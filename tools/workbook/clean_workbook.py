"""
clean_workbook.py - makes the final, lean workbook.

Removes sheets that the report does not need (Guide, eNRTL_summary and the two
Pitzer-databank copies), links the summary sheet directly to the calculation
sheets, moves the eNRTL parameter table into eNRTL_vs_Pitzer, replaces
work-in-progress notes with short descriptions and adds a Contents sheet.
Usage:  python clean_workbook.py input.xlsx output.xlsx
Requires LibreOffice with its Python (python3-uno). Run fix_chart_titles.py afterwards.
"""
import uno, sys, time, subprocess
from com.sun.star.beans import PropertyValue
def P(n, v): p = PropertyValue(); p.Name = n; p.Value = v; return p
src, dst = sys.argv[1], sys.argv[2]
proc = subprocess.Popen(['soffice', '--headless', '--invisible', '--norestore',
                         '--accept=socket,host=localhost,port=2004;urp;'])
for i in range(60):
    try:
        local = uno.getComponentContext()
        res = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = res.resolve("uno:socket,host=localhost,port=2004;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
desk = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
doc = desk.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (P("Hidden", True),))
S = doc.Sheets
def cell(sh, a): return S.getByName(sh).getCellRangeByName(a)
def put(sh, a, v):
    c = cell(sh, a)
    if isinstance(v, str):
        c.setFormula(v) if v.startswith('=') else c.setString(v)
    else: c.setValue(float(v))

# 1) summary sheet: link directly to the calculation sheets instead of eNRTL_summary
links = {'B5': '$NaCl_compare.C36', 'C5': '$NaCl_compare.G36', 'B6': '$NaCl_compare.C37', 'C6': '$NaCl_compare.G37',
         'B7': '$NaCl_compare.C38', 'C7': '$NaCl_compare.G38', 'B8': '$KCl_compare.C33', 'C8': '$KCl_compare.C33',
         'B9': '$KCl_compare.C34', 'C9': '$KCl_compare.C34', 'B11': '$NaCl_compare.D40', 'C11': '$NaCl_compare.G40',
         'F11': '$NaCl_compare.C40', 'B12': '$KCl_compare.D37', 'C12': '$KCl_compare.D37', 'F12': '$KCl_compare.C37'}
for a, r in links.items(): put('eNRTL_vs_Pitzer', a, '=' + r)

# 2) move the eNRTL parameter table (eNRTL_summary A18:G28) under the summary (row 43)
summ = S.getByName('eNRTL_vs_Pitzer')
srcr = S.getByName('eNRTL_summary').getCellRangeByName('A18:G28').RangeAddress
dest = summ.getCellRangeByName('A43').CellAddress
summ.copyRange(dest, srcr)
put('eNRTL_vs_Pitzer', 'A43', 'eNRTL parameters at 25 °C (tau = C + D/298.15)')

# 3) delete sheets that are not needed
for n in ['Guide', 'eNRTL_summary', 'Aspen_NaCl_Pitzer_db', 'Aspen_KCl_Pitzer_db']:
    if S.hasByName(n): S.removeByName(n)

# 4) replace work-in-progress instructions with short descriptions
txt = {
 ('Aspen_NaCl', 'A1'): 'Aspen run S-1 (NaCl + H2O, 25 °C, 1 atm): eNRTL (ENRTL-RK), databank parameters',
 ('Aspen_NaCl', 'A2'): 'Columns A-G: Aspen sensitivity results; columns H-K: gamma±, phi calculated from them.',
 ('Aspen_NaCl_reg', 'A1'): 'Aspen run S-1: eNRTL with the regressed H2O-NaCl parameters (case NACLGAM), NaCl(s) A = -203.531',
 ('Aspen_NaCl_reg', 'A2'): 'Columns A-G: Aspen sensitivity results; columns H-K: gamma±, phi calculated from them.',
 ('Aspen_NaCl_Pitzer', 'A1'): 'Aspen run S-1 (NaCl + H2O, 25 °C, 1 atm): Pitzer (PITZER) with regressed parameters',
 ('Aspen_NaCl_Pitzer', 'A2'): 'Columns A-G: Aspen sensitivity results; columns H-K: gamma±, phi calculated from them.',
 ('Aspen_NaCl_Pitzer', 'A3'): 'Case PITNACL: GMPTB0 = 0.0762793, GMPTB1 = 0.269505, GMPTC = 0.0012455; NaCl(s) A = -203.4464.',
 ('Aspen_KCl', 'A1'): 'Aspen run S-2 (KCl + H2O, 25 °C, 1 atm): eNRTL (ENRTL-RK), databank parameters',
 ('Aspen_KCl', 'A2'): 'Columns A-G: Aspen sensitivity results; columns H-K: gamma±, phi calculated from them.',
 ('Aspen_KCl_Pitzer', 'A1'): 'Aspen run S-2 (KCl + H2O, 25 °C, 1 atm): Pitzer (PITZER) with regressed parameters',
 ('Aspen_KCl_Pitzer', 'A2'): 'Columns A-G: Aspen sensitivity results; columns H-K: gamma±, phi calculated from them.',
 ('Aspen_KCl_Pitzer', 'A3'): 'Case PITKCL: GMPTB0 = 0.0463169, GMPTB1 = 0.218427, GMPTC = -0.00039545; KCl(s) A = -226.338 (databank).',
 ('Ternary_solubility', 'A2'): 'Aspen runs S-3 and S-4 (VARY, MNA, MK) and experimental 25 °C points in molality.',
 ('Ternary_solubility', 'K11'): '',
 ('Ternary_Pitzer', 'A2'): 'Aspen runs S-3/S-4 with Pitzer. Columns A-G: databank parameters and databank mixing terms (theta = +0.007, psi = 0). Columns I-O: regressed parameters (PITNACL, PITKCL) + literature theta = -0.012, psi = -0.0018 (final).',
 ('BPE', 'A2'): 'Aspen runs S-5 and S-6 (VARY, TB, M) at 1 atm; row 5 = pure water. BPE = TB - TB(pure water).',
 ('BPE', 'N38'): 'No tabulated BPE curve for KCl(aq) was found; KCl is compared only at saturation.',
 ('BPE_Pitzer', 'A2'): 'Aspen runs S-5/S-6 with Pitzer at 1 atm; row 5 = pure water (100.188 °C with PITZER, 100.05 °C with ENRTL-RK; the offset cancels in the BPE).',
 ('BPE_Pitzer', 'M31'): 'Literature: NaCl 108.668 °C at 40.7 g/100 g H2O; KCl 108.6 °C (see Sources).',
 ('eNRTL_vs_Pitzer', 'A2'): 'Summary of all results (report Tables 3-8). Column D (Pitzer databank parameters) holds values from the earlier Pitzer runs; all other columns are linked to the calculation sheets.',
 ('Sources', 'C11'): 'Aspen Plus V11 sensitivity runs S-1 to S-6 (this work).',
 ('Sources', 'C15'): 'Aspen Plus V11 sensitivity runs S-1 to S-6 with the PITZER property method (this work).',
}
for (sh, a), v in txt.items(): put(sh, a, v)

# 5) Contents sheet
S.insertNewByName('Contents', 0)
rows = [
 ('CHE 5321 Project 3: H2O + NaCl + KCl, eNRTL vs. Pitzer (Aspen Plus V11)', '', ''),
 ('', '', ''),
 ('Sheet', 'What it contains', 'Used in report'),
 ('eNRTL_vs_Pitzer', 'Summary of all results; Pitzer, eNRTL and solubility-constant parameters', 'Tables 3-8'),
 ('Pitzer_regression', 'Aspen Data Regression System results (PITNACL, PITKCL) and fit profiles', 'Table 4'),
 ('Sources', 'References for all experimental data and literature parameters', 'Table 1'),
 ('NaCl_compare', 'NaCl gamma± and phi: Hamer & Wu vs. eNRTL (databank and regressed)', 'Fig. 2, Table 5'),
 ('NaCl_Pitzer_compare', 'NaCl gamma± and phi: Hamer & Wu vs. Pitzer', 'Fig. 2, Table 5'),
 ('KCl_compare', 'KCl gamma± and phi: Hamer & Wu vs. eNRTL', 'Fig. 3, Table 5'),
 ('KCl_Pitzer_compare', 'KCl gamma± and phi: Hamer & Wu vs. Pitzer', 'Fig. 3, Table 5'),
 ('Aspen_NaCl, Aspen_NaCl_reg, Aspen_NaCl_Pitzer', 'Aspen run S-1 results (eNRTL databank, eNRTL regressed, Pitzer)', 'Fig. 2'),
 ('Aspen_KCl, Aspen_KCl_Pitzer', 'Aspen run S-2 results (eNRTL, Pitzer)', 'Fig. 3'),
 ('Ternary_solubility', 'Runs S-3/S-4 with eNRTL, experimental isotherm (Thomsen), invariant points', 'Figs. 4-5, Table 6'),
 ('Ternary_Pitzer', 'Runs S-3/S-4 with Pitzer (databank and final mixing terms)', 'Figs. 4-5, Table 6'),
 ('BPE', 'Runs S-5/S-6 with eNRTL, Hakuta data, saturated solutions', 'Fig. 6, Table 7'),
 ('BPE_Pitzer', 'Runs S-5/S-6 with Pitzer and comparison of all models', 'Fig. 6, Table 7'),
 ('', '', ''),
 ('Figures 2, 3, 4 and 6 are drawn from these sheets by figure_code/make_figures.py; Figure 5 by figure_code/fig5_ternary_wt.py.', '', ''),
]
for i, (a, b, c) in enumerate(rows, 1):
    put('Contents', f'A{i}', a); put('Contents', f'B{i}', b); put('Contents', f'C{i}', c)
ws = S.getByName('Contents')
for a in ['A1', 'A3:C3']: ws.getCellRangeByName(a).setPropertyValue('CharWeight', 150.0)
for i, w in enumerate([9500, 15500, 4200]): ws.Columns.getByIndex(i).Width = w
ctrl = doc.getCurrentController(); ctrl.setActiveSheet(ws)

doc.calculateAll()
doc.storeToURL(uno.systemPathToFileUrl(dst), (P("FilterName", "Calc MS Excel 2007 XML"),))
doc.close(True); proc.terminate()
print('ok')

"""
extract_data.py  -  Step 1 of the figure workflow (Figures 2-5).

Reads the project workbook (Project3_NaCl_KCl_eNRTL_vs_Pitzer.xlsx) and
writes data.json with every series that make_figures.py plots.
Nothing is computed here: values are copied exactly as they appear in
the workbook (cached values of the formula cells).

Usage:
    python extract_data.py Project3_NaCl_KCl_eNRTL_vs_Pitzer.xlsx data.json
Requires: openpyxl
"""
import sys, json, openpyxl

xlsx = sys.argv[1] if len(sys.argv) > 1 else 'Project3_NaCl_KCl_eNRTL_vs_Pitzer.xlsx'
out = sys.argv[2] if len(sys.argv) > 2 else 'data.json'
wb = openpyxl.load_workbook(xlsx, data_only=True)

def col(letter):
    return openpyxl.utils.column_index_from_string(letter)

def block(sheet, first_row, cols):
    """Read rows from first_row down until column cols[0] is empty."""
    ws = wb[sheet]
    rows, r = [], first_row
    while True:
        v0 = ws.cell(r, col(cols[0])).value
        if v0 is None or isinstance(v0, str):
            break
        rows.append([ws.cell(r, col(c)).value for c in cols])
        r += 1
    return rows

D = {  # binary activity / osmotic coefficients at 25 C (Figures 2 and 3)
    # m, phi exp, gamma exp, gamma eNRTL databank, phi eNRTL databank,
    # gamma eNRTL regressed (NACLGAM), phi eNRTL regressed
    'nacl':  block('NaCl_compare', 5, ['A', 'B', 'C', 'D', 'E', 'M', 'N']),
    # m, phi exp, gamma exp, gamma eNRTL databank, phi eNRTL databank
    'kcl':   block('KCl_compare', 5, ['A', 'B', 'C', 'D', 'E']),
    # m (MAPP), gamma Pitzer regressed, phi Pitzer regressed
    'naclP': block('Aspen_NaCl_Pitzer', 5, ['G', 'H', 'I']),
    'kclP':  block('Aspen_KCl_Pitzer', 5, ['G', 'H', 'I']),
}

T = {  # ternary solubility isotherm at 25 C, (m NaCl, m KCl) (Figure 4)
    'exp': block('Ternary_solubility', 5, ['I', 'J']),            # Thomsen (2009)
    'ed3': block('Ternary_solubility', 5, ['B', 'C']),            # eNRTL databank, S-3
    'ed4': block('Ternary_solubility', 5, ['F', 'G']),            # eNRTL databank, S-4
    'em3': block('Ternary_solubility', 33, ['B', 'C']),           # eNRTL + B&C pair, S-3
    'em4': block('Ternary_solubility', 33, ['F', 'G']),           # eNRTL + B&C pair, S-4
    'er3': block('Ternary_solubility', 61, ['B', 'C']),           # eNRTL regressed + pair, S-3
    'er4': block('Ternary_solubility', 61, ['F', 'G']),           # eNRTL regressed + pair, S-4
    'pd3': block('Ternary_Pitzer', 5, ['B', 'C']),                # Pitzer databank, S-3
    'pd4': block('Ternary_Pitzer', 5, ['F', 'G']),                # Pitzer databank, S-4
    'pr3': block('Ternary_Pitzer', 5, ['J', 'K']),                # Pitzer regressed + lit., S-3
    'pr4': block('Ternary_Pitzer', 5, ['N', 'O']),                # Pitzer regressed + lit., S-4
}

B = {  # boiling-point elevation at 1 atm, (m, BPE in K) (Figure 5)
    'enrtl_NaCl':     block('BPE', 5, ['C', 'D']),                # S-5 eNRTL databank
    'enrtl_KCl':      block('BPE', 5, ['I', 'J']),                # S-6 eNRTL databank
    'enrtl_reg_NaCl': block('BPE', 5, ['AD', 'AE']),              # S-5 eNRTL regressed
    'hakuta':         block('BPE_Pitzer', 5, ['N', 'O']),         # Hakuta et al. (1974)
    'pit_NaCl':       block('BPE_Pitzer', 5, ['C', 'D']),         # S-5 Pitzer regressed
    'pit_KCl':        block('BPE_Pitzer', 5, ['I', 'J']),         # S-6 Pitzer regressed
}

json.dump({'D': D, 'T': T, 'B': B}, open(out, 'w'), indent=1)
print('wrote', out)

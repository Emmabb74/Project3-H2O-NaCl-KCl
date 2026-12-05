# CHE 5321 Project 3: H2O + NaCl + KCl, Electrolyte NRTL vs. Pitzer

Code and data for the CHE 5321 Project 3 report *H2O + NaCl + KCl: Electrolyte NRTL vs. Pitzer*
(Emmanuel Balderas Barrales, December 2026).

The system was modeled in Aspen Plus V11 with the eNRTL (ENRTL-RK) and Pitzer (PITZER) property
methods and compared with literature data for activity and osmotic coefficients (25 °C),
NaCl + KCl solubility (25 °C) and boiling point elevation (1 atm).

## Contents

| Folder / file | What it is |
|---|---|
| `data/Project3_NaCl_KCl_eNRTL_vs_Pitzer.xlsx` | Excel workbook with the experimental data, all Aspen results, the deviation calculations and the values of the report tables. The first sheet, `Contents`, says what each sheet holds and where it is used in the report. |
| `data/data.json` | The data plotted in Figures 2–5, read from the workbook by `extract_data.py`. |
| `scripts/extract_data.py` | Reads the workbook and writes `data.json`. |
| `scripts/make_figures.py` | Draws Figures 2–5 of the report from `data.json`. |
| `scripts/fig1_workflow.tex` | LaTeX (TikZ) source of Figure 1, the Aspen Plus workflow. |
| `figures/` | Figures 1–5 as PDF and PNG. |
| `tools/workbook/` | Python scripts used to update and clean the workbook (see below). Not needed to make the figures. |

The Aspen Plus files (`.apwz`) are submitted with the report.

## Figures

| Figure | Content | Made by |
|---|---|---|
| 1 | Aspen Plus calculation scheme | `scripts/fig1_workflow.tex` |
| 2 | NaCl: activity and osmotic coefficients at 25 °C | `make_figures.py` → `fig2_nacl.pdf` |
| 3 | KCl: activity and osmotic coefficients at 25 °C | `make_figures.py` → `fig3_kcl.pdf` |
| 4 | Solubility of NaCl and KCl in water at 25 °C | `make_figures.py` → `fig4_tern.pdf` |
| 5 | Boiling point elevation at 1 atm | `make_figures.py` → `fig5_bpe.pdf` |

The figures show the final eNRTL and final Pitzer models only.

## How to reproduce the figures

```bash
pip install -r requirements.txt
python scripts/extract_data.py data/Project3_NaCl_KCl_eNRTL_vs_Pitzer.xlsx data/data.json
python scripts/make_figures.py data/data.json figures/
pdflatex -output-directory figures scripts/fig1_workflow.tex     # optional, Figure 1
```

The figures produced this way are identical to the ones in the report.

## Workbook tools (`tools/workbook/`)

These scripts record how the workbook was updated after the Pitzer regression and then cleaned.
They use LibreOffice through its Python interface (`python3-uno`), which keeps the formulas and
charts of the workbook.

| Script | Purpose |
|---|---|
| `build_regression_data.py` | Final Aspen results (runs S-1 to S-6 with the regressed Pitzer parameters, regressions PITNACL and PITKCL) and the cells where they go → `regression_cells.json` |
| `update_workbook.py` | Writes `regression_cells.json` into the workbook |
| `clean_workbook.py` | Removes sheets not needed for the report, adds the `Contents` sheet |
| `fix_chart_titles.py` | Restores the chart legend names after LibreOffice saves the file |
| `export_charts.py` | Exports the workbook charts to PNG/SVG for a visual check |

## Data sources

Hamer & Wu (1972) for activity and osmotic coefficients; Thomsen (2009) for the ternary
solubility; Hakuta et al. (1974) and literature boiling points for the boiling point elevation.
Full references are in the report and in the `Sources` sheet of the workbook.

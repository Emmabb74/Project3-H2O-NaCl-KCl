"""
make_figures.py  -  Step 2 of the figure workflow.

Draws Figures 2-5 of the report from data.json (made by extract_data.py
from the project workbook). Only the final model of each type is shown:
  eNRTL  = final eNRTL parameters (fitted H2O-NaCl pair, databank H2O-KCl
           pair, Bhattacharia & Chen NaCl-KCl pair)
  Pitzer = final Pitzer parameters (fitted NaCl and KCl, literature theta, psi)
Output (PDF):
  fig2_nacl.pdf  - NaCl: (a) gamma± vs sqrt(m), (b) osmotic coefficient
  fig3_kcl.pdf   - KCl:  (a) gamma± vs sqrt(m), (b) osmotic coefficient
  fig4_tern.pdf  - NaCl + KCl + H2O solubility diagram at 25 C
  fig5_bpe.pdf   - boiling point elevation at 1 atm, (a) NaCl, (b) KCl

Usage:
    python make_figures.py data.json figs/
Requires: numpy, matplotlib
Fixed numbers in this file: Debye-Hückel slope 0.5108 (25 C) and the
literature boiling points of the saturated solutions quoted in the report
(NaCl 6.964 mol/kg, 8.668 K; KCl 8.6 K).
"""
import sys, os, json
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 10, 'font.family': 'serif', 'axes.linewidth': 0.8,
                     'legend.fontsize': 8, 'legend.frameon': False})
DATA = sys.argv[1] if len(sys.argv) > 1 else 'data.json'
O = sys.argv[2] if len(sys.argv) > 2 else 'figs/'
os.makedirs(O, exist_ok=True)
J = json.load(open(DATA)); D, T, B = J['D'], J['T'], J['B']
CE, CP = '#1f77b4', '#d62728'            # eNRTL blue, Pitzer red
EXP = dict(ls='none', marker='o', ms=4.5, mfc='white', mec='k', mew=1.0)

def A(rows, cols):
    """Rows of the given columns where every value is present, as columns."""
    a = [[r[c] for c in cols] for r in rows if all(r[c] is not None and r[c] != '' for c in cols)]
    return np.array(a, float).T

# ---------------- Figures 2 and 3: single-salt solutions ----------------
def binfig(key, fn, ecols):
    m, phe, ge = A(D[key], [0, 1, 2])                    # Hamer & Wu
    me, gE, pE = A(D[key], [0] + ecols)                   # final eNRTL
    mp, gp, pp = A(D[key + 'P'], [0, 1, 2])               # final Pitzer
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.4))
    xs = np.sqrt(np.linspace(1e-4, m.max(), 200))
    ax[0].plot(np.sqrt(m), ge, label='Hamer & Wu (1972)', **EXP)
    ax[0].plot(np.sqrt(me), gE, '-', c=CE, lw=1.5, label='eNRTL')
    ax[0].plot(np.sqrt(mp), gp, '--', c=CP, lw=1.5, label='Pitzer')
    ax[0].plot(xs, 10**(-0.5108*xs), ':', c='gray', label='Debye–Hückel limiting law')
    ax[0].set_ylim(0.5, 1.06)
    ax[0].set_xlabel(r'$m^{1/2}$ / (mol kg$^{-1}$)$^{1/2}$'); ax[0].set_ylabel(r'$\gamma_\pm$')
    s = m >= 0.005; ax[1].plot(m[s], phe[s], **EXP)
    s = me >= 0.005; ax[1].plot(me[s], pE[s], '-', c=CE, lw=1.5)
    s = mp >= 0.005; ax[1].plot(mp[s], pp[s], '--', c=CP, lw=1.5)
    ax[1].set_xlabel(r'$m$ / mol kg$^{-1}$'); ax[1].set_ylabel(r'osmotic coefficient $\phi$')
    for a, l in zip(ax, 'ab'): a.text(0.03, 0.96, f'({l})', transform=a.transAxes, va='top', fontweight='bold')
    h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc='lower center', ncol=4, fontsize=8)
    fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig(O + fn); plt.close(fig)

binfig('nacl', 'fig2_nacl.pdf', [5, 6])   # NaCl: fitted eNRTL parameters (final)
binfig('kcl', 'fig3_kcl.pdf', [3, 4])     # KCl: databank eNRTL parameters (final, not refitted)

# ---------------- Figure 4: mixed-salt solubility ----------------
def iso(k):
    """Join the KCl-saturated (S-3) and NaCl-saturated (S-4) branches at the invariant point."""
    a = A(T[k + '3'], [0, 1]).T; b = A(T[k + '4'], [0, 1]).T
    inv = a[-1]; a = a[a[:, 0] < inv[0] - 1e-3]; b = b[b[:, 1] < inv[1] - 1e-3]
    return np.vstack([a, inv, b[::-1]]), inv

fig, ax = plt.subplots(figsize=(5.6, 4.2))
for k, lab, c, ls in [('er', 'eNRTL', CE, '-'), ('pr', 'Pitzer', CP, '--')]:
    cur, inv = iso(k)
    ax.plot(cur[:, 0], cur[:, 1], ls, c=c, lw=1.6, label=lab)
    ax.plot(*inv, 'D', c=c, ms=5)
ex = A(T['exp'], [0, 1]).T
ax.plot(ex[:, 0], ex[:, 1], label='Experimental (Thomsen 2009)', zorder=5, **EXP)
ax.set_xlim(0, 7.2); ax.set_ylim(0, 5.6)
ax.set_xlabel(r'NaCl molality / mol kg$^{-1}$'); ax.set_ylabel(r'KCl molality / mol kg$^{-1}$')
ax.text(1.3, 1.3, 'Unsaturated solution\n(no solid)', ha='center', fontsize=9)
ax.text(2.0, 4.7, 'Solid KCl forms', ha='center', fontsize=9)
ax.text(6.45, 2.3, 'Solid NaCl\nforms', ha='center', fontsize=9)
ax.annotate('Both salts saturated\n(invariant point)', xy=(5.12, 2.2), xytext=(5.6, 3.6), fontsize=9,
            ha='center', arrowprops=dict(arrowstyle='->', lw=0.7))
ax.legend(loc='upper right', fontsize=8)
fig.tight_layout(); fig.savefig(O + 'fig4_tern.pdf'); plt.close(fig)

# ---------------- Figure 5: boiling point elevation ----------------
def cl(rows):
    """BPE curve up to the predicted saturation (last point = largest molality)."""
    a = A(rows, [0, 1]).T; i = np.argmax(a[:, 0]); return a[:i + 1]

fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.2))
h = A(B['hakuta'], [0, 1]).T
for key, lab, c, ls in [('enrtl_reg_NaCl', 'eNRTL', CE, '-'), ('pit_NaCl', 'Pitzer', CP, '--')]:
    a = cl(B[key]); ax[0].plot(a[:, 0], a[:, 1], ls, c=c, lw=1.5, label=lab); ax[0].plot(a[-1, 0], a[-1, 1], 'D', c=c, ms=5)
ax[0].plot(h[:, 0], h[:, 1], label='Hakuta et al. (1974)', **EXP)
ax[0].plot(6.964, 8.668, 'k*', ms=10, label='saturated solution (lit.)')
for key, lab, c, ls in [('enrtl_KCl', 'eNRTL', CE, '-'), ('pit_KCl', 'Pitzer', CP, '--')]:
    a = cl(B[key]); ax[1].plot(a[:, 0], a[:, 1], ls, c=c, lw=1.5, label=lab); ax[1].plot(a[-1, 0], a[-1, 1], 'D', c=c, ms=5)
ax[1].axhline(8.6, c='k', lw=0.7, ls=':', label='saturated solution (lit., 8.6 K)')
for i, a in enumerate(ax):
    a.set_xlabel(r'$m$ / mol kg$^{-1}$'); a.set_ylabel('BPE / K')
    a.text(0.03, 0.96, f'({"ab"[i]}) {["NaCl", "KCl"][i]}', transform=a.transAxes, va='top', fontweight='bold')
    a.legend(loc='lower right', fontsize=7.5); a.set_xlim(0, 8.2); a.set_ylim(0, 10)
fig.tight_layout(); fig.savefig(O + 'fig5_bpe.pdf'); plt.close(fig)
print('figures written to', O)

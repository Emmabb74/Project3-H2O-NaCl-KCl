"""
build_regression_data.py - writes regression_cells.json.

Holds the final Aspen results that were typed in from the Aspen Plus V11 forms
(runs S-1 to S-6 with the regressed Pitzer parameters and the Data Regression
System results of PITNACL and PITKCL) and lists the workbook cells where each
value goes, including the new sheet Pitzer_regression.
Usage:  python build_regression_data.py      -> regression_cells.json
"""
import json
cells=[]; new=[]; bold=[]; fmts=[]
def c(sh,a,v): cells.append([sh,a,v])
def n(a,v,b=False):
    new.append(['Pitzer_regression',a,v]); 
    if b: bold.append(a)
cols='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# ---------- S-1 (final run, A = -203.4464)
s1=[l.split() for l in """0.001 0.965118277 0.999964387 0.00100000784
0.002 0.951863025 0.99992909 0.00200001568
0.005 0.927402934 0.999824171 0.00500003919
0.01 0.902466495 0.999651256 0.0100000784
0.02 0.871297197 0.999309646 0.0200001568
0.05 0.820835506 0.998301636 0.0500003919
0.1 0.777499371 0.996646246 0.100000784
0.2 0.733022251 0.993366491 0.200001568
0.4 0.692101762 0.986819484 0.400003135
0.5 0.680763737 0.983532119 0.500003919
0.6 0.672540054 0.980229736 0.600004703
0.7 0.666503016 0.97690973 0.700005486
0.8 0.662096231 0.973570073 0.80000627
0.9 0.658960545 0.970209086 0.900007054
1 0.656851091 0.966825327 1.00000784
1.2 0.655060238 0.959984592 1.20000941
1.4 0.655799533 0.953039364 1.40001097
1.6 0.658522817 0.945982861 1.60001254
1.8 0.662882465 0.938809672 1.80001411
2 0.668645377 0.931515539 2.00001568
2.5 0.68823849 0.912731737 2.50001959
3 0.714190411 0.893144534 3.00002351
4 0.782894736 0.851562331 4.00003135
4.5 0.825382296 0.829612326 4.50003527
5 0.873443785 0.806941714 5.00003919
5.5 0.927357068 0.78360222 5.50004311
6 0.987504184 0.759653531 6.00004703
6.144 1.00604791 0.752652542 6.14404816
6.5 1.00604501 0.752653626 6.14402593
7 1.00606617 0.752645732 6.14418781""".splitlines()]
assert len(s1)==30
for i,(v,g,aw,m) in enumerate(s1):
    r=5+i; sh='Aspen_NaCl_Pitzer'
    for col,val in zip('ABCDEFG',[i+1,'OK',float(v),float(g),float(g),float(aw),float(m)]): c(sh,f'{col}{r}',val)
c('Aspen_NaCl_Pitzer','A3','PITZER property method with NaCl parameters regressed in Aspen DRS (case PITNACL: GMPTB0 = 0.0762793, GMPTB1 = 0.269505, GMPTC = 0.0012455); S-1 run with NaCl(s) A = -203.4464. GNA = GCL in this run. Databank results kept in sheet Aspen_NaCl_Pitzer_db.')
# ---------- S-2
s2=[l.split() for l in """0.001 0.964966909 0.99996439 0.00100000784
0.002 0.951568428 0.999929101 0.00200001568
0.005 0.926703985 0.999824238 0.00500003919
0.01 0.901145145 0.999651514 0.0100000784
0.02 0.868845935 0.999310632 0.0200001568
0.05 0.815483357 0.998307275 0.0500003919
0.1 0.768132975 0.99666681 0.100000784
0.2 0.71705839 0.993439759 0.200001568
0.4 0.665401003 0.987075731 0.400003135
0.5 0.649289477 0.983914932 0.500003919
0.6 0.636510034 0.980761322 0.600004703
0.7 0.626064001 0.97761187 0.700005486
0.8 0.617346658 0.97446431 0.80000627
0.9 0.60996411 0.971316849 0.900007054
1 0.603645444 0.968168009 1.00000784
1.2 0.59347244 0.96186139 1.20000941
1.4 0.585784565 0.955536406 1.40001097
1.6 0.579953494 0.949186946 1.60001254
1.8 0.575570425 0.942808303 1.80001411
2 0.572353826 0.93639686 2.00001568
2.5 0.568209813 0.920208469 2.50001959
3 0.568186877 0.903774322 3.00002351
4 0.576494868 0.870153591 4.00003135
4.5 0.583715991 0.852986634 4.50003527
4.803 0.588620251 0.842993767 4.78822455
5 0.588620262 0.842993746 4.78822517
5.5 0.588620258 0.842993753 4.78822496""".splitlines()]
assert len(s2)==27
for i,(v,g,aw,m) in enumerate(s2):
    r=5+i; sh='Aspen_KCl_Pitzer'
    for col,val in zip('ABCDEFG',[i+1,'OK',float(v),float(g),float(g),float(aw),float(m)]): c(sh,f'{col}{r}',val)
c('Aspen_KCl_Pitzer','A3','PITZER property method with KCl parameters regressed in Aspen DRS (case PITKCL: GMPTB0 = 0.0463169, GMPTB1 = 0.218427, GMPTC = -0.00039545); S-2 run, KCl(s) A = databank value (-226.338). Databank results kept in sheet Aspen_KCl_Pitzer_db.')
# ---------- S-3 / S-4 into lit columns
s3=[l.split() for l in """0 0 4.78811264
0.5 0.500003919 4.47390539
1 1.00000784 4.16980466
1.5 1.50001176 3.87617235
2 2.00001568 3.59360098
2.5 2.50001959 3.32256487
3 3.00002351 3.06349478
3.5 3.50002743 2.81676568
4 4.00003135 2.58268491
4.5 4.50003527 2.36148119
5 5.00003919 2.1532951
5.5 5.12443331 2.10350068
6 5.12459798 2.10353053""".splitlines()]
for i,row in enumerate(s3):
    for col,val in zip('IJK',row): c('Ternary_Pitzer',f'{col}{5+i}',float(val))
s4=[l.split() for l in """0 6.14398557 0
0.25 6.01835856 0.250001959
0.5 5.89378482 0.500003919
0.75 5.77047648 0.750005878
1 5.64838484 1.00000784
1.25 5.5275221 1.2500098
1.5 5.40790027 1.50001176
1.75 5.28953158 1.75001372
2 5.17242844 2.00001568
2.25 5.12440689 2.10350183
2.5 5.12462666 2.1035354
3 5.12435935 2.10348789""".splitlines()]
for i,row in enumerate(s4):
    for col,val in zip('MNO',row): c('Ternary_Pitzer',f'{col}{5+i}',float(val))
c('Ternary_Pitzer','I3','S-3 Pitzer regressed + lit. theta, psi (KCl-sat.)')
c('Ternary_Pitzer','M3','S-4 Pitzer regressed + lit. theta, psi (NaCl-sat.)')
c('Ternary_Pitzer','A3','S-3 Pitzer default, databank binaries (KCl-sat.)')
c('Ternary_Pitzer','E3','S-4 Pitzer default, databank binaries (NaCl-sat.)')
c('Ternary_Pitzer','A2','Yellow = Aspen S-3/S-4 results (VARY, MNA, MK). Columns A-G: databank binary parameters and databank mixing terms (theta = +0.007, psi = 0), NaCl(s) A = -203.441. Columns I-O: binary parameters regressed in Aspen DRS (PITNACL, PITKCL) + literature theta = -0.012, psi = -0.0018 (Pitzer & Kim 1974; Harvie et al. 1984), NaCl(s) A = -203.4464.')
c('Ternary_Pitzer','A26','Pitzer default (databank binaries, theta, psi)')
c('Ternary_Pitzer','A27','Pitzer regressed + literature theta, psi')
c('Ternary_Pitzer','H33','Pitzer default')
c('Ternary_Pitzer','I33','Pitzer reg. + lit.')
c('Ternary_Pitzer','M33','Dev. Pitzer reg. + lit.')
# ---------- S-5 / S-6
s5=[l.split() for l in """100.18787 0
100.421098 0.250001959
100.655585 0.500003919
101.143927 1.00000784
101.661783 1.50001176
102.210738 2.00001568
102.790817 2.50001959
103.401559 3.00002351
104.041394 3.50002743
104.708327 4.00003135
105.399932 4.50003527
106.113428 5.00003919
106.845732 5.50004311
107.593503 6.00004703
108.353169 6.50005095
109.12096 7.00005486
109.378885 7.16693729
109.378696 7.16730122
109.378693 7.16699621
109.378693 7.16724903
109.378693 7.1670413""".splitlines()]
for i,(t,m) in enumerate(s5):
    c('BPE_Pitzer',f'B{5+i}',float(t)); c('BPE_Pitzer',f'C{5+i}',float(m))
s6=[l.split() for l in """100.18787 0
100.4197 0.250001959
100.650931 0.500003919
101.128635 1.00000784
101.630867 1.50001176
102.159377 2.00001568
102.714443 2.50001959
103.295404 3.00002351
103.900926 3.50002743
104.529157 4.00003135
105.177825 4.50003527
105.845997 5.00003919
106.527768 5.50004311
107.221126 6.00004703
107.66216 6.31457277
107.66186 6.3147972
107.661856 6.31466199
107.661856 6.31474124""".splitlines()]
for i,(t,m) in enumerate(s6):
    c('BPE_Pitzer',f'H{5+i}',float(t)); c('BPE_Pitzer',f'I{5+i}',float(m))
c('BPE_Pitzer','A3','S-5 Pitzer (regressed binaries): NaCl + H2O')
c('BPE_Pitzer','G3','S-6 Pitzer (regressed binaries): KCl + H2O')
c('BPE_Pitzer','M27','NaCl, Pitzer regressed'); c('BPE_Pitzer','M29','KCl, Pitzer regressed')
# ---------- summary sheet
old={5:0.001149567269065,6:0.000866067823389644,7:0.00458167330677285,8:0.000904088255511328,9:0.000764659777574027,10:0.0033116197183099,11:6.14468,12:4.7842,13:5.13403,14:2.10114,15:-0.0405753424657534,16:0.0132316833500062,17:0.0278100680730489,18:7.16395,19:9.20699999999999,20:6.3354,21:7.467}
for r,v in old.items(): c('eNRTL_vs_Pitzer',f'D{r}',v)
c('eNRTL_vs_Pitzer','D4','Pitzer databank binaries + lit. theta, psi (before DRS regression; static values)')
c('eNRTL_vs_Pitzer','E4','Pitzer regressed (Aspen DRS) + lit. theta, psi (final)')
c('eNRTL_vs_Pitzer','A2','eNRTL columns and the final Pitzer column (E) are linked to the calculation sheets. Column D keeps the earlier Pitzer results (Pitzer & Mayorga databank binaries, NaCl(s) A = -203.441) as static values for comparison.')
c('eNRTL_vs_Pitzer','F25','Regressed, Aspen DRS (this work)'); c('eNRTL_vs_Pitzer','G25','Std. deviation')
for r,(v,s) in zip(range(26,32),[(0.0762793,0.000257283),(0.269505,0.00161203),(0.0012455,4.90717e-05),(0.0463169,0.000202831),(0.218427,0.00103926),(-0.00039545,4.84684e-05)]):
    c('eNRTL_vs_Pitzer',f'F{r}',v); c('eNRTL_vs_Pitzer',f'G{r}',s)
c('eNRTL_vs_Pitzer','F32','not regressed (lit. value used)'); c('eNRTL_vs_Pitzer','F33','not regressed (lit. value used)')
c('eNRTL_vs_Pitzer','D36','A Pitzer (final)'); c('eNRTL_vs_Pitzer','D37',-203.4464)
c('eNRTL_vs_Pitzer','A40','Pitzer NaCl(s) A: databank -203.587 -> -203.441 (+0.146, databank binaries; solubility 5.898 -> 6.1447 mol/kg) -> -203.4464 (-0.0054 = 2[ln(6.144/6.1533) + ln(1.00605/1.00726)] after the DRS regression; solubility 6.1533 -> 6.1440 mol/kg). KCl(s) A left at the databank value (4.7882 mol/kg).')
c('NaCl_Pitzer_compare','A2','Experimental values linked from NaCl_compare; eNRTL = eNRTL, regressed; Pitzer from Aspen_NaCl_Pitzer (PITZER with NaCl parameters regressed in Aspen DRS, case PITNACL).')
c('KCl_Pitzer_compare','A2','Experimental values linked from KCl_compare; eNRTL = eNRTL databank; Pitzer from Aspen_KCl_Pitzer (PITZER with KCl parameters regressed in Aspen DRS, case PITKCL).')

# ---------- new sheet
r=1
n('A1','Pitzer regression in Aspen Plus V11 Data Regression System (DRS): cases PITNACL and PITKCL',True)
n('A2','All values copied from the Aspen DRS results forms (Parameters, Sum of Squares, Correlation, Profiles). Deviation columns are formulas.')
n('A4','Regression setup',True)
setup=[('Property method','PITZER (GMPT1 liquid, ESRKS vapor)'),('Chemistry ID / approach','GLOBAL; apparent components (Use true components unchecked)'),
('Objective / algorithm','Maximum likelihood; New Britt-Luecke; Deming initialization'),
('Data sets NaCl','HWNACL (GAMMAM) + HWNACLPH (OSMOT), Hamer & Wu (1972), 16 points each, 0.1-6.0 mol/kg, 25 °C, 1.01325 bar'),
('Data sets KCl','HWKCL (GAMMAM) + HWKCLPH (OSMOT), Hamer & Wu (1972), 13 points each, 0.1-4.5 mol/kg, 25 °C, 1.01325 bar'),
('Standard deviations','gamma± 1 %, phi 0.5 %, x(water) 0.1 %'),
('Regressed parameters','GMPTB0, GMPTB1, GMPTC element 1 (25 °C value) for NA+/CL- and K+/CL-; temperature elements 2-5 kept at databank values'),
('Initial values','databank (Pitzer & Mayorga 1973): NaCl 0.0765, 0.2664, 0.00127; KCl 0.04835, 0.2122, -0.00084'),
('Convergence','PITNACL: converged in 4 iterations; PITKCL: converged in 4 iterations')]
for i,(a,b) in enumerate(setup):
    n(f'A{5+i}',a); n(f'B{5+i}',b)
n('A15','Regressed parameters',True)
hdr=['Parameter','Ion pair','Databank (P&M 1973)','Regressed','Std. deviation','Change vs databank']
for j,h in enumerate(hdr): n(f'{cols[j]}16',h,True)
P=[('beta(0) GMPTB0','NA+ / CL-',0.0765,0.0762793,0.000257283),('beta(1) GMPTB1','NA+ / CL-',0.2664,0.269505,0.00161203),('C(phi) GMPTC','NA+ / CL-',0.00127,0.0012455,4.90717e-05),
   ('beta(0) GMPTB0','K+ / CL-',0.04835,0.0463169,0.000202831),('beta(1) GMPTB1','K+ / CL-',0.2122,0.218427,0.00103926),('C(phi) GMPTC','K+ / CL-',-0.00084,-0.00039545,4.84684e-05)]
for i,row in enumerate(P):
    rr=17+i
    for j,v in enumerate(row): n(f'{cols[j]}{rr}',v)
    n(f'F{rr}',f'=(D{rr}-C{rr})/ABS(C{rr})'); fmts.append([f'F{rr}','0.0%'])
n('A24','Regression statistics',True)
for j,h in enumerate(['Case','Weighted sum of squares','Residual RMS error','Points (gamma± + phi)']): n(f'{cols[j]}25',h,True)
n('A26','PITNACL'); n('B26',0.380478); n('C26',0.114542); n('D26',32)
n('A27','PITKCL'); n('B27',0.0813816); n('C27',0.0594839); n('D27',26)
n('A28','NACLGAM (eNRTL, same NaCl data, for comparison)'); n('B28',79.55); n('C28',1.63); n('D28',32)
n('A30','Parameter correlation matrices (1 = beta(0), 2 = beta(1), 3 = C(phi))',True)
n('A31','PITNACL',True); n('E31','PITKCL',True)
for j,h in enumerate(['','1','2','3']): n(f'{cols[j]}32',h,True); n(f'{cols[4+j]}32',h,True)
CN=[[1,None,None],[-0.892592,1,None],[-0.977524,0.816093,1]]; CK=[[1,None,None],[-0.913733,1,None],[-0.981262,0.850087,1]]
for i in range(3):
    n(f'A{33+i}',str(i+1)); n(f'E{33+i}',str(i+1))
    for j in range(3):
        if CN[i][j] is not None: n(f'{cols[1+j]}{33+i}',CN[i][j])
        if CK[i][j] is not None: n(f'{cols[5+j]}{33+i}',CK[i][j])
# profiles
def prof(title,r0,xs,exp,est,qty):
    n(f'A{r0}',title,True)
    h=['x WATER','x salt','m (mol/kg)',f'{qty} exp','%s Aspen DRS'%qty,'Rel. deviation']
    for j,t in enumerate(h): n(f'{cols[j]}{r0+1}',t,True)
    for i,(x,e,s) in enumerate(zip(xs,exp,est)):
        rr=r0+2+i
        n(f'A{rr}',1-x); n(f'B{rr}',x); n(f'C{rr}',f'=B{rr}/(A{rr}*0.018015)'); n(f'D{rr}',e); n(f'E{rr}',s); n(f'F{rr}',f'=(E{rr}-D{rr})/D{rr}')
        fmts.append([f'C{rr}','0.000']); fmts.append([f'F{rr}','0.00%'])
    last=r0+1+len(xs)
    n(f'A{last+1}','MRD'); n(f'F{last+1}',f'=SUMPRODUCT(ABS(F{r0+2}:F{last}))/COUNT(F{r0+2}:F{last})'); fmts.append([f'F{last+1}','0.000%'])
    n(f'A{last+2}','Max |dev|'); n(f'F{last+2}',f'=MAX(ABS(MAX(F{r0+2}:F{last}));ABS(MIN(F{r0+2}:F{last})))'); fmts.append([f'F{last+2}','0.000%'])
    return last+4
xn=[0.001798,0.00359,0.005375,0.008927,0.012453,0.017696,0.024601,0.034777,0.043097,0.051274,0.059313,0.067216,0.074988,0.082632,0.09015,0.097546]
gne=[0.779,0.734,0.709,0.681,0.667,0.657,0.656,0.668,0.688,0.714,0.746,0.783,0.826,0.874,0.928,0.986]
gnc=[0.777521,0.733038,0.708293,0.680783,0.666524,0.656873,0.655823,0.66867,0.688266,0.714218,0.745857,0.782922,0.825412,0.873478,0.927392,0.987525]
pne=[0.933,0.924,0.921,0.921,0.926,0.936,0.953,0.984,1.013,1.045,1.08,1.116,1.153,1.191,1.231,1.27]
pnc=[0.932372,0.923604,0.920869,0.921716,0.926238,0.936356,0.953538,0.984474,1.01373,1.04547,1.07929,1.1149,1.15208,1.19067,1.23053,1.27155]
xk=xn[:13]
gke=[0.768,0.717,0.687,0.649,0.626,0.604,0.586,0.573,0.568,0.568,0.571,0.576,0.584]
gkc=[0.768156,0.717074,0.686697,0.649308,0.626086,0.603667,0.585805,0.572377,0.568233,0.568211,0.571198,0.57652,0.583742]
pke=[0.927,0.913,0.906,0.9,0.898,0.898,0.902,0.912,0.923,0.936,0.95,0.965,0.981]
pkc=[0.926646,0.91337,0.90661,0.900116,0.897752,0.89784,0.901665,0.911948,0.923163,0.936018,0.950081,0.965052,0.980719]
r0=38
r0=prof('Profiles PITNACL, data set HWNACL (gamma±)',r0,xn,gne,gnc,'gamma±')
r0=prof('Profiles PITNACL, data set HWNACLPH (phi)',r0,xn,pne,pnc,'phi')
r0=prof('Profiles PITKCL, data set HWKCL (gamma±)',r0,xk,gke,gkc,'gamma±')
r0=prof('Profiles PITKCL, data set HWKCLPH (phi)',r0,xk,pke,pkc,'phi')
# before / after
n(f'A{r0}','Effect of the regression on the simulation results (S-1 to S-6)',True)
for j,h in enumerate(['Quantity','Pitzer databank binaries','Pitzer regressed (final)','Experimental / literature']): n(f'{cols[j]}{r0+1}',h,True)
ba=[('MRD gamma± NaCl, 25 °C (workbook comparison)','=$eNRTL_vs_Pitzer.D5','=$eNRTL_vs_Pitzer.E5','—'),
('MRD phi NaCl, 25 °C','=$eNRTL_vs_Pitzer.D6','=$eNRTL_vs_Pitzer.E6','—'),
('MRD gamma± KCl, 25 °C','=$eNRTL_vs_Pitzer.D8','=$eNRTL_vs_Pitzer.E8','—'),
('MRD phi KCl, 25 °C','=$eNRTL_vs_Pitzer.D9','=$eNRTL_vs_Pitzer.E9','—'),
('NaCl solubility, 25 °C (mol/kg)','=$eNRTL_vs_Pitzer.D11','=$eNRTL_vs_Pitzer.E11',6.144),
('KCl solubility, 25 °C (mol/kg)','=$eNRTL_vs_Pitzer.D12','=$eNRTL_vs_Pitzer.E12',4.803),
('Invariant point m NaCl (lit. theta, psi)','=$eNRTL_vs_Pitzer.D13','=$eNRTL_vs_Pitzer.E13',5.154),
('Invariant point m KCl (lit. theta, psi)','=$eNRTL_vs_Pitzer.D14','=$eNRTL_vs_Pitzer.E14',2.19),
('MRD ternary isotherm','=$eNRTL_vs_Pitzer.D16','=$eNRTL_vs_Pitzer.E16','—'),
('MRD BPE NaCl vs. Hakuta','=$eNRTL_vs_Pitzer.D17','=$eNRTL_vs_Pitzer.E17','—'),
('NaCl m_sat at Tb (mol/kg)','=$eNRTL_vs_Pitzer.D18','=$eNRTL_vs_Pitzer.E18','=$eNRTL_vs_Pitzer.F18'),
('BPE saturated NaCl (K)','=$eNRTL_vs_Pitzer.D19','=$eNRTL_vs_Pitzer.E19','=$eNRTL_vs_Pitzer.F19'),
('KCl m_sat at Tb (mol/kg)','=$eNRTL_vs_Pitzer.D20','=$eNRTL_vs_Pitzer.E20','—'),
('BPE saturated KCl (K)','=$eNRTL_vs_Pitzer.D21','=$eNRTL_vs_Pitzer.E21','=$eNRTL_vs_Pitzer.F21')]
for i,row in enumerate(ba):
    for j,v in enumerate(row): n(f'{cols[j]}{r0+2+i}',v)
    if 'MRD' in row[0]:
        fmts.append([f'B{r0+2+i}','0.000%']); fmts.append([f'C{r0+2+i}','0.000%'])
n(f'A{r0+17}','NaCl(s) A = -203.4464 for the final Pitzer runs (shift -0.0054 after the regression); KCl(s) A = -226.338 (databank). Mixing terms theta = -0.012, psi = -0.0018 in all final runs.')
widths=[9000,6500,5000,4200,4200,4200,3500,3500]
json.dump(dict(cells=cells,newcells=new,bold=bold,formats=fmts,widths=widths,newsheet='Pitzer_regression',newsheet_after='eNRTL_vs_Pitzer',
  copies=[['Aspen_NaCl_Pitzer','Aspen_NaCl_Pitzer_db'],['Aspen_KCl_Pitzer','Aspen_KCl_Pitzer_db']]),open('regression_cells.json','w'))
print(len(cells),len(new))

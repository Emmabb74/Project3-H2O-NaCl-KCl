"""
fix_chart_titles.py - restores the legend names of the Excel charts.

LibreOffice rewrites literal series names as cell references when it saves an
.xlsx; this copies the original series names back, matching series by their data
ranges.
Usage:  python fix_chart_titles.py unzipped_original_xlsx_folder input.xlsx output.xlsx
"""
import re, sys, glob, os, zipfile, shutil
orig_dir, lean_xlsx, out_xlsx = sys.argv[1], sys.argv[2], sys.argv[3]
def key(ser):
    fs = re.findall(r'<c:(?:xVal|yVal|val|cat)>.*?<c:f>(.*?)</c:f>', ser, re.S)
    return tuple(fs)
names = {}
for f in glob.glob(orig_dir + '/xl/charts/chart*.xml'):
    for ser in re.findall(r'<c:ser>.*?</c:ser>', open(f, encoding='utf8').read(), re.S):
        tx = re.search(r'<c:tx>.*?</c:tx>', ser, re.S).group(0)
        names[key(ser)] = tx
tmp = out_xlsx + '.d'; shutil.rmtree(tmp, ignore_errors=True)
zipfile.ZipFile(lean_xlsx).extractall(tmp)
n = miss = 0
for f in glob.glob(tmp + '/xl/charts/chart*.xml'):
    s = open(f, encoding='utf8').read()
    def rep(m):
        global n, miss
        ser = m.group(0); k = key(ser)
        if k in names:
            n += 1
            return re.sub(r'<c:tx>.*?</c:tx>', lambda _: names[k], ser, count=1, flags=re.S)
        miss += 1; return ser
    s = re.sub(r'<c:ser>.*?</c:ser>', rep, s, flags=re.S)
    open(f, 'w', encoding='utf8').write(s)
with zipfile.ZipFile(lean_xlsx) as zin, zipfile.ZipFile(out_xlsx, 'w', zipfile.ZIP_DEFLATED) as zout:
    for it in zin.infolist():
        zout.write(os.path.join(tmp, it.filename), it.filename)
shutil.rmtree(tmp)
print('replaced', n, 'missing', miss)

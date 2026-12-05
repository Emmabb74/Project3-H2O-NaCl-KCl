"""
update_workbook.py - writes the values of regression_cells.json into the workbook.

Uses LibreOffice (UNO) so that formulas and charts are kept. Formulas in the
json use LibreOffice syntax ($Sheet.A1, ";" separators).
Usage:  python update_workbook.py input.xlsx output.xlsx regression_cells.json
Requires LibreOffice with its Python (python3-uno).
"""
import uno, sys, time, subprocess, json
from com.sun.star.beans import PropertyValue
def P(n,v): p=PropertyValue(); p.Name=n; p.Value=v; return p
src,dst,datafile=sys.argv[1],sys.argv[2],sys.argv[3]
D=json.load(open(datafile))
proc=subprocess.Popen(['soffice','--headless','--invisible','--norestore','--accept=socket,host=localhost,port=2003;urp;'])
for i in range(60):
    try:
        local=uno.getComponentContext()
        res=local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver",local)
        ctx=res.resolve("uno:socket,host=localhost,port=2003;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
smgr=ctx.ServiceManager
desk=smgr.createInstanceWithContext("com.sun.star.frame.Desktop",ctx)
doc=desk.loadComponentFromURL(uno.systemPathToFileUrl(src),"_blank",0,(P("Hidden",True),))
S=doc.Sheets
def put(sh,addr,v):
    c=S.getByName(sh).getCellRangeByName(addr)
    if isinstance(v,str):
        if v.startswith('='): c.setFormula(v)
        else: c.setString(v)
    elif v is None: c.setString('')
    else: c.setValue(float(v))
for name,newname in D.get('copies',[]):
    if not S.hasByName(newname):
        i=[n for n in S.ElementNames].index(name)+1
        S.copyByName(name,newname,i)
for sh,addr,v in D['cells']: put(sh,addr,v)
# new sheet
idx=[n for n in S.ElementNames].index(D['newsheet_after'])+1
if not S.hasByName(D['newsheet']): S.insertNewByName(D['newsheet'],idx)
for sh,addr,v in D['newcells']: put(sh,addr,v)
ws=S.getByName(D['newsheet'])
for addr in D.get('bold',[]):
    ws.getCellRangeByName(addr).setPropertyValue('CharWeight',150.0)
cols=ws.Columns
for i,w in enumerate(D.get('widths',[])): cols.getByIndex(i).Width=w
for addr,fmt in D.get('formats',[]):
    r=ws.getCellRangeByName(addr); nf=doc.NumberFormats
    key=nf.queryKey(fmt,uno.createUnoStruct('com.sun.star.lang.Locale'),False)
    if key==-1: key=nf.addNew(fmt,uno.createUnoStruct('com.sun.star.lang.Locale'))
    r.setPropertyValue('NumberFormat',key)
doc.calculateAll()
doc.storeToURL(uno.systemPathToFileUrl(dst),(P("FilterName","Calc MS Excel 2007 XML"),))
doc.close(True); proc.terminate()
print('ok')

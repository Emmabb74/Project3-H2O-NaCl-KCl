"""
export_charts.py - exports every chart of a workbook to PNG and SVG (visual check).
Usage:  python export_charts.py workbook.xlsx output_folder
Requires LibreOffice with its Python (python3-uno).
"""
import uno, sys, os, time, subprocess
from com.sun.star.beans import PropertyValue
def P(n,v): p=PropertyValue(); p.Name=n; p.Value=v; return p
proc=subprocess.Popen(['soffice','--headless','--invisible','--norestore','--accept=socket,host=localhost,port=2002;urp;'])
ctx=None
for i in range(60):
    try:
        local=uno.getComponentContext()
        res=local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver",local)
        ctx=res.resolve("uno:socket,host=localhost,port=2002;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
smgr=ctx.ServiceManager
desk=smgr.createInstanceWithContext("com.sun.star.frame.Desktop",ctx)
doc=desk.loadComponentFromURL(uno.systemPathToFileUrl(sys.argv[1]),"_blank",0,(P("Hidden",True),))
out=sys.argv[2]
for sh in doc.Sheets:
    dp=sh.DrawPage
    for i in range(dp.Count):
        shp=dp.getByIndex(i)
        f=smgr.createInstanceWithContext("com.sun.star.drawing.GraphicExportFilter",ctx)
        f.setSourceDocument(shp)
        for ext,mime in (('png','image/png'),('svg','image/svg+xml')):
            fn=os.path.join(out,f"{sh.Name}_{i}.{ext}")
            data=(P("PixelWidth",2000),P("PixelHeight",int(2000*shp.Size.Height/shp.Size.Width))) if ext=='png' else ()
            f.filter((P("URL",uno.systemPathToFileUrl(fn)),P("MediaType",mime),P("FilterData",uno.Any("[]com.sun.star.beans.PropertyValue",data))))
        print(sh.Name,i,shp.ShapeType,shp.Size.Width,shp.Size.Height)
doc.close(True); proc.terminate()

import sys, io, subprocess, os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
src, dst, title, theme = sys.argv[1:5]
r = PdfReader(src); n = len(r.pages)
col = '#8a93a6' if theme == 'dark' else '#6b7385'
pages = ''.join(f'<div class="pg"><div class="f">{"" if i == 0 else f"정보(데이터과학) {title} · {i+1}/{n}"}</div></div>' for i in range(n))
html = f'''<html><head><meta charset="utf-8"><style>@page{{size:210mm 297mm;margin:0}}html,body{{margin:0;background:transparent}}
.pg{{width:210mm;height:297mm;position:relative;break-after:page}}.f{{position:absolute;bottom:5mm;width:100%;text-align:center;font:7.5pt 'Noto Sans CJK KR';color:{col}}}</style></head><body>{pages}</body></html>'''
fh = dst + '.foot.html'; fp = dst + '.foot.pdf'
open(fh, 'w').write(html)
subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foot.js'), fh, fp], check=True)
F = PdfReader(fp); w = PdfWriter()
for i, pg in enumerate(r.pages):
    W, Hh = float(pg.mediabox.width), float(pg.mediabox.height)
    b = io.BytesIO(); c = canvas.Canvas(b, pagesize=(W, Hh))
    if theme == 'dark':
        c.setFillColorRGB(0x12/255, 0x14/255, 0x1a/255); c.rect(0, 0, W, Hh, stroke=0, fill=1)
    c.showPage(); c.save(); b.seek(0)
    bg = PdfReader(b).pages[0]
    bg.merge_page(pg); bg.merge_page(F.pages[i])
    w.add_page(bg)
w.write(dst); os.remove(fh); os.remove(fp)

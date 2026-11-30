import sys; sys.path.insert(0,'.')
import diagrams, figs
d=diagrams.build(); f=figs.build()
h='<html><body style="background:#12141a;color:#eee;width:760px;padding:20px;font-family:Noto Sans CJK KR">'
for k,v in {**d,**f}.items(): h+=f'<h4>{k}</h4><div style="background:#1b1f28;padding:10px;border-radius:8px">{v}</div>'
open('prev.html','w').write(h+'</body></html>')

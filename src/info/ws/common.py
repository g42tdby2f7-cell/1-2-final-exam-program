import io, re, contextlib, html as H
import numpy as np, pandas as pd
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter

CSS = r"""
@page { size: A4; }
html,body{background:#12141a;margin:0;color:#e8eaf0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Noto Sans CJK KR',sans-serif;font-size:10.4pt;line-height:1.68;padding:0 15mm;word-break:keep-all}
h1{font-size:21pt;margin:0 0 4mm;padding:3mm 0 3mm;border-bottom:2px solid #5ab0ff;color:#fff;break-before:page;break-after:avoid}
h1 .no{color:#5ab0ff;margin-right:8px}
h2{font-size:14.5pt;margin:8mm 0 2.5mm;color:#ffd75e;break-after:avoid}
h3{font-size:12pt;margin:5mm 0 2mm;color:#b58cff;break-after:avoid}
p{margin:1.6mm 0}
b,strong{color:#fff}
code{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:9.2pt;background:#262b37;border-radius:4px;padding:.5px 5px;color:#ffd7a0}
.code{background:#0d0f14;border:1px solid #2c3242;border-radius:8px;padding:9px 13px;margin:2.5mm 0;break-inside:avoid;position:relative}
.code pre{margin:0;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:9.4pt;line-height:1.5;white-space:pre-wrap}
.code .tag{position:absolute;top:6px;right:10px;font-size:8pt;background:#2c3242;color:#97a0b3;border-radius:4px;padding:0 6px}
.out{background:#0b1a12;border:1px solid #24553a;border-left:4px solid #4fd18b;border-radius:6px;padding:7px 12px;margin:-1mm 0 2.5mm;break-inside:avoid}
.out .lab{font-size:8pt;color:#4fd18b;font-weight:700;letter-spacing:1px}
.out pre{margin:2px 0 0;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:9.4pt;line-height:1.45;color:#d6ffe6;white-space:pre}
.out.err{background:#1f0f14;border-color:#5a2533;border-left-color:#ff6b8b}.out.err .lab{color:#ff6b8b}.out.err pre{color:#ffd0da;white-space:pre-wrap}
.box{border-radius:8px;padding:8px 13px;margin:3mm 0;break-inside:avoid;border:1px solid}
.box .bt{font-weight:700;margin-bottom:2px}
.box.key{background:#141d2e;border-color:#2e4a78}.box.key .bt{color:#5ab0ff}
.box.tip{background:#13221b;border-color:#2b5a41}.box.tip .bt{color:#4fd18b}
.box.warn{background:#2a1418;border-color:#6b2a37}.box.warn .bt{color:#ff6b8b}
.box.ana{background:#221d12;border-color:#6a5626}.box.ana .bt{color:#ffd75e}
.box p{margin:1mm 0}
.box ul{margin:1mm 0;padding-left:5mm}
.fig{background:#1b1f28;border:1px solid #2c3242;border-radius:10px;padding:10px 12px 6px;margin:3mm 0;break-inside:avoid}
.fig .cap{text-align:center;font-size:8.8pt;color:#97a0b3;margin-top:3px}
table.t{border-collapse:collapse;width:100%;margin:2.5mm 0;font-size:9.6pt;break-inside:avoid}
table.t th{background:#232a3a;color:#ffd75e;font-weight:700;padding:5px 8px;border:1px solid #333b4d;text-align:left}
table.t td{padding:5px 8px;border:1px solid #333b4d;vertical-align:top}
table.t tr:nth-child(even) td{background:#171b23}
table.t.c td, table.t.c th{text-align:center}
.q{border:1px solid #333b4d;border-radius:10px;padding:9px 14px 10px;margin:3.5mm 0;background:#161a22;break-inside:avoid}
.q .qn{display:inline-block;background:#5ab0ff;color:#0b0d12;font-weight:800;border-radius:6px;padding:0 8px;margin-right:7px;font-size:10pt}
.q .lv{float:right;font-size:8pt;color:#97a0b3;border:1px solid #3a4152;border-radius:10px;padding:0 7px}
.q.hard .qn{background:#ff6b8b}.q.mid .qn{background:#ffad5a}
.ansline{border-bottom:1px dashed #4a5266;height:8.2mm}
.anshead{font-size:8.5pt;color:#97a0b3;margin-top:2mm}
.blank{display:inline-block;min-width:68px;border-bottom:2px solid #ffd75e;color:#ffd75e;text-align:center;font-weight:700;font-family:'Noto Sans CJK KR'}
.cover{height:262mm;display:flex;flex-direction:column;justify-content:center}
.cover .t1{font-size:12pt;color:#5ab0ff;letter-spacing:3px}
.cover .t2{font-size:30pt;font-weight:800;color:#fff;line-height:1.3;margin:4mm 0}
.cover .t3{font-size:12pt;color:#97a0b3}
.toc{margin-top:10mm}
.sol{border-left:3px solid #4fd18b;padding:2px 0 2px 12px;margin:2mm 0}
.step{display:inline-block;background:#2a3142;color:#ffd75e;border-radius:4px;padding:0 6px;font-size:8.6pt;font-weight:700;margin-right:5px}
.ans{display:inline-block;background:#163524;border:1px solid #2e7a4f;color:#bff5d4;border-radius:6px;padding:1px 9px;font-weight:700}
ol,ul{margin:1.5mm 0;padding-left:6mm}
li{margin:.6mm 0}
.two{display:flex;gap:4mm}.two>div{flex:1}
.mute{color:#97a0b3}
.hl{color:#ffd75e;font-weight:700}
.pb{break-before:page}
"""

_fmt = HtmlFormatter(noclasses=True, nobackground=True, style='one-dark')

def md(t):
    """tiny inline markup: `code`, **bold**, ==highlight=="""
    t = H.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'==([^=]+)==', r'<span class="hl">\1</span>', t)
    t = t.replace('&lt;br&gt;', '<br>').replace('&amp;nbsp;', '&nbsp;')
    return t

def P(*ts): return ''.join(f'<p>{md(t)}</p>' for t in ts)
def h1(no, t): return f'<h1><span class="no">{no}</span>{H.escape(t)}</h1>'
def h2(t): return f'<h2>{md(t)}</h2>'
def h3(t): return f'<h3>{md(t)}</h3>'
def UL(items): return '<ul>' + ''.join(f'<li>{md(i)}</li>' for i in items) + '</ul>'
def OL(items): return '<ol>' + ''.join(f'<li>{md(i)}</li>' for i in items) + '</ol>'

def box(kind, title, *body):
    inner = ''.join(b if b.lstrip().startswith('<') else f'<p>{md(b)}</p>' for b in body)
    return f'<div class="box {kind}"><div class="bt">{H.escape(title)}</div>{inner}</div>'

def fig(svg, cap=''):
    return f'<div class="fig">{svg}' + (f'<div class="cap">{md(cap)}</div>' if cap else '') + '</div>'

def T(rows, head=None, cls=''):
    h = ''
    if head: h = '<tr>' + ''.join(f'<th>{md(x)}</th>' for x in head) + '</tr>'
    b = ''.join('<tr>' + ''.join(f'<td>{md(str(x))}</td>' for x in r) + '</tr>' for r in rows)
    return f'<table class="t {cls}">{h}{b}</table>'

def code(src, tag='python'):
    src = src.strip('\n')
    blanks = re.findall(r'____\((.)\)____', src)
    s2 = re.sub(r'____\((.)\)____', lambda m: 'BLANKX' + str(ord(m.group(1))), src)
    hl = highlight(s2, PythonLexer(), _fmt)
    hl = re.sub(r'BLANKX(\d+)', lambda m: f'<span class="blank">({chr(int(m.group(1)))})</span>', hl)
    hl = hl.replace('<div class="highlight"><pre>', '<pre>').replace('</pre></div>', '</pre>')
    hl = re.sub(r'^<div[^>]*><pre[^>]*>', '<pre>', hl)
    hl = re.sub(r'</pre></div>\s*$', '</pre>', hl)
    hl = re.sub(r'<pre style="[^"]*">', '<pre>', hl)
    return f'<div class="code"><span class="tag">{tag}</span>{hl}</div>'

PRE = "import numpy as np\nimport pandas as pd\n"
def run(src, ns=None):
    ns = ns if ns is not None else {}
    exec(PRE, ns)
    buf = io.StringIO()
    err = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(src, ns)
        except Exception as e:
            err = f'{type(e).__name__}: {e}'
    o = buf.getvalue().replace('dtype: str', 'dtype: object').rstrip('\n')
    return o, err

def out(text, err=False, lab='출력'):
    brk = ' style="break-inside:auto"' if text.count('\n') > 14 else ''
    return f'<div class="out{" err" if err else ""}"{brk}><div class="lab">{lab}</div><pre>{H.escape(text)}</pre></div>'

def ex(src, ns=None, show=True):
    """code + auto-run output"""
    o, e = run(src, ns)
    h = code(src)
    if show:
        if o: h += out(o)
        if e: h += out(e, err=True, lab='오류')
    return h

def lines(n): return '<div class="anshead">답</div>' + '<div class="ansline"></div>' * n

def Q(no, text, body='', n=3, lv='기본'):
    cls = {'기본': '', '응용': ' mid', '심화': ' hard'}[lv]
    t = text if text.lstrip().startswith('<') else md(text)
    return (f'<div class="q{cls}"><span class="qn">{no}</span><span class="lv">{lv}</span>{t}{body}'
            + (lines(n) if n else '') + '</div>')

def page(title, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'

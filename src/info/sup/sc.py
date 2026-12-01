import sys, os, io, contextlib, warnings, html as H
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ws'))
import common as C
from common import md, P, h2, h3, UL, OL, box, T, code, lines
import numpy as np, pandas as pd
pd.set_option('future.infer_string', False)   # 학교 Colab(pandas 2) 처럼 문자열 열을 object로 표시
import data
DATA = '/tmp/sup_data'; data.make(DATA)
from pygments.formatters import HtmlFormatter
THEME = {'v': 'dark'}

def set_theme(t):
    THEME['v'] = t
    C._fmt = HtmlFormatter(noclasses=True, nobackground=True, style='one-dark' if t == 'dark' else 'friendly')

EXTRA = r"""
code{white-space:pre-wrap}
@page{size:A4;margin:12mm 0 13mm 0}
h1{break-before:page}
.lead{font-size:10.6pt;color:#cfd5e2;border-left:4px solid #5ab0ff;padding:3px 0 3px 10px;margin:2mm 0 3mm}
.out.wrn{background:#2a2410;border-color:#6a5626;border-left-color:#ffd75e}.out.wrn .lab{color:#ffd75e}.out.wrn pre{color:#fff3c4;white-space:pre-wrap}
.grid{border-collapse:collapse;margin:1mm 4px;font-family:'DejaVu Sans Mono',monospace;font-size:9.4pt}
.grid td{border:1px solid #3a4152;min-width:30px;height:22px;text-align:center;padding:1px 6px}
.grid td.ix{background:#232a3a;color:#ffd75e;font-weight:700}
.grid td.hd{background:#232a3a;color:#ffd75e;font-weight:700}
.grid td.h1{background:#1e4f8a;color:#fff;font-weight:700}
.grid td.h2{background:#7a2c45;color:#fff;font-weight:700}
.grid td.h3{background:#1f6b45;color:#fff;font-weight:700}
.grid td.dim{color:#6b7385}
.vis{display:flex;gap:6mm;align-items:center;flex-wrap:wrap;background:#1b1f28;border:1px solid #2c3242;border-radius:10px;padding:8px 12px;margin:3mm 0;break-inside:avoid}
.vis .cap{width:100%;text-align:center;font-size:8.8pt;color:#97a0b3}
.vis .lbl{font-size:8.6pt;color:#97a0b3;text-align:center;margin-bottom:2px}
.arrow{font-size:16pt;color:#5ab0ff}
.chip{display:inline-block;border-radius:5px;padding:0 6px;font-size:8.6pt;font-weight:700}
.chip.v{background:#1e4f8a;color:#fff}.chip.c{background:#1f6b45;color:#fff}.chip.x{background:#7a2c45;color:#fff}
.qa td:first-child{white-space:nowrap}
"""

LIGHT = r"""
html,body{background:#fff;color:#1d2330}
h1{color:#0f1a33;border-bottom-color:#2f6fdb} h1 .no{color:#2f6fdb}
h2{color:#b5530a} h3{color:#6b3fc4} b,strong{color:#000}
code{background:#eef1f6;color:#a2390f}
.code{background:#f6f8fb;border-color:#d5dbe6}.code .tag{background:#e3e8f0;color:#5b6475}
.out{background:#effaf3;border-color:#a9dcbf;border-left-color:#22a05b}.out .lab{color:#1b8a4c}.out pre{color:#123b25}
.out.err{background:#fff0f2;border-color:#f0b1bd;border-left-color:#d93a5b}.out.err .lab{color:#c4243a}.out.err pre{color:#5c1020}
.out.wrn{background:#fff8e1;border-color:#ecd28a;border-left-color:#d9a400}.out.wrn .lab{color:#9a6b00}.out.wrn pre{color:#4a3800}
.box.key{background:#eef4ff;border-color:#a9c4f2}.box.key .bt{color:#1f5cc4}
.box.tip{background:#ecf8f1;border-color:#a9dcbf}.box.tip .bt{color:#1b8a4c}
.box.warn{background:#fff0f2;border-color:#f0b1bd}.box.warn .bt{color:#c4243a}
.box.ana{background:#fff8e1;border-color:#ecd28a}.box.ana .bt{color:#9a6b00}
.fig,.vis{background:#f7f9fc;border-color:#d5dbe6}.fig .cap,.vis .cap,.vis .lbl{color:#5b6475}
table.t th{background:#eaf0fa;color:#8a3f00;border-color:#cfd7e4} table.t td{border-color:#cfd7e4} table.t tr:nth-child(even) td{background:#f6f8fb}
.q{background:#fbfcfe;border-color:#cfd7e4}.q .lv{color:#5b6475;border-color:#cfd7e4}
.ansline{border-bottom-color:#b9c1cf}.anshead,.mute{color:#5b6475}
.blank{color:#b5530a;border-bottom-color:#b5530a}
.cover .t2{color:#0f1a33}.cover .t3{color:#5b6475}.cover .t1{color:#2f6fdb}
.lead{color:#333b4a;border-left-color:#2f6fdb}
.grid td{border-color:#c3cad8}.grid td.ix,.grid td.hd{background:#eaf0fa;color:#8a3f00}
.grid td.h1{background:#2f6fdb}.grid td.h2{background:#c4385e}.grid td.h3{background:#22a05b}.grid td.dim{color:#a0a8b8}
.step{background:#eaf0fa;color:#8a3f00}.ans{background:#e3f6ea;border-color:#8fd1ab;color:#0d4a28}.hl{color:#b5530a}
.arrow{color:#2f6fdb}
"""

def page(title, body):
    css = C.CSS + EXTRA + (LIGHT if THEME['v'] == 'light' else '')
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>{body}</body></html>'

def h1(no, t): return f'<h1><span class="no">{no}</span>{H.escape(t)}</h1>'
def lead(t): return f'<div class="lead">{md(t)}</div>'

PRE = "import numpy as np\nimport pandas as pd\n"
def run(src, ns=None):
    ns = ns if ns is not None else {}
    if 'np' not in ns: exec(PRE, ns)
    buf = io.StringIO(); err = None; cwd = os.getcwd(); os.chdir(DATA)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        with contextlib.redirect_stdout(buf):
            try: exec(src, ns)
            except Exception as e:
                m = str(e).split('\n'); err = f'{type(e).__name__}: {m[0]}' + (' …' if len(m) > 1 else '')
    os.chdir(cwd)
    wl = []
    for x in w:
        nm = type(x.message).__name__
        if nm in ('DeprecationWarning', 'PendingDeprecationWarning', 'Pandas4Warning'): continue
        wl.append(f'{nm}: ' + str(x.message).split('\n')[0])
    o = buf.getvalue().rstrip('\n')
    return o, err, wl

def out(text, kind='', lab='출력'):
    brk = ' style="break-inside:auto"' if text.count('\n') > 14 else ''
    return f'<div class="out {kind}"{brk}><div class="lab">{lab}</div><pre>{H.escape(text)}</pre></div>'

LOG = []
def ex(src, ns=None, show=True):
    src = src.strip('\n')
    o, e, wl = run(src, ns)
    LOG.append((src, o, e, wl))
    h = code(src)
    if show:
        if o: h += out(o)
        for x in dict.fromkeys(wl): h += out(x, 'wrn', '경고 (실행은 됨)')
        if e: h += out(e, 'err', '오류')
    return h

def NS():
    ns = {}; exec(PRE, ns); return ns

def grid(rows, hl=None, ix=None, cols=None):
    """rows: 2D list; hl: {(r,c): 'h1'}; ix: row labels; cols: col labels"""
    hl = hl or {}
    s = '<table class="grid">'
    if cols is not None:
        s += '<tr>' + ('<td class="hd"></td>' if ix is not None else '') + ''.join(f'<td class="hd">{H.escape(str(c))}</td>' for c in cols) + '</tr>'
    for r, row in enumerate(rows):
        s += '<tr>' + (f'<td class="ix">{H.escape(str(ix[r]))}</td>' if ix is not None else '')
        for c, v in enumerate(row):
            k = hl.get((r, c), hl.get((r, None), hl.get((None, c), '')))
            s += f'<td class="{k}">{H.escape(str(v))}</td>'
        s += '</tr>'
    return s + '</table>'

def vis(parts, cap=''):
    """parts: list of (label, html) or '→' strings"""
    s = '<div class="vis">'
    for p in parts:
        if isinstance(p, str): s += f'<div class="arrow">{p}</div>'
        else: s += f'<div><div class="lbl">{md(p[0])}</div>{p[1]}</div>'
    return s + (f'<div class="cap">{md(cap)}</div>' if cap else '') + '</div>'

def svgfig(fn, cap=''):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    light = THEME['v'] == 'light'
    BG, TX, LN = ('#f7f9fc', '#1d2330', '#c3cad8') if light else ('#1b1f28', '#e8eaf0', '#3a4152')
    plt.rcParams.update({'font.family': 'Noto Sans CJK JP', 'axes.unicode_minus': False, 'figure.facecolor': BG, 'axes.facecolor': BG,
                         'text.color': TX, 'axes.labelcolor': TX, 'xtick.color': TX, 'ytick.color': TX, 'axes.edgecolor': LN})
    cwd = os.getcwd(); os.chdir(DATA)
    try:
        fig = fn(plt, light)
    finally:
        os.chdir(cwd)
    b = io.StringIO(); fig.savefig(b, format='svg', bbox_inches='tight'); plt.close(fig)
    svg = b.getvalue(); svg = svg[svg.find('<svg'):]
    return f'<div class="fig">{svg}' + (f'<div class="cap">{md(cap)}</div>' if cap else '') + '</div>'

def Q(no, text, body='', n=3, lv='기본'):
    cls = {'기본': '', '응용': ' mid', '심화': ' hard'}[lv]
    t = text if text.lstrip().startswith('<') else md(text)
    return (f'<div class="q{cls}"><span class="qn">{no}</span><span class="lv">{lv}</span>{t}{body}'
            + (lines(n) if n else '') + '</div>')

import re as _re
def mdh(t):
    """raw HTML 안에서도 `code`, **bold**, ==hl== 를 처리 (code 안은 escape)"""
    t = _re.sub(r'`([^`]+)`', lambda m: '<code>' + H.escape(m.group(1), quote=False) + '</code>', t)
    t = _re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    t = _re.sub(r'==([^=]+)==', r'<span class="hl">\1</span>', t)
    return t
def box(kind, title, *body):
    inner = ''.join(mdh(b) if b.lstrip().startswith('<') else f'<p>{md(b)}</p>' for b in body)
    return f'<div class="box {kind}"><div class="bt">{H.escape(title)}</div>{inner}</div>'

import re, html as H
KEY = [False]
def esc(s): return H.escape(s, quote=False)

def _bk(s):
    # {가} -> boxed blank
    return re.sub(r'\{(.)\}', lambda m: f'<span class="bk">({m.group(1)})</span>', s)

def PROG(code, title='[프로그램]'):
    return f'<div class="pbox"><div class="ph2">{title}</div><pre>{_bk(esc(code.strip(chr(10))))}</pre></div>'
def OUT(text, title='[출력]'):
    return f'<div class="pbox"><div class="ph2">{title}</div><pre class="o">{_bk(esc(text.strip(chr(10))))}</pre></div>'
def OUTFIG(svg, title='[출력]'):
    return f'<div class="pbox"><div class="ph2">{title}</div><div class="figw">{svg}</div></div>'
def DESC(text, title='[프로그램 설명]'):
    return f'<div class="pbox"><div class="ph2">{title}</div><div class="dsc">{text}</div></div>'
def QH(no, text, tot):
    return f'<div class="qh"><b>{no}.</b> {text} (총 {tot}점)</div>'
def SUB(n, text, pts):
    return f'<div class="sq">({n}) {text} ({pts}점)</div>'
def TXT(t): return f'<div class="tx">{t}</div>'
def A(flex=1, ans='', crit=''):
    """answer area labelled 답안>"""
    inner = ''
    if KEY[0]:
        inner = f'<div class="ka">{ans}</div>' + (f'<div class="kc">[채점] {crit}</div>' if crit else '')
    return f'<div class="sp" style="flex:{flex}"><span class="lb">답안&gt;</span>{inner}</div>'
def AT(rows, h=22, crit=''):
    """rows: [(label, answer)]"""
    t = '<table class="at">' + ''.join(
        f'<tr><td class="l">{r[0]}</td><td style="height:{r[2] if len(r) > 2 else h}px">{("<span class=ka>"+r[1]+"</span>") if KEY[0] else ""}</td></tr>' for r in rows) + '</table>'
    if KEY[0] and crit: t += f'<div class="kc">[채점] {crit}</div>'
    return t
def GAP(f=1): return f'<div style="flex:{f}"></div>'
def ST(items):
    return '<table class="st">' + ''.join(f'<tr><td>{n}.점수</td><td>/ {p}점</td></tr>' for n, p in items) + '</table>'
def TB(rows, head, cls='dt'):
    h = f'<table class="{cls}"><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>'
    return h + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table>'

CSS = '''
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:"Noto Sans CJK KR",sans-serif;color:#111;font-size:8.9pt;line-height:1.45}
.page{width:210mm;height:297mm;padding:8mm 10mm 7mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.hd{white-space:nowrap;display:flex;align-items:center;gap:8px;border-bottom:1px solid #222;padding-bottom:4px;margin-bottom:6px}
.hd .tag{border:1.2px solid #222;border-radius:4px;padding:0 8px;font-size:9pt;font-weight:700}
.hd .nm{font-size:12pt;font-weight:800}.hd .dt{font-size:8.6pt;color:#333}.hd .pg{margin-left:auto;font-weight:800;font-size:10pt}
.sid{width:100%;border-collapse:collapse;margin-bottom:6px}
.sid td{border:1px solid #222;padding:3px 6px;font-size:8.6pt;height:20px}.sid .l{width:8%;text-align:center;background:#f4f4f4}
.cover{width:100%;border-collapse:collapse;margin-bottom:6px}
.cover td{border:1px solid #222;text-align:center;font-size:9pt;padding:4px}
.cover .big{font-size:13pt;font-weight:500;line-height:1.35}.cover .sch{font-size:11.5pt;font-weight:800}.cover .cp{font-size:6.6pt;font-weight:700;line-height:1.25;text-align:left}
.cont{font-size:8.4pt;font-weight:700;margin:0 0 4px}
.body{flex:1;display:grid;grid-template-columns:1fr 1fr;border:1.2px solid #222;min-height:0}
.col{display:flex;flex-direction:column;min-height:0;padding:7px 9px;overflow:hidden}
.col+.col{border-left:1.2px solid #222}
.info{display:flex;border:1.2px solid #222;margin:0 0 6px}
.info .a{padding:4px 7px;font-size:8.3pt;font-weight:700;line-height:1.45;flex:1}.info .b{border-left:1.2px solid #222;width:22px;writing-mode:vertical-rl;text-align:center;font-weight:800;font-size:8.6pt;display:flex;align-items:center;justify-content:center}.info .c{border-left:1px solid #222;width:58px}
.notice{border:1px solid #222;padding:4px 7px;font-size:8.2pt;margin-bottom:6px}
.notice pre{margin:2px 0 0;font-family:"DejaVu Sans Mono","Noto Sans Mono CJK KR",monospace;font-size:8pt}
.qh{margin:2px 0 4px;font-size:9.2pt}.qh b{font-size:10pt}
.pbox{border:1px solid #333;margin:3px 0 4px}
.ph2{background:#ddd;font-weight:800;font-size:8.3pt;padding:1px 6px;border-bottom:1px solid #333}
.pbox pre{margin:0;padding:4px 7px;font-family:"DejaVu Sans Mono","Noto Sans Mono CJK KR",monospace;font-size:7.9pt;line-height:1.42;white-space:pre-wrap}
.pbox pre.o{line-height:1.35}
.dsc{padding:3px 7px;font-size:8.4pt}
.figw{padding:3px 5px}
.bk{display:inline-block;border:1.1px solid #111;border-radius:3px;padding:0 9px;font-family:"Noto Sans CJK KR";font-weight:700;font-size:7.8pt;line-height:1.25;background:#fff}
.sq{margin:5px 0 2px;font-size:8.8pt}
.tx{font-size:8.6pt;margin:2px 0}
.sp{min-height:16px;font-size:8.4pt;display:flex;flex-direction:column}
.sp .lb{font-weight:700}
.at{width:100%;border-collapse:collapse;margin:3px 0}
.at td{border:1px solid #222;padding:2px 6px;font-size:8.4pt}.at .l{width:19%;white-space:nowrap;text-align:center;font-weight:700;background:#f6f6f6}
.ka{color:#c00;font-size:8.3pt;line-height:1.42;white-space:pre-wrap}
.kc{color:#c00;font-size:7.6pt;line-height:1.35;opacity:.85}
.st{border-collapse:collapse;margin:6px 0 0 auto;font-size:8.6pt}
.st td{border:1px solid #222;padding:2px 10px;font-weight:700}.st td:first-child{width:70px}.st td:last-child{width:80px;text-align:right}
.dt{width:100%;border-collapse:collapse;font-size:7.6pt;margin:3px 0}
.dt th{background:#e8e8e8;border:1px solid #444;padding:1px 3px}.dt td{border:1px solid #444;padding:1px 3px;text-align:center}
.band{border:1.2px solid #222;border-top:0;text-align:center;font-weight:800;font-size:11pt;padding:8px}
.pf{text-align:center;font-size:8pt;margin-top:4px}
.end{text-align:right;font-weight:800;text-decoration:underline;margin-top:6px}
.chk{width:100%;border-collapse:collapse;font-size:8.3pt;margin:3px 0}.chk td,.chk th{border:1px solid #222;padding:2px 5px;text-align:center}.chk th{background:#eee}
'''

def build(E, key):
    KEY[0] = key
    pages = E['pages'](); NP = len(pages)
    out = []
    for pi, (L, R) in enumerate(pages, 1):
        h = '<div class="page">'
        h += f'<div class="hd"><span class="tag">{E["tag"]}</span><span class="nm">2026 {E["subj"]} 2회 고사 (모의)</span><span class="dt">{E["date"]}</span><span class="pg">{pi} / {NP}쪽</span></div>'
        if pi % 2 == 1: h += '<table class="sid"><tr><td class="l">학 번</td><td style="width:26%"></td><td class="l">이 름</td><td style="width:26%"></td><td class="l" style="width:11%">감독확인</td><td></td></tr></table>'
        else: h += '<div class="cont">•앞면에 이어서 지정된 답란에 계속 답안을 작성하시오.</div>'
        if pi == 1:
            h += (f'<table class="cover"><tr><td style="width:24%">2026년 12월 ○일 {E["period"]}</td><td rowspan="2" class="big">( 1 )학년 2학기<br>({E["subj"]}) 2회 고사 {"정답 및 채점 기준" if key else "문제지 및 답안지"}</td>'
                  f'<td rowspan="2" style="width:24%"><div class="sch">부산과학고등학교</div><div class="cp">※ 이 시험지의 저작권은 본교에 있으며 저작권법의 보호를 받는 저작물로 전재와 복제는 금지되며, 이를 어길 시 저작권법에 의거 처벌될 수 있습니다.</div></td></tr><tr><td>CODE No. : {E["code"]}</td></tr></table>')
        h += '<div class="body"><div class="col">'
        if pi == 1:
            h += (f'<div class="info"><div class="a">전체 : ({NP}) 쪽 ({E["N"]}) 문항<br>서답형 : ({E["N"]}) 문항 (100) 점<br>※ 풀이과정을 상세하게 기술할 것!</div><div class="b">총점</div>'
                  f'<div class="c">{"<b style=color:#c00;font-size:13pt;display:flex;height:100%;align-items:center;justify-content:center>100</b>" if key else ""}</div></div>')
        h += ''.join(L) + '</div><div class="col">' + ''.join(R)
        if pi == NP: h += '<div class="end">&lt;수고하셨습니다&gt;</div>'
        h += '</div></div>'
        if pi % 2 == 0: h += '<div class="band">이 부분은 채점시 가려지므로 반드시 지정된 답란에 답안을 작성하시오.</div>'
        h += f'<div class="pf">( 1 )학년 2학기 ({E["subj"]}) 2회 고사 {pi}/{NP}</div></div>'
        out.append(h)
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body data-k="1">' + ''.join(out) + '</body></html>'

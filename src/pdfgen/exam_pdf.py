"""복습 프로그램 문제 → 시험지 형식 PDF (문제지 + 채점기준표)
python3 exam_pdf.py  →  docs/pdf/exam/*.html (+ render.js 로 PDF)"""
import json, re, os, html as H, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
s = open(f'{ROOT}/docs/data.js', encoding='utf-8').read()
QS = json.loads(re.search(r'const QS=(\[.*?\]);\nconst KB=', s, re.S).group(1))
FIG = json.loads(re.search(r'const FIG=(\{.*?\});\nconst IMG=', s, re.S).group(1))
OUT = f'{ROOT}/docs/pdf/exam'; os.makedirs(OUT, exist_ok=True)
SUBJ = {'phys': ('물리학', '#1f4fb0'), 'chem': ('화학', '#b5530a'), 'bio': ('생명과학', '#15803d'), 'earth': ('지구과학', '#6d28d9')}
K = '/opt/npm-tools/node_modules/katex/dist'
CIRC = '①②③④⑤⑥'

CSS = r"""
@page{size:A4;margin:11mm 10mm 13mm}
*{box-sizing:border-box}
body{margin:0;font-family:'Noto Serif CJK KR','Noto Sans CJK KR',serif;font-size:9.6pt;line-height:1.55;color:#111;word-break:keep-all}
.hd{border:2px solid #111;margin-bottom:3mm}
.hd .r1{display:flex;align-items:stretch;border-bottom:1.2px solid #111}
.hd .yr{flex:1;padding:2mm 3mm;font-size:9pt}
.hd .yr b{display:block;font-size:15pt;letter-spacing:1px;margin-top:.5mm}
.hd .sj{width:42mm;border-left:1.2px solid #111;display:flex;align-items:center;justify-content:center;font-size:15pt;font-weight:900;letter-spacing:4px}
.hd .r2{display:flex;font-size:9pt}
.hd .r2 div{padding:1.5mm 3mm;border-right:1px solid #111}.hd .r2 div:last-child{border-right:0;flex:1}
.hd .r2 span{display:inline-block;width:22mm}
.note{font-size:8.3pt;color:#333;border:1px solid #888;padding:1.5mm 3mm;margin-bottom:3mm;line-height:1.5}
.cols{column-count:2;column-gap:7mm;column-rule:1px solid #555}
.q{break-inside:avoid;margin:0 0 5mm;padding-bottom:1mm}
.q.long{break-inside:auto}
.qh{font-weight:700}
.qn{font-weight:900;font-size:11pt;margin-right:1.5mm}
.pt{font-weight:700;white-space:nowrap}
.src{display:inline-block;font-size:7.6pt;color:#555;border:1px solid #999;border-radius:2px;padding:0 3px;margin-left:2px;font-weight:400}
.fig{margin:2mm auto;text-align:center;break-inside:avoid}.fig svg{max-width:100%!important;height:auto}
.ch{display:grid;grid-template-columns:1fr 1fr;gap:.8mm 3mm;margin:1.5mm 0 0 1mm}
.ch.one{grid-template-columns:1fr}
.ab{margin-top:2mm;font-size:9pt}.ab .bx{display:inline-block;min-width:36mm;border-bottom:1px solid #111;height:5.5mm;vertical-align:bottom}
.es{border:1px solid #444;min-height:28mm;margin-top:2mm;background:repeating-linear-gradient(transparent 0 6.6mm,#ccc 6.6mm 6.9mm)}
.pa{margin:2mm 0 0 1mm}.pa .ph{font-weight:600}
.pa .es{min-height:20mm}
.tbw{margin:2mm 0;overflow:hidden}
table{border-collapse:collapse;margin:1.5mm auto;font-size:8.6pt}td,th{border:1px solid #555;padding:1px 5px;text-align:center}th{background:#eee}
.bogi{border:1.2px solid #444;padding:1.5mm 3mm;margin:2mm 0}.bogi .bt{text-align:center;font-weight:700;letter-spacing:2px}
details.pcom,div.pcom{border:1px dashed #888;padding:1mm 2.5mm;margin:1.5mm 0;font-size:8.4pt;color:#333}details.pcom summary{font-weight:700;list-style:none}
.fin{font-weight:700}
.end{text-align:center;font-weight:700;margin-top:4mm;letter-spacing:2px}
/* 채점기준표 */
.key .q{margin-bottom:4mm}
.key .stem{color:#555;font-size:8.4pt}
.ans{color:#d0021b;font-weight:700}
.sol{color:#9b1c1c;font-size:8.8pt;margin-top:.8mm}
.sol .katex,.ans .katex{color:inherit}
.kp{color:#9b1c1c;font-size:8.6pt;margin:.5mm 0 0 3mm;padding-left:3mm}
.katex{font-size:1.02em}
"""

def clean(t):
    if t is None: return ''
    t = str(t)
    t = re.sub(r'<details class="pcom">\s*<summary>(.*?)</summary>', r'<div class="pcom"><b>\1</b><br>', t, flags=re.S).replace('</details>', '</div>')
    t = t.replace('\n', '<br>')
    return t

def pts_of(q):
    if q['t'] == 'set': return sum(int(p.get('pt', 0)) for p in q['parts'])
    return {'mc': 3, 'num': 4, 'txt': 3, 'essay': 6}.get(q['t'], 3)

def fig(q):
    f = q.get('fig')
    return f'<div class="fig">{FIG[f]}</div>' if f and f in FIG else ''

def srcbadge(q):
    m = re.match(r'\s*\[([^\]]{4,60}변형)\]\s*', q['q'])
    return m

def qtext(q):
    t = q['q']
    m = srcbadge(q)
    badge = ''
    if m: t = t[m.end():]; badge = f'<span class="src">{H.escape(m.group(1))}</span>'
    t = re.sub(r'\s*\[\d+점\]\s*$', '', t)
    return clean(t), badge

def numans(a, unit):
    v = float(a); s = ('%g' % v)
    return f'{s} {unit or ""}'.strip()

def q_html(n, q):
    t, badge = qtext(q)
    P = pts_of(q)
    h = f'<div class="q{" long" if q["t"]=="set" and len(q["parts"])>3 else ""}"><div><span class="qn">{n}.</span>{t} <span class="pt">[{P}점]</span>{badge}</div>'
    if q.get('tb'): h += f'<div class="tbw">{clean(q["tb"])}</div>'
    h += fig(q)
    if q['t'] == 'mc':
        L = max(len(re.sub(r'<[^>]+>|\$', '', c)) for c in q['c'])
        h += f'<div class="ch{" one" if L > 16 else ""}">' + ''.join(f'<div>{CIRC[i]} {clean(c)}</div>' for i, c in enumerate(q['c'])) + '</div>'
    elif q['t'] in ('num', 'txt'):
        h += f'<div class="ab">답: <span class="bx"></span> {H.escape(q.get("unit") or "")}</div>'
    elif q['t'] == 'essay':
        h += '<div class="es"></div>'
    elif q['t'] == 'set':
        for i, p in enumerate(q['parts'], 1):
            h += f'<div class="pa"><span class="ph">({i})</span> {clean(p["p"])} <span class="pt">[{p.get("pt", 0)}점]</span>'
            if p['t'] == 'essay': h += '<div class="es"></div>'
            else: h += f'<div class="ab">답: <span class="bx"></span> {H.escape(p.get("unit") or "")}</div>'
            h += '</div>'
    return h + '</div>'

def key_html(n, q):
    t, badge = qtext(q)
    stem = re.sub(r'<[^>]+>', '', t)
    stem = stem[:70] + ('…' if len(stem) > 70 else '')
    h = f'<div class="q"><div><span class="qn">{n}.</span><span class="stem">{stem}</span> <span class="pt">[{pts_of(q)}점]</span>{badge}</div>'
    if q['t'] == 'mc':
        h += f'<div class="ans">정답 {CIRC[q["a"]]} {clean(q["c"][q["a"]])}</div>'
        if q.get('ex'): h += f'<div class="sol">{clean(q["ex"])}</div>'
    elif q['t'] == 'num':
        h += f'<div class="ans">정답 {numans(q["a"], q.get("unit"))}</div>'
        if q.get('ex'): h += f'<div class="sol">{clean(q["ex"])}</div>'
    elif q['t'] == 'txt':
        h += f'<div class="ans">정답 {clean(q["a"][0])}</div>'
        if len(q['a']) > 1: h += f'<div class="sol">인정 답: {", ".join(H.escape(x) for x in q["a"][1:4])}</div>'
        if q.get('ex'): h += f'<div class="sol">{clean(q["ex"])}</div>'
    elif q['t'] == 'essay':
        h += '<div class="ans">채점 요소</div><ul class="kp">' + ''.join(f'<li>{clean(k)}</li>' for k in q.get('kp', [])) + '</ul>'
        if q.get('sol'): h += f'<div class="sol"><b>모범 답안</b> {clean(q["sol"])}</div>'
    elif q['t'] == 'set':
        for i, p in enumerate(q['parts'], 1):
            if p['t'] == 'num': a = numans(p['a'], p.get('unit'))
            elif p['t'] == 'txt': a = clean(p['a'][0])
            else: a = '서술 (채점 요소 참고)'
            h += f'<div style="margin-top:1mm"><span class="ans">({i}) {a}</span> <span class="pt" style="font-weight:400">[{p.get("pt",0)}점]</span>'
            if p.get('kp'): h += '<ul class="kp">' + ''.join(f'<li>{clean(k)}</li>' for k in p['kp']) + '</ul>'
            h += f'<div class="sol">{clean(p["sol"])}</div></div>'
    return h + '</div>'

def page(title, body):
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>{H.escape(title)}</title>
<link rel="stylesheet" href="file://{K}/katex.min.css"><script src="file://{K}/katex.min.js"></script><script src="file://{K}/contrib/auto-render.min.js"></script>
<style>{CSS}</style></head><body>{body}
<script>renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}},{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:false}});document.body.dataset.done=1</script></body></html>'''

def header(subj, kind, units, n, total, key=False):
    name, col = SUBJ[subj]
    lab = '채점기준표' if key else '문제지'
    return (f'<div class="hd"><div class="r1"><div class="yr">2026학년도 1학년 2학기 2회고사 대비 · {lab}<b>{H.escape(kind)}</b></div>'
            f'<div class="sj">{name}</div></div>'
            f'<div class="r2"><div>학번 <span></span></div><div>이름 <span></span></div><div>{n}문항 · {total}점 · 단원: {H.escape(" · ".join(units))}</div></div></div>')

PAPERS = []
PCOM = re.compile(r'<details class="pcom">.*?</details>', re.S)
def make(fname, subj, kind, qs, note):
    pcs = [PCOM.findall(q.get('tb') or '') for q in qs]
    flat = [p for l in pcs for p in l]
    if flat and len(set(flat)) <= 3:
        qs = [dict(q, tb=PCOM.sub('', q.get('tb') or '')) for q in qs]
        note = (note + '<br>' if note else '') + ''.join(clean(p) for p in dict.fromkeys(flat))
    units = list(dict.fromkeys(q['u'] for q in qs))
    total = sum(pts_of(q) for q in qs)
    body = header(subj, kind, units, len(qs), total) + (f'<div class="note">{note}</div>' if note else '')
    body += '<div class="cols">' + ''.join(q_html(i, q) for i, q in enumerate(qs, 1)) + '<div class="end">― 끝 ―</div></div>'
    open(f'{OUT}/{fname}_q.html', 'w').write(page(kind + ' 문제지', body))
    body = header(subj, kind, units, len(qs), total, True)
    body += '<div class="cols key">' + ''.join(key_html(i, q) for i, q in enumerate(qs, 1)) + '</div>'
    open(f'{OUT}/{fname}_a.html', 'w').write(page(kind + ' 채점기준표', body))
    PAPERS.append(dict(f=fname, s=subj, kind=kind, n=len(qs), pts=total, units=units))

NOCALC = '※ 계산기를 사용할 수 없습니다. 필요한 근삿값은 문항에 주어집니다.'
if __name__ == '__main__':
  for subj in SUBJ:
      past = [q for q in QS if q['s'] == subj and q.get('col') == 'past']
      for xs, tag in [('임용', 'imyong'), ('MEET·DEET', 'xeet'), ('PEET', 'peet')]:
          pq = [q for q in past if q.get('xs') == xs]
          if pq:
              make(f'{subj}_{tag}', subj, f'{xs} 기출 변형', pq,
                   f'※ {xs} 기출 문항을 1-2 기말 범위에 맞게 숫자·조건·표현을 바꾼 변형 문항입니다. 각 문항의 출처 표시를 참고하세요. ' + ('' if subj == 'chem' else NOCALC))
  json.dump(PAPERS, open(f'{OUT}/papers.json', 'w'), ensure_ascii=False, indent=0)
  print(len(PAPERS), [(p['f'], p['n']) for p in PAPERS])

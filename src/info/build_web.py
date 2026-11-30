import os, sys, shutil, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
WS = '/tmp/wsweb'
shutil.rmtree(WS, ignore_errors=True)
shutil.copytree(os.path.join(HERE, 'ws'), WS, ignore=shutil.ignore_patterns('*.html', '__pycache__'))
os.chdir(WS); sys.path.insert(0, WS)

import common
from common import md, code, run, out
from probs import PR
import ans
QA = ans.QA

def sol_html(no):
    p = PR[no]
    body = ''.join(x if x.lstrip().startswith('<') else f'<p>{md(x)}</p>' for x in p['sol'])
    src = p['run']
    if src is None and p['code'] and '____' not in p['code'] and p['part'] != 4 and no != '5-5':
        src = p['code']
    if src:
        o, e = run(src)
        if o: body += out(o, lab='실행 결과')
        if e: body += out(e, err=True, lab='오류')
    return body

def webQ(no, text, body='', n=3, lv='기본'):
    cls = {'기본': '', '응용': ' mid', '심화': ' hard'}[lv]
    t = text if text.lstrip().startswith('<') else md(text)
    a = QA.get(no, '')
    return (f'<div class="q{cls}" id="q-{no}"><span class="qn">{no}</span><span class="lv">{lv}</span>{t}{body}'
            f'<div class="qbtns"><button class="b-ans" onclick="tog(this,\'a\')">정답 보기</button>'
            f'<button class="b-sol" onclick="tog(this,\'s\')">자세한 풀이</button>'
            f'<button class="b-ok" onclick="mark(\'ws{no}\',1,this)">맞혔어요</button><button class="b-no" onclick="mark(\'ws{no}\',0,this)">틀렸어요</button></div>'
            f'<div class="qa" hidden><span class="lab">정답</span> <span class="ansv">{common.H.escape(a)}</span></div>'
            f'<div class="sol" hidden>{sol_html(no)}</div></div>')

common.Q = webQ
import ws  # builds X with webQ
html = ''.join(ws.X)
parts = re.split(r'(?=<h1>)', html)
parts = [p for p in parts if p.startswith('<h1>')]
CH = []
for p in parts:
    m = re.match(r'<h1><span class="no">([^<]*)</span>([^<]*)</h1>', p)
    no, title = m.group(1), m.group(2)
    h2s = re.findall(r'<h2>(.*?)</h2>', p)
    CH.append(dict(no=no, title=title, html=p, toc=[re.sub('<[^>]+>', '', x) for x in h2s]))
print('chapters', [(c['no'], c['title'], len(c['html'])) for c in CH])

# 학습지 확인 문제 모음
PROB = {}
for no, p in PR.items():
    body = (code(p['code']) if p['code'] else '') + p['extra']
    PROB.setdefault(p['part'], []).append(webQ(no, p['text'], body, p['n'], p['lv']))

# 퀴즈 문항
os.chdir(HERE); sys.path.insert(0, HERE)
import runitems
ITEMS = []
for it in runitems.I:
    d = dict(id=it['id'], t=it['t'], k=it['k'], lv=it['lv'], q=md(it['q']), ex=md(it['ex']))
    if it.get('code'): d['code'] = code(it['code'])
    if it['k'] == 'out': d['a'] = it['a']
    elif it['k'] == 'short': d['a'] = it['a']
    else: d['opts'] = [md(o) for o in it['opts']]; d['a'] = it['a']
    ITEMS.append(d)

CSS = common.CSS
tmpl = open(os.path.join(HERE, 'app.html')).read()
data = dict(ch=CH, prob={str(k): v for k, v in PROB.items()}, items=ITEMS)
js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
outp = tmpl.replace('/*__DATA__*/', 'const DATA=' + js + ';')
dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'index.html')
open(dst, 'w').write(outp)
print('wrote', dst, len(outp) // 1024, 'KB', 'items', len(ITEMS))

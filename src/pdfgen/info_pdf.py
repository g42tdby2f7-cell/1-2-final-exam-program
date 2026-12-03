"""정보 공부방 퀴즈 82문항 → 시험지 형식 PDF (문제지 + 채점기준표)"""
import sys, os, re, html as H, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'info'))
import runitems
from runitems import I
import exam_pdf as E
E.SUBJ['info'] = ('정 보', '#333')
CSS2 = r"""
pre.code{border:1px solid #555;background:#f6f6f6;padding:1.5mm 2.5mm;margin:1.5mm 0;font:8.4pt/1.42 'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;white-space:pre-wrap;break-inside:avoid}
pre.out{border:1px solid #d0021b;background:#fff5f5;color:#d0021b;padding:1.2mm 2.5mm;margin:1mm 0;font:8.4pt/1.42 'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;white-space:pre-wrap}
code{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:.92em;background:#eee;padding:0 2px}
.obox{border:1px solid #444;min-height:16mm;margin-top:1.5mm}
.part{font-weight:900;font-size:10.5pt;border-bottom:1.5px solid #111;margin:1mm 0 3mm;padding-bottom:.5mm;break-after:avoid}
"""
E.CSS += CSS2
def md(t): return re.sub(r'`([^`]+)`', lambda m: '<code>' + H.escape(m.group(1)) + '</code>', H.escape(t, quote=False).replace('&lt;br&gt;', '<br>')).replace('\n', '<br>')
PTS = {'out': 4, 'short': 3, 'mc': 3}
NAMES = {'py': '파이썬 기초', 'np': 'NumPy', 'pd': 'pandas', 'viz': '시각화 (Matplotlib · Seaborn)'}
order = ['py', 'np', 'pd', 'viz']
items = sorted(I, key=lambda x: order.index(x['t']))
total = sum(PTS[i['k']] for i in items)
NOTE = ('※ 모든 프로그램은 Google Colab 환경에서 Python 언어로 작성 및 실행됨을 원칙으로 합니다. 출력 결과는 Colab 출력과 동일하게 작성하시오.<br>'
        '※ 다음 라이브러리가 이미 포함된 상태로 실행됩니다: <code>import numpy as np</code> · <code>import pandas as pd</code> · <code>import matplotlib.pyplot as plt</code> · <code>import seaborn as sns</code>')
def head(key):
    lab = '채점기준표' if key else '문제지'
    return (f'<div class="hd"><div class="r1"><div class="yr">2026학년도 1학년 2학기 2회고사 대비 · {lab}<b>정보 공부방 문제 모음</b></div><div class="sj">정 보</div></div>'
            f'<div class="r2"><div>학번 <span></span></div><div>이름 <span></span></div><div>{len(items)}문항 · {total}점 · 파이썬 · NumPy · pandas · 시각화</div></div></div>')
qb, kb, cur = [], [], None
for n, it in enumerate(items, 1):
    if it['t'] != cur:
        cur = it['t']; sec = f'<div class="part">{NAMES[cur]}</div>'; qb.append(sec); kb.append(sec)
    p = PTS[it['k']]
    q = f'<div class="q"><div><span class="qn">{n}.</span>{md(it["q"])} <span class="pt">[{p}점]</span></div>'
    if it.get('code'): q += f'<pre class="code">{H.escape(it["code"])}</pre>'
    k = f'<div class="q"><div><span class="qn">{n}.</span><span class="stem">{md(it["q"])}</span> <span class="pt">[{p}점]</span></div>'
    if it['k'] == 'out':
        q += '<div class="ab">[출력]</div><div class="obox" style="min-height:%dmm"></div>' % max(10, 5 * (it['a'].count('\n') + 1) + 4)
        k += f'<pre class="code">{H.escape(it["code"])}</pre><div class="ans">정답 (실행 결과)</div><pre class="out">{H.escape(it["a"])}</pre>'
    elif it['k'] == 'short':
        q += '<div class="ab">답: <span class="bx"></span></div>'
        k += f'<div class="ans">정답 {H.escape(it["a"][0])}</div>' + (f'<div class="sol">인정 답: {H.escape(", ".join(it["a"][1:4]))}</div>' if len(it['a']) > 1 else '')
    else:
        L = max(len(o) for o in it['opts'])
        q += f'<div class="ch{" one" if L > 16 else ""}">' + ''.join(f'<div>{E.CIRC[i]} {md(o)}</div>' for i, o in enumerate(it['opts'])) + '</div>'
        k += f'<div class="ans">정답 {E.CIRC[it["a"]]} {md(it["opts"][it["a"]])}</div>'
    k += f'<div class="sol">{md(it["ex"])}</div></div>'
    qb.append(q + '</div>'); kb.append(k)
open(f'{E.OUT}/info_quiz_q.html', 'w').write(E.page('정보 공부방 문제지', head(False) + f'<div class="note">{NOTE}</div><div class="cols">' + ''.join(qb) + '<div class="end">― 끝 ―</div></div>'))
open(f'{E.OUT}/info_quiz_a.html', 'w').write(E.page('정보 공부방 채점기준표', head(True) + '<div class="cols key">' + ''.join(kb) + '</div>'))
P = json.load(open(f'{E.OUT}/papers.json'))
P = [p for p in P if 'review' not in p['f'] and p['f'] != 'info_quiz'] + [dict(f='info_quiz', s='info', kind='정보 공부방 문제 모음', n=len(items), pts=total, units=list(NAMES.values()))]
json.dump(P, open(f'{E.OUT}/papers.json', 'w'), ensure_ascii=False, indent=0)
print(len(items), total)

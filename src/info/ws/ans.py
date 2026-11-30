import sys; sys.path.insert(0, '.')
from common import *
from probs import PR

QA = {
 '1-1': '5 6 [8, 1]', '1-2': '9', '1-3': '[10, 12]', '1-4': '[3, 6, 9, 12] 13', '1-5': '(1) 7 5.0  (2) 중앙값', '1-6': '[92, 85, 88, 95] 4',
 '1-7': '(ㄱ) num % 4 == 0  (ㄴ) ②', '1-8': '(ㄱ) a[0]**2 + a[1]**2 / [13, 17, 25, 2]',
 '2-1': '[ 3  7 11 15 19] / (5,) 1', '2-2': '[5 6 7 8] / [ 3  7 11] / [10 11]', '2-3': '[ 7 21] / [[ 7  3] [13 21]] / [19 22 17 21] / 12.0',
 '2-4': '[5 7 9] / [3. 4.] / 3.5', '2-5': '[[1 2 5 6] [3 4 7 8]] / (4, 2)', '2-6': '①, ③, ④ — 모두 (2, 3)', '2-7': 'flatten / -1 / median',
 '3-1': '[4 2 9] / 3', '3-2': 'p NaN, q 6.0, r 12.0, s NaN / float64', '3-3': "['민지', '서준', '지아'] / 83.0, 81.5 / 2, 95",
 '3-4': '(5, 4) / 과학 8.0, 소설 16.0 / 14.0 / 52 / object, 0', '3-5': '20.0 3 4 / 15.0 1', '3-6': 'split / 1 / groupby / agg',
 '4-1': 'plot, scatter, hist, countplot, boxplot, bar', '4-2': '2행 2열 / 3행 1열', '4-3': "4 / bar / scatter / '미세먼지 농도(㎍/㎥)' / hist",
 '4-4': '5, 4.0 / 14, 30 / 9 / 서술', '4-5': 'y축 0부터 + 축 이름·단위', '4-6': 'countplot / hue / boxenplot',
 '5-1': '[[10  3] [50  7] [90 11]] / [ 13  57 101] / [ 5 10]', '5-2': '[3 8 1] (3,) / [3 8 1 1 8 3]', '5-3': '[[32. 54.] [28. 36.] [36. 60.]] / [86. 64. 96.]',
 '5-4': '[ True  True False  True] / [90 88 92] / 3×3 배열', '5-5': '원소 수, 브로드캐스팅, 행 수, axis', '5-6': 'split·1·1 / (8, 3) 8.0 / 6.0·10.0·8.0 / 2·3 / 6.0 / 4.0 / 36.0 / barplot hue',
 '5-7': 'countplot은 개수만 → barplot, boxplot', '5-8': '(4, 3)'}

TITLES = {1: '파이썬 기초', 2: 'NumPy', 3: 'pandas', 4: '시각화', 5: '심화·실전'}
X = []; a = X.append
a('''<div class="cover"><div class="t1">정보(데이터과학) 학습지</div><div class="t2">정답 및 자세한 풀이</div>
<div class="t3">모든 출력은 코드를 실제로 실행해서 확인한 값이다. 공백 한 칸까지 그대로 맞춰 보자.</div>''')
a(box('key', '답지 보는 법', '<ol><li>먼저 다음 쪽의 <b>빠른 정답표</b>로 채점한다.</li><li>틀린 문제는 뒤쪽의 <b>단계별 풀이</b>를 읽는다. 노란 번호가 생각하는 순서다.</li>'
      '<li>초록 상자는 실제 실행 결과다. 내 답과 쉼표·공백·소수점까지 비교한다.</li></ol>'))
a('</div>')
a(h1('', '빠른 정답표'))
rows = [[k, v] for k, v in QA.items()]
def qt(rs):
    return ('<table class="t"><tr><th style="width:14%">문항</th><th>정답</th></tr>' + ''.join(
        f'<tr><td>{k}</td><td><span style="font-family:DejaVu Sans Mono,Noto Sans Mono CJK KR,monospace;white-space:pre-wrap;font-size:9.4pt">{H.escape(v)}</span></td></tr>' for k, v in rs) + '</table>')
a(qt(rows[:18])); a(qt(rows[18:]))

part = 0
for no, p in PR.items():
    if p['part'] != part:
        part = p['part']; a(h1(f'{part}부', TITLES[part] + ' 풀이'))
    lvcol = {'기본': '', '응용': ' mid', '심화': ' hard'}[p['lv']]
    q = f'<div class="q{lvcol}"><span class="qn">{no}</span><span class="lv">{p["lv"]}</span>{md(p["text"])}'
    if p['code']: q += code(p['code'])
    q += '</div>'
    a(q)
    body = ''.join(x if x.lstrip().startswith('<') else f'<p>{md(x)}</p>' for x in p['sol'])
    src = p['run']
    if src is None and p['code'] and '____' not in p['code'] and p['part'] != 4 and no != '5-5':
        src = p['code']
    if src:
        o, e = run(src)
        if o: body += out(o, lab='실행 결과')
        if e: body += out(e, err=True, lab='오류')
    a(f'<div class="sol">{body}</div>')

open('answers.html', 'w').write(page('정보 학습지 답지', ''.join(X)))
print('ok')

import sys, json, subprocess, os
from sc import *
import pr, p_np, p_pd, p_viz

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sup_out'
os.makedirs(OUT, exist_ok=True)

def worksheet():
    X = []; a = X.append
    a('<div class="cover"><div class="t1">부산과학고 1학년 2학기 · 2회 고사 대비 · 정보(데이터과학)</div>'
      '<div class="t2">벼락치기 보충 학습지<br><span style="font-size:20pt">기존 학습지에 빠진 핵심만</span></div>'
      '<div class="t3">쌤 수업 노트북 · 과제 · numpy-lab / pandas-lab 사이트 범위 중 시험에 나올 만한 것</div>')
    a(T([['1부 NumPy', 'N1 `*` vs `@`·전치 / N2 뷰와 사본 / N3 linspace·zeros·난수 / N4 std·argmax·cumsum / N5 &·where·NaN / N6 loadtxt·관절염 과제'],
         ['2부 pandas', 'P1 read_csv·info·describe / P2 [], iloc, loc / P3 sort_values·value_counts / P4 연쇄 할당·CoW / P5 fillna 함정 / P6 replace·to_numeric·범주 정리 / P7 map·apply·lambda'],
         ['3부 시각화 앞뒤', 'V1 corr·heatmap / V2 문자열·날짜 정리 / V3 EDA 7단계·결측의 의미']], ['부', '내용']))
    a(box('key', '이 학습지 쓰는 법', '<ol><li>**초록 상자 = 실제 실행 결과**, 빨간 상자 = 오류, 노란 상자 = 경고. 전부 코드를 진짜로 돌려서 붙였다.</li>'
          '<li>예제 데이터는 수업 데이터와 **구조가 같은 작은 연습용 파일**이다(타이타닉 8명, 라면 8개, 지진 8건 등). 값이 작아서 손으로 따라가며 확인할 수 있다.</li>'
          '<li>각 절 끝 확인 문제는 출력을 손으로 써 본다. 번호 색: <span style="color:#5ab0ff">파랑 기본</span> · <span style="color:#ffad5a">주황 응용</span> · <span style="color:#ff6b8b">빨강 심화</span></li>'
          '<li>pandas는 사이트 기준(pandas 3)으로 실행했고, 옛 버전(학교 Colab 2.x)과 결과가 다른 곳은 **버전 차이** 상자에 따로 적었다.</li></ol>'))
    a('</div>')
    for m in (p_np, p_pd, p_viz): X += m.build()
    a(h1('', '시험 직전 체크리스트'))
    a(T([['`A * B` vs `A @ B`', '원소별 곱 vs 행렬곱 (안쪽 숫자 같아야)'], ['슬라이싱 / 팬시·불리언', 'NumPy: 뷰(원본 바뀜) / 사본'],
         ['`linspace(a, b, n)`', '끝 포함, 개수 n / arange는 끝 미포함, 간격'], ['`randint(1, 7)`', '1~6'], ['`argmax(axis=1)`', '행마다 최댓값의 **위치**'],
         ['`astype(int)`', '버림 (1.9 → 1)'], ['`&`, `|`, `~` + 괄호', '배열 조건 (and/or는 오류)'], ['`np.where(조건, 참, 거짓)`', '조건으로 값 고르기'],
         ['`nan == nan`', 'False → `isnan` / `isna`'], ['`np.mean` vs `df.mean()`', 'NaN 있으면 nan vs NaN 빼고 계산'],
         ['`df.shape` / `df.info()`', '속성(괄호 X) / 메서드(괄호 O)'], ['`iloc[1:3]` vs `loc[1:3]`', '1, 2 vs 1, 2, 3'], ['정렬 후 인덱스', '라벨은 행을 따라감 → reset_index(drop=True)'],
         ['값 바꾸기', '`df.loc[조건, 열] = 값` / `df[열] = df[열].fillna(...)`'], ['`fillna(\'0\')`', '열이 object → 계산 오류'],
         ['`pd.to_numeric(s, errors=\'coerce\')`', '못 바꾸는 값은 NaN'], ['범주 정리', '`str.strip()` + `replace`'], ['`map(사전)`', '사전에 없는 값 → NaN'],
         ['NaN 비교', '항상 False → if문 else로 샘'], ['`corr(numeric_only=True)`', '글자 열 있으면 필수'], ['`.dt.year`', 'to_datetime 후에만'], ['결측 0으로 채우기', '합계 그대로, 평균 바뀜']],
        ['기억할 것', '핵심']))
    return ''.join(X)

def answers():
    X = []; a = X.append
    a('<div class="cover"><div class="t1">정보(데이터과학) 벼락치기 보충 학습지</div><div class="t2">정답 및 자세한 풀이</div>'
      '<div class="t3">초록 "실행 결과" 상자는 문제 코드를 실제로 실행한 값이다. 공백·쉼표·소수점까지 비교하자.</div>')
    a(box('key', '답지 보는 법', '<ol><li>다음 쪽 <b>빠른 정답표</b>로 먼저 채점한다.</li><li>틀린 문제는 뒤쪽 풀이의 노란 번호 순서대로 읽는다.</li><li>답이 여러 줄 출력이면 정답표에서는 ` / `로 줄을 구분했다.</li></ol>'))
    a('</div>')
    a(h1('', '빠른 정답표'))
    rows = ''.join(f'<tr><td>{p["no"]}</td><td><span style="font-family:DejaVu Sans Mono,Noto Sans Mono CJK KR,monospace;white-space:pre-wrap;font-size:9.2pt">{H.escape(p["ans"].replace("`", ""))}</span></td></tr>' for p in pr.PR)
    a(f'<table class="t qa"><tr><th style="width:12%">문항</th><th>정답</th></tr>{rows}</table>')
    cur = None
    names = {'N': '1부 NumPy 풀이', 'P': '2부 pandas 풀이', 'V': '3부 시각화 앞뒤 풀이'}
    for p in pr.PR:
        if p['no'][0] != cur:
            cur = p['no'][0]; a(h1('', names[cur]))
        lvcol = {'기본': '', '응용': ' mid', '심화': ' hard'}[p['lv']]
        q = f'<div class="q{lvcol}"><span class="qn">{p["no"]}</span><span class="lv">{p["lv"]}</span>{md(p["text"]) if not p["text"].lstrip().startswith("<") else p["text"]}'
        if p['src']: q += code(p['src'])
        a(q + '</div>')
        body = f'<p><span class="ans">정답</span> <span style="font-family:DejaVu Sans Mono,Noto Sans Mono CJK KR,monospace;white-space:pre-wrap;font-size:9.3pt">{H.escape(p["ans"].replace("`", ""))}</span></p>'
        body += ''.join(f'<p><span class="step">{i}</span>{md(s)}</p>' for i, s in enumerate(p['sol'], 1))
        if p['run']:
            ns = NS()
            if p['setup']: run(p['setup'], ns)
            o, e, wl = run(p['run'], ns)
            p['_out'] = (o, e)
            if o: body += out(o, lab='실행 결과')
            for x in dict.fromkeys(wl): body += out(x, 'wrn', '경고')
            if e: body += out(e, 'err', '오류')
        a(f'<div class="sol">{body}</div>')
    return ''.join(X)

res = {}
for th in ('dark', 'light'):
    set_theme(th); pr.PR.clear(); LOG.clear()
    w = page('정보 보충 학습지', worksheet())
    an = page('정보 보충 학습지 답지', answers())
    open(f'{OUT}/sup_ws_{th}.html', 'w').write(w); open(f'{OUT}/sup_ans_{th}.html', 'w').write(an)
# 검증용 덤프
with open(f'{OUT}/check.txt', 'w') as f:
    for p in pr.PR:
        f.write(f"=== {p['no']}\nANS: {p['ans']}\n")
        if '_out' in p: f.write(f"OUT:\n{p['_out'][0]}\nERR: {p['_out'][1]}\n")
    f.write('\n\n######## EXAMPLES\n')
    for s, o, e, wl in LOG:
        f.write(f">>> {s}\n{o}\n" + (f"ERR {e}\n" if e else '') + (f"WRN {wl}\n" if wl else ''))
print('built', len(pr.PR), 'problems')

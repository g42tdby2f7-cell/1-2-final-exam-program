import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_info import *
from run import R, L, FILES
import figs
E_ = esc
def K(s):   # 답 표시용 (출력은 고정폭 글꼴로)
    return '<span style="font-family:DejaVu Sans Mono,Noto Sans Mono CJK KR,monospace;font-size:7.9pt">' + E_(s) + '</span>'

NOTICE = ('<div class="notice">※ 모든 프로그램은 Google Colab 환경에서 Python 언어로 작성 및 실행됨을 원칙으로 합니다.<br>'
          '※ 모든 프로그램은 다음 라이브러리가 이미 포함된 상태로 실행됩니다.<pre>import numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns</pre></div>')

def FILE(name, shown=None, title=None):
    t = shown if shown is not None else FILES[name].rstrip('\n')
    return f'<div class="pbox"><div class="ph2">{title or "[파일] " + name}</div><pre>{E_(t)}</pre></div>'

def Q(n):  # 질문 블록 생성기들
    return QS[n]()

QS = {}
def q(n):
    def deco(f): QS[n] = f; return f
    return deco

# ---------------------------------------------------------------- 1
@q(1)
def _():
    c = '''records = [('수학', 80), ('과학', 95), ('수학', 70),
           ('정보', 88), ('과학', 85)]
total = {}
cnt = {}
for subj, sc in records:
    total[subj] = total.get(subj, 0) + sc
    cnt[subj] = cnt.get(subj, 0) + 1

avg = {k: total[k] / cnt[k] for k in total}
print(total)
print(avg)
print(max(avg, key=avg.get))'''
    o = L(c)
    return [QH(1, '아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}'),
            SUB(1, '[프로그램]에 의해 [출력]되는 (가)~(다)를 작성하시오. (Colab 출력과 동일하게 작성)', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2]))], crit='각 1점. 딕셔너리는 넣은 순서대로 출력되고, 나눗셈(/) 결과는 실수(75.0)이다.'),
            SUB(2, '5번째 줄을 <code>total[subj] = total[subj] + sc</code>로 바꾸면 어떻게 되는지 이유와 함께 쓰시오.', 1),
            A(1, "KeyError가 난다. 처음 나온 과목('수학')은 아직 딕셔너리에 키가 없어서 total['수학']을 읽을 수 없기 때문이다. get(키, 0)은 키가 없으면 0을 돌려준다.", 'KeyError 0.5점 + 키가 없다는 이유 0.5점')]

# ---------------------------------------------------------------- 2
@q(2)
def _():
    c = '''import math
xs = list(range(0, 271, 90))
ys = [round(math.sin(math.radians(x)), 2) for x in xs]
sq = [x ** 2 for x in range(-2, 3)]
print(xs)
print(ys)
print(sq)
print(round(math.sin(90), 2))'''
    o = L(c)
    return [QH(2, '함수 그래프를 그리기 위한 값을 만드는 아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}\n0.89'),
            SUB(1, '(가)~(다)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2]))], crit='각 1점. range의 끝 271은 포함 안 함 → 270까지. sin180°는 아주 작은 수(1.2×10⁻¹⁶)라 반올림하면 0.0.'),
            SUB(2, '마지막 줄의 출력이 1.0이 아니라 0.89인 이유를 쓰시오.', 1),
            A(1, 'math.sin은 각을 도(°)가 아니라 라디안으로 받는다. sin(90)은 90라디안의 사인값이다. 90°의 사인을 구하려면 math.sin(math.radians(90))처럼 라디안으로 바꿔야 한다.', '라디안 언급 시 1점')]

# ---------------------------------------------------------------- 3
@q(3)
def _():
    c = '''a = np.linspace(0, 2, 5)
b = np.arange(0, 2, 0.5)
c = np.full((2, 3), 7)
d = np.eye(3, dtype=int)
print(a)
print(b.shape, b[-1])
print(c.sum(), c.ndim)
print(d[1])'''
    o = L(c)
    return [QH(3, '아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3]))], crit='(가) 1점, (나)~(라) 각 0.5점+… (가)는 양 끝을 포함한 5개, 간격 0.5. (나) arange는 끝(2) 미포함 → 4개. (다) 7×6 = 42, 2차원.'),
            SUB(2, '<code>np.random.randint(1, 7, size=(3, 4))</code>의 결과 배열의 shape와, 나올 수 있는 값을 모두 쓰시오.', 1),
            A(1, 'shape (3, 4), 값은 1, 2, 3, 4, 5, 6 중 하나 (끝 값 7은 포함하지 않는다)', 'shape 0.5점 + 1~6 0.5점')]

# ---------------------------------------------------------------- 4
@q(4)
def _():
    c = '''a = np.arange(1, 10).reshape(3, 3)
b = a[1]
c = a[[0, 2]]
d = a.flatten()
e = a.ravel()

b[0] = 0
c[0, 0] = -1
d[1] = -2
e[2] = 100
print(a)
print(c[0])'''
    o = R(c).split('\n')
    return [QH(4, '아래 [프로그램]을 보고 물음에 답하시오.', 5), PROG(c), OUT('{가}\n\n\n{나}'),
            SUB(1, '(가), (나)를 작성하시오.', 3),
            AT([('(가)', K('\n'.join(o[:3])), 52), ('(나)', K(o[3]))], crit='(가) 2점(값 1점, 자릿수 맞춘 공백 1점), (나) 1점. a[1]과 ravel은 뷰 → 원본이 바뀜. 팬시 인덱싱 c와 flatten d는 사본.'),
            SUB(2, 'b, c, d, e 중 값을 바꾸면 a도 함께 바뀌는 것을 모두 고르고, 그 이유를 뷰(view)와 사본(copy)으로 설명하시오.', 2),
            A(1, 'b, e. b = a[1](정수·슬라이스 인덱싱)과 e = a.ravel()은 원본 데이터를 함께 쓰는 뷰라서 고치면 a가 바뀐다. c(팬시 인덱싱)와 d(flatten)는 데이터를 새로 만든 사본이라 a에 영향이 없다.', '고르기 1점 + 뷰/사본 설명 1점')]

# ---------------------------------------------------------------- 5
@q(5)
def _():
    c = '''A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 3]])
v = np.array([1, -1])
print(A * B)
print(A @ B)
print(A @ v)
print((A.T @ A).shape, v.T.shape)'''
    o = R(c).split('\n')
    return [QH(5, '아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n\n{나}\n\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K('\n'.join(o[0:2])), 36), ('(나)', K('\n'.join(o[2:4])), 36), ('(다)', K(o[4])), ('(라)', K(o[5]))],
               crit='(가)(나) 각 1점, (다)(라) 각 0.5점. *는 같은 자리끼리 곱, @는 행렬곱. 1차원 v의 .T는 그대로 (2,).'),
            SUB(2, 'M과 N이 모두 shape (2, 3)인 배열일 때 <code>M @ N</code>을 실행하면 오류가 난다. 그 이유와, 행렬곱이 되도록 고친 식 하나와 그 결과의 shape를 쓰시오.', 1),
            A(1, '행렬곱은 앞 행렬의 열 수(3)와 뒤 행렬의 행 수(2)가 같아야 하는데 다르다. M @ N.T → shape (2, 2) (또는 M.T @ N → (3, 3))', '이유 0.5점 + 식·shape 0.5점')]

# ---------------------------------------------------------------- 6
@q(6)
def _():
    c = '''s = np.array([[60, 80, 70],
              [90, 70, 80],
              [75, 90, 60],
              [95, 60, 70]])   # 학생 4명 × 과목 3개
m = s.mean(axis=0)
print(m)
print(s.argmax(axis=0) + 1)
print(s.max(axis=1) - s.min(axis=1))
print(np.cumsum(s[0]))
print(s[:, 2].std())'''
    o = R(c).split('\n')
    return [QH(6, '아래 [프로그램]을 보고 물음에 답하시오. (단, √2 ≈ 1.414로 계산한다.)', 5), PROG(c), OUT('{가}\n{나}\n{다}\n{라}\n{마}'),
            SUB(1, '(가)~(마)를 작성하시오. (마)는 소수 둘째 자리까지 쓴다.', 4),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3])), ('(마)', K(o[4]) + ' → 약 7.07')],
               crit='각 0.8점. (가) 과목별 평균. (나) 과목마다 최고점 학생 번호(1부터). (다) 학생별 최고−최저. (마) 3과목 [70 80 60 70], 평균 70, 분산 (0+100+100+0)/4 = 50, √50 = 5√2 ≈ 7.07 (NumPy는 n으로 나눔).'),
            SUB(2, '<code>s - s.mean(axis=1)</code>을 실행하면 오류가 나는 이유와 고친 코드를 쓰시오.', 1),
            A(1, 's.mean(axis=1)의 shape는 (4,)인데, 브로드캐스팅은 뒤쪽 차원부터 맞추므로 (4, 3)의 마지막 차원 3과 4가 달라 맞지 않는다. s - s.mean(axis=1).reshape(4, 1) (또는 keepdims=True)', '이유 0.5점 + 고친 코드 0.5점')]

# ---------------------------------------------------------------- 7
@q(7)
def _():
    c = '''t = np.array([12.5, np.nan, 30.0, 4.0, np.nan, 18.0])
ok = ~np.isnan(t)
print(ok.sum(), np.nanmean(t))
print(t[ok & (t > 10)])
print(np.where(np.isnan(t), 0, t).mean())
print(np.where(t > 15)[0])
print(np.nan == np.nan, t.mean())'''
    o = R(c).split('\n')
    return [QH(7, '어느 지역의 6일간 강수량(결측 포함)에 대한 아래 [프로그램]을 보고 물음에 답하시오.', 5), PROG(c), OUT('{가}\n{나}\n{다}\n{라}\n{마}'),
            SUB(1, '(가)~(마)를 작성하시오.', 4),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3])), ('(마)', K(o[4]))],
               crit='각 0.8점. (가) NaN 아닌 4개, (12.5+30+4+18)/4 = 16.125. (다) NaN을 0으로 → 64.5/6 = 10.75. (라) NaN과의 비교는 False → 2, 5번. (마) NaN은 자기 자신과도 다르고, NaN이 섞인 mean은 nan.'),
            SUB(2, '<code>t[(t > 10) and (t < 20)]</code>을 실행하면 오류가 난다. 그 이유와 고친 코드를 쓰시오.', 1),
            A(1, '배열의 True/False 여러 개를 and 하나로 판단할 수 없어 ValueError가 난다. 원소별 "그리고"는 &를 쓴다: t[(t > 10) & (t < 20)]', '이유 0.5점 + & 0.5점')]

# ---------------------------------------------------------------- 8
@q(8)
def _():
    c = '''data = np.loadtxt('patients.csv', delimiter=',', skiprows=1)
print(data.shape)
print(data.argmax(axis=1) + 1)
print(data.mean(axis=0))
print(data[2].max(), data[:, 2].sum())'''
    o = R(c).split('\n')
    return [QH(8, '환자 3명의 5일간 염증 수치가 저장된 [파일]과 [프로그램]을 보고 물음에 답하시오. (행: 환자, 열: 날짜)', 4), FILE('patients.csv'), PROG(c), OUT('{가}\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3]))],
               crit='(가)(나)(라) 각 0.75점, (다) 0.75점. (나) 환자별 최고 수치인 날(1일부터). (다) 날짜별 평균 [1/3, 2, 4, 3, 1]. loadtxt는 실수로 읽어 6.0처럼 점이 붙는다.'),
            SUB(2, '이 파일에서 <code>skiprows=1</code>을 빼면 어떻게 되는지 쓰고, 반대로 헤더가 없는 파일에 skiprows=1을 주면 어떤 문제가 생기는지 쓰시오.', 1),
            A(1, "빼면 첫 줄 'd1,d2,...'의 글자를 실수로 바꿀 수 없어 ValueError. 헤더 없는 파일에 주면 오류 없이 첫 번째 환자 행이 사라진다.", '각 0.5점')]

# ---------------------------------------------------------------- 9
@q(9)
def _():
    c = '''a = pd.Series([3, 5, 2], index=['x', 'y', 'z'])
b = pd.Series([10, 20, 30], index=['y', 'z', 'w'])
c = a + b
print(c)
print(c.isna().sum(), c.dtype)
s = pd.Series(['A', 'B', 'A', 'C', 'A', 'B'])
print(s.value_counts().to_dict())
print(s.map({'A': 1, 'B': 2}).sum())'''
    o = R(c).split('\n')
    return [QH(9, '아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n\n\n\n\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K('\n'.join(o[0:5])), 78), ('(나)', K(o[5])), ('(다)', K(o[6])), ('(라)', K(o[7]))],
               crit='(가) 1.5점(인덱스 합집합·정렬 0.5, NaN 0.5, 값 0.5), (나)(다)(라) 각 0.5점. y: 5+10 = 15.0, z: 2+20 = 22.0. map은 사전에 없는 C를 NaN으로 만들고 sum은 NaN을 빼고 1+2+1+2+1 = 7.0.'),
            SUB(2, 'c의 dtype이 int64가 아닌 이유를 쓰시오.', 1),
            A(1, '짝이 없는 인덱스(w, x)는 NaN이 되는데, NaN은 실수(float)라서 열 전체가 float64가 된다.', 'NaN이 실수라는 설명 1점')]

# ---------------------------------------------------------------- 10
DFNOTE = '<div class="tx">※ 문항 10~16은 아래 [파일] lab.csv를 <code>df = pd.read_csv(\'lab.csv\')</code>로 새로 읽은 상태에서 각각 실행한다.</div>'
@q(10)
def _():
    info = R("df = pd.read_csv('lab.csv'); df.info()").replace("<class 'pandas.DataFrame'>", "<class 'pandas.core.frame.DataFrame'>")
    lines = info.split('\n')
    shown = '\n'.join(l.replace('7 non-null', '{가}') if '점수' in l else (l.replace('object ', '{나}    ') if '분야' in l else l) for l in lines[:-2])
    c2 = "print(df.describe().loc[['count', 'mean', '50%'], ['점수', '시간']])"
    o2 = R(c2, "df = pd.read_csv('lab.csv')")
    return [QH(10, '과학 체험 프로그램 신청 자료 lab.csv에 대한 물음에 답하시오.', 5), DFNOTE, FILE('lab.csv'),
            PROG("df = pd.read_csv('lab.csv')\ndf.info()"), OUT(shown + '\n...'),
            SUB(1, '[출력]의 빈칸 (가), (나)에 들어갈 내용을 쓰시오.', 2),
            AT([('(가)', '7 non-null'), ('(나)', 'object')], crit='각 1점. 다솜의 점수가 비어 있어 비결측은 7개. 글자 열은 object (pandas 3에서는 str로 표시).'),
            SUB(2, '다음 코드의 출력에서 점수의 count, mean과 시간의 50%를 각각 쓰시오.<br><code>' + E_(c2) + '</code>', 2),
            A(2, K(o2) + '\n→ 점수 count 7.0, mean 83.0 / 시간 50%(중앙값) 47.5', 'count 0.5, mean 0.5(581÷7 = 83), 50% 1점(정렬 30 35 40 45 50 55 60 65 → (45+50)/2)'),
            SUB(3, '학년 열은 int64인데 점수 열은 float64인 이유를 쓰시오.', 1),
            A(1, '점수 열에는 결측치(NaN)가 하나 있고 NaN은 실수이므로, 정수로 보이는 값도 모두 실수(float64)로 저장된다.', '1점')]

# ---------------------------------------------------------------- 11
@q(11)
def _():
    c = '''s = df.sort_values('점수', ascending=False)
print(s.index.tolist())
print(s.iloc[0, 0], s.loc[0, '이름'])
print(s.iloc[1:3]['이름'].tolist())
print(df.loc[1:3, '이름'].tolist())
print(df.loc[(df['학년'] == 2) & (df['시간'] >= 55), '이름'].tolist())'''
    o = L(c, "df = pd.read_csv('lab.csv')")
    return [QH(11, 'lab.csv를 읽은 df에 대한 아래 [프로그램]을 보고 물음에 답하시오.', 5), PROG(c), OUT('{가}\n{나}\n{다}\n{라}\n{마}'),
            SUB(1, '(가)~(마)를 작성하시오.', 4),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3])), ('(마)', K(o[4]))],
               crit='각 0.8점. (가) 정렬해도 라벨은 행을 따라가고, NaN(다솜, 2)은 맨 뒤. (나) iloc[0, 0]은 맨 위 행·0번 열 = 마루, loc[0]은 라벨 0 = 가윤. (다) iloc 끝 미포함 → 위치 1, 2. (라) loc 끝 포함 → 라벨 1, 2, 3.'),
            SUB(2, "<code>df.iloc[0, '이름']</code>이 오류 나는 이유를 쓰시오.", 1),
            A(1, 'iloc은 정수 위치로만 고른다. 열 이름(라벨)은 loc에 써야 한다: df.loc[0, \'이름\'] 또는 df.iloc[0, 0]', '1점')]

# ---------------------------------------------------------------- 12
@q(12)
def _():
    codes = ["df.loc[df['분야'] == '물리', '시간'] = 0", "df[df['분야'] == '물리']['시간'] = 0", "df['점수'] = df['점수'].fillna(0)",
             "df['점수'].fillna(0, inplace=True)", "df.drop('시간', axis=1)", "df = df.drop(columns='시간')"]
    nums = '①②③④⑤⑥'
    box = '<div class="pbox"><div class="ph2">&lt;보기&gt;</div><pre>' + '\n'.join(f'{nums[i]} {E_(c)}' for i, c in enumerate(codes)) + '</pre></div>'
    return [QH(12, 'lab.csv를 새로 읽은 df에 대하여 &lt;보기&gt;의 코드를 하나씩 실행한다. 물음에 답하시오.', 4), box,
            SUB(1, '실행 후 원본 df의 내용이 (pandas 버전과 관계없이) 확실히 바뀌는 것을 모두 고르시오.', 2),
            A(1, '①, ③, ⑥', '모두 맞으면 2점, 하나 틀릴 때마다 −1점. ② 연쇄 할당 ④ 꺼낸 열에 inplace(pandas 3에서는 안 바뀜, 옛 버전은 경고와 함께 바뀌기도 함) ⑤ 결과를 받지 않음'),
            SUB(2, '②가 원본을 바꾸지 못하는 이유를 쓰고, 같은 일을 하도록 고친 코드를 쓰시오.', 2),
            A(2, "df[조건]이 먼저 새 DataFrame(임시 복사본)을 만들고, 그 복사본의 '시간'을 바꾼 뒤 버려지기 때문이다(연쇄 할당). Copy-on-Write 규칙에 따라 잘라낸 표를 고치면 그 순간 복사가 일어나 원본은 바뀌지 않는다. 고친 코드: df.loc[df['분야'] == '물리', '시간'] = 0",
              '이유 1점 + loc 한 번으로 고친 코드 1점')]

# ---------------------------------------------------------------- 13
@q(13)
def _():
    c = '''a = df['점수'].mean()
b = df['점수'].fillna(0).mean()
c = len(df.dropna())
df2 = df.copy()
df2['점수'] = df2['점수'].fillna('0')
print(a, b, c)
print(df2['점수'].dtype)
print(df['점수'].to_numpy().mean())'''
    o = L(c, "df = pd.read_csv('lab.csv')")
    e = R("df2 = df.copy(); df2['점수'] = df2['점수'].fillna('0'); df2['점수'].mean()", "df = pd.read_csv('lab.csv')").split('\n')[-1]
    return [QH(13, 'lab.csv를 읽은 df의 결측치에 대한 아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}'),
            SUB(1, '(가)~(다)를 작성하시오.', 2.5),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2]))],
               crit='(가) 1점: pandas mean은 NaN을 빼고 581/7 = 83.0, 0으로 채우면 581/8 = 72.625, dropna는 다솜 행이 빠져 7. (나) 0.75점. (다) 0.75점: NumPy 배열의 mean은 NaN이 있으면 nan.'),
            SUB(2, "<code>df2['점수'].mean()</code>을 실행하면 어떻게 되는지 쓰고 그 이유를 설명하시오.", 1.5),
            A(1, f"{E_(e)}\n숫자 0이 아니라 글자 '0'으로 채워서 점수 열이 object(숫자와 글자가 섞인 열)가 되었고, 평균을 구하려고 실수와 문자열을 더하다가 오류가 난다.", '오류 0.5점 + 글자 \'0\'으로 object가 됨 1점')]

# ---------------------------------------------------------------- 14
@q(14)
def _():
    c = '''stars = pd.Series(['4.5', '3', 'Unrated', '4.5', '-'])
n = pd.to_numeric(stars, errors='coerce')
print(n.tolist())
print(n.mean())
c = pd.Series(['Korea', 'korea ', 'USA', 'United States', ' Korea'])
c2 = c.str.strip().str.lower().replace('united states', 'usa')
print(c.nunique(), c2.nunique())
print(c2.value_counts().to_dict())'''
    o = L(c)
    e = R("pd.Series(['4.5', '3', 'Unrated', '4.5', '-']).astype(float)").split('\n')[-1]
    return [QH(14, '라면 평점 자료를 정리하는 아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3]))],
               crit="각 0.75점. 숫자로 못 바꾸는 'Unrated', '-'는 NaN. 평균 (4.5+3+4.5)/3 = 4.0. 정리 전에는 공백·대소문자가 달라 5종류, 정리 후 korea 3, usa 2."),
            SUB(2, '<code>stars.astype(float)</code>를 실행하면 어떻게 되는지 쓰시오.', 1),
            A(1, f"{E_(e)}\n'Unrated' 같은 글자는 실수로 바꿀 수 없어 오류가 난다.", '1점')]

# ---------------------------------------------------------------- 15
@q(15)
def _():
    c = '''df['등급'] = df['점수'].apply(lambda x: 'A' if x >= 85 else 'B')
g = df.groupby('분야')['시간'].agg(['mean', 'max'])
print(g)
print(df['등급'].value_counts().to_dict())
print(df.loc[2, '등급'])'''
    S = "df = pd.read_csv('lab.csv')"
    o = R(c, S).split('\n')
    g = R("print(df.groupby('분야')['시간'].agg(['mean', 'max']))", S)
    m = R("print(df.groupby('학년')['점수'].mean().to_dict())", S)
    tbl = TB([['물리', '{가}', '65'], ['생명', '32.5', '{나}'], ['지구', '45.0', '45'], ['화학', '{다}', '55']], ['분야', 'mean', 'max'])
    return [QH(15, 'lab.csv를 읽은 df에 대한 아래 [프로그램]을 보고 물음에 답하시오.', 5), PROG(c),
            TXT('[출력]의 첫 번째 결과 g를 표로 나타내면 다음과 같다.'), tbl, OUT('(표 g)\n{라}\n{마}'),
            SUB(1, '표의 (가)~(다)와 [출력]의 (라), (마)를 작성하시오.', 3),
            AT([('(가)~(다)', '55.0 / 35 / 52.5'), ('(라)', K(o[-2])), ('(마)', K(o[-1]))],
               crit='(가)~(다) 1.5점(각 0.5), (라)(마) 각 0.75점. 분야 이름은 가나다 순으로 정렬된다. 물리 (40+60+65)/3 = 55.0.\n실제 g 출력:\n' + K(g)),
            SUB(2, '(마)를 보면 다솜의 등급이 B이다. 이것이 잘못된 결과인 이유와, 결측이면 \'미응시\'가 되도록 lambda를 고친 코드를 쓰시오.', 1.5),
            A(1, "다솜의 점수는 NaN인데 NaN >= 85는 False이므로 else로 빠져 B가 된다(점수를 모르는데 B로 분류). lambda x: '미응시' if pd.isna(x) else ('A' if x >= 85 else 'B')",
              '이유 0.75점 + 고친 코드 0.75점'),
            SUB(3, "<code>df.groupby('학년')['점수'].mean()</code>의 결과를 쓰시오.", 0.5),
            A(1, '1학년 85.0, 2학년 81.5  (실행 결과 ' + K(m) + ')', '0.5점. 1학년 (85+95+75)/3 = 85.0 (다솜의 NaN 제외), 2학년 (90+70+80+86)/4 = 81.5')]

# ---------------------------------------------------------------- 16
@q(16)
def _():
    c = '''tp = pd.read_csv('temp.csv')
tp['날짜'] = tp['날짜'].str.strip()
tp = tp[tp['날짜'] != ''].copy()
tp[['년', '월', '일']] = tp['날짜'].str.split('-', expand=True)
tp['날짜'] = pd.to_datetime(tp['날짜'])
print(tp.shape)
print(tp['월'].tolist())
print(tp['날짜'].dt.year.unique())
print((tp['년'] > '2015').sum(), tp.groupby('년')['기온'].mean().to_dict())'''
    o = L(c)
    shown = FILES['temp.csv'].replace('\t', '⇥').rstrip('\n')
    return [QH(16, '기상청에서 받은 기온 파일 temp.csv를 정리하는 [프로그램]을 보고 물음에 답하시오. ([파일]의 ⇥는 눈에 보이지 않는 탭 문자이다.)', 5),
            FILE('temp.csv', shown), PROG(c), OUT('{가}\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3]))],
               crit="각 0.75점. 탭만 있던 마지막 행이 빠져 4행, 열은 날짜·기온·년·월·일 5개. split 결과는 글자라 '07'처럼 0이 남는다. (라) 글자 비교 '2016' > '2015' → 2개, 2015년 (27.5−1.5)/2 = 13.0, 2016년은 NaN 빼고 30.0."),
            SUB(2, '2~3번째 줄(탭 제거와 빈 행 제거)을 하지 않고 바로 <code>pd.to_datetime(tp[\'날짜\'])</code>를 실행하면 어떻게 되는지 이유와 함께 쓰시오.', 1),
            A(1, "ValueError가 난다. 모든 날짜 앞에 탭이 붙어 있고, 마지막 행은 탭만 있어서 날짜 형식으로 바꿀 수 없기 때문이다.", '1점'),
            SUB(3, "<code>tp['년'] > '2015'</code>처럼 글자로 된 연도를 비교하는 것이 위험한 이유를 예를 들어 쓰시오.", 1),
            A(1, "글자는 첫 글자부터 사전 순서로 비교한다. 네 자리끼리는 우연히 맞지만 '999' > '2015'는 True가 된다. astype(int)로 바꾼 뒤 비교해야 한다.", '1점')]

# ---------------------------------------------------------------- 17
@q(17)
def _():
    c = '''wide = pd.DataFrame({'반': ['1반', '2반'],
                     '수학': [80, 70], '과학': [90, 85]})
long = wide.melt(id_vars='반', var_name='과목', value_name='점수')
print(long.shape, long['점수'].tolist())
back = long.pivot_table(index='반', columns='과목', values='점수')
print(back.loc['2반', '과학'])
t = pd.DataFrame({'반': ['1반', '2반'], '담임': ['김', '이']})
m = pd.merge(long, t, on='반')
print(m.shape, m.loc[3, '담임'])
cat = pd.concat([wide, wide])
print(cat.shape, cat.index.tolist())'''
    o = L(c)
    return [QH(17, '표의 모양을 바꾸고 합치는 아래 [프로그램]을 보고 물음에 답하시오.', 4), PROG(c), OUT('{가}\n{나}\n{다}\n{라}'),
            SUB(1, '(가)~(라)를 작성하시오.', 3),
            AT([('(가)', K(o[0])), ('(나)', K(o[1])), ('(다)', K(o[2])), ('(라)', K(o[3]))],
               crit="각 0.75점. melt: 과목 열 2개 × 반 2개 → 4행 3열, 수학 먼저(80, 70) 다음 과학(90, 85). pivot_table은 평균을 내므로 실수 85.0. merge 결과 3번 행은 2반 과학 → 이. concat은 인덱스를 그대로 이어 붙여 [0, 1, 0, 1]."),
            SUB(2, 'wide 표와 long 표 중 seaborn으로 <code>hue=\'과목\'</code>을 써서 그래프를 그리기 알맞은 것은 무엇인지 이유와 함께 쓰시오.', 1),
            A(1, "long 표. seaborn은 한 열이 한 변수인 긴 표를 받아 '과목' 같은 열 이름으로 색(hue)을 나눌 수 있기 때문이다.", '1점')]

# ---------------------------------------------------------------- 18
@q(18)
def _():
    c = '''x = [1, 2, 3, 4, 5]
y = [3, 5, 2, 6, 4]
plt.figure(figsize=(8, 5))
plt.subplot(2, 3, 1)
plt.plot(x, y, marker='o', linestyle='--', label='A')
plt.legend()
plt.subplot(2, 3, 3); plt.bar(x, y)
plt.subplot(2, 3, 4); plt.barh(x, y)
plt.subplot(2, 3, 5)
plt.pie([40, 30, 30], labels=['가', '나', '다'],
        autopct='%1.1f%%', startangle=90)
plt.subplot(2, 3, 6); plt.scatter(x, y); plt.grid(True)
plt.subplot(2, 3, 2)
plt.hist([1, 2, 2, 3, 3, 3, 4, 8], bins=4)
plt.show()'''
    return [QH(18, '아래 [프로그램]을 실행하면 [출력]과 같은 그림이 나온다. (가)는 가려진 영역이다. 물음에 답하시오.', 7), PROG(c), OUTFIG(figs.q18()),
            SUB(1, '[출력]의 ㄱ~ㅁ을 그린 함수 이름(plt.○○)을 각각 쓰시오.', 2),
            AT([('ㄱ ㄴ ㄷ', 'plot / bar / barh'), ('ㄹ ㅁ', 'scatter / hist')], crit='각 0.4점. subplot(2, 3, k)의 k는 왼쪽 위부터 오른쪽으로 1, 2, 3, 다음 줄 4, 5, 6.'),
            SUB(2, '(가)에 그려지는 그래프의 이름을 쓰고, autopct=\'%1.1f%%\'와 startangle=90의 뜻을 쓰시오.', 1.5),
            A(1, "파이 차트(원그래프). autopct='%1.1f%%': 각 조각에 비율을 소수 첫째 자리까지 %로 표시(40.0%, 30.0%, 30.0%). startangle=90: 첫 조각을 90°(12시 방향)에서 시작.", '이름 0.5 + 각 뜻 0.5'),
            SUB(3, '변화 / 비교 / 관계 / 비율 / 분포를 보여 주기에 가장 알맞은 그래프를 위 함수 중에서 하나씩 쓰시오.', 1.5),
            A(1, '변화: plot(꺾은선) / 비교: bar(또는 barh) / 관계: scatter / 비율: pie / 분포: hist (또는 boxplot)', '5개 모두 1.5점, 4개 1점, 3개 0.5점'),
            SUB(4, '<code>plt.plot([1, 2, 3], [4, 5])</code>를 실행하면 어떻게 되는지 쓰시오. 또 legend()를 썼는데 범례가 비어 있다면 무엇을 빠뜨린 것인지 쓰시오.', 1),
            A(1, 'x와 y의 개수가 달라서(3개, 2개) ValueError가 난다. 범례가 비면 plot에 label=\'…\'을 주지 않은 것이다.', '각 0.5점'),
            SUB(5, '한글 제목이 □□□처럼 깨질 때 Colab에서 하는 일과, <code>plt.figure()</code>를 연달아 두 번 부르면 어떻게 되는지 쓰시오.', 1),
            A(1, 'koreanize-matplotlib을 설치(pip install koreanize-matplotlib)하고 import koreanize_matplotlib으로 한글 글꼴을 쓴다. plt.figure()를 두 번 부르면 그림(Figure)이 두 장 만들어진다(앞의 빈 그림이 하나 더 생김).', '각 0.5점')]

# ---------------------------------------------------------------- 19
@q(19)
def _():
    box_vals = ', '.join(map(str, figs.BOX))
    return [QH(19, '어느 학교 1~3반 학생 60명의 키·몸무게·점수 자료 d로 seaborn 그래프를 그렸다. 물음에 답하시오.', 8), OUTFIG(figs.q19(), '[그래프 A~F]'),
            SUB(1, '[그래프 A~F]를 그린 함수를 &lt;보기&gt;에서 골라 쓰시오.<br>&lt;보기&gt; barplot, countplot, boxplot, violinplot, stripplot, swarmplot, pointplot, lineplot, histplot, kdeplot, scatterplot, regplot', 3),
            AT([('A B C', 'violinplot / pointplot / histplot(kde=True)'), ('D E F', 'regplot / stripplot / countplot')], crit='각 0.5점. C는 막대+곡선(kde=True). D는 산점도+회귀선+신뢰구간 띠. F는 y 없이 개수만 셈(hue로 성별).'),
            SUB(2, f'점수 10개 [{box_vals}]로 그린 상자수염 그림이다. 중앙값, 이상치의 값, 상자 안에 들어가는 자료의 비율(약 몇 %)을 쓰시오.', 2),
            OUTFIG(figs.q19box(), '[상자수염 그림]'),
            AT([('중앙값', '71 ((70+72)/2)'), ('이상치', '38'), ('상자 비율', '약 50% (Q1~Q3 사이)')], crit='각 0.6~0.7점. Q1 = 65, Q3 = 79, IQR = 14, 아래 경계 65 − 1.5×14 = 44보다 작은 38이 이상치. 상자 가운데 선은 평균이 아니라 중앙값.'),
            SUB(3, '다음 빈칸에 알맞은 것을 쓰시오.<br>(가) <code>sns.lmplot(data=d, x=\'키\', y=\'몸무게\', col=\'반\', col_wrap=2)</code>는 반마다 그래프를 나눠 그리고 한 줄에 ____개씩 놓는다.<br>'
                   '(나) 옛 코드 <code>sns.distplot(d[\'키\'])</code> 대신 <code>sns.____(d[\'키\'], kde=True)</code>를 쓴다.<br>'
                   '(다) 키와 몸무게의 산점도와 각각의 분포를 한 번에 보려면 <code>sns.____(data=d, x=\'키\', y=\'몸무게\', kind=\'hex\')</code><br>'
                   '(라) 숫자 열들의 모든 쌍을 산점도로 한 번에 훑어보려면 <code>sns.____(d)</code><br>'
                   '(마) barplot의 막대 위 검은 선(오차 막대)은 옛 버전에서 ci, 지금은 ____ 옵션으로 정한다.', 2.5),
            AT([('(가) (나) (다)', '2 / histplot / jointplot'), ('(라) (마)', 'pairplot / errorbar')], crit='각 0.5점.'),
            SUB(4, 'barplot의 막대 높이는 무엇을 나타내는지 쓰고, countplot과의 차이를 쓰시오.', 0.5),
            A(1, 'barplot 막대 = 그 범주의 y값 평균(검은 선은 신뢰구간). countplot은 y 없이 범주별 행의 개수를 센다.', '0.5점')]

# ---------------------------------------------------------------- 20
@q(20)
def _():
    hs, c = figs.q20heat()
    code = '''t = pd.DataFrame({'공부시간': [1, 2, 3, 4, 5],
                  '점수': [52, 60, 71, 78, 89],
                  '게임': [9, 7, 6, 3, 1],
                  '수면': [7, 6, 8, 7, 6],
                  '이름': ['가', '나', '다', '라', '마']})
corr = t.corr(numeric_only=True).round(2)
sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1)'''
    e = R("t = pd.DataFrame({'공부시간': [1, 2, 3, 4, 5], '점수': [52, 60, 71, 78, 89], '게임': [9, 7, 6, 3, 1], '수면': [7, 6, 8, 7, 6], '이름': ['가', '나', '다', '라', '마']}); t.corr()").split('\n')[-1]
    return [QH(20, '아래 [프로그램]을 실행하여 [출력]의 heatmap을 얻었다. 물음에 답하시오.', 4), PROG(code), OUTFIG(hs),
            SUB(1, '공부시간과 가장 강한 음의 상관관계를 가진 변수와 그 상관계수를 쓰고, 대각선 값이 모두 1인 이유를 쓰시오.', 1.5),
            A(1, '게임, −0.99. 대각선은 자기 자신과의 상관계수라 항상 1이다.', '변수·값 1점 + 대각선 이유 0.5점'),
            SUB(2, 'numeric_only=True를 빼고 <code>t.corr()</code>를 실행하면 어떻게 되는지 이유와 함께 쓰시오.', 1),
            A(1, f"{E_(e)}\n'이름' 같은 글자 열은 숫자로 바꿀 수 없어 오류가 난다(지금 pandas는 글자 열을 자동으로 빼 주지 않는다).", '1점'),
            SUB(3, "점수와 공부시간의 상관계수가 1.00이므로 '공부시간이 늘어난 것이 점수를 올린 원인이다'라고 결론 내릴 수 있는지 쓰시오. 또 annot=True의 역할을 쓰시오.", 1.5),
            A(1, '단정할 수 없다. 상관관계는 함께 움직이는 정도일 뿐 원인과 결과(인과)를 보여 주지는 않는다. annot=True는 칸 안에 상관계수 숫자를 표시한다.', '인과 아님 1점 + annot 0.5점')]

# ---------------------------------------------------------------- 21
@q(21)
def _():
    c = '''rain = pd.Series([10.0, None, 20.0, None, None, 30.0])
print(rain.sum(), rain.mean())
print(rain.fillna(0).sum(), rain.fillna(0).mean())'''
    o = L(c)
    return [QH(21, '정직한 그래프와 탐색적 데이터 분석(EDA)에 대한 물음에 답하시오.', 6), OUTFIG(figs.q21bar(), '[그래프 P, Q] 두 학원의 평균 점수 (72점, 75점)'),
            SUB(1, '[그래프 P]가 보는 사람에게 줄 수 있는 오해를 쓰고, 막대그래프의 축을 어떻게 그려야 하는지 쓰시오.', 1.5),
            A(1, 'y축이 70에서 시작해서 3점 차이가 막대 길이로는 2.5배 차이처럼 보여 B 학원이 훨씬 잘하는 것처럼 오해하게 한다. 막대는 길이로 비교하므로 y축을 0부터 시작해야 한다([그래프 Q]).', '오해 0.75 + 0부터 0.75'),
            SUB(2, '서로 단위가 다른 두 자료를 왼쪽·오른쪽 두 개의 y축(이중 y축)에 겹쳐 그리는 것이 위험한 이유를 쓰시오.', 1),
            A(1, '각 축의 범위를 마음대로 정할 수 있어서, 관계없는 두 자료도 같이 움직이는 것처럼(또는 교차하는 것처럼) 보이게 만들 수 있기 때문이다.', '1점'),
            PROG(c, '[프로그램] 6일간 강수량 (None은 결측)'), OUT('{가}\n{나}'),
            SUB(3, '(가), (나)를 쓰고, 결측을 0으로 채운 평균과 채우지 않은 평균이 다른 이유를 결측의 뜻과 관련지어 쓰시오.', 2),
            AT([('(가)', K(o[0])), ('(나)', K(o[1]))], crit='각 0.5점'),
            A(1, '합계는 같지만 평균은 나누는 개수가 다르다(3개 vs 6개). 결측이 "비가 안 와서 비워 둔 날"이면 0으로 채운 값이 하루 평균이고, 관측을 못 한 "모르는 값"이라면 0으로 채우면 평균이 실제보다 작아진다. 그래서 결측의 뜻을 먼저 판단해야 한다.', '1점'),
            SUB(4, 'EDA 7단계를 순서대로 쓰시오.', 1.5),
            A(1, '불러오기 → 정제 → 단일 변수 살펴보기 → 관계 살펴보기 → 시계열·그룹 요약 → 시각화 → 통찰 정리', '순서 모두 맞으면 1.5점, 하나 틀리면 0.5점')]

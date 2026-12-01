from pr import *
from p_pd import csvbox, rawbox

def heat(plt, light):
    import seaborn as sns
    df = pd.read_csv('titanic.csv')
    corr = df.corr(numeric_only=True).round(2)
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, ax=ax, annot_kws={'size': 9})
    ax.set_title('타이타닉 8명 — 숫자 열의 상관계수')
    return fig

def corrscatter(plt, light):
    import numpy as np
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 2.6))
    rng = np.random.default_rng(1); x = rng.normal(0, 1, 60)
    for ax, (y, t) in zip(axs, [(x * 0.9 + rng.normal(0, .35, 60), 'r ≈ +0.9 (함께 커짐)'), (rng.normal(0, 1, 60), 'r ≈ 0 (관계 없음)'), (-x * 0.9 + rng.normal(0, .35, 60), 'r ≈ −0.9 (반대로)')]):
        ax.scatter(x, y, s=12, color='#2f6fdb' if light else '#5ab0ff')
        ax.set_title(t, fontsize=10); ax.set_xticks([-2, 0, 2]); ax.set_yticks([-2, 0, 2]); ax.set_xlabel('x'); ax.set_ylabel('y')
    fig.tight_layout(); return fig

def rainfig(plt, light):
    r = pd.read_csv('rain.csv')
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    days = r['날짜'].str[-2:] + '일'
    vals = r['강수량'].fillna(0)
    cols = ['#9aa3b5' if pd.isna(v) else ('#2f6fdb' if light else '#5ab0ff') for v in r['강수량']]
    ax.bar(days, vals, color=cols)
    for i, v in enumerate(r['강수량']):
        ax.text(i, (0 if pd.isna(v) else v) + 0.8, '결측' if pd.isna(v) else f'{v:g}', ha='center', fontsize=9)
    ax.set_ylim(0, 35); ax.set_yticks([0, 10, 20, 30]); ax.set_ylabel('강수량 (mm)'); ax.set_title('7월 1~6일 강수량 (회색 = 결측)')
    return fig

def build():
    X = []; a = X.append
    a(h1('3부', '시각화 앞뒤 — 상관계수, 전처리, EDA'))
    a(lead('그래프를 그리기 **전**에 하는 일(문자열·날짜 정리, 결측 판단)과, 표를 **색으로** 읽는 heatmap, 그리고 쌤 EDA 노트북의 7단계를 정리한다.'))

    # ---------------- V1 ----------------
    ns = NS()
    a(h2('V1. 상관계수 corr()와 heatmap'))
    a(P('**상관계수**는 두 숫자 열이 "같이 커지는지(+), 반대로 움직이는지(−), 상관없는지(0)"를 −1 ~ +1 사이 숫자로 나타낸 것이다.'))
    a(svgfig(corrscatter, '상관계수의 부호와 크기 — 점들이 직선에 가까울수록 절댓값이 1에 가깝다'))
    a(ex('''df = pd.read_csv('titanic.csv')
df.corr()''', ns))
    a(P('Name, Sex 같은 **글자 열이 섞여 있으면** 상관계수를 계산할 수 없어서 오류가 난다(옛 pandas는 글자 열을 몰래 빼고 계산해 줬지만 지금은 오류). 숫자 열만 쓰라고 알려 주는 옵션이 `numeric_only=True`다.'))
    a(ex('''corr = df.corr(numeric_only=True)
print(corr.round(2))''', ns))
    a(T([['대각선이 전부 1', '자기 자신과의 상관계수는 항상 1'], ['위아래가 대칭', 'A와 B의 상관 = B와 A의 상관'],
         ['Pclass–Fare = −0.97', '등급 숫자가 클수록(3등석) 요금이 싸다 → 매우 강한 음의 상관'], ['NaN이 있는 Age', 'NaN이 있는 행은 짝지어 계산할 때 빼고 계산']], ['읽는 법', '뜻']))
    a(ex('''print(df['Pclass'].corr(df['Fare']).round(2))    # 두 열만''', ns))
    a(h3('heatmap — 상관계수 표를 색으로'))
    a(code('''import seaborn as sns
import matplotlib.pyplot as plt

corr = df.corr(numeric_only=True).round(2)
sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('타이타닉 8명 — 숫자 열의 상관계수')
plt.show()'''))
    a(svgfig(heat, '`annot=True`: 칸 안에 숫자 표시 / `cmap`: 색 지도 / `vmin, vmax`: 색의 범위를 −1~1로 고정'))
    a(box('warn', '오해 주의', '<ul><li>상관계수가 크다고 **원인과 결과**는 아니다(상관 ≠ 인과).</li>'
          '<li>상관계수는 **직선 관계**만 잰다. 곡선 관계는 0에 가깝게 나올 수 있다.</li>'
          '<li>`sns.heatmap(df)`에 원본 표를 그대로 넣는 게 아니라, 보통 `df.corr(numeric_only=True)`의 결과(정사각형 표)를 넣는다.</li>'
          '<li>−0.8은 0.5보다 **더 강한** 관계다. 강도는 부호가 아니라 절댓값으로 본다.</li></ul>'))
    a(h3('V1 확인 문제'))
    a(prob('V1-1', '다음 중 옳은 것을 모두 고르시오.<br>① 상관계수는 −1 이상 1 이하이다.<br>② `df.corr()`의 대각선 값은 항상 0이다.<br>③ 상관계수 −0.8은 0.3보다 관계가 약하다.<br>④ 글자 열이 섞인 df에서 `df.corr(numeric_only=True)`는 숫자 열끼리만 계산한다.<br>⑤ heatmap에서 `annot=True`를 주면 칸 안에 숫자가 표시된다.', '', 2, '기본',
           '①, ④, ⑤', ['② 자기 자신과의 상관은 1.', '③ 강도는 절댓값: 0.8 > 0.3 이므로 더 강하다.'], run=''))
    a(prob('V1-2', '출력 결과를 쓰시오.', '''t = pd.DataFrame({'공부시간': [1, 2, 3, 4],
                  '점수':   [50, 60, 70, 80],
                  '게임':   [8, 6, 4, 2],
                  '이름':   ['가', '나', '다', '라']})
c = t.corr(numeric_only=True)
print(c.shape)
print(c.loc['공부시간', '점수'], c.loc['공부시간', '게임'])''', 2, '응용', '(3, 3) / 1.0 -1.0',
           ['숫자 열 3개(이름 제외) → 3×3 표.', '점수는 공부시간에 정확히 비례(직선, 같은 방향) → 1.0.', '게임은 정확히 반대로 줄어듦 → −1.0.']))
    a(prob('V1-3', '`t.corr()`(옵션 없이)를 실행하면 어떻게 되는지, 그 이유와 함께 쓰시오. (t는 V1-2의 표)', '', 2, '응용',
           "ValueError — '이름' 글자 열은 숫자로 바꿀 수 없어서", ['지금 pandas는 글자 열을 자동으로 빼 주지 않는다 → numeric_only=True 필요.'],
           run="t.corr()", ns_setup="t = pd.DataFrame({'공부시간': [1, 2, 3, 4], '점수': [50, 60, 70, 80], '게임': [8, 6, 4, 2], '이름': ['가', '나', '다', '라']})"))

    # ---------------- V2 ----------------
    ns = NS()
    a(h2('V2. 문자열과 날짜 정리 — 기상청 기온 파일'))
    a(P('쌤 시각화 노트북(서울 일별 기온)은 그래프 전에 **탭 제거 → 빈 행 제거 → 날짜 쪼개기**를 했다. 똑같은 문제를 가진 작은 파일로 따라 해 본다.'))
    a(h3('이 절에서 쓰는 파일 ④ seoul_temp.csv (서울 기온 6일 + 빈 행 — 연습용)'))
    a(rawbox('날짜,지점,평균기온,최저기온,최고기온\n⇥2010-01-01,108,-3.2,-7.1,1.0\n⇥2010-01-02,108,-1.5,-4.8,2.9\n⇥2010-07-31,108,28.4,24.9,33.1\n⇥2011-01-01,108,-6.4,-10.2,-1.7\n⇥2011-08-01,108,26.9,23.5,31.2\n⇥2011-08-02,108,,24.0,30.8\n⇥,,,,', 'seoul_temp.csv'))
    a(P('`⇥`는 눈에 안 보이는 **탭 문자**(`\\t`)를 표시한 것이다. 기상청 원본 파일도 날짜마다 앞에 탭이 붙어 있고, **마지막 줄은 탭만 있는 빈 행**이다.'))
    a(ex('''tp = pd.read_csv('seoul_temp.csv')
print(tp.shape)
print(repr(tp['날짜'][0]))       # repr: 숨은 글자까지 보여 줌
print(tp.dtypes)''', ns))
    a(P('`지점`은 정수(108)인데 `float64`다. 마지막 빈 행의 NaN 때문이다 — NaN이 하나라도 있으면 실수 열이 된다.'))
    a(ex('''pd.to_datetime(tp['날짜'])        # 바로 날짜로 바꾸면?''', ns))
    a(h3('① 탭 제거 + 빈 행 걸러내기'))
    a(ex('''tp['날짜'] = tp['날짜'].str.strip()        # 앞뒤 공백·탭 제거
tp = tp[tp['날짜'] != ''].copy()            # 빈 문자열인 행 버리기 (+copy)
print(tp.shape, repr(tp['날짜'].iloc[0]))
print(tp['지점'].astype(int).unique())''', ns))
    a(h3('② 방법 A — split으로 년·월·일 쪼개기'))
    a(ex('''tp[['년', '월', '일']] = tp['날짜'].str.split('-', expand=True)
print(tp[['날짜', '년', '월', '일']].head(3))
print(tp['년'].dtype)''', ns))
    a(P('`.copy()`를 붙인 이유: 걸러낸 표에 새 열을 만들 때 옛 pandas가 내는 경고(SettingWithCopyWarning)를 피하고 "이제부터 이 표가 내 표"임을 분명히 하려고. 쪼갠 결과는 아직 **글자**(object)다. 숫자로 계산하려면 `astype(int)`.'))
    a(ex('''tp['년'] = tp['년'].astype(int)
tp['월'] = tp['월'].astype(int)
print(tp.groupby('년')['평균기온'].mean().round(2))''', ns))
    a(h3('③ 방법 B — to_datetime과 .dt'))
    a(ex('''tp['날짜'] = pd.to_datetime(tp['날짜'])
print(tp['날짜'].dtype)          # 옛 pandas는 datetime64[ns]
print(tp['날짜'].dt.year.tolist())
print(tp['날짜'].dt.month.tolist())
print(tp[tp['날짜'].dt.month == 8]['최고기온'].max())''', ns))
    a(h3('★ 함정 — 글자로 된 연도 비교'))
    a(ex('''y = pd.Series(['2009', '2010', '2011', '999'])
print((y > '2010').tolist())     # 글자 비교 (사전 순서)
print((y.astype(int) > 2010).tolist())''', ns))
    a(P('글자는 **첫 글자부터 사전 순서**로 비교한다. 네 자리 연도끼리는 우연히 숫자 비교와 결과가 같지만, `\'999\' > \'2010\'`은 첫 글자 9 > 2라서 True가 된다. 연도는 숫자로 바꾼 뒤 비교하자.'))
    a(box('warn', '오해 주의', '<ul><li>`str.strip()`은 **앞뒤** 공백과 탭만 지운다. 가운데 공백은 그대로.</li>'
          '<li>`split(\'-\', expand=True)`의 결과는 글자다. 숫자 계산 전에 `astype(int)`.</li>'
          '<li>`.dt.year`는 **datetime으로 바꾼 열**에서만 쓸 수 있다. 글자 열에 쓰면 AttributeError.</li>'
          '<li>결측 채우기도 같은 원리: `tp[\'평균기온\'].fillna(0, inplace=True)`는 원본을 못 바꾼다(P4). `tp[\'평균기온\'] = tp[\'평균기온\'].fillna(...)`.</li></ul>'))
    a(h3('V2 확인 문제'))
    a(prob('V2-1', '출력 결과를 쓰시오.', '''d = pd.Series(['\\t2024-03-05', '\\t2023-12-25', '\\t'])
d = d.str.strip()
print(d.tolist())
d = d[d != '']
p = d.str.split('-', expand=True)
print(p.shape, p[1].tolist())''', 3, '기본', "['2024-03-05', '2023-12-25', ''] / (2, 3) ['03', '12']",
           ['strip으로 탭 제거 → 마지막은 빈 문자열.', '빈 문자열 행 제거 → 2개.', "split → 2행 3열, 1번 열(월)은 글자 '03', '12' (앞의 0도 남는다)."]))
    a(prob('V2-2', '출력 결과를 쓰시오.', '''t = pd.DataFrame({'날짜': ['2011-08-01', '2012-01-15', '2012-08-20']})
t['날짜'] = pd.to_datetime(t['날짜'])
print(t['날짜'].dt.year.tolist())
print((t['날짜'].dt.month == 8).sum())''', 2, '기본', '[2011, 2012, 2012] / 2', ['dt.year로 연도, dt.month로 월.', '8월은 2개.']))
    a(prob('V2-3', '`tp[\'년\'] > \'2010\'`처럼 글자 연도를 비교하는 것이 위험한 이유를 예를 들어 쓰시오.', '', 2, '응용',
           "글자는 사전 순서로 비교 → 예: '999' > '2010'이 True", ['네 자리끼리는 우연히 맞지만 자릿수가 다르면 틀린다. astype(int) 후 비교.'], run=''))

    # ---------------- V3 ----------------
    ns = NS()
    a(h2('V3. EDA 7단계와 결측의 의미 — 부산 강수량'))
    a(P('**EDA(탐색적 데이터 분석)**는 처음 보는 데이터를 이리저리 살펴서 특징을 찾는 과정이다. 쌤 EDA 노트북의 7단계:'))
    a(T([['1', '불러오기', '`read_csv`, `head`, `tail`, `shape`, `info`'], ['2', '정제', '결측·이상한 값·자료형 정리 (`isna`, `fillna`, `strip`, `to_datetime`)'],
         ['3', '단일 변수 살펴보기', '한 열의 분포: `describe`, `value_counts`, 히스토그램·상자그림'], ['4', '관계 살펴보기', '두 열의 관계: `corr`, 산점도, heatmap'],
         ['5', '시계열·그룹 요약', '`groupby`로 연도·월·범주별 평균/합계'], ['6', '시각화', 'seaborn으로 정리된 그림'], ['7', '통찰 정리', '본 것을 문장 몇 줄로']],
        ['단계', '이름', '주로 쓰는 것'], 'c'))
    a(h3('이 절에서 쓰는 파일 ⑤ rain.csv (6일 강수량 — 연습용)'))
    a(csvbox('rain.csv'))
    a(svgfig(rainfig))
    a(ex('''rain = pd.read_csv('rain.csv')
print(rain['강수량'].isna().sum(), rain['강수량'].isna().mean())''', ns))
    a(P('실제 부산 자료(1907~2024)는 **63.8%가 결측**이다. 그 많은 결측의 뜻이 뭘까? 사이트 V6.3에서 증거를 모아 보면(결측 비율이 해마다 고르고, 비가 적은 겨울에 결측이 더 많다) 대부분 **비가 안 와서 비워 둔 날**로 판단된다. 그렇다면 결측을 어떻게 처리하느냐에 따라 결과가 크게 달라진다.'))
    a(ex('''print(rain['강수량'].sum(), rain['강수량'].mean())                       # 결측 그대로
print(rain['강수량'].fillna(0).sum(), rain['강수량'].fillna(0).mean())   # 결측 = 비 안 옴(0)
print(len(rain.dropna()))''', ns))
    a(T([['그대로 두기 / dropna', '50.0', '16.67', '"**비 온 날**의 평균 강수량"'], ['`fillna(0)`', '50.0', '8.33', '"**하루** 평균 강수량"']],
        ['처리', '합계', '평균', '평균의 뜻'], 'c'))
    a(P('**합계는 그대로인데 평균은 2배 차이**가 난다. 어느 쪽이 틀린 게 아니라 **묻는 질문이 다르다.** 결측이 "관측 장비 고장"이라면 0으로 채우면 안 되고, "비가 안 와서 비워 둔 것"이라면 하루 평균을 구할 때 0이 맞다. 그래서 EDA 2단계(정제)에서 **결측이 무엇을 뜻하는지 먼저 판단**해야 한다.'))
    a(ex('''rain['비'] = rain['강수량'].notna()          # 비 온 날 표시
print(f"{len(rain)}일 중 {rain['비'].sum()}일 비")
print(rain.loc[rain['비'], '강수량'].describe()[['count', 'mean', 'max']])''', ns))
    a(box('key', '정직한 그래프와 이어지는 점', '결측을 0으로 그려 버리면 그래프에 **가짜 계곡**(갑자기 뚝 떨어지는 구간)이 생긴다. 사이트 V5.5의 "서울에서 가장 추운 해는 1953년?"도 그해 자료가 비어서 생긴 착시였다. 그래프가 이상하면 **데이터부터 의심**한다.'))
    a(h3('V3 확인 문제'))
    a(prob('V3-1', 'EDA 7단계를 순서대로 쓰시오.', '', 2, '기본', '불러오기 → 정제 → 단일 변수 → 관계 → 시계열/그룹 요약 → 시각화 → 통찰 정리', ['쌤 EDA 노트북 셀 1의 표.'], run=''))
    a(prob('V3-2', '출력 결과를 쓰시오.', '''w = pd.Series([4.0, np.nan, 6.0, np.nan, np.nan, 10.0, np.nan, np.nan])
print(w.isna().mean())
print(w.mean(), w.fillna(0).mean())
print(w.sum() == w.fillna(0).sum())''', 3, '응용', '0.625 / 6.666666666666667 2.5 / True',
           ['결측 5개 / 8개 = 0.625.', '그대로: (4+6+10)/3 = 6.666…, fillna(0): 20/8 = 2.5.', '합계는 둘 다 20 → True.']))
    a(prob('V3-3', '강수량 자료에서 결측을 0으로 채우는 것이 **맞는 경우**와 **틀린 경우**를 각각 한 가지씩 쓰시오.', '', 3, '심화',
           '맞는 경우: 결측이 "비가 안 와서 비워 둔 날"이고 하루 평균을 구할 때 / 틀린 경우: 결측이 관측 장비 고장 등 "모르는 값"일 때',
           ['결측의 뜻에 따라 처리가 달라진다는 것이 핵심.', '모르는 값을 0으로 채우면 평균이 실제보다 작아진다.'], run=''))
    return X

from pr import *
from data import FILES

def rawbox(text, tag):
    return f'<div class="code"><span class="tag">{tag}</span><pre>{H.escape(text)}</pre></div>'
def csvbox(name):
    return rawbox(FILES[name].rstrip('\n'), name)

def build():
    X = []; a = X.append
    a(h1('2부', 'pandas 보충'))
    a(lead('기존 학습지 3부(Series·DataFrame 만들기, 인덱스 정렬, split, drop, groupby, 결측치 기초)에 이어, 쌤 수업 노트북(타이타닉·라면)과 지진 과제에서 실제로 썼던 것들을 채운다. 예제는 아래의 **작은 연습용 파일**을 실제로 읽어서 실행한 결과다.'))
    a(h3('이 장에서 쓰는 파일 ① titanic.csv (타이타닉 8명 — 연습용)'))
    a(csvbox('titanic.csv'))
    a(P('`Age`가 비어 있는 사람이 2명(6번 Moran, 8번 Nasser) 있다. 빈칸은 읽으면 `NaN`이 된다.'))

    # ---------------- P1 ----------------
    ns = NS()
    a(h2('P1. read_csv로 읽고 첫눈에 파악하기 — head, info, describe'))
    a(P('지진 과제 1~3단계가 정확히 이 순서였다: **읽기 → 생김새 보기 → 결측·자료형 확인 → 요약 통계.**'))
    a(ex('''df = pd.read_csv('titanic.csv')
print(df.head(3))      # 앞 3줄 (안 쓰면 5줄)''', ns))
    a(ex('''print(df.tail(2))      # 뒤 2줄
print(df.shape)        # (행, 열)  - 괄호 없음! 속성이다
print(df.columns)''', ns))
    a(ex('''print(df.dtypes)''', ns))
    a(P('숫자만 있는 열은 `int64`, 소수나 **NaN이 섞인 열은 `float64`**(Age는 정수처럼 보여도 NaN 때문에 실수), 글자 열은 `object`다.'))
    a(box('tip', '버전 차이', 'pandas 3(사이트 기준)에서는 글자 열이 `object` 대신 `str`로 표시된다. 뜻은 같다. 이 학습지는 학교 Colab처럼 `object`로 표시했다.'))
    a(h3('info() — 데이터 건강검진표'))
    a(ex('''df.info()''', ns))
    a(T([['`RangeIndex: 8 entries, 0 to 7`', '행 8개, 인덱스 0~7'], ['`Non-Null Count`', '비어 있지 **않은** 값의 개수 → Age만 6이므로 **결측 2개**'],
         ['`Dtype`', '열마다 자료형'], ['첫 줄(class 이름)·memory usage 줄', '버전마다 조금 다르다 — 신경 안 써도 됨']], ['읽는 곳', '뜻']))
    a(h3('describe() — 숫자 열의 요약 통계'))
    a(ex('''print(df.describe())''', ns))
    a(T([['count', 'NaN이 **아닌** 값의 개수 (Age는 6)'], ['mean / std', '평균 / 표준편차 (pandas는 **n−1**로 나눔)'], ['min / max', '최솟값 / 최댓값'],
         ['25% / 50% / 75%', '사분위수. **50%가 중앙값**'], ['포함되는 열', '숫자 열만 (Name, Sex는 빠짐)']], ['줄', '뜻']))
    a(ex('''print(df['Age'].mean(), df['Age'].count(), len(df))
print(df['Sex'].value_counts())
print(df['Pclass'].value_counts())''', ns))
    a(ex('''print(df.describe)     # 괄호를 빼먹으면?''', ns))
    a(box('warn', '오해 주의', '<ul><li>`df.shape`, `df.columns`, `df.dtypes`는 **괄호 없음**(속성). `df.head()`, `df.info()`, `df.describe()`는 **괄호 있음**(메서드).</li>'
          '<li>괄호를 빼면 오류가 아니라 `<bound method ...>`라는 이상한 글자가 출력된다(위). 함수 자체를 출력한 것이다.</li>'
          '<li>pandas의 `mean()`은 NaN을 **빼고** 계산한다(NumPy의 `mean`은 NaN이 있으면 nan). 그래서 Age 평균은 6명의 평균 35.0이다.</li>'
          '<li>`value_counts()`는 **많은 순**으로 정렬된다. 개수가 같으면 순서가 바뀔 수 있다.</li></ul>'))
    a(h3('P1 확인 문제'))
    a(prob('P1-1', '`df = pd.read_csv(\'titanic.csv\')`일 때 출력 결과를 쓰시오.', '''print(df.shape)
print(df['Age'].count(), df['Age'].isna().sum())
print(df['Fare'].max(), df['Survived'].sum())''', 3, '기본', '(8, 7) / 6 2 / 71.28 4',
           ['8행 7열.', 'count는 NaN이 아닌 개수 6, isna().sum()은 결측 2.', 'Fare 최댓값 71.28, Survived(0/1)의 합 = 생존자 수 4.'], ns_setup="df = pd.read_csv('titanic.csv')"))
    a(prob('P1-2', '빈칸에 알맞은 것을 쓰시오.<br>(1) 앞의 10줄을 보려면 `df.____(가)____(10)`<br>(2) 열별 결측 개수와 자료형을 한 번에 보려면 `df.____(나)____()`<br>(3) 숫자 열의 평균·표준편차·사분위수를 보려면 `df.____(다)____()`<br>(4) 범주형 열 `Sex`의 값별 개수는 `df[\'Sex\'].____(라)____()`', '', 2, '기본',
           '(가) head (나) info (다) describe (라) value_counts', ['지진 과제 순서 그대로: head → info → describe → value_counts.'], run=''))
    a(prob('P1-3', '`df.describe()` 결과에서 Age 열의 **count가 6**인 이유와, **50%** 줄이 뜻하는 것을 쓰시오.', '', 3, '응용',
           'NaN(결측) 2개는 세지 않아서 / 중앙값', ['count는 비어 있지 않은 값의 개수.', '25%·50%·75%는 사분위수이고 50%가 중앙값.'], run=''))

    # ---------------- P2 ----------------
    ns = NS(); run("df = pd.read_csv('titanic.csv')", ns)
    a(h2('P2. [], iloc, loc — 행과 열을 꺼내는 세 가지 방법'))
    a(P('같은 "2"가 어떤 때는 **2번째 위치**, 어떤 때는 **이름(라벨)이 2인 행**을 뜻한다. 이 차이가 pandas 시험의 단골이다.'))
    a(T([['`df[\'열\']` / `df[[\'열1\', \'열2\']]`', '**열** 고르기 (하나면 Series, 리스트면 DataFrame)'],
         ['`df[1:3]`', '**행** 슬라이싱 (위치 기준)'], ['`df[조건]`', '조건이 True인 **행**'],
         ['`df.iloc[행 위치, 열 위치]`', '**위치(정수 번호)**로. 슬라이스 끝은 **포함 안 함**'],
         ['`df.loc[행 이름, 열 이름]`', '**라벨(이름)**로. 슬라이스 끝도 **포함**. 조건도 가능']], ['쓰는 법', '뜻']))
    a(ex('''df = pd.read_csv('titanic.csv')
print(df['Name'].head(2))          # 열 하나 -> Series
print(df[['Name', 'Age']][:2])     # 열 여러 개 -> DataFrame, 그 다음 [:2]는 행''', ns))
    a(h3('iloc — 몇 번째인가 (위치)'))
    a(ex('''print(df.iloc[0])            # 0번째 행 전체 (Series로)''', ns))
    a(ex('''print(df.iloc[1:3, 3:5])     # 1~2행, 3~4열  (끝 미포함)
print(df.iloc[-1, 3])        # 마지막 행, 3번째 열
print(df.iloc[[0, 2], [3, 5]])''', ns))
    a(vis([('`df.iloc[1:3, 3:5]`', grid([[1, 2, 'Braund', 'male', 22], [2, 1, 'Cumings', 'female', 38], [3, 1, 'Heikkinen', 'female', 26], [4, 1, 'Futrelle', 'female', 35]],
                                        {(1, 3): 'h1', (1, 4): 'h1', (2, 3): 'h1', (2, 4): 'h1'}, ix=[0, 1, 2, 3], cols=['0:Id', '1:Surv', '2:Pcl', '3:Name', '4:Sex']))],
          '행 1, 2 / 열 3, 4 — 끝 번호(3행, 5열)는 빠진다 (표는 앞 4행 5열만 그림)'))
    a(h3('loc — 이름이 무엇인가 (라벨)'))
    a(ex('''print(df.loc[2, 'Name'])
print(df.loc[1:3, 'Name':'Age'])   # 끝(3행, Age열)도 포함!''', ns))
    a(ex('''print(df.loc[df['Sex'] == 'female', ['Name', 'Age']])   # 조건 + 열''', ns))
    a(ex('''print(df.loc[(df['Pclass'] == 3) & (df['Survived'] == 0), 'Name'])''', ns))
    a(h3('★ 정렬하면 위치와 라벨이 달라진다'))
    a(ex('''s = df.sort_values('Fare', ascending=False)   # 요금 비싼 순
print(s[['Name', 'Fare']].head(3))
print(s.iloc[0]['Name'])     # 지금 맨 위(위치 0)
print(s.loc[0]['Name'])      # 라벨이 0인 사람 (원래 0번)''', ns))
    a(vis([('정렬 후 s', grid([[1, 'Cumings', 71.28], [3, 'Futrelle', 53.1], [6, 'McCarthy', 51.86], ['…', '…', '…'], [0, 'Braund', 7.25]],
                            {(0, None): 'h1', (4, None): 'h2'}, cols=['라벨', 'Name', 'Fare'])),
           ('', '<div><span class="chip v">s.iloc[0]</span> 맨 위 → Cumings<br><br><span class="chip x">s.loc[0]</span> 라벨 0 → Braund</div>')],
          '정렬해도 라벨(인덱스)은 행을 따라간다. 위치 0과 라벨 0은 다른 사람이다'))
    a(h3('loc로 값 바꾸기'))
    a(ex('''t = df.copy()
t.loc[t['Age'].isna(), 'Age'] = 30      # 나이 모르는 사람 -> 30
t.loc[0, 'Fare'] = 10.0
print(t[['Name', 'Age', 'Fare']].head(6))''', ns))
    a(ex('''print(df.iloc[0, 'Name'])''', ns))
    a(ex('''print(df.loc[0, 'name'])     # 대소문자 틀림''', ns))
    a(box('warn', '오해 주의', '<ul><li>`iloc`은 **정수 위치만**. 열 이름을 주면 오류(위). `loc`은 **이름만**.</li>'
          '<li>슬라이스 끝: `iloc[1:3]`은 1, 2 / `loc[1:3]`은 1, 2, **3**.</li>'
          '<li>처음 읽은 직후에는 라벨 = 위치(0, 1, 2…)라서 둘의 결과가 같아 보인다. **정렬·필터링 뒤에는 달라진다.**</li>'
          '<li>`df[\'Age\', \'Name\']`처럼 대괄호 하나에 두 열을 쓰면 KeyError. 여러 열은 `df[[\'Age\', \'Name\']]` (대괄호 두 겹).</li>'
          '<li>`df[0]`은 0번째 행이 아니라 이름이 0인 **열**을 찾는다 → KeyError. 행은 `df.iloc[0]`.</li></ul>'))
    a(h3('P2 확인 문제 (titanic.csv)'))
    a(prob('P2-1', '출력 결과를 쓰시오.', '''print(df.iloc[2, 3])
print(df.loc[4, 'Age'])
print(df.iloc[1:3]['Name'].tolist())
print(df.loc[1:3, 'Name'].tolist())''', 4, '기본', "Heikkinen / 35.0 / ['Cumings', 'Heikkinen'] / ['Cumings', 'Heikkinen', 'Futrelle']",
           ['iloc[2, 3]: 위치 2행, 3열(Name) → Heikkinen.', 'loc[4, \'Age\']: 라벨 4(Allen)의 Age → 35.0 (Age는 float64).',
            'iloc[1:3]은 1, 2행만.', 'loc[1:3]은 1, 2, 3행 모두 (끝 포함).'], ns_setup="df = pd.read_csv('titanic.csv')"))
    a(prob('P2-2', '출력 결과를 쓰시오.', '''f = df[df['Fare'] > 30]
print(f.index.tolist())
print(f.iloc[1]['Name'], f.loc[3, 'Name'])''', 2, '응용', '[1, 3, 6, 7] / Futrelle Futrelle',
           ['요금 30 초과: Cumings(1) 71.28, Futrelle(3) 53.1, McCarthy(6) 51.86, Nasser(7) 30.07 → 라벨 [1, 3, 6, 7].',
            'f.iloc[1]은 f의 두 번째 행 = 라벨 3 = Futrelle. f.loc[3]도 라벨 3 → Futrelle. (같은 사람이지만 이유가 다르다: 위치 1 vs 라벨 3)'],
           ns_setup="df = pd.read_csv('titanic.csv')"))
    a(prob('P2-3', '다음 코드 중 **오류가 나는 것**을 모두 고르시오.<br>① `df.iloc[0, 3]` ② `df.iloc[0, \'Name\']` ③ `df.loc[0, \'Name\']` ④ `df[0]` ⑤ `df[[\'Name\', \'Sex\']]` ⑥ `df.loc[df[\'Age\'] > 30, \'Name\']`', '', 2, '응용',
           '②, ④', ['② iloc에 열 이름 → 오류(정수만).', '④ df[0]은 이름이 0인 열을 찾음 → KeyError.', '나머지는 정상.'],
           run='''for c in ["df.iloc[0, 3]", "df.iloc[0, 'Name']", "df.loc[0, 'Name']", "df[0]", "df[['Name', 'Sex']]", "df.loc[df['Age'] > 30, 'Name']"]:
    try: eval(c); print(c, '-> OK')
    except Exception as e: print(c, '->', type(e).__name__)''', ns_setup="df = pd.read_csv('titanic.csv')"))
    a(prob('P2-4', '여성 승객 중 나이가 30 이상인 사람의 이름(Name)만 출력하는 코드를 `loc`를 써서 한 줄로 쓰시오. 출력 결과도 쓰시오.', '', 4, '심화',
           "df.loc[(df['Sex'] == 'female') & (df['Age'] >= 30), 'Name']  →  1 Cumings, 3 Futrelle",
           ['조건 두 개는 `&`, 각각 괄호.', '여성: 1, 2, 3, 7 / 그중 Age ≥ 30: Cumings 38, Futrelle 35 (Nasser는 NaN → 비교 결과 False라 빠짐).'],
           run="print(df.loc[(df['Sex'] == 'female') & (df['Age'] >= 30), 'Name'])", ns_setup="df = pd.read_csv('titanic.csv')"))

    # ---------------- P3 ----------------
    ns = NS()
    a(h2('P3. 정렬과 순위 — sort_values, value_counts, reset_index'))
    a(h3('이 절에서 쓰는 파일 ② quake.csv (지진 기록 8개 — 연습용으로 만든 데이터)'))
    a(csvbox('quake.csv'))
    a(P('지진 과제의 "규모 큰 지진 Top 10", "지진이 많은 나라 Top 5"를 이 작은 파일로 똑같이 해 본다. place 안에 쉼표가 있어서 따옴표로 묶여 있다 — read_csv가 알아서 한 칸으로 읽는다.'))
    a(ex('''q = pd.read_csv('quake.csv')
top = q.sort_values('mag', ascending=False)    # 큰 순 (내림차순)
print(top.head(3))''', ns))
    a(P('정렬해도 **인덱스(라벨)는 행을 따라간다**(2, 6, 0). 새 번호를 0부터 다시 매기려면 `reset_index(drop=True)`.'))
    a(ex('''print(top.head(3).reset_index(drop=True))
print(top.head(3).reset_index())        # drop 안 하면 옛 인덱스가 'index' 열로 남는다''', ns))
    a(ex('''print(q.sort_values('depth').head(2)[['place', 'depth']])   # 기본은 오름차순
print(q.sort_values('mag', ascending=False).index[:3].tolist())
print(top.sort_index().index.tolist())     # 인덱스 순으로 되돌리기''', ns))
    a(h3('나라 이름 뽑아서 세기 — value_counts().head()'))
    a(ex('''q['country'] = q['place'].str.split(', ').str[-1]    # 쉼표 뒤 마지막 조각
print(q['country'].tolist())
cnt = q['country'].value_counts()
print(cnt)
print(cnt.head(2))''', ns))
    a(ex('''strong = q[q['mag'] >= 6.0]          # 강도 6 이상 (지진 과제 8단계)
print(len(strong), strong['country'].value_counts().index[0])
print(q.groupby('country')['mag'].max().sort_values(ascending=False))''', ns))
    a(h3('여러 기준으로 정렬, 열 이름 바꾸기'))
    a(ex('''print(q.sort_values(['country', 'mag'], ascending=[True, False])[['country', 'mag']])''', ns))
    a(ex('''r = q.rename(columns={'mag': '규모', 'depth': '깊이'})
print(r.columns.tolist())''', ns))
    a(box('warn', '오해 주의', '<ul><li>`sort_values`는 **새 DataFrame을 돌려준다**. `q.sort_values(\'mag\')`만 쓰고 끝내면 q는 그대로다. `q = q.sort_values(...)`로 받거나 결과를 바로 쓴다.</li>'
          '<li>기본은 **오름차순**(작은 것부터). Top N은 `ascending=False` 후 `head(N)`.</li>'
          '<li>정렬 후 `head(3)`의 인덱스는 0, 1, 2가 아니다. 출력에 인덱스까지 쓰라면 원래 라벨을 써야 한다.</li>'
          '<li>`rename`도 새 DataFrame을 돌려준다. 바꿀 것만 `{옛이름: 새이름}` 딕셔너리로.</li></ul>'))
    a(h3('P3 확인 문제 (quake.csv)'))
    a(prob('P3-1', '출력 결과를 쓰시오.', '''q = pd.read_csv('quake.csv')
s = q.sort_values('mag')
print(s['mag'].head(3).tolist())
print(s.index[0], s.index[-1])
print(s.reset_index(drop=True).index[0])''', 3, '기본', '[4.5, 4.8, 5.1] / 7 2 / 0',
           ['오름차순: 4.5(7번), 4.8(3번), 5.1(1번) …, 가장 큰 7.1은 2번.', '정렬 후 첫 행 라벨 7, 마지막 행 라벨 2.', 'reset_index(drop=True)로 0부터 다시.']))
    a(prob('P3-2', '출력 결과를 쓰시오.', '''q['country'] = q['place'].str.split(', ').str[-1]
print(q['country'].value_counts()['USA'])
print(q['country'].nunique())
print(q.loc[q['mag'] >= 6, 'country'].value_counts().tolist())''', 3, '응용', '3 / 4 / [2, 1, 1]',
           ["쉼표+공백 뒤 마지막 조각: Taiwan, Japan, Japan, USA, USA, Philippines, Japan, USA.", 'USA는 3번 → 3. 나라 종류는 Taiwan, Japan, USA, Philippines → 4.',
            '규모 6 이상: Taiwan 6.4, Japan 7.1, USA 6.0, Japan 6.8 → Japan 2, Taiwan 1, USA 1 → 개수만 많은 순으로 [2, 1, 1].'],
           ns_setup="q = pd.read_csv('quake.csv')"))
    a(prob('P3-3', '다음 코드 실행 후 `print(q.index[0])`의 결과와 그 이유를 쓰시오.', '''q = pd.read_csv('quake.csv')
q.sort_values('mag', ascending=False)
print(q.index[0])''', 2, '응용', '0 / sort_values는 새 DataFrame을 반환할 뿐 q를 바꾸지 않음',
           ['결과를 변수에 받지 않았으므로 q는 원래 순서 그대로.', '정렬된 결과를 쓰려면 `q = q.sort_values(...)`.']))

    # ---------------- P4 ----------------
    ns = NS()
    a(h2('P4. 고쳤는데 왜 안 바뀌지? — 연쇄 할당과 Copy-on-Write'))
    a(P('사이트 7장과 쌤 노트북 정정 목록에서 "학생이 가장 많이 틀리는 곳"으로 꼽힌 주제다. 결론부터:'))
    a(box('key', '값을 바꿀 때 쓰는 올바른 형태는 딱 세 가지', '<ol><li>`df.loc[행조건, \'열\'] = 값` — 조건에 맞는 행의 한 열을 바꾼다 (**한 번의 loc**)</li>'
          '<li>`df[\'열\'] = df[\'열\'].fillna(0)` — 열 전체를 새로 계산해서 **다시 대입**한다</li>'
          '<li>`df = df.drop(...)` — 새 결과를 **변수에 다시 받는다**</li></ol>'))
    a(h3('틀린 형태 ① 대괄호 두 번 이어서 대입 (연쇄 할당)'))
    a(ex('''df = pd.read_csv('titanic.csv')
df[df['Sex'] == 'male']['Fare'] = 0      # ✗
print(df['Fare'].tolist())''', ns))
    a(P('`df[조건]`이 먼저 **임시 표(복사본)**를 만들고, 그 임시 표의 Fare를 0으로 바꾼 뒤 버려진다. 원본 df는 그대로다.'))
    a(ex('''df.loc[df['Sex'] == 'male', 'Fare'] = 0   # ✓ 한 번의 loc
print(df['Fare'].tolist())''', ns))
    a(h3('틀린 형태 ② 열을 꺼내서 inplace=True'))
    a(ex('''df = pd.read_csv('titanic.csv')
df['Age'].fillna(0, inplace=True)        # ✗
print(df['Age'].isna().sum())''', ns))
    a(ex('''df['Age'] = df['Age'].fillna(0)          # ✓ 다시 대입
print(df['Age'].isna().sum())''', ns))
    a(h3('틀린 형태 ③ drop만 하고 받지 않기'))
    a(ex('''df = pd.read_csv('titanic.csv')
df.drop('Name', axis=1)                  # 새 표를 만들고 버림
print('Name' in df.columns)
df = df.drop('Name', axis=1)             # ✓ 받아야 한다 (또는 inplace=True)
print('Name' in df.columns)''', ns))
    a(h3('잘라낸 표를 고치면 원본은?'))
    a(ex('''df = pd.read_csv('titanic.csv')
first = df[df['Pclass'] == 1]            # 1등석만
first['Fare'] = 0                        # 잘라낸 표를 고침
print(df['Fare'].head(4).tolist())       # 원본은 그대로''', ns))
    a(ex('''first = df[df['Pclass'] == 1].copy()     # 따로 쓸 거라면 copy()로 의도를 분명히
first['Fare'] = 0
print(first['Fare'].tolist())''', ns))
    a(box('ana', '왜 이렇게 되나 — Copy-on-Write(CoW)', '<b>Copy-on-Write</b>는 "잘라낸 표는 원본과 처음엔 데이터를 같이 쓰다가, **누가 고치려는 순간 따로 복사**한다"는 규칙이다. 그래서 잘라낸 표나 꺼낸 열을 고쳐도 원본은 절대 안 바뀐다. pandas 3부터는 항상 이 규칙이다. 원본을 바꾸는 유일한 길은 **원본에 직접** `df.loc[...] = 값` 또는 `df[\'열\'] = ...`로 대입하는 것.'))
    a(box('warn', '오해 주의 — 버전 차이', '<ul><li>옛 pandas(2.x, 예전 Colab)에서도 ①(연쇄 할당)과 잘라낸 표 고치기의 결과(원본 안 바뀜)는 같다. 다만 경고 이름이 `SettingWithCopyWarning`이다.</li>'
          '<li>②(`df[\'Age\'].fillna(0, inplace=True)`)는 옛 버전에서는 경고와 함께 **원본이 바뀌기도 했다.** 버전에 따라 결과가 다르니, 시험에서는 "**어떤 버전에서든 확실히 동작하는 코드**" = `df[\'Age\'] = df[\'Age\'].fillna(0)`을 쓰자.</li>'
          '<li>NumPy의 슬라이싱(뷰라서 원본이 **바뀜**, N2)과 반대 느낌이니 섞지 말 것.</li></ul>'))
    a(h3('P4 확인 문제'))
    a(prob('P4-1', '다음 중 실행 후 원본 `df`의 Age 결측이 **확실히 채워지는** 코드를 모두 고르시오.<br>① `df[\'Age\'] = df[\'Age\'].fillna(30)`<br>② `df[\'Age\'].fillna(30, inplace=True)`<br>③ `df.loc[df[\'Age\'].isna(), \'Age\'] = 30`<br>④ `df[df[\'Age\'].isna()][\'Age\'] = 30`<br>⑤ `df.fillna({\'Age\': 30})`', '', 2, '응용', '①, ③',
           ['① 다시 대입 ✓. ③ 한 번의 loc ✓.', '② 꺼낸 열에 inplace — pandas 3에서는 안 바뀜(옛 버전에선 바뀌기도 함) → "확실히"가 아님.',
            '④ 연쇄 할당 → 안 바뀜.', '⑤ 새 DataFrame을 돌려줄 뿐 받지 않았다 → 안 바뀜 (`df = df.fillna({\'Age\': 30})`이면 ✓).'],
           run='''base = pd.read_csv('titanic.csv')
codes = ["df['Age'] = df['Age'].fillna(30)", "df['Age'].fillna(30, inplace=True)", "df.loc[df['Age'].isna(), 'Age'] = 30",
         "df[df['Age'].isna()]['Age'] = 30", "df.fillna({'Age': 30})"]
import warnings
for i, c in enumerate(codes, 1):
    df = base.copy()
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); exec(c)
    print(i, '채워짐' if df['Age'].isna().sum() == 0 else '그대로')'''))
    a(prob('P4-2', '출력 결과를 쓰시오.', '''df = pd.read_csv('titanic.csv')
sub = df[df['Survived'] == 1]
sub['Fare'] = 0
df.loc[df['Survived'] == 0, 'Fare'] = -1
print(df['Fare'].tolist())''', 2, '심화', '[-1.0, 71.28, 7.92, 53.1, -1.0, -1.0, -1.0, 30.07]',
           ['sub는 잘라낸 표 → sub를 고쳐도 df는 그대로(Copy-on-Write).', 'df.loc[...]는 원본에 직접 대입 → 사망자(0, 4, 5, 6번) Fare만 −1.',
            '생존자(1, 2, 3, 7번)의 Fare는 원래 값.']))
    a(prob('P4-3', '`df[df[\'Pclass\'] == 3][\'Fare\'] = 0`이 원본을 바꾸지 못하는 이유를 쓰고, 올바른 코드로 고치시오.', '', 3, '응용',
           "df[조건]이 임시 복사본을 만들고 그 복사본을 고친 뒤 버려짐 → df.loc[df['Pclass'] == 3, 'Fare'] = 0",
           ['대괄호를 두 번 이어 쓰는 연쇄 할당은 원본이 아니라 중간 결과(임시 표)를 고친다.', '행 조건과 열을 **한 번의 loc**에 같이 쓴다.'], run=''))

    # ---------------- P5 ----------------
    ns = NS()
    a(h2('P5. 결측치 함정 — fillna(\'0\'), fillna(0), dropna'))
    a(P('기존 학습지에서 isna·fillna·dropna 사용법은 했다. 여기서는 **에러 없이 결과가 틀어지는** 함정을 본다.'))
    a(h3('★★ fillna(\'0\') — 따옴표 하나가 열을 망친다'))
    a(ex('''df = pd.read_csv('titanic.csv')
print(df['Age'].dtype)
df['Age'] = df['Age'].fillna('0')        # 숫자 0이 아니라 글자 '0'
print(df['Age'].dtype)
print(df['Age'].tolist())''', ns))
    a(ex('''print(df['Age'].mean())''', ns))
    a(P('글자 `\'0\'`이 하나 섞이는 순간 열 전체가 `object`(글자가 섞일 수 있는 열)가 되고, 평균을 내려고 숫자와 글자를 더하다가 **TypeError**가 난다.'))
    a(h3('fillna(0) — 에러는 없지만 평균이 틀어진다'))
    a(ex('''df = pd.read_csv('titanic.csv')
print(df['Age'].mean())                  # NaN 빼고 6명 평균
print(df['Age'].fillna(0).mean())        # "2명이 0살"이라고 우긴 평균
print(df['Age'].fillna(df['Age'].mean()).mean())   # 평균으로 채우면 평균 그대로''', ns))
    a(T([['그대로 두기', '35.0', 'pandas는 NaN을 빼고 계산'], ['`fillna(0)`', '26.25', '(210 + 0 + 0) ÷ 8 — 평균이 **작아짐**'], ['`fillna(평균)`', '35.0', '평균은 유지, 대신 퍼짐(표준편차)은 줄어듦']],
        ['방법', 'Age 평균', '이유'], 'c'))
    a(h3('dropna — 지우면 행이 줄어든다'))
    a(ex('''print(len(df), len(df.dropna()), len(df.dropna(subset=['Age'])))
print(df.dropna().index.tolist())''', ns))
    a(box('warn', '오해 주의', '<ul><li>숫자 열은 `fillna(0)`, **절대 `fillna(\'0\')`이 아니다.**</li>'
          '<li>"0으로 채울지, 평균으로 채울지, 지울지"는 **결측이 무슨 뜻인지**에 따라 다르다(3부 V3에서 강수량 예). 무조건 0이 정답이 아니다.</li>'
          '<li>`fillna(method=\'bfill\')`는 최신 pandas에서 오류. 대신 `df.bfill()`, `df.ffill()`.</li>'
          '<li>`dropna()`는 **어느 열이든** NaN이 하나라도 있는 행을 지운다. 특정 열만 보려면 `subset=[\'열\']`.</li></ul>'))
    a(h3('P5 확인 문제 (titanic.csv)'))
    a(prob('P5-1', '출력 결과를 쓰시오. (Age의 값: 22, 38, 26, 35, 35, NaN, 54, NaN)', '''df = pd.read_csv('titanic.csv')
print(df['Age'].sum(), df['Age'].mean())
print(df['Age'].fillna(10).mean())
print(df['Age'].fillna('0').dtype)''', 3, '기본', '210.0 35.0 / 28.75 / object',
           ['합 210(NaN 제외), 평균 210/6 = 35.0.', 'NaN 2개를 10으로: (210 + 20) / 8 = 28.75.', "글자 '0'이 섞여 object."]))
    a(prob('P5-2', '다음 코드의 문제점을 쓰고 고치시오.', '''df['Age'] = df['Age'].fillna('0')
print(df['Age'].mean())''', 3, '응용', "숫자 열에 글자 '0'을 채워 object가 되어 mean에서 TypeError → fillna(0) (숫자)",
           ["'0'은 문자열이다. 숫자 열에 문자열이 섞이면 계산이 안 된다.", '고친 코드: `df[\'Age\'] = df[\'Age\'].fillna(0)` (단, 0으로 채우면 평균이 작아진다는 점도 알아둘 것).'], run=''))

    # ---------------- P6 ----------------
    ns = NS()
    a(h2('P6. 숫자인데 왜 계산이 안 되지? — replace, to_numeric, 범주 정리'))
    a(h3('이 절에서 쓰는 파일 ③ ramen.csv (라면 평점 8개 — 연습용)'))
    a(csvbox('ramen.csv'))
    a(P('쌤 수업 노트북의 라면 데이터에서 `Stars`(별점)는 숫자처럼 보이지만 `Unrated`(평가 안 함)라는 글자가 섞여 있어서 **열 전체가 object**다. 그리고 `Country`에는 같은 나라가 다르게 적힌 값이 있다.'))
    a(ex('''r = pd.read_csv('ramen.csv')
print(r.dtypes)''', ns))
    a(ex('''print(r['Stars'].astype(float))''', ns))
    a(h3('방법 1. replace로 고친 뒤 astype'))
    a(ex('''s1 = r['Stars'].replace('Unrated', np.nan).astype(float)
print(s1.tolist())
print(s1.mean())''', ns))
    a(h3('방법 2. pd.to_numeric(errors=\'coerce\') — 숫자로 못 바꾸는 건 NaN으로'))
    a(ex('''s2 = pd.to_numeric(r['Stars'], errors='coerce')
print(s2.dtype, s2.isna().sum())''', ns))
    a(ex('''pd.to_numeric(r['Stars'])        # errors를 안 주면?''', ns))
    a(h3('★ 범주 정리 — 실제 데이터는 더럽다'))
    a(ex('''print(r['Country'].value_counts())''', ns))
    a(P('사람 눈엔 같은 나라인데 컴퓨터는 **다른 값**으로 센다: `South Korea`와 `\' South Korea\'`(앞에 공백), `USA`와 `United States`. 집계 전에 범주를 눈으로 확인하고 정리해야 한다.'))
    a(ex('''r['Country'] = r['Country'].str.strip()                       # 앞뒤 공백 제거
r['Country'] = r['Country'].replace('United States', 'USA')    # 같은 뜻 통일
print(r['Country'].value_counts())''', ns))
    a(ex('''r['Stars'] = pd.to_numeric(r['Stars'], errors='coerce')
print(r.groupby('Country')['Stars'].mean().round(2))''', ns))
    a(T([['`s.replace(옛값, 새값)`', '값 바꾸기 (딕셔너리 `{옛: 새}`로 여러 개)'], ['`s.astype(float)`', '자료형 바꾸기 — 못 바꾸는 값 있으면 **오류**'],
         ['`pd.to_numeric(s, errors=\'coerce\')`', '숫자로 — 못 바꾸는 값은 **NaN**'], ['`s.str.strip()`', '앞뒤 공백·탭 제거'], ['`s.str.lower()` / `upper()`', '소문자/대문자로 통일']], ['코드', '하는 일']))
    a(box('warn', '오해 주의', '<ul><li>`to_numeric`은 `pd.to_numeric(열)` 꼴이다(`열.to_numeric()` 아님).</li>'
          '<li>`replace`는 **값 전체가 같을 때만** 바꾼다. 글자 일부를 바꾸려면 `.str.replace(\'a\', \'b\')`.</li>'
          '<li>`astype(int)`는 NaN이 있으면 오류(NaN은 실수라서). 먼저 결측을 처리하거나 `astype(float)`.</li></ul>'))
    a(h3('P6 확인 문제'))
    a(prob('P6-1', '출력 결과를 쓰시오.', '''s = pd.Series(['3', '7', '-', '5'])
n = pd.to_numeric(s, errors='coerce')
print(n.tolist())
print(n.sum(), n.mean())
print(s.replace('-', '0').astype(int).tolist())''', 3, '기본', '[3.0, 7.0, nan, 5.0] / 15.0 5.0 / [3, 7, 0, 5]',
           ["'-'는 숫자로 못 바꿔 NaN → 열은 float.", 'NaN 빼고 합 15.0, 평균 15/3 = 5.0.', "'-'를 '0'으로 바꾸면 모두 숫자 글자 → int 변환 가능."]))
    a(prob('P6-2', '출력 결과를 쓰시오.', '''c = pd.Series(['Korea', ' Korea', 'korea', 'Japan'])
print(c.nunique())
c2 = c.str.strip().str.lower()
print(c2.nunique(), c2.value_counts().iloc[0])''', 2, '응용', '4 / 2 3',
           ["'Korea', ' Korea', 'korea'는 컴퓨터에겐 모두 다른 값 → 고유값 4개.", 'strip + lower → korea 3개, japan 1개 → 고유값 2, 최빈값 개수 3.']))
    a(prob('P6-3', '`r[\'Stars\'].astype(float)`에서 오류가 나는 이유와, 오류 없이 숫자 열로 바꾸는 방법 **두 가지**를 쓰시오.', '', 3, '응용',
           "'Unrated' 글자가 있어서 → ① replace('Unrated', np.nan) 후 astype(float) ② pd.to_numeric(r['Stars'], errors='coerce')",
           ['글자를 실수로 바꿀 수 없어서 ValueError.', '두 방법 모두 Unrated 자리가 NaN이 된다.'], run=''))

    # ---------------- P7 ----------------
    ns = NS(); run("df = pd.read_csv('titanic.csv')", ns)
    a(h2('P7. map, apply, lambda — 열에 규칙을 한 번에 적용'))
    a(T([['`s.map(딕셔너리)`', '값을 바꿔 끼우기 — **딕셔너리에 없는 값은 NaN**'], ['`s.map(함수)` / `s.apply(함수)`', '모든 값에 함수를 적용 (Series에서는 거의 같음)'],
         ['`lambda x: 식`', '이름 없는 한 줄짜리 함수'], ['`df.apply(함수, axis=1)`', '**행마다** 함수 적용 (여러 열을 같이 볼 때)']], ['코드', '하는 일']))
    a(ex('''print(df['Sex'].map({'male': '남', 'female': '여'}).tolist())
print(df['Sex'].map({'male': 0}).tolist())       # female은 사전에 없다 -> NaN''', ns))
    a(ex('''print(df['Fare'].apply(lambda x: round(x)).tolist())
print(df['Name'].apply(len).tolist())             # 이름 글자 수
print(df['Age'].apply(lambda x: x + 1).tolist())  # NaN + 1 = NaN''', ns))
    a(ex('''df['가족요금'] = df.apply(lambda row: row['Fare'] * 2 if row['Pclass'] == 1 else row['Fare'], axis=1)
print(df[['Pclass', 'Fare', '가족요금']].head(4))''', ns))
    a(h3('★★ 쌤 노트북의 나이 분류 함수 — NaN은 어디로 갈까?'))
    a(ex('''def get_category(age):
    if age <= 12:
        cat = 'Child'
    elif age <= 30:
        cat = 'Young'
    elif age <= 50:
        cat = 'Adult'
    else:
        cat = 'Elderly'
    return cat

df['Age_cat'] = df['Age'].apply(get_category)
print(df[['Name', 'Age', 'Age_cat']])''', ns))
    a(P('Moran(5번)과 Nasser(7번)는 **나이를 모르는데 Elderly**로 분류됐다. NaN은 `<=`, `>` 어떤 비교를 해도 **False**라서 if와 elif를 모두 통과해 else로 떨어진다. 에러도 경고도 없다.'))
    a(ex('''print(np.nan <= 12, np.nan <= 50, np.nan > 50)''', ns))
    a(ex('''def get_category2(age):
    if pd.isna(age):              # 결측부터 먼저 처리!
        return 'Unknown'
    if age <= 12: return 'Child'
    elif age <= 30: return 'Young'
    elif age <= 50: return 'Adult'
    else: return 'Elderly'

print(df['Age'].apply(get_category2).value_counts())''', ns))
    a(box('warn', '오해 주의', '<ul><li>`apply(get_category)`처럼 함수 **이름만** 넘긴다. `apply(get_category())`처럼 괄호를 붙이면 그 자리에서 실행돼 오류.</li>'
          '<li>`map(딕셔너리)`는 사전에 없는 값을 NaN으로 만든다 — 철자 하나 틀려도 조용히 NaN.</li>'
          '<li>"조건문을 쓰기 전에 결측을 확인한다." NaN은 크지도 작지도 같지도 않다.</li>'
          '<li>`df.apply(..., axis=1)`은 행마다, axis를 안 주면(0) 열마다 함수를 적용한다.</li></ul>'))
    a(h3('P7 확인 문제 (titanic.csv)'))
    a(prob('P7-1', '출력 결과를 쓰시오.', '''print(df['Pclass'].map({1: 'First', 3: 'Third'}).tolist())
print(df['Fare'].apply(lambda f: 'high' if f > 50 else 'low').value_counts().to_dict())''', 3, '기본',
           "['Third', 'First', 'Third', 'First', 'Third', 'Third', 'First', nan] / {'low': 5, 'high': 3}",
           ['Pclass [3 1 3 1 3 3 1 2] → 2는 사전에 없어 NaN.', '50 초과: 71.28, 53.1, 51.86 → high 3, 나머지 low 5.'], ns_setup="df = pd.read_csv('titanic.csv')"))
    a(prob('P7-2', '위 `get_category` 함수로 분류했을 때 `Elderly`는 몇 명인가? 그중 실제로 50세 초과인 사람은 몇 명인가?', '', 2, '응용', '3명 / 1명 (McCarthy 54세, 나머지 2명은 NaN)',
           ['Age 54(McCarthy) → Elderly.', 'NaN 2명(Moran, Nasser)도 모든 비교가 False라 else → Elderly.', '합계 3명 중 진짜는 1명.'],
           run="print(df['Age'].apply(get_category).value_counts()['Elderly'], (df['Age'] > 50).sum())",
           ns_setup="""df = pd.read_csv('titanic.csv')
def get_category(age):
    if age <= 12: cat = 'Child'
    elif age <= 30: cat = 'Young'
    elif age <= 50: cat = 'Adult'
    else: cat = 'Elderly'
    return cat"""))
    a(prob('P7-3', '출력 결과를 쓰시오.', '''s = pd.Series([4, 9, np.nan, 16])
print(s.apply(lambda x: x ** 0.5).tolist())
print(s.map({4: 'a', 9: 'b'}).isna().sum())''', 2, '응용', '[2.0, 3.0, nan, 4.0] / 2',
           ['√: 2, 3, NaN, 4 (NaN은 계산해도 NaN).', '사전에 없는 NaN과 16 → NaN 2개.']))
    return X

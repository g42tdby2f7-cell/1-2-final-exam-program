# 정보(데이터과학) 퀴즈 문항 — 'out' 문항의 정답은 build 때 실제 실행해서 채운다
I = []
def O(t, code, ex, lv=1, q='출력 결과를 쓰시오.'):
    I.append(dict(k='out', t=t, q=q, code=code.strip('\n'), ex=ex, lv=lv))
def S(t, q, a, ex, code=None, lv=1):
    I.append(dict(k='short', t=t, q=q, a=a if isinstance(a, list) else [a], ex=ex, code=(code or '').strip('\n'), lv=lv))
def M(t, q, opts, a, ex, code=None, lv=1):
    I.append(dict(k='mc', t=t, q=q, opts=opts, a=a, ex=ex, code=(code or '').strip('\n'), lv=lv))

# ============ 파이썬 기초 ============
O('py', '''
a = [5, 2, 9, 4]
a.append(7)
print(a[-1], a[1:4], len(a))
''', '`append`는 맨 뒤에 추가 → [5, 2, 9, 4, 7]. `a[-1]`=7, `a[1:4]`는 1·2·3번 칸, 길이 5.')
O('py', '''
a = [10, 20, 30, 40, 50]
print(a[:2], a[3:], a[::2])
''', '`a[:2]` 앞에서 2개, `a[3:]` 3번부터 끝, `a[::2]` 두 칸씩 건너뛰며(0, 2, 4번).')
O('py', '''
arr = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(arr[2][0], arr[1])
print(len(arr), len(arr[0]))
''', '`arr[2][0]`은 2번 줄의 0번 칸 = 7. `arr[1]`은 1번 줄 통째로. 줄 수 3, 한 줄의 칸 수 3.')
O('py', '''
arr = [[3, 1], [4, 1], [5, 9]]
s = 0
for row in arr:
    s += row[0]
print(s)
''', '각 행의 0번 칸(첫 열)만 더한다: 3 + 4 + 5 = 12.')
O('py', '''
arr = [[1, 2, 3], [4, 5, 6]]
col = []
for j in range(3):
    t = 0
    for i in range(2):
        t += arr[i][j]
    col.append(t)
print(col)
''', '바깥 for의 j가 열 번호. 열마다 위아래 두 칸을 더한다: 1+4, 2+5, 3+6.', 2)
O('py', '''
res = []
n = 1
while len(res) < 3:
    if n % 4 == 0:
        res.append(n)
    n += 1
print(res, n)
''', '4의 배수 4, 8, 12를 담는다. 12를 담은 뒤에도 같은 반복 안의 `n += 1`이 실행되어 n = 13.', 2)
O('py', '''
total = 0
for i in range(1, 6):
    if i % 2 == 0:
        continue
    total += i
print(total)
''', '`continue`는 짝수일 때 아래 줄을 건너뛴다. 홀수 1 + 3 + 5 = 9.')
O('py', '''
nums = [7, 3, 8, 1]
m = nums[0]
for x in nums:
    if x > m:
        m = x
print(m, max(nums), sum(nums) / len(nums))
''', '최댓값 찾기 패턴 → 8. `/`는 항상 실수: 19 / 4 = 4.75.')
O('py', '''
def f(v):
    v = sorted(v)
    n = len(v)
    if n % 2 == 1:
        return v[n // 2]
    return (v[n // 2 - 1] + v[n // 2]) / 2
print(f([9, 1, 5]), f([8, 2, 6, 4]))
''', '정렬 후 가운데 값 = 중앙값. [1, 5, 9] → 5. [2, 4, 6, 8] → (4 + 6) / 2 = 5.0 (`/`라서 실수).', 2)
O('py', '''
words = ['apple', 'kiwi', 'banana']
out = [len(w) for w in words]
print(out)
print([w for w in words if len(w) > 4])
''', '리스트 컴프리헨션: `[식 for 변수 in 모음 if 조건]`. 길이 [5, 4, 6], 길이 4 초과만 남긴다.', 2)
O('py', '''
a = [1, 2, 3]
b = [4, 5]
print(a + b, a * 2)
''', '리스트끼리 `+`는 이어 붙이기, `* 2`는 두 번 반복. NumPy 배열과 다르다(배열은 원소끼리 계산).')
O('py', '''
d = {'a': 3, 'b': 5}
d['c'] = 1
for k in d:
    print(k, d[k])
print(len(d))
''', '딕셔너리는 키→값. 새 키를 넣으면 맨 뒤에 추가되고, `for k in d`는 키를 순서대로 꺼낸다.', 2)
M('py', '`for i in range(2, 10, 3):`에서 i가 차례로 갖는 값은?', ['2, 5, 8', '2, 5, 8, 11', '3, 6, 9', '2, 3, 4, …, 9'], 0,
  '`range(시작, 끝, 간격)`. 끝(10)은 포함하지 않는다: 2, 5, 8.')

# ============ NumPy ============
O('np', '''
a = np.arange(3, 20, 4)
print(a, a.shape, a.ndim)
''', '3부터 4씩, 20 직전까지: 3 7 11 15 19. 1차원이므로 shape는 `(5,)` — 쉼표 주의. 배열 출력은 쉼표 없이, 자릿수 맞춤 공백이 들어간다.')
O('np', '''
a = np.arange(12).reshape(3, 4)
print(a)
print(a.shape, a.size)
''', '0~11을 3행 4열로. 두 자리 수가 있으니 한 자리 수 앞에 공백 한 칸이 붙는다.')
O('np', '''
a = np.arange(1, 7).reshape(2, -1)
print(a.shape)
print(a.flatten())
''', '`-1`은 "나머지는 알아서": 6개를 2행으로 → 3열. `flatten()`은 다시 1차원으로 편다.')
O('np', '''
a = np.arange(12).reshape(3, 4)
print(a[1, 2], a[2])
print(a[:, 1])
''', '`a[1, 2]`는 1행 2열 = 6. `a[2]`는 2행 전체. `a[:, 1]`은 모든 행의 1열(세로줄) → 1차원 배열.')
O('np', '''
a = np.arange(12).reshape(3, 4)
print(a[0:2, 1:3])
''', '행 0~1, 열 1~2를 잘라낸 사각형. 슬라이싱은 2차원 모양을 유지한다.', 2)
O('np', '''
a = np.arange(12).reshape(3, 4)
print(a[[0, 2], [1, 3]])
''', '팬시 인덱싱에 리스트 두 개를 주면 **좌표 짝**: (0, 1)과 (2, 3) → 1과 11. 사각형이 아니다!', 2)
O('np', '''
a = np.arange(12).reshape(3, 4)
print(a[[0, 2]][:, [1, 3]])
''', '먼저 0, 2행을 고르고(2×4), 그다음 1, 3열을 고른다 → 2×2 사각형. 위 문제(좌표 짝)와 비교!', 3)
O('np', '''
a = np.array([4, 9, 2, 7, 5])
print(a[a > 4])
print(a > 4)
''', '불리언 인덱싱: 조건이 True인 칸만 남긴다. `a > 4` 자체는 True/False 배열. True 앞에 공백이 붙어 False와 길이를 맞춘다.')
O('np', '''
a = np.array([3, 8, 1, 6])
print(a[(a > 2) & (a < 7)], (a % 2 == 0).sum())
''', '`&`(그리고)로 조건 묶기, 괄호 필수. 3과 6. 짝수 개수는 True를 1로 세서 2.', 2)
O('np', '''
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.hstack([a, b]))
print(np.vstack([a, b]).shape)
''', '`hstack`은 옆으로(열이 늘어남) → 2×4. `vstack`은 아래로(행이 늘어남) → (4, 2).')
O('np', '''
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.sum(axis=0))
print(a.sum(axis=1))
print(a.mean())
''', '`axis=0`은 세로로 눌러 **열마다**, `axis=1`은 가로로 눌러 **행마다**. mean은 항상 실수: 21 / 6 = 3.5.')
O('np', '''
a = np.array([[2, 9, 4], [7, 1, 6]])
print(a.max(axis=0), a.argmax(axis=1))
''', '열마다 최댓값 [7 9 6]. `argmax`는 최댓값의 **위치(인덱스)**: 0행은 9가 1번, 1행은 7이 0번.', 2)
O('np', '''
a = np.array([1, 2, 3])
print(a * 2, a + a, a ** 2)
''', '배열은 원소끼리 계산한다. 리스트의 `* 2`(반복)와 다르다.')
O('np', '''
a = np.arange(6).reshape(2, 3)
b = np.array([10, 20, 30])
print(a + b)
''', '브로드캐스팅: (2, 3) + (3,) → b가 각 행에 복사된 것처럼 더해진다.', 2)
O('np', '''
a = np.arange(6).reshape(3, 2)
b = np.array([[100], [200], [300]])
print(a + b)
''', '(3, 2) + (3, 1): 오른쪽 끝부터 비교해 2와 1 → 1이 늘어난다. 각 행에 100, 200, 300이 더해짐.', 2)
M('np', 'shape가 (2, 3)인 배열 a와 더했을 때 **오류가 나는** 것은?', ['np.array([1, 2, 3])', 'np.array([[1], [2]])', 'np.array([1, 2])', '5'], 2,
  '브로드캐스팅은 오른쪽 끝부터 비교해 "같거나 1"이어야 한다. (2, 3)과 (2,)는 3 ≠ 2라서 오류.', lv=2)
O('np', '''
a = np.array([7, 1, 9, 4])
print(np.median(a), np.sort(a), a.mean())
''', '정렬 [1 4 7 9], 가운데 두 값 평균 (4 + 7) / 2 = 5.5. mean = 21 / 4 = 5.25. NumPy 실수 출력.')
O('np', '''
a = np.array([1, 2, 3, 4])
b = a.reshape(2, 2)
print(b.T)
print(b @ b)
''', '`.T`는 전치(행↔열). `@`는 행렬곱: [[1·1+2·3, 1·2+2·4], [3·1+4·3, 3·2+4·4]].', 3)
O('np', '''
a = np.array([1, 2, 3])
print(a / 2, a // 2)
''', '`/`는 실수 결과 `[0.5 1.  1.5]` (1.0은 `1.`로 출력). `//`는 몫: [0 1 1].', 2)
O('np', '''
lst = [[1, 2], [3, 4]]
arr = np.array(lst)
print(lst * 2)
print(arr * 2)
''', '리스트 `* 2`는 반복(쉼표 있는 출력), 배열 `* 2`는 원소마다 곱하기(쉼표 없는 출력).', 2)
S('np', '2차원 배열 a를 1차원으로 펴는 메서드 이름을 쓰시오. `a.____()`', ['flatten', 'ravel'], '`a.flatten()` (복사본). `ravel()`도 비슷하게 1차원으로 편다.')
S('np', '빈칸에 들어갈 숫자는? `np.arange(20).reshape(4, ____)` 가 오류 없이 (4, 5)가 되도록 "알아서 계산"하게 하려면?', ['-1', '5'], '`-1`은 나머지 차원을 자동 계산한다. 20 / 4 = 5.')
S('np', '배열의 중앙값을 구하는 NumPy 함수: `np.____(a)`', 'median', '평균은 `np.mean`, 중앙값은 `np.median`.')
M('np', 'a.shape가 (3, 4)일 때 `a.sum(axis=1)`의 shape는?', ['(3,)', '(4,)', '(3, 1)', '(1, 4)'], 0,
  'axis=1(가로) 방향을 눌러 없앤다 → 행마다 하나씩 3개 → (3,).')

# ============ pandas ============
O('pd', '''
s = pd.Series([3, 7, 2], index=['a', 'b', 'c'])
print(s['b'], s.sum())
print(s[s > 2])
''', '인덱스 이름으로 접근 `s["b"]` = 7. 불리언 인덱싱은 NumPy와 같지만 인덱스가 함께 출력된다.')
O('pd', '''
a = pd.Series([1, 2, 3], index=['x', 'y', 'z'])
b = pd.Series([10, 20, 30], index=['y', 'z', 'w'])
print(a + b)
''', 'Series 연산은 **인덱스 이름으로 줄을 맞춘다**. 한쪽에만 있는 w, x는 NaN. NaN이 섞이면 전체가 float64. 결과는 인덱스 사전순.', 2)
O('pd', '''
s = pd.Series(['A', 'B', 'A', 'C', 'A', 'B'])
print(s.unique())
print(s.nunique())
''', '`unique()`는 처음 나온 순서대로 중복 없이(배열). `nunique()`는 그 개수.')
O('pd', '''
s = pd.Series(['A', 'B', 'A', 'C', 'A', 'B'])
print(s.value_counts())
''', '값마다 개수를 세어 **많은 순**으로 정렬. 이름 `count`, dtype int64.', 2)
O('pd', '''
df = pd.DataFrame({'이름': ['민지', '서준', '지아'],
                   '수학': [80, 95, 70]})
print(df.shape)
print(df['수학'].mean())
''', '3행 2열 → (3, 2). 열 하나를 고르면 Series, 평균은 실수 81.66…')
O('pd', '''
df = pd.DataFrame({'반': [1, 2, 1, 2],
                   '점수': [80, 70, 90, 60]})
print(df.groupby('반')['점수'].mean())
''', '반별로 묶고(groupby) 점수 평균: 1반 (80+90)/2 = 85.0, 2반 65.0.', 2)
O('pd', '''
df = pd.DataFrame({'반': [1, 2, 1, 2],
                   '점수': [80, 70, 90, 60]})
print(df.groupby('반')['점수'].agg(['max', 'count']))
''', '`agg`에 함수 이름 리스트를 주면 열마다 하나씩 → DataFrame.', 3)
O('pd', '''
df = pd.DataFrame({'날짜': ['2024-03', '2025-11']})
p = df['날짜'].str.split('-', expand=True)
print(p)
print(p[1].astype(int).sum())
''', '`expand=True`는 조각을 열(0, 1)로 펼친다. 조각은 글자(object)라서 `astype(int)`로 바꿔야 3 + 11 = 14.', 2)
O('pd', '''
df = pd.DataFrame({'a': [1, 2], 'b': [3, 4], 'c': [5, 6]})
print(df.drop('b', axis=1))
print(df.drop(0).shape)
''', '열 삭제는 `axis=1`. 기본(axis=0)은 행 삭제 → 0번 행이 빠져 (1, 3).', 2)
O('pd', '''
df = pd.DataFrame({'과목': ['국어', '수학', '정보', '수학']})
print(df['과목'].isin(['수학', '정보']).sum())
''', '`isin`은 "목록 안에 있으면 True". 수학, 정보, 수학 → 3.')
O('pd', '''
s = pd.Series([4, None, 8, None])
print(s.isna().sum(), s.mean())
print(s.fillna(0).tolist())
''', '`None`은 NaN이 되고 Series는 float64. `mean()`은 NaN을 빼고 (4+8)/2 = 6.0. fillna(0) 후 리스트 출력은 실수.', 2)
O('pd', '''
s = pd.Series([4, None, 8, None])
print(s.dropna())
''', '`dropna()`는 NaN 행을 지운다. 원래 인덱스(0, 2)가 그대로 남는다. 값은 실수(4.0).', 2)
O('pd', '''
df = pd.DataFrame({'x': [3, 1, 2], 'y': ['c', 'a', 'b']})
print(df.sort_values('x'))
''', '`sort_values("x")`는 x 기준 오름차순. 인덱스가 원래 번호를 따라 움직인다.', 2)
O('pd', '''
df = pd.DataFrame({'키': [150, 162, 171, 158]})
print(df[df['키'] >= 160])
print(len(df[df['키'] < 155]))
''', '조건으로 행 거르기. 160 이상은 1, 2번 행. 155 미만은 1개.')
O('pd', '''
s = pd.Series([10, 20, 30])
print(s.dtype, (s / 10).dtype, s.astype(str).dtype)
''', '정수 Series는 int64, 나누면 float64, `astype(str)`은 object(글자).', 2)
O('pd', '''
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
print(df.sum())
print(df.sum(axis=1).tolist())
''', 'DataFrame도 axis=0(기본)은 **열마다**, axis=1은 **행마다**.', 2)
O('pd', '''
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
print(df.loc[1, 'b'], df.iloc[2, 0])
''', '`loc`은 이름(라벨)으로, `iloc`은 위치 번호로. 1번 행 b열 = 5, 2번째 행 0번째 열 = 3.', 2)
O('pd', '''
df = pd.DataFrame({'점수': ['90', '85', '70']})
print(df['점수'].dtype)
print(df['점수'].astype(int).max() - 80)
''', "글자 '90' 등은 object. 숫자 계산 전에 `astype(int)`.")
S('pd', '열을 삭제할 때 drop에 넣어야 하는 인자: `df.drop("열이름", axis=____)`', '1', 'axis=0(기본)은 행, axis=1은 열.')
S('pd', '값마다 몇 번 나왔는지 많은 순으로 세는 Series 메서드: `s.____()`', ['value_counts'], '`value_counts()`. 종류만 보려면 `unique()`, 종류 개수는 `nunique()`.')
S('pd', '"2024-05"에서 연도와 월을 각각의 열로 나누려면? `df["날짜"].str.split("-", ____=True)`', 'expand', '`expand=True`가 없으면 리스트가 든 Series 하나가 된다.')
S('pd', '반별 평균을 구하는 코드의 빈칸: `df.____("반")["점수"].mean()`', 'groupby', '"~별로" = groupby.')
S('pd', '결측치(NaN)를 0으로 채우는 메서드: `df.____(0)`', 'fillna', '채우기는 `fillna`, 지우기는 `dropna`, 개수 세기는 `isna().sum()`.')
S('pd', "글자로 저장된 숫자 열을 정수로 바꾸는 메서드: `df['점수'].____(int)`", 'astype', '`astype(int)`, `astype(float)`, `astype(str)`.')
M('pd', 'NaN이 하나 섞인 정수 Series의 dtype은?', ['int64', 'float64', 'object', 'bool'], 1, 'NaN은 실수 값이라서 정수와 섞이면 전체가 float64가 된다.')
M('pd', '다음 중 결과가 DataFrame인 것은? (df는 열 a, b, c가 있는 표)', ["df['a']", "df[['a']]", "df['a'].mean()", "df['a'].unique()"], 1,
  '대괄호 안에 **리스트**를 넣으면 열이 하나여도 DataFrame. `df["a"]`는 Series.', lv=2)

# ============ 시각화 ============
M('viz', '시간에 따른 기온 **변화**를 보여 주기에 가장 알맞은 그래프는?', ['plt.plot (꺾은선)', 'plt.pie', 'plt.hist', 'sns.countplot'], 0, '변화(추세) → 꺾은선. 비교 → 막대, 관계 → 산점도, 분포 → 히스토그램·상자수염.')
M('viz', '키와 몸무게 사이의 **관계**를 보려면?', ['plt.bar', 'plt.scatter', 'plt.pie', 'sns.countplot'], 1, '두 숫자 변수의 관계 → 산점도(scatter).')
M('viz', '시험 점수가 어느 구간에 많이 몰렸는지(**분포**)를 보려면?', ['plt.hist', 'plt.plot', 'plt.pie', 'plt.bar'], 0, '연속 값의 분포 → 히스토그램. `bins`로 구간 수를 정한다.')
M('viz', '`plt.subplot(2, 3, 5)`가 가리키는 칸은?', ['2행 2열', '2행 3열', '1행 5열', '3행 2열'], 0,
  '2행 3열 격자에서 왼쪽 위부터 가로로 번호: 1 2 3 / 4 5 6. 5번은 2행의 가운데(2열).', lv=2)
M('viz', '`sns.countplot(data=df, x="반")`이 막대 높이로 나타내는 것은?', ['반별 행(사람) 수', '반별 점수 평균', '반별 점수 합', '반별 최댓값'], 0,
  'countplot은 y가 없다 — 개수를 센다. 평균을 그리려면 `sns.barplot(x=, y=)`.')
M('viz', '`sns.barplot(data=df, x="반", y="점수")`의 막대 높이는 기본적으로?', ['점수 평균', '점수 합', '인원 수', '중앙값'], 0, 'barplot은 기본 추정치가 평균(mean)이고, 검은 선은 신뢰구간(오차 막대).')
S('viz', '성별에 따라 막대 색을 나눠 그리는 인자: `sns.barplot(data=df, x="반", y="점수", ____="성별")`', 'hue', 'hue = 색으로 집단 나누기.')
M('viz', '상자수염 그림(boxplot)에서 상자 안의 가운데 선은?', ['중앙값', '평균', '최빈값', '최댓값'], 0,
  '상자: Q1~Q3(가운데 50%), 가운데 선: 중앙값, 수염 밖 점: 이상치. 평균이 아니다!')
M('viz', '상자수염 그림에서 상자의 위·아래 끝은?', ['Q1과 Q3(사분위수)', '최솟값과 최댓값', '평균 ± 표준편차', '10%와 90%'], 0, '상자 높이 = IQR = Q3 − Q1.')
M('viz', '데이터가 매우 많아 꼬리 부분 분포까지 여러 단계 상자로 보여 주는 seaborn 그래프는?', ['boxenplot', 'boxplot', 'countplot', 'stripplot'], 0, 'boxenplot은 상자를 여러 겹으로 그려 큰 데이터의 꼬리 분포를 보여 준다.', lv=2)
M('viz', '정직한 그래프 원칙으로 **틀린** 것은?', ['막대그래프의 y축은 0부터 시작한다', '축 이름과 단위를 쓴다', '차이를 강조하려고 y축을 중간부터 시작한다', '인원이 다른 집단은 비율로 비교한다'], 2,
  '막대는 길이로 비교하므로 y축을 자르면 차이가 부풀려 보인다(착시).')
S('viz', 'x축 이름을 붙이는 함수: `plt.____("나이")`', 'xlabel', '`xlabel`, `ylabel`, `title`, `legend`.')
S('viz', '여러 선에 label을 붙인 뒤 범례를 표시하는 함수: `plt.____()`', 'legend', 'plot에 `label="남"`을 주고 `plt.legend()`.')
S('viz', '막대를 가로로 그리는 matplotlib 함수: `plt.____(y, width)`', 'barh', '세로 막대 `bar`, 가로 막대 `barh`.')
M('viz', '`plt.hist(data, bins=5)`에서 bins는?', ['구간(막대) 개수', '막대 너비(픽셀)', '데이터 개수', '색 개수'], 0, '값의 범위를 5개 구간으로 나눠 구간마다 개수를 센다.')
M('viz', '범주별 **비율**(전체 중 몇 %)을 보여 줄 때 쓰는 matplotlib 함수는?', ['plt.pie', 'plt.scatter', 'plt.hist', 'plt.plot'], 0, '파이 차트. `autopct="%.1f%%"`로 비율 글자 표시.')
M('viz', '두 변수의 관계 + 각 변수의 분포를 한 번에 보여 주는 seaborn 함수는?', ['sns.jointplot', 'sns.countplot', 'sns.lineplot', 'sns.barplot'], 0, 'jointplot: 가운데 산점도(또는 hex), 위·오른쪽에 히스토그램.', lv=2)
M('viz', '산점도에 회귀선(추세선)을 함께 그리는 seaborn 함수는?', ['sns.regplot', 'sns.boxplot', 'sns.countplot', 'sns.histplot'], 0, 'regplot / lmplot. lmplot은 col/row/hue로 여러 칸에 나눠 그릴 수 있다.', lv=2)
M('viz', '숫자 열들 사이의 상관계수 표를 색으로 보여 주는 그래프는?', ['sns.heatmap(df.corr())', 'sns.countplot(df)', 'plt.pie(df)', 'plt.hist(df.corr())'], 0, '`df.corr()`로 상관계수 행렬, `heatmap`에 `annot=True`면 숫자도 표시.', lv=2)

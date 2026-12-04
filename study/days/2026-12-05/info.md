---
title: pandas ① read_csv·head·info·describe · Series · 인덱스 정렬과 NaN · value_counts · iloc/loc
part: pandas-lab 불러오기·Series·선택 · 보충 학습지 P1·P2 복습 (새 파일 lab.csv) · 학습지 3부 Series
---

!!! tip "정보 남은 일정"
    ① 파이썬 기초 ✔ → ② NumPy 배열 만들기·뷰/사본 ✔ → ③ 인덱싱·불리언·where·NaN ✔ → ④ 결합·브로드캐스팅·axis·통계 ✔ → **⑤ 오늘: pandas ① 불러오기·Series·value_counts·iloc/loc** → ⑥ pandas ② → ⑦ matplotlib → ⑧ seaborn·EDA → ⑨ 총정리(12/9)
    오늘부터 **pandas**예요. NumPy 배열에 **이름표(인덱스·열 이름)**를 붙인 것이라고 생각하면 쉬워요. 보충 학습지 P1·P2(titanic.csv)와 같은 문제는 반복하지 않고 **새 파일 `lab.csv`**로 복습해요. 아래 출력은 모두 직접 실행한 결과이고, 모든 코드는 `import pandas as pd`, `import numpy as np`를 했다고 봐요.

## 0. pandas의 두 주인공 — Series와 DataFrame

```
 Series (1차원: 이름표 + 값 한 줄)        DataFrame (2차원: 표)
 ┌───────┬──────┐                         열 이름 →   name   club  grade  score
 │ index │ 값   │                        ┌────┬──────┬──────┬──────┬──────┐
 ├───────┼──────┤                 인덱스→│ 0  │ Jiho │ phys │  1   │ 88.0 │
 │   a   │  30  │                        │ 1  │ Sora │ chem │  2   │ 75.0 │
 │   b   │  10  │                        │ 2  │ Minu │ phys │  1   │ 92.0 │
 │   c   │  20  │                        └────┴──────┴──────┴──────┴──────┘
 └───────┴──────┘                          열 하나를 뽑으면 → Series
```

!!! key "한 줄 정리"
    - **Series** = NumPy 1차원 배열 + **인덱스(이름표)** + (선택) 이름(name)
    - **DataFrame** = 같은 인덱스를 공유하는 **Series 여러 개를 옆으로 붙인 표**
    - `df['score']` → **Series** / `df[['score']]` → 열이 하나인 **DataFrame** (대괄호 두 겹!)

## 1. read_csv로 읽고 첫눈에 파악하기

오늘 쓰는 파일 `lab.csv` (과학 동아리 실험 점수, 6명). **쉼표 사이가 비어 있으면 NaN**이 돼요.

```
name,club,grade,score,time
Jiho,phys,1,88,12.5
Sora,chem,2,75,          ← time 비어 있음
Minu,phys,1,92,10.0
Yuna,bio,2,,14.0         ← score 비어 있음
Doha,chem,1,81,11.5
Hari,phys,2,70,13.0
```

```python
df = pd.read_csv('lab.csv')
print(df.head(3))          # 앞 3줄 (숫자를 안 쓰면 5줄)
```
```
   name  club  grade  score  time
0  Jiho  phys      1   88.0  12.5
1  Sora  chem      2   75.0   NaN
2  Minu  phys      1   92.0  10.0
```

!!! warn "score가 왜 88이 아니라 88.0?"
    파일에는 `88`이라고 정수로 썼는데 **88.0**으로 나와요. 같은 열에 **빈칸(NaN)이 하나라도 있으면 그 열 전체가 float64**가 되기 때문이에요. ==NaN은 실수(float)라서, 정수와 섞이면 모두 실수로 바뀐다.== grade 열은 빈칸이 없으니 그대로 정수 `1`.

```python
print(df.shape, len(df))   # (6, 5) 6          ← shape은 괄호 없는 속성, len은 행 수
print(df.dtypes)
```
```
name      object
club      object
grade      int64
score    float64
time     float64
dtype: object
```

!!! mem "dtypes 읽기"
    | 열의 내용 | dtype | 예 |
    |---|---|---|
    | 정수만 | `int64` | grade |
    | 소수가 있거나 **NaN이 섞인** 숫자 | `float64` | score(정수인데 NaN 때문에), time |
    | 글자 | `object` (pandas 3에서는 `str`로 표시) | name, club |

    - 마지막 줄 `dtype: object`는 "이 **목록 자체**가 글자 모음"이라는 뜻이라 늘 붙어요. 출력 쓰기에서 빠뜨리기 쉬움!

### info() — 건강검진표

```python
df.info()
```
```
<class 'pandas.DataFrame'>
RangeIndex: 6 entries, 0 to 5
Data columns (total 5 columns):
 #   Column  Non-Null Count  Dtype  
---  ------  --------------  -----  
 0   name    6 non-null      object 
 1   club    6 non-null      object 
 2   grade   6 non-null      int64  
 3   score   5 non-null      float64
 4   time    5 non-null      float64
dtypes: float64(2), int64(1), object(2)
memory usage: 372.0+ bytes
```

| 읽는 곳 | 뜻 |
|---|---|
| `RangeIndex: 6 entries, 0 to 5` | 행 6개, 인덱스 0~5 |
| `Non-Null Count` | **비어 있지 않은** 값 개수 → score·time이 5 → **결측 각 1개** (6 − 5) |
| `dtypes: float64(2), int64(1), object(2)` | 자료형별 **열 개수** 요약 |
| 첫 줄 class 이름, memory usage | 버전마다 다름(Colab은 `pandas.core.frame.DataFrame`) — 신경 안 써도 됨 |

!!! warn "info()는 print 없이 바로 출력, 반환값은 None"
    `df.info()`는 스스로 화면에 찍고 **None을 돌려줘요.** `print(df.info())`라고 쓰면 표가 나온 **뒤에 `None`이 한 줄 더** 찍혀요. 결측 개수만 숫자로 원하면 `df.isna().sum()`.
    ```
    name     0
    club     0
    grade    0
    score    1
    time     1
    dtype: int64
    ```

### describe() — 숫자 열의 요약 통계

```python
print(df.describe())
```
```
          grade      score       time
count  6.000000   5.000000   5.000000
mean   1.500000  81.200000  12.200000
std    0.547723   9.038805   1.524795
min    1.000000  70.000000  10.000000
25%    1.000000  75.000000  11.500000
50%    1.500000  81.000000  12.500000
75%    2.000000  88.000000  13.000000
max    2.000000  92.000000  14.000000
```

!!! key "describe 핵심 4가지"

    1. **숫자 열만** 나와요 → name, club(글자)은 빠짐.
    2. `count`는 **NaN을 뺀 개수** → score는 6이 아니라 **5**. count까지 전부 실수 `5.000000`로 표시.
    3. `mean`도 **NaN을 빼고** 계산: (88 + 75 + 92 + 81 + 70) / 5 = 406 / 5 = **81.2** (6으로 나누지 않음!)
    4. `50%` = **중앙값**. score를 정렬하면 70, 75, **81**, 88, 92 → 81. `std`는 pandas가 **n − 1**로 나눠요(④일차 NumPy는 n).

```python
print(df['score'].mean(), df['score'].count(), df['score'].sum())   # 81.2 5 406.0
```
`count`는 정수 `5`, `sum`은 float 열의 합이라 `406.0`. NaN은 합에서 **0처럼 빠져요.**

## 2. Series 자세히 — 인덱스가 핵심

```python
s = pd.Series([30, 10, 20])
print(s)
t = pd.Series([30, 10, 20], index=['a', 'b', 'c'], name='kg')
print(t)
```
```
0    30          a    30
1    10          b    10
2    20          c    20
dtype: int64     Name: kg, dtype: int64
```
(왼쪽이 `s`, 오른쪽이 `t`. 실제로는 위아래로 차례로 출력돼요.)

- 인덱스를 안 주면 **0, 1, 2, …** 자동. name을 주면 마지막 줄에 `Name: kg,`가 붙어요.
- 딕셔너리로 만들면 **키 = 인덱스**: `pd.Series({'Mon': 3, 'Tue': 5})` → `Mon 3`, `Tue 5`.

```python
print(t['b'], t.iloc[0], t.index.tolist(), t.values)   # 10 30 ['a', 'b', 'c'] [30 10 20]
```
`t.values`는 NumPy 배열이라 **쉼표 없이** `[30 10 20]`, `tolist()`는 파이썬 리스트라 **쉼표 있음**.

### 인덱스 정렬(alignment) — "이름이 같은 것끼리" 계산

NumPy는 **자리(위치)**끼리 더했죠(④일차). pandas Series는 ==**인덱스 이름이 같은 것끼리**== 더해요.

```
 x                y                x + y
 b │  1           d │ 10           a │ NaN    ← y에만 있음
 c │  2           a │ 20           b │ 31.0   ← 1 + 30
 d │  3           b │ 30           c │ NaN    ← x에만 있음
                                   d │ 13.0   ← 3 + 10
```

```python
x = pd.Series([1, 2, 3], index=['b', 'c', 'd'])
y = pd.Series([10, 20, 30], index=['d', 'a', 'b'])
print(x + y)
print(x.add(y, fill_value=0))
print((x + y).sum(), (x + y).mean(), (x + y).count())
```
```
a     NaN            a    20.0
b    31.0            b    31.0
c     NaN            c     2.0
d    13.0            d    13.0
dtype: float64       dtype: float64
44.0 22.0 2
```

!!! mem "인덱스 정렬 3법칙"

    1. 짝이 없는 이름 → **NaN**
    2. 결과 인덱스 = 두 인덱스의 **합집합**, **정렬된 순서**(a, b, c, d)
    3. NaN이 하나라도 생기면 **전체가 float64** → `31`이 아니라 `31.0`
    - `add(…, fill_value=0)`: 없는 쪽을 **0으로 보고** 더함 → NaN 대신 값 그대로(a: 0 + 20 = 20.0).
    - `sum`, `mean`, `count`는 **NaN을 건너뜀**: 합 31 + 13 = 44.0, 평균 44 / **2** = 22.0.

!!! warn "인덱스가 숫자여도 '이름'으로 맞춰요"
    ```python
    print(pd.Series([1, 2, 3]) + pd.Series([10, 20, 30], index=[2, 1, 0]))
    ```
    ```
    0    31
    1    22
    2    13
    dtype: int64
    ```
    오른쪽 Series의 **첫 칸(10)은 이름이 2**예요. 그래서 0번끼리: 1 + 30, 1번끼리: 2 + 20, 2번끼리: 3 + 10. 짝이 다 맞아 NaN이 없으니 **int64 그대로**. (NumPy였다면 `[11 22 33]`)

!!! tip "NaN 복습 (③일차와 연결)"
    - `np.nan == np.nan` → `False`. 그래서 NaN 찾기는 `==`가 아니라 `isna()`.
    - `pd.Series([1, None, 3])`의 dtype → `float64` (None도 숫자 열에서는 NaN으로 바뀜).

## 3. value_counts — "값마다 몇 개?"

```python
print(df['club'].value_counts())
```
```
club
phys    3
chem    2
bio     1
Name: count, dtype: int64
```

```
 출력 생김새 해부
 club              ← 맨 윗줄: 원래 열 이름 (인덱스 이름이 됨)
 phys    3         ← 값(인덱스) + 개수
 chem    2           많은 것부터 내림차순
 bio     1
 Name: count, dtype: int64   ← 결과 Series의 이름은 'count', 개수라 int64
```

```python
v = pd.Series(['B', 'A', 'B', 'C', 'A', 'B', np.nan])
print(v.value_counts())                 # 이름 없는 Series → 맨 윗줄 없음
print(v.value_counts(dropna=False))
```
```
B    3                            B      3
A    2                            A      2
C    1                            C      1
Name: count, dtype: int64         NaN    1
                                  Name: count, dtype: int64
```

| 쓰는 법 | 결과 |
|---|---|
| `v.value_counts()` | 많은 순, **NaN은 세지 않음** |
| `v.value_counts(dropna=False)` | **NaN도 셈** |
| `v.value_counts(ascending=True)` | **적은 순** (C 1, A 2, B 3) |
| `v.value_counts().head(2)` | 상위 2개 (B 3, A 2) — 쌤 수업 「가장 많은 나라 TOP 5」 패턴 |
| `v.value_counts().sort_index()` | 값 이름 순 (A 2, B 3, C 1) |
| `df['grade'].value_counts(normalize=True)` | 비율: `1 0.5`, `2 0.5`, `Name: proportion, dtype: float64` |

!!! warn "value_counts 결과에서 값 꺼내기"
    ```python
    c = df['club'].value_counts()
    print(c.index[0], c.iloc[0])     # phys 3
    ```

    - **가장 많은 값의 이름** → `c.index[0]` (`'phys'`)
    - **그 개수** → `c.iloc[0]` 또는 `c['phys']` (`3`)
    - `c[0]`처럼 쓰는 건 헷갈리니 위치는 꼭 `iloc`!

## 4. 행·열 꺼내기 — [] · iloc · loc

```
              iloc 열 번호 →   0      1      2      3      4
                loc 열 이름 → name   club  grade  score  time
 iloc 행 번호 / loc 인덱스
        0  /  0              Jiho   phys    1    88.0   12.5
        1  /  1              Sora   chem    2    75.0    NaN
        2  /  2              Minu   phys    1    92.0   10.0
        3  /  3              Yuna   bio     2     NaN   14.0
```

!!! mem "iloc vs loc — 끝 포함 여부가 다르다!"
    | | **iloc** | **loc** |
    |---|---|---|
    | 무엇으로? | **위치 번호** (0부터, integer location) | **인덱스 이름 · 열 이름** (label) |
    | 슬라이스 끝 | ==**미포함**== (파이썬 리스트처럼) | ==**포함**== |
    | 예 | `df.iloc[1:3, 0:2]` → 1·2행, 0·1열 | `df.loc[1:3, 'name':'grade']` → 1·2·3행, name~grade |
    | 조건으로 고르기 | ✗ | ✓ `df.loc[조건, 열]` |

```python
print(df.iloc[1:3, 0:2])
print(df.loc[1:3, 'name':'grade'])
```
```
   name  club              name  club  grade
1  Sora  chem           1  Sora  chem      2
2  Minu  phys           2  Minu  phys      1
                        3  Yuna   bio      2
```
같은 `1:3`인데 **iloc은 2행, loc은 3행!**

```python
print(df.iloc[2])                     # 행 하나 → Series (세로로 출력)
```
```
name     Minu
club     phys
grade       1
score    92.0
time     10.0
Name: 2, dtype: object
```
- 행 하나를 뽑으면 **열 이름이 인덱스**가 되는 Series로 **세로** 출력. `Name: 2`는 그 행의 인덱스.
- 글자·정수·실수가 섞였으니 dtype은 **object**.

```python
print(df.loc[df['club'] == 'phys', ['name', 'score']])   # 조건 + 열 고르기
print(df.iloc[-1, 3], df.loc[0, 'time'])                 # 70.0 12.5
```
```
   name  score
0  Jiho   88.0
2  Minu   92.0
5  Hari   70.0
```
조건으로 고르면 **원래 인덱스(0, 2, 5)가 그대로** 남아요. 0, 1, 2로 다시 매겨지지 않아요(다시 매기는 reset_index는 ⑥일차).

!!! warn "인덱스가 0부터가 아닐 때 — 진짜 시험 함정"
    ```python
    df = pd.DataFrame({'name': ['A', 'B', 'C', 'D', 'E'],
                       'kor': [70, 85, 60, 95, 80]}, index=[10, 20, 30, 40, 50])
    df.loc[0]      # KeyError: 0     ← 이름이 0인 행은 없음
    df.iloc[5]     # IndexError: single positional indexer is out-of-bounds
                   # ← 위치는 0~4번까지만
    ```

    - **loc** = 이름으로 찾기 → 없는 이름이면 **KeyError**
    - **iloc** = 번호로 찾기 → 범위 밖이면 **IndexError**
    - 정렬·조건 선택 뒤에는 인덱스가 뒤섞여서 **loc[0]이 '첫 행'이 아닐 수 있어요.** 첫 행은 언제나 `iloc[0]`.

!!! warn "🙋 내가 헷갈렸던 것 — 출력은 받아쓰기처럼"
    "출력 쓰기(공백·쉼표·실수 표기)를 정확히 맞추는 것"이 시험 포인트였죠. pandas는 **마지막 줄**에서 많이 틀려요.

    - Series 출력 끝에는 항상 `dtype: ...` 줄이 있어요. name이 있으면 `Name: kg, dtype: int64`처럼 **쉼표로 한 줄**.
    - `value_counts()` 끝줄은 `Name: count, dtype: int64`, `normalize=True`면 `Name: proportion, dtype: float64`.
    - 열에 NaN이 하나라도 있으면 **그 열 전체가 실수**: `88`이 아니라 `88.0`, 합도 `406.0`.
    - `count`는 정수(`5`), `describe()` 안의 count는 실수(`5.000000`).
    - `.values`는 `[30 10 20]`(쉼표 ✗), `.tolist()`는 `[30, 10, 20]`(쉼표 ○).
    - loc 슬라이스는 **끝 포함**, iloc은 **끝 미포함**.

!!! q "확인 문제 (출력을 쓰시오 · 계산기 ✗)"
    1\. 다음 코드의 출력을 쓰시오.
    ```python
    import io
    text = """city,temp,rain
    Busan,14,3
    Seoul,9,
    Jeju,17,5
    Daegu,11,0
    """
    w = pd.read_csv(io.StringIO(text))
    print(w.shape)
    print(w['temp'].dtype, w['rain'].dtype)
    print(w['rain'].sum(), w['rain'].count())
    ```
    (1) 세 줄의 출력을 쓰시오. (2) `w['rain'].mean()`은 2.0인가, 2.666…인가? 이유와 함께 쓰시오.

    2\. 출력을 쓰시오.
    ```python
    p = pd.Series([4, 6, 8], index=['x', 'y', 'z'])
    q = pd.Series([1, 2, 3], index=['z', 'w', 'x'])
    print(p + q)
    print((p - q).dropna().tolist())
    ```

    3\. 출력을 쓰시오.
    ```python
    m = pd.Series(['rock', 'pop', 'rock', 'jazz', 'pop', 'rock'])
    c = m.value_counts()
    print(c)
    print(c.index[0], c.iloc[-1], len(c))
    ```

    4\. 아래 `df`에 대해 출력을 쓰시오.
    ```python
    df = pd.DataFrame({'name': ['A', 'B', 'C', 'D', 'E'],
                       'kor':  [70, 85, 60, 95, 80],
                       'sci':  [90, 75, 88, 65, 99]}, index=[10, 20, 30, 40, 50])
    print(df.iloc[1:3])
    print(df.loc[20:40, 'kor'])
    print(df.loc[30, 'name'], df.loc[df['sci'] >= 88, 'name'].tolist())
    ```

    5\. `lab.csv`(본문 1번)를 `df`로 읽었을 때, 옳은 것을 **모두** 고르시오.
    ① `df.describe()`에는 name, club 열도 나온다.
    ② `df['score'].mean()`은 406을 6으로 나눈 값이다.
    ③ `df.info()`에서 score의 Non-Null Count는 5이다.
    ④ `df['grade'].dtype`은 int64이다.
    ⑤ `df[['score']]`의 type은 Series이다.

    6\. 다음 중 **옳지 않은** 것을 모두 고르시오.
    ① `df.iloc[0:2]`와 `df.loc[0:2]`는 인덱스가 0, 1, 2, …일 때도 행 수가 다르다.
    ② 인덱스가 10, 20, 30인 DataFrame에서 `df.loc[0]`은 첫 행을 꺼낸다.
    ③ `pd.Series([1, 2]) + pd.Series([1, 2], index=[1, 2])`의 결과는 NaN이 없고 dtype이 int64이다.
    ④ `s.value_counts()`는 기본적으로 NaN의 개수도 함께 센다.
    ⑤ `print(df.info())`를 실행하면 마지막에 `None`이 출력된다.

    7\. [서답형] `lab.csv`를 읽은 `df`에서 다음을 구하는 코드를 **한 줄씩** 쓰고, 그 출력도 쓰시오.
    (1) 동아리(club)가 `'phys'`인 학생들의 score 평균 (loc 사용)
    (2) 가장 많은 동아리의 **이름** (value_counts 사용)
    (3) score의 결측 개수

<!--ANSWERS-->

## 정답과 풀이

**1.** (1) `(4, 3)` / `int64 float64` / `8.0 3`

(2) **2.666…** (`2.6666666666666665`). mean은 **NaN을 빼고** 3개로 나눠요: (3 + 5 + 0) / 3 = 8 / 3. 4로 나누면 2.0이지만 그건 NaN을 0으로 채운 경우예요(⑥일차 fillna 함정과 연결).

- shape은 헤더를 뺀 **데이터 4행**, 열 3개.
- temp는 빈칸이 없어 int64, rain은 Seoul이 빈칸이라 **float64** → 합도 `8.0`(실수), count는 정수 `3`.

**2.** 
```
w    NaN
x    7.0
y    NaN
z    9.0
dtype: float64
[1.0, 7.0]
```

- x: 4 + 3 = 7, z: 8 + 1 = 9. w(q에만), y(p에만)는 짝이 없어 NaN. 인덱스는 **합집합을 정렬** → w, x, y, z.
- NaN이 섞였으니 float64 → `7.0`. `p - q`: x는 4 − 3 = 1, z는 8 − 1 = 7 → dropna 후 리스트 `[1.0, 7.0]` (정렬 순서 x, z).

**3.** 
```
rock    3
pop     2
jazz    1
Name: count, dtype: int64
rock 1 3
```

- 이름 없는 Series라 **맨 윗줄(열 이름) 없음**. 많은 순 정렬.
- `c.index[0]` = 가장 많은 값 `rock`, `c.iloc[-1]` = 마지막(가장 적은) 개수 `1`, `len(c)` = 서로 다른 값 3종.

**4.** 
```
   name  kor  sci
20    B   85   75
30    C   60   88
20    85
30    60
40    95
Name: kor, dtype: int64
C ['A', 'C', 'E']
```

- `iloc[1:3]` = **1·2번째 위치**(끝 미포함) → 인덱스 20, 30. 인덱스 이름은 그대로 출력돼요.
- `loc[20:40, 'kor']` = 이름 20~40 **끝 포함** → 3행. 열 하나라 Series → `Name: kor`.
- sci ≥ 88: A(90), C(88 — 이상이라 포함), E(99).

**5.** **③, ④**

- ① ✗: describe는 **숫자 열만**(grade, score, time).
- ② ✗: NaN을 뺀 **5**로 나눠요 → 406 / 5 = 81.2.
- ③ ○: 6명 중 Yuna의 score가 비어 5.
- ④ ○: grade는 빈칸이 없는 정수 열.
- ⑤ ✗: 대괄호 **두 겹** `[['score']]`는 **DataFrame**. 한 겹 `['score']`가 Series.

**6.** **②, ③, ④**

- ① ○ (옳음): iloc[0:2]는 0·1 → 2행, loc[0:2]는 0·1·2 → **3행**.
- ② ✗: loc은 **이름**으로 찾아요. 이름이 0인 행이 없으니 **KeyError**. 첫 행은 `iloc[0]`.
- ③ ✗: 왼쪽 인덱스 0, 1 / 오른쪽 1, 2. 짝이 맞는 건 이름 1뿐(2 + 1 = 3) → 결과 `0 NaN`, `1 3.0`, `2 NaN`, `dtype: float64`. NaN이 2개 생기고 **float64**예요.
- ④ ✗: 기본은 NaN을 **세지 않아요**. 세려면 `dropna=False`.
- ⑤ ○ (옳음): info()는 스스로 출력하고 None을 반환 → print가 None을 한 줄 더 찍어요.

**7.** (1) `df.loc[df['club'] == 'phys', 'score'].mean()` → `83.33333333333333` ((88 + 92 + 70) / 3 = 250 / 3)

(2) `df['club'].value_counts().index[0]` → `phys`

(3) `df['score'].isna().sum()` → `1`

- (1)에서 `df.loc[조건, '열']` 순서: **행 조건이 먼저, 열이 나중**. `df[df['club'] == 'phys']['score'].mean()`도 같은 값이지만 문제 조건(loc 사용)을 지켜야 해요.
- (2)는 `.iloc[0]`을 쓰면 이름이 아니라 개수 `3`이 나와요 → 조건 위반.

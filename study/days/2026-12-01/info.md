---
title: 파이썬 기초 · 리스트 · 반복문 · 조건문 · 함수 · 출력 규칙
part: 데이터과학 2회 고사 1~2번 유형 (코드 추적·출력 쓰기)
---

!!! tip "정보 9일 계획"
    ① 오늘: 파이썬 기초 → ② NumPy 배열·reshape → ③ 인덱싱(팬시·불리언) → ④ 결합·브로드캐스팅·axis → ⑤ pandas Series → ⑥ DataFrame·groupby → ⑦ matplotlib → ⑧ seaborn·정직한 그래프 → ⑨ 총정리(12/9)
    사이트의 **정보 공부방**(출력 예측 자동 채점 · NumPy 무한 연습)과 같이 쓰면 효과가 두 배예요. 아래 모든 출력은 실제로 실행한 결과예요.

## 0. 출력 쓰기 규칙 (시험 내내 쓰임)

!!! mem "받아쓰기처럼 정확하게"
    1. `print(a, b)` → 값 사이에 **공백 한 칸**
    2. 리스트 출력은 **쉼표 + 공백**: `[1, 2, 3]` / NumPy 배열은 **쉼표 없음**: `[1 2 3]`
    3. `/` 나눗셈은 **항상 실수**: `6 / 2` → `3.0` / 몫 `//`, 나머지 `%`는 정수끼리면 정수
    4. 문자열 리스트는 따옴표까지: `['a', 'b']`
    5. `print(..., end=' ')` → 줄을 바꾸지 않고 끝에 공백

## 1. 리스트: 0번부터 시작하는 칸들

```python
a = [3, 8, 1, 6, 4]
print(a[0], a[-1], a[-2])   # 3 4 6
print(a[1:3], a[:2], a[3:]) # [8, 1] [3, 8] [6, 4]
print(a[::2])               # [3, 1, 4]
print(len(a))               # 5
a.append(9)
print(a)                    # [3, 8, 1, 6, 4, 9]
```

!!! key "슬라이싱 a[i:j]"
    "**i부터 j 직전까지**", 개수는 **j − i개**예요. `a[1:3]` → 1번, 2번 (2개)
    `a[::2]`는 0번부터 **두 칸씩 건너뛰며**, `a[::-1]`은 **거꾸로**예요.
    음수 인덱스 `-1`은 맨 뒤, `-2`는 뒤에서 두 번째예요.

!!! warn "리스트 연산 ≠ 배열 연산"
    ```python
    a = [1, 2, 3]
    print(a + [4, 5], a * 2)   # [1, 2, 3, 4, 5] [1, 2, 3, 1, 2, 3]
    ```
    리스트의 `+`는 **이어 붙이기**, `* 2`는 **반복**이에요. NumPy 배열은 **원소마다 계산**해요(2일차).

### 2차원 리스트 = 표

```python
arr = [[2, 7], [5, 1], [3, 4]]
print(arr[1])          # [5, 1]  ← 1번 줄 통째로
print(arr[1][0])       # 5       ← 1번 줄의 0번 칸
print(len(arr), len(arr[0]))   # 3 2  ← 줄 수, 한 줄의 칸 수
```

## 2. for 반복문과 누적 패턴

```python
total = 0                  # ① 바구니 비우기
for n in [4, 7, 1]:
    total += n             # ② 하나씩 담기 (total = total + n)
print(total)               # 12

for i in range(1, 10, 3):  # range(시작, 끝, 간격) — 끝은 포함 ✗
    print(i, end=' ')      # 1 4 7
```

!!! ex "열 합 구하기 (작년 기출 유형)"
    ```python
    arr = [[2, 7], [5, 1], [3, 4]]
    col = []
    for j in range(2):        # 바깥: 열 번호
        s = 0                 # ★ 열마다 0으로 초기화
        for i in range(3):    # 안쪽: 행 번호
            s += arr[i][j]
        col.append(s)
    print(col)                # [10, 12]
    ```

| j | 더하는 칸 | s |
|---|---|---|
| 0 | arr[0][0] + arr[1][0] + arr[2][0] | 2 + 5 + 3 = **10** |
| 1 | arr[0][1] + arr[1][1] + arr[2][1] | 7 + 1 + 4 = **12** |

!!! warn "초기화 위치 함정"
    `s = 0`이 **바깥 for 밖**에 있으면 열이 바뀌어도 리셋되지 않아요. 그러면 `[10, 22]`가 출력돼요.
    출력 문제에서는 **초기화 줄의 들여쓰기**를 꼭 확인하세요.

## 3. 조건문 · while · continue · break

```python
res = []
num = 1
while len(res) < 4:
    if num % 3 == 0:      # 3의 배수일 때만
        res.append(num)
    num += 1
print(res, num)           # [3, 6, 9, 12] 13
```

!!! warn "마지막 값 함정 (num은 12가 아니라 13)"
    12를 넣은 **뒤에도 같은 반복 안의** `num += 1`이 실행돼요. 그다음 while 조건을 검사할 때 멈춰요.
    추적표를 그려서 **"검사 시점의 값"과 "증가 후 값"**을 구분하세요.

```python
total = 0
for i in range(1, 8):
    if i % 2 == 0:
        continue          # 짝수면 아래를 건너뛰고 다음 반복
    if i > 5:
        break             # 5보다 크면 반복 자체를 끝냄
    total += i
print(total)              # 1 + 3 + 5 = 9
```

## 4. 함수와 중앙값 (NumPy median의 원리)

```python
def cal(vals):
    arr = sorted(vals)            # 정렬한 새 리스트
    n = len(arr)
    if n % 2 == 1:
        return arr[n // 2]        # 홀수 개: 가운데
    return (arr[n//2 - 1] + arr[n//2]) / 2   # 짝수 개: 가운데 두 값의 평균

print(cal([7, 2, 9]), cal([4, 1, 8, 6]))      # 7 5.0
```

!!! key "왜 5가 아니라 5.0?"
    짝수 개일 때 `/ 2`를 하니까 **실수**가 돼요. 이 함수가 구하는 통계량은 **중앙값**이고, NumPy로는 `np.median(arr)` 한 줄이에요.
    `sorted(vals)`는 원본을 바꾸지 않고 정렬된 **새 리스트**를 돌려줘요. `vals.sort()`는 원본을 바꾸고 `None`을 반환해요.

## 5. 리스트 컴프리헨션 · 딕셔너리

```python
words = ['apple', 'kiwi', 'banana']
print([len(w) for w in words])                 # [5, 4, 6]
print([w for w in words if len(w) > 4])        # ['apple', 'banana']

d = {'a': 3, 'b': 5}
d['c'] = 1
for k in d:
    print(k, d[k])     # a 3 / b 5 / c 1 (한 줄씩)
print(len(d))          # 3
```

!!! q "확인 문제 (출력을 쓰시오)"
    1\.
    ```python
    a = [10, 20, 30, 40, 50]
    print(a[1:4], a[-3], len(a[::2]))
    ```
    2\.
    ```python
    scores = [[78, 92, 85], [66, 88, 95]]
    high = []
    for row in scores:
        for s in row:
            if s >= 85:
                high.append(s)
    print(high, len(high))
    ```
    3\.
    ```python
    res = []
    n = 1
    while len(res) < 3:
        if n % 4 == 0:
            res.append(n)
        n += 1
    print(res, n)
    ```
    4\.
    ```python
    nums = [7, 3, 8, 1]
    print(max(nums), sum(nums) / len(nums), sorted(nums)[1])
    ```
    5\. 다음 코드의 빈칸에 들어갈 식을 쓰시오. (리스트에서 짝수만 골라 제곱하기)
    ```python
    a = [1, 2, 3, 4]
    print([ ______ for x in a if x % 2 == 0])   # [4, 16]
    ```

<!--ANSWERS-->

## 정답과 풀이

1. `[20, 30, 40] 30 3` — `a[1:4]`는 1~3번, `a[-3]`은 뒤에서 세 번째(30), `a[::2]`는 [10, 30, 50]이라 길이 3이에요.
2. `[92, 85, 88, 95] 4` — 85 **이상**이므로 85도 들어가요.
3. `[4, 8, 12] 13` — 12를 담은 뒤에도 `n += 1`이 실행돼요.
4. `8 4.75 3` — 19 / 4 = 4.75, 정렬하면 [1, 3, 7, 8]이라 1번 칸은 3이에요.
5. `x ** 2` (또는 `x * x`)

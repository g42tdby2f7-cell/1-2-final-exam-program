# 정보 시험범위 우선순위 (2026-12-02 정리)

전체 범위: Matplotlib PPT, Seaborn PPT, numpy-lab(https://yakimbss26.github.io/numpy-lab/), pandas-lab(https://yakimbss26.github.io/pandas-lab/).
원본 소스: GitHub yakimbss26/numpy-lab (numpy.md), yakimbss26/pandas-lab (pandas.md, docs/정정표*.md).
사용자는 벼락치기 중 → 시험에 나올 가능성 높은 것부터.

## 1순위 (쌤 수업·과제에 직접 나옴) — 보충 학습지 src/info/sup 에 수록
- loc/iloc, read_csv·head·info·describe, sort_values·value_counts().head·reset_index
- 뷰와 사본(np.copy, 쌤 '얇은 복사' PDF), pandas 연쇄 할당·Copy-on-Write·inplace 함정
- np.where·all·any·NaN(isnan, nan==nan False)·inf
- std·var·argmax(axis=1)·cumsum·sqrt·astype(int) 버림·np.round, loadtxt·관절염 과제
- apply·map·lambda, get_category의 NaN→else 함정
- replace·to_numeric(errors='coerce')·범주 정리(strip, USA/United States)
- corr(numeric_only=True)+heatmap(annot=True)
- 기온 전처리: str.strip(탭), 빈 행 제거, split(expand), to_datetime·.dt, 글자 연도 비교 함정
- `*` vs `@`·전치 .T, np.random(rand/randn/randint/normal/choice/seed)·linspace·zeros/eye
- EDA 7단계(불러오기→정제→단일 변수→관계→시계열/그룹→시각화→통찰), 결측을 0으로 채우면 합계 그대로·평균 변화

## 2순위 (PPT — 시각화 노트 docs/info/viz 에 있음, 학습지엔 부족)
- Matplotlib: pie(autopct, startangle), barh, plt.boxplot(labels), linestyle·color·grid, koreanize, 함수 그래프(math.radians, tan+ylim, linspace), x·y 길이 다르면 ValueError, dict.get(과목, 0) 과제
- Seaborn: lineplot, pointplot, violin/strip/swarm, scatter/jointplot(kind), histplot/kde/rug(distplot→histplot(kde=True)), regplot/lmplot(col_wrap), pairplot, FacetGrid, relplot/catplot, errorbar(ci→errorbar), 겹쳐 그리기
- plt.figure() 두 번 → 그림 두 장, figure(3)의 3은 그림 번호

## 3순위 (짧게만)
- rename·set_index, concat·merge, melt·pivot_table, fillna('0'), 정직한 그래프 나머지(결측 계곡, 피라미드 음수 눈금)

## 생략 가능
- linalg·노름·유클리드 거리, nbytes·int8 오버플로, np.save, split, 노트북 실행 순서
- 머신러닝(선형회귀): 수업에서 했는지 확인 전까지 보류

import io, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'NotoSansCJK-Regular' in f or 'NotoSansCJK-Bold' in f:
        fm.fontManager.addfont(f)
BG, CARD, TX, MU, LN = '#1b1f28', '#1b1f28', '#e8eaf0', '#97a0b3', '#3a4152'
B, G, O, P, V, Y = '#5ab0ff', '#4fd18b', '#ffad5a', '#ff6b8b', '#b58cff', '#ffd75e'
plt.rcParams.update({'font.family': 'Noto Sans CJK JP', 'axes.unicode_minus': False, 'svg.fonttype': 'path',
    'figure.facecolor': BG, 'axes.facecolor': BG, 'axes.edgecolor': MU, 'axes.labelcolor': TX, 'text.color': TX,
    'xtick.color': MU, 'ytick.color': MU, 'axes.titlecolor': TX, 'font.size': 10, 'axes.titlesize': 11,
    'grid.color': LN, 'legend.facecolor': BG, 'legend.edgecolor': LN})
for fam in ['Noto Sans CJK KR', 'Noto Sans CJK JP']:
    try:
        fm.findfont(fam, fallback_to_default=False); plt.rcParams['font.family'] = fam; break
    except Exception: pass

def svg(fig):
    b = io.StringIO(); fig.savefig(b, format='svg', bbox_inches='tight', facecolor=BG); plt.close(fig)
    t = b.getvalue(); t = t[t.find('<svg'):]
    import re
    t = re.sub(r'<svg([^>]*?) width="[^"]*" height="[^"]*"', r'<svg\1', t, count=1)
    return t.replace('<svg', '<svg style="width:100%;display:block;margin:0 auto"', 1)

def f_chart4():
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.2))
    yr = [2019, 2020, 2021, 2022, 2023]; t = [14.9, 15.2, 15.6, 15.1, 15.9]
    ax[0, 0].plot(yr, t, marker='o', color=B); ax[0, 0].set_title("plt.plot  · 시간에 따른 변화"); ax[0, 0].set_xticks(yr)
    ax[0, 0].set_ylabel('기온(℃)')
    ax[0, 1].bar(['1반', '2반', '3반', '4반'], [78, 85, 81, 74], color=O); ax[0, 1].set_title("plt.bar  · 범주끼리 비교"); ax[0, 1].set_ylabel('평균 점수(점)')
    rng = np.random.default_rng(3); h = rng.normal(168, 6, 60); w = 0.9 * (h - 100) + rng.normal(0, 5, 60)
    ax[1, 0].scatter(h, w, s=14, color=G); ax[1, 0].set_title("plt.scatter  · 두 수치의 관계"); ax[1, 0].set_xlabel('키(cm)'); ax[1, 0].set_ylabel('몸무게(kg)')
    sc = np.clip(rng.normal(70, 12, 120), 20, 100)
    ax[1, 1].hist(sc, bins=8, color=V, edgecolor=BG); ax[1, 1].set_title("plt.hist(bins=8)  · 분포"); ax[1, 1].set_xlabel('점수(점)'); ax[1, 1].set_ylabel('학생 수(명)')
    for a in ax.flat:
        a.spines[['top', 'right']].set_visible(False)
    fig.tight_layout(h_pad=1.6)
    return svg(fig)

def book_df():
    rng = np.random.default_rng(7)
    g = rng.choice(['소설', '과학', '역사'], 90, p=[.45, .3, .25])
    reg = rng.choice(['국내', '해외'], 90)
    base = {'소설': 14, '과학': 9, '역사': 7}
    loan = np.array([max(0, rng.normal(base[x], 3.5)) for x in g]).round()
    loan[3] = 34; loan[10] = 29
    return pd.DataFrame({'장르': g, '지역': reg, '대출': loan})

def f_sns():
    df = book_df(); order = ['소설', '과학', '역사']
    fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.6))
    sns.countplot(data=df, x='장르', order=order, ax=ax[0, 0], color=B); ax[0, 0].set_title("countplot(x='장르')  · 개수 세기")
    ax[0, 0].set_ylabel('책 수(권)')
    sns.barplot(data=df, x='장르', y='대출', hue='지역', order=order, ax=ax[0, 1], palette=[O, G], err_kws={'color': TX, 'linewidth': 1.2})
    ax[0, 1].set_title("barplot(..., hue='지역')  · 평균 + 오차 막대"); ax[0, 1].set_ylabel('평균 대출(회)')
    sns.boxplot(data=df, x='장르', y='대출', order=order, ax=ax[1, 0], color=V,
                boxprops={'edgecolor': TX}, whiskerprops={'color': TX}, capprops={'color': TX}, medianprops={'color': Y, 'linewidth': 2},
                flierprops={'markeredgecolor': P, 'marker': 'o'})
    ax[1, 0].set_title("boxplot  · 중앙값·사분위·이상치"); ax[1, 0].set_ylabel('대출(회)')
    sns.boxenplot(data=df, x='장르', y='대출', order=order, ax=ax[1, 1], color=B, k_depth='full', line_kws={'color': Y})
    ax[1, 1].set_title("boxenplot(k_depth='full')  · 여러 층"); ax[1, 1].set_ylabel('대출(회)')
    for a in ax.flat:
        a.spines[['top', 'right']].set_visible(False); a.set_xlabel('장르')
    leg = ax[0, 1].get_legend(); leg.set_title('지역')
    fig.tight_layout(h_pad=1.6)
    return svg(fig)

def f_box():
    d = [2, 4, 4, 5, 7, 9, 30]
    fig, ax = plt.subplots(figsize=(7, 2.7))
    ax.boxplot(d, vert=False, widths=.45, patch_artist=True,
               boxprops={'facecolor': '#2a3550', 'edgecolor': TX}, whiskerprops={'color': TX}, capprops={'color': TX},
               medianprops={'color': Y, 'linewidth': 2.4}, flierprops={'markeredgecolor': P, 'markerfacecolor': P, 'markersize': 7})
    ax.scatter(d, [0.52] * 7, color=G, s=18, zorder=3)
    ax.text(-0.3, 0.52, '데이터', color=G, fontsize=9, va='center', ha='right')
    def lab(x, tx, ty, t, c, ha='center'):
        ax.annotate(t, (x, 1.24), (tx, ty), ha=ha, va='center', color=c, fontsize=10, arrowprops={'arrowstyle': '-', 'color': c, 'lw': .8})
    lab(4, 3.7, 1.6, 'Q1 = 4', TX, 'right'); lab(5, 5.3, 1.6, '중앙값 = 5', Y, 'left'); lab(8, 8.6, 1.42, 'Q3 = 8', TX, 'left')
    lab(30, 30, 1.5, '이상치 30', P)
    ax.annotate('수염 끝 2', (2, 0.9), (2, 0.7), ha='center', va='center', color=MU, fontsize=9, arrowprops={'arrowstyle': '-', 'color': MU, 'lw': .8})
    ax.annotate('수염 끝 9', (9, 0.9), (9, 0.7), ha='center', va='center', color=MU, fontsize=9, arrowprops={'arrowstyle': '-', 'color': MU, 'lw': .8})
    ax.axvline(14, color=P, ls='--', lw=1); ax.text(14.4, 0.75, '기준선 14 = Q3 + 1.5×IQR', color=P, fontsize=9)
    ax.annotate('', (4, 1.33), (8, 1.33), arrowprops={'arrowstyle': '<->', 'color': O})
    ax.text(6, 1.4, 'IQR = 4', color=O, fontsize=9, ha='center')
    ax.set_yticks([]); ax.set_xticks(range(0, 32, 2)); ax.set_ylim(0.4, 1.75); ax.set_xlim(-2.5, 32); ax.set_xlabel('대출 수(회)')
    ax.spines[['top', 'right', 'left']].set_visible(False)
    return svg(fig)

def f_honest():
    fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.8))
    for a, lo, t, c in [(ax[0], 96, '나쁜 예: y축이 96부터', P), (ax[1], 0, '좋은 예: y축이 0부터', G)]:
        a.bar(['A교', 'B교'], [98, 102], color=[B, O], width=.55)
        a.set_ylim(lo, 104 if lo else 110); a.set_title(t, color=c)
        a.spines[['top', 'right']].set_visible(False)
    ax[0].set_ylabel('?'); ax[1].set_ylabel('하루 평균 방문자 수(명)')
    ax[0].text(0.5, 103, 'B가 A의 3배?!', ha='center', color=P, fontsize=10)
    fig.tight_layout()
    return svg(fig)

def build():
    return {k: f() for k, f in [('f_chart4', f_chart4), ('f_sns', f_sns), ('f_box', f_box), ('f_honest', f_honest)]}

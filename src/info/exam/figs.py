import io, re, numpy as np, matplotlib, warnings
warnings.filterwarnings('ignore')
matplotlib.use('Agg')
import matplotlib.pyplot as plt, seaborn as sns, pandas as pd
from matplotlib.ticker import AutoMinorLocator
plt.rcParams.update({'font.family': 'Noto Sans CJK JP', 'axes.unicode_minus': False, 'svg.fonttype': 'path', 'font.size': 8.5,
                     'xtick.minor.visible': False, 'ytick.minor.visible': True})

def svg(fig):
    b = io.StringIO(); fig.savefig(b, format='svg', bbox_inches='tight'); plt.close(fig)
    t = b.getvalue(); t = t[t.find('<svg'):]
    t = re.sub(r'<svg([^>]*?) width="[^"]*" height="[^"]*"', r'<svg\1', t, count=1)
    return t.replace('<svg', '<svg style="width:100%;display:block"', 1)

def mask(ax, txt):
    ax.add_patch(plt.Rectangle((-.02, -.02), 1.04, 1.04, transform=ax.transAxes, color='#c8c8c8', zorder=10, clip_on=False))
    ax.text(.5, .5, txt, transform=ax.transAxes, ha='center', va='center', fontsize=13, zorder=11, fontweight='bold')
    ax.set_xticks([]); ax.set_yticks([]); ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())

def tag(ax, t):
    ax.set_title(t, loc='left', fontsize=10, fontweight='bold')

def q18():
    x = [1, 2, 3, 4, 5]; y = [3, 5, 2, 6, 4]
    fig = plt.figure(figsize=(7.2, 4.2))
    a1 = plt.subplot(2, 3, 1); plt.plot(x, y, marker='o', linestyle='--', label='A'); plt.legend(); tag(a1, 'ㄱ')
    a3 = plt.subplot(2, 3, 3); plt.bar(x, y); tag(a3, 'ㄴ')
    a4 = plt.subplot(2, 3, 4); plt.barh(x, y); tag(a4, 'ㄷ')
    a5 = plt.subplot(2, 3, 5); plt.pie([40, 30, 30], labels=['가', '나', '다'], autopct='%1.1f%%', startangle=90); mask(a5, '(가)')
    a6 = plt.subplot(2, 3, 6); plt.scatter(x, y); plt.grid(True); tag(a6, 'ㄹ')
    a2 = plt.subplot(2, 3, 2); plt.hist([1, 2, 2, 3, 3, 3, 4, 8], bins=4); tag(a2, 'ㅁ')
    fig.tight_layout(); return svg(fig)

def sdata():
    rng = np.random.default_rng(11)
    n = 60
    ban = np.repeat(['1반', '2반', '3반'], 20)
    sex = np.tile(['남', '여'], 30)
    h = np.round(rng.normal(168, 6, n) + np.where(sex == '남', 4, -4), 1)
    w = np.round((h - 100) * 0.9 + rng.normal(0, 4, n), 1)
    sc = np.clip(np.round(rng.normal(70, 10, n) + np.select([ban == '1반', ban == '2반'], [5, -3], 0)), 30, 100)
    return pd.DataFrame({'반': ban, '성별': sex, '키': h, '몸무게': w, '점수': sc})

def q19():
    d = sdata(); out = []
    specs = [('A', lambda ax: sns.violinplot(data=d, x='반', y='점수', ax=ax)),
             ('B', lambda ax: sns.pointplot(data=d, x='반', y='점수', hue='성별', ax=ax)),
             ('C', lambda ax: sns.histplot(data=d, x='키', kde=True, bins=8, ax=ax)),
             ('D', lambda ax: sns.regplot(data=d, x='키', y='몸무게', ax=ax, scatter_kws={'s': 8})),
             ('E', lambda ax: sns.stripplot(data=d, x='반', y='점수', ax=ax, size=3, jitter=.25)),
             ('F', lambda ax: sns.countplot(data=d, x='반', hue='성별', ax=ax))]
    fig, axs = plt.subplots(2, 3, figsize=(7.4, 4.4))
    for ax, (t, f) in zip(axs.flat, specs):
        f(ax); tag(ax, t); ax.set_xlabel(ax.get_xlabel(), fontsize=8); ax.set_ylabel(ax.get_ylabel(), fontsize=8)
        if ax.get_legend(): ax.legend(fontsize=6, title_fontsize=6, loc='best')
    fig.tight_layout(); return svg(fig)

BOX = [38, 62, 64, 68, 70, 72, 76, 80, 84, 90]
def q19box():
    fig = plt.figure(figsize=(3.4, 2.3))
    ax = plt.gca(); sns.boxplot(y=BOX, ax=ax, width=.35)
    ax.set_ylabel('점수'); ax.set_yticks(range(50, 101, 10)); ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    ax.grid(axis='y', which='both', ls=':', lw=.5)
    fig.tight_layout(); return svg(fig)

def q21bar():
    fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.3))
    for ax, lo, t in [(axs[0], 70, '[그래프 P]'), (axs[1], 0, '[그래프 Q]')]:
        ax.bar(['A 학원', 'B 학원'], [72, 75], color=['#888', '#333'], width=.55)
        ax.set_ylim(lo, 80 if lo else 85); ax.set_title(t, fontsize=9); ax.set_ylabel('평균 점수')
        ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    fig.tight_layout(); return svg(fig)

def q20heat():
    t = pd.DataFrame({'공부시간': [1, 2, 3, 4, 5], '점수': [52, 60, 71, 78, 89], '게임': [9, 7, 6, 3, 1], '수면': [7, 6, 8, 7, 6]})
    c = t.corr().round(2)
    fig = plt.figure(figsize=(3.9, 2.9))
    sns.heatmap(c, annot=True, cmap='coolwarm', vmin=-1, vmax=1, annot_kws={'size': 8})
    fig.tight_layout(); return svg(fig), c

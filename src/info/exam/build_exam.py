import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_info
from lib_info import *
import exam
from exam import QS, NOTICE

PTS = {}
def blocks(n):
    b = QS[n]()
    m = re.search(r'\(총 ([0-9.]+)점\)', b[0]); PTS[n] = float(m.group(1))
    return b

LAYOUT = [  # (왼쪽 단, 오른쪽 단) : 문항 번호 또는 (번호, 시작, 끝) 블록 슬라이스
    ([1], [2]), ([3], [4]), ([5], [6]), ([7], [8]), ([9], [10]), ([11], [12]), ([13], [14]), ([15], [16]),
    ([17], [20]), ([(18, 0, 5)], [(18, 5, None)]), ([(19, 0, 4)], [(19, 4, None)]), ([(21, 0, 6)], [(21, 6, None)]),
]

def pages():
    P = []
    cache = {}
    for pi, (Ls, Rs) in enumerate(LAYOUT):
        cols = []
        qs_on_page = []
        for spec in (Ls, Rs):
            col = [NOTICE] if (pi == 0 and spec is Ls) else []
            for it in spec:
                n, a, b = (it, 0, None) if isinstance(it, int) else it
                if n not in cache: cache[n] = blocks(n)
                col += cache[n][a:b]
                if n not in qs_on_page: qs_on_page.append(n)
            cols.append(col)
        cols[1].append(ST([(n, (int(PTS[n]) if PTS[n] == int(PTS[n]) else PTS[n])) for n in qs_on_page]))
        P.append((cols[0], cols[1]))
    return P

E = dict(code='11', tag='정보', subj='데이터과학', date='2026.12.10 (모의·전 범위)', period='2, 3교시', N=21, pages=pages)
out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/exam_out'
os.makedirs(out, exist_ok=True)
for key, nm in [(False, 'q'), (True, 'a')]:
    exam.LOG = []
    PTS.clear()
    h = build(E, key)
    open(f'{out}/exam_{nm}.html', 'w').write(h)
print('total points', sum(PTS.values()))

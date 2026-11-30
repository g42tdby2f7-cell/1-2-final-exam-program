from dg import S, C, MONO, SANS, label
B, G, O, P, V, Y = C['blue'], C['green'], C['orange'], C['pink'], C['purple'], C['yellow']
M = C['mute']
D = {}

# ---------- 1부 ----------
def d_list_index():
    s = S(560, 200)
    a = [3, 8, 1, 6, 4]
    x0, y0, cw = 120, 60, 64
    s.text(60, y0 + 22, 'a =', size=15, font=MONO)
    for j, v in enumerate(a):
        col = B if j in (1, 2) else (O if j == 3 else None)
        s.rect(x0 + j * cw, y0, cw, 44, fill=col or C['cell'], op=.3 if col else 1, stroke=col or C['line'], sw=2 if col else 1.1)
        s.text(x0 + j * cw + cw / 2, y0 + 22, v, size=17, font=MONO, weight='700' if col else '400')
        s.text(x0 + j * cw + cw / 2, y0 - 16, j, size=13, font=MONO, col=G)
        s.text(x0 + j * cw + cw / 2, y0 + 62, j - 5, size=13, font=MONO, col=P)
    s.text(x0 - 14, y0 - 16, '앞에서', size=11, col=G, anchor='end')
    s.text(x0 - 14, y0 + 62, '뒤에서', size=11, col=P, anchor='end')
    # bracket for slice 1:3
    s.path(f'M{x0+cw},{y0+90} L{x0+cw},{y0+98} L{x0+3*cw},{y0+98} L{x0+3*cw},{y0+90}', col=B, sw=2)
    s.text(x0 + 2 * cw, y0 + 112, 'a[1:3] → [8, 1]  (3번은 빠짐)', size=12, col=B)
    s.text(x0 + 3.5 * cw + 120, y0 + 22, '← a[-2] = 6', size=12, col=O, anchor='start')
    return s.svg(560)

def d_2dlist():
    s = S(560, 200)
    arr = [[2, 7], [5, 1], [3, 4]]
    x0, y0 = 120, 50
    s.grid(x0, y0, arr, cs=40, rlab=['i=0', 'i=1', 'i=2'], clab=['j=0', 'j=1'], hl={(0, 0): B, (1, 0): B, (2, 0): B})
    s.text(x0 + 40, y0 + 140, '10', size=16, font=MONO, col=B, weight='700')
    s.text(x0 + 120, y0 + 140, '12', size=16, font=MONO, col=G, weight='700')
    s.line(x0 + 20, y0 + 122, x0 + 20, y0 + 132, col=B)
    s.text(x0 - 60, y0 + 140, '열 합 →', size=12, col=M)
    s.text(330, 70, 'arr[1][0] = 5', size=14, font=MONO, anchor='start', col=B)
    s.text(330, 96, '1번 줄(행)의 0번 칸(열)', size=12, anchor='start', col=M)
    s.text(330, 130, '바깥 for가 j → 열마다 한 번', size=12, anchor='start', col=M)
    s.text(330, 152, '안쪽 for가 i → 위에서 아래로 더함', size=12, anchor='start', col=M)
    return s.svg(560)

# ---------- 2부 ----------
def d_arange():
    s = S(600, 120)
    x0, y0 = 40, 55
    xs = lambda v: x0 + (v - 2) * 27
    s.line(xs(2), y0, xs(21), y0, col=M, sw=1.4, arrow=True)
    for v in range(2, 21):
        s.line(xs(v), y0 - 4, xs(v), y0 + 4, col=C['line'])
    for k, v in enumerate([3, 7, 11, 15, 19]):
        s.raw(f'<circle cx="{xs(v)}" cy="{y0}" r="8" fill="{B}"/>')
        s.text(xs(v), y0 + 24, v, size=13, font=MONO, col=B, weight='700')
        if k < 4:
            s.path(f'M{xs(v)+4},{y0-12} Q{xs(v+2)},{y0-36} {xs(v+4)-4},{y0-12}', col=G, sw=1.4, arrow=True)
            s.text(xs(v + 2), y0 - 36, '+4', size=11, col=G)
    s.raw(f'<circle cx="{xs(20)}" cy="{y0}" r="7" fill="none" stroke="{P}" stroke-width="2"/>')
    s.text(xs(20), y0 + 24, '20', size=13, font=MONO, col=P)
    s.text(xs(20), y0 + 42, '끝값은 안 들어감', size=11, col=P)
    return s.svg(600)

def d_reshape():
    s = S(640, 225)
    cols = [B, G, O]
    x0, y0 = 20, 40
    for k in range(12):
        s.rect(x0 + k * 32, y0, 32, 32, fill=cols[k // 4], op=.28, stroke=cols[k // 4])
        s.text(x0 + k * 32 + 16, y0 + 16, k + 1, size=13, font=MONO)
    s.text(x0, y0 - 16, 'np.arange(1, 13)   shape (12,)', size=12, anchor='start', col=M, font=MONO)
    s.line(x0 + 190, y0 + 42, x0 + 190, y0 + 66, col=M, arrow=True)
    s.text(x0 + 200, y0 + 54, '.reshape(3, 4)  — 4개씩 끊어서 줄 바꿈', size=12, anchor='start', col=Y, font=MONO)
    arr = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    gx, gy = 130, 112
    hl = {(i, j): cols[i] for i in range(3) for j in range(4)}
    s.grid(gx, gy, arr, cs=32, hl=hl)
    s.text(gx + 160, gy + 48, 'shape (3, 4)', size=13, col=M, font=MONO, anchor='start')
    s.text(gx + 160, gy + 72, '원소 수 3×4 = 12 ✓', size=12, col=G, anchor='start')
    s.text(gx + 340, gy + 30, 'flatten()은', size=12, col=M, anchor='start')
    s.text(gx + 340, gy + 50, '이걸 다시 한 줄로', size=12, col=M, anchor='start')
    return s.svg(640)

Z = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
def d_index4():
    s = S(680, 210)
    specs = [('z[1]', {(1, j): B for j in range(4)}, '[5 6 7 8]'),
             ('z[:, 2]', {(i, 2): G for i in range(3)}, '[ 3  7 11]'),
             ('z[-1, 1:3]', {(2, 1): O, (2, 2): O}, '[10 11]'),
             ('z[1:3, 2:4]', {(1, 2): V, (1, 3): V, (2, 2): V, (2, 3): V}, '2×2 배열')]
    for k, (t, hl, r) in enumerate(specs):
        x = 30 + k * 165
        s.text(x + 56, 22, t, size=13, font=MONO, col=Y)
        s.grid(x, 46, Z, cs=28, hl=hl, fs=12, rlab=['0', '1', '2'] if k == 0 else None, clab=['0', '1', '2', '3'])
        s.text(x + 56, 150, '→ ' + r, size=12, font=MONO, col=list(hl.values())[0])
    s.text(340, 190, '쉼표 앞은 행, 뒤는 열.  :는 "전부",  a:b는 a부터 b-1까지', size=12, col=M)
    return s.svg(680)

ARR = [[12, 7, 19, 3], [4, 22, 8, 10], [17, 13, 9, 21]]
def d_fancy():
    s = S(680, 265)
    x1, y = 60, 60
    s.text(x1 + 70, 22, 'arr[[0, 2], [1, 3]]', size=13, font=MONO, col=Y)
    s.grid(x1, y, ARR, cs=34, hl={(0, 1): B, (2, 3): O}, rlab=['0', '1', '2'], clab=['0', '1', '2', '3'], fs=13)
    s.text(x1 + 70, y + 125, '행 [0, 2]', size=12, font=MONO, col=M)
    s.text(x1 + 70, y + 143, '열 [1, 3]', size=12, font=MONO, col=M)
    s.text(x1 + 70, y + 165, '세로로 짝: (0,1) (2,3) → [ 7 21]', size=12, col=G)
    x2 = 390
    s.text(x2 + 70, 22, 'arr[[0, 2]][:, [1, 3]]', size=13, font=MONO, col=Y)
    s.grid(x2, y, ARR, cs=34, hl={(0, 1): V, (0, 3): V, (2, 1): V, (2, 3): V}, rlab=['0', '1', '2'], clab=['0', '1', '2', '3'], fs=13,
           dim={(1, j) for j in range(4)})
    s.text(x2 + 70, y + 125, '① 0·2행만 남기고', size=12, col=M)
    s.text(x2 + 70, y + 143, '② 그중 1·3열', size=12, col=M)
    s.text(x2 + 70, y + 165, '→ [[ 7  3]  [13 21]]  (2×2)', size=12, col=G, font=MONO)
    s.text(340, 250, '대괄호 안에 리스트가 두 개 나란히 = 좌표 짝.  대괄호를 두 번 = 사각형', size=12, col=P)
    return s.svg(680)

def d_bool():
    s = S(640, 170)
    hl = {(i, j): P for i in range(3) for j in range(4) if ARR[i][j] > 15}
    s.text(130, 18, 'arr > 15  (참인 칸 표시)', size=12, col=Y)
    s.grid(60, 40, ARR, cs=34, hl=hl, fs=13)
    s.line(220, 90, 290, 90, col=M, arrow=True)
    s.text(255, 74, '행 순서대로', size=11, col=M)
    s.text(255, 108, '꺼내기', size=11, col=M)
    vals = [19, 22, 17, 21]
    for k, v in enumerate(vals):
        s.rect(310 + k * 40, 73, 40, 34, fill=P, op=.3, stroke=P)
        s.text(330 + k * 40, 90, v, size=14, font=MONO, weight='700')
    s.text(390, 130, 'arr[arr > 15] → [19 22 17 21]', size=12, font=MONO, col=P)
    return s.svg(640)

def d_axis():
    s = S(680, 290)
    m = [[1, 5, 3], [4, 2, 6]]
    x, y = 70, 60
    s.text(x + 60, 22, 'axis=0 : 세로로 ↓ 묶기', size=13, col=B)
    s.grid(x, y, m, cs=40, fs=15)
    for j in range(3):
        s.line(x + 20 + j * 40, y + 84, x + 20 + j * 40, y + 110, col=B, arrow=True)
    for j, v in enumerate([5, 7, 9]):
        s.rect(x + j * 40, y + 116, 40, 34, fill=B, op=.3, stroke=B)
        s.text(x + 20 + j * 40, y + 133, v, size=15, font=MONO, weight='700')
    s.text(x + 60, y + 170, 'sum(axis=0) → [5 7 9]', size=12, font=MONO, col=B)
    s.text(x + 60, y + 188, '결과 개수 = 열 개수', size=11, col=M)
    x = 390
    s.text(x + 90, 22, 'axis=1 : 가로로 → 묶기', size=13, col=G)
    s.grid(x, y, m, cs=40, fs=15)
    for i in range(2):
        s.line(x + 126, y + 20 + i * 40, x + 156, y + 20 + i * 40, col=G, arrow=True)
    for i, v in enumerate(['3.', '4.']):
        s.rect(x + 162, y + i * 40 + 3, 46, 34, fill=G, op=.3, stroke=G)
        s.text(x + 185, y + i * 40 + 20, v, size=15, font=MONO, weight='700')
    s.text(x + 100, y + 120, 'mean(axis=1) → [3. 4.]', size=12, font=MONO, col=G)
    s.text(x + 100, y + 138, '결과 개수 = 행 개수', size=11, col=M)
    s.text(340, 274, 'axis를 안 쓰면 전체를 하나로: m.sum() → 21,  np.median(m) → 3.5', size=12, col=M)
    return s.svg(680)

def d_stack():
    s = S(680, 220)
    a, b = [[1, 2], [3, 4]], [[5, 6], [7, 8]]
    s.text(70, 22, 'a', size=13, font=MONO, col=B); s.grid(40, 40, a, cs=30, hl={(i, j): B for i in range(2) for j in range(2)})
    s.text(160, 22, 'b', size=13, font=MONO, col=O); s.grid(130, 40, b, cs=30, hl={(i, j): O for i in range(2) for j in range(2)})
    s.text(70, 125, '둘 다 (2, 2)', size=12, col=M)
    hx = 280
    s.text(hx + 60, 22, 'np.hstack((a, b))  가로로', size=12, font=MONO, col=Y)
    hl = {(i, j): (B if j < 2 else O) for i in range(2) for j in range(4)}
    s.grid(hx, 40, [[1, 2, 5, 6], [3, 4, 7, 8]], cs=30, hl=hl)
    s.text(hx + 60, 118, 'shape (2, 4) · 행 수가 같아야 함', size=11, col=M)
    vx = 540
    s.text(vx + 30, 22, 'np.vstack  세로로', size=12, font=MONO, col=Y)
    hl = {(i, j): (B if i < 2 else O) for i in range(4) for j in range(2)}
    s.grid(vx, 40, [[1, 2], [3, 4], [5, 6], [7, 8]], cs=30, hl=hl)
    s.text(vx + 30, 180, 'shape (4, 2)', size=11, col=M)
    s.text(vx + 30, 198, '열 수가 같아야 함', size=11, col=M)
    s.text(250, 170, '괄호가 두 겹!  np.hstack((a, b))', size=12, col=P)
    s.text(250, 192, 'concatenate((a, b), axis=1) = hstack', size=11, col=M, font=MONO)
    return s.svg(680)

def d_broadcast():
    s = S(680, 330)
    x = [[1, 2, 3], [4, 5, 6]]
    # case 1
    s.text(110, 18, '(2, 3) + (3,)  ✓', size=13, col=G, font=MONO)
    s.grid(20, 36, x, cs=28)
    s.text(115, 64, '+', size=18)
    s.grid(130, 36, [[10, 20, 30], ['', '', '']], cs=28, hl={(0, 0): G, (0, 1): G, (0, 2): G}, fs=11)
    s.grid(130, 64, [[10, 20, 30]], cs=28, dash='4 3', fs=11)
    s.text(172, 106, '↑ 아래로 복사', size=11, col=G)
    # case 2
    s.text(350 + 110, 18, '(2, 3) + (2, 1)  ✓', size=13, col=G, font=MONO)
    s.grid(360, 36, x, cs=28)
    s.text(455, 64, '+', size=18)
    s.grid(470, 36, [[10], [20]], cs=28, hl={(0, 0): B, (1, 0): B}, fs=11)
    s.grid(498, 36, [[10, 10], [20, 20]], cs=28, dash='4 3', fs=11)
    s.text(530, 106, '→ 옆으로 복사', size=11, col=B)
    # case 3
    s.text(110, 150, '(2, 3) + (2,)  ✗ ValueError', size=13, col=P, font=MONO)
    s.grid(20, 168, x, cs=28)
    s.text(115, 196, '+', size=18)
    s.grid(130, 168, [[10, 20]], cs=28, hl={(0, 0): P, (0, 1): P}, fs=11)
    s.text(200, 228, '3칸 줄에 2칸을 못 맞춤', size=11, col=P)
    # rule box
    rx = 360
    s.rect(rx, 150, 300, 150, fill=C['card'], stroke=C['line'], rx=8)
    s.text(rx + 150, 170, '판정법: shape를 오른쪽 끝에 맞춰 세운다', size=12, col=Y)
    rows = [('(2, 3)', '(   3)', '3=3', G), ('(2, 3)', '(   2)', '3≠2', P), ('(2, 3)', '(2, 1)', '3 vs 1', G)]
    for k, (a, b, c, col) in enumerate(rows):
        yy = 200 + k * 30
        s.text(rx + 60, yy, a, size=13, font=MONO)
        s.text(rx + 130, yy, b, size=13, font=MONO)
        s.text(rx + 225, yy, c + (' ✓' if col == G else ' ✗'), size=12, col=col)
    s.text(rx + 150, 288, '각 자리가 같거나, 한쪽이 1이면 OK', size=11, col=M)
    return s.svg(680)

# ---------- 3부 ----------
def d_align():
    s = S(680, 220)
    def ser(x, y, idx, val, col, name):
        s.text(x + 40, y - 18, name, size=13, font=MONO, col=col)
        for k, (i, v) in enumerate(zip(idx, val)):
            s.rect(x, y + k * 30, 30, 30, fill=C['card'], stroke=C['line'])
            s.text(x + 15, y + k * 30 + 15, i, size=12, font=MONO, col=M)
            s.rect(x + 30, y + k * 30, 50, 30, fill=col, op=.25, stroke=col)
            s.text(x + 55, y + k * 30 + 15, v, size=13, font=MONO)
    ser(30, 50, ['p', 'q', 'r'], [3, 5, 2], B, 'a')
    ser(150, 50, ['r', 's', 'q'], [10, 4, 1], O, 'b')
    s.line(250, 95, 300, 95, col=M, arrow=True)
    s.text(275, 78, '인덱스로', size=11, col=M); s.text(275, 112, '줄 맞추기', size=11, col=M)
    hdr = ['인덱스', 'a', 'b', 'a + b']
    rows = [('p', '3', '없음', 'NaN'), ('q', '5', '1', '6.0'), ('r', '2', '10', '12.0'), ('s', '없음', '4', 'NaN')]
    x0, y0 = 320, 30
    ws = [60, 60, 60, 80]
    xx = x0
    for h, w in zip(hdr, ws):
        s.text(xx + w / 2, y0 + 10, h, size=12, col=M); xx += w
    for k, r in enumerate(rows):
        xx = x0
        for c, (v, w) in enumerate(zip(r, ws)):
            nan = (v in ('NaN', '없음'))
            col = P if nan else (G if c == 3 else None)
            s.rect(xx, y0 + 26 + k * 32, w, 32, fill=col or C['cell'], op=.25 if col else 1, stroke=col or C['line'])
            s.text(xx + w / 2, y0 + 42 + k * 32, v, size=13 if v != '없음' else 11, font=MONO, col=P if nan else C['text'])
            xx += w
    s.text(340, 200, '한쪽에만 있는 인덱스 → NaN,  NaN이 생기면 전부 실수(float64)로', size=12, col=Y)
    return s.svg(680)

def d_split():
    s = S(680, 215)
    s.text(110, 20, "'소설-국내-3'", size=15, font=MONO, col=Y)
    s.text(110, 44, ".str.split('-', expand=True)", size=12, font=MONO, col=M)
    parts = [('소설', B), ('국내', G), ('3', O)]
    for k, (t, col) in enumerate(parts):
        s.rect(30 + k * 58, 66, 58, 34, fill=col, op=.28, stroke=col)
        s.text(59 + k * 58, 83, t, size=14)
        s.text(59 + k * 58, 116, f'[{k}]', size=12, font=MONO, col=col)
    s.text(110, 145, "'-'를 가위로 자른다고 생각", size=12, col=M)
    s.text(110, 165, "자른 조각은 0, 1, 2번 열이 됨", size=12, col=M)
    # dataframe
    x0, y0 = 330, 30
    hdr = ['', '0', '1', '2']
    data = [['0', '소설', '국내', '3'], ['1', '과학', '해외', '5'], ['2', '소설', '해외', '4']]
    w = [40, 70, 70, 70]
    cols = [None, B, G, O]
    xx = x0
    for h, ww, c in zip(hdr, w, cols):
        s.text(xx + ww / 2, y0 + 10, h, size=13, font=MONO, col=c or M, weight='700'); xx += ww
    for k, r in enumerate(data):
        xx = x0
        for c, (v, ww) in enumerate(zip(r, w)):
            col = cols[c]
            s.rect(xx, y0 + 24 + k * 32, ww, 32, fill=col or C['card'], op=.18 if col else 1, stroke=C['line'])
            s.text(xx + ww / 2, y0 + 40 + k * 32, v, size=13, col=M if c == 0 else C['text'])
            xx += ww
    s.text(455, 172, "sp[0] → 장르,  sp[2] → 평점", size=12, col=M)
    s.text(455, 196, "평점의 '3'은 숫자가 아니라 글자(object)!", size=12, col=P)
    return s.svg(680)

def d_drop():
    s = S(640, 200)
    x0, y0 = 120, 50
    hdr = ['코드', '대출', '장르']
    w = 80
    for j, h in enumerate(hdr):
        col = G if j == 0 else None
        s.rect(x0 + j * w, y0, w, 30, fill=col or C['card'], op=.3 if col else 1, stroke=col or C['line'])
        s.text(x0 + j * w + w / 2, y0 + 15, h, size=13, weight='700')
    for i in range(3):
        s.text(x0 - 16, y0 + 45 + i * 30, i, size=12, font=MONO, col=M)
        for j in range(3):
            col = G if j == 0 else (B if i == 0 else None)
            s.rect(x0 + j * w, y0 + 30 + i * 30, w, 30, fill=col or C['cell'], op=.18 if col else 1, stroke=C['line'])
    s.line(x0 - 50, y0 + 30, x0 - 50, y0 + 120, col=B, arrow=True)
    s.text(x0 - 70, y0 + 75, 'axis=0', size=12, font=MONO, col=B, anchor='end')
    s.text(x0 - 70, y0 + 93, '행(가로줄)', size=11, col=B, anchor='end')
    s.line(x0, y0 - 18, x0 + 240, y0 - 18, col=G, arrow=True)
    s.text(x0 + 120, y0 - 34, 'axis=1 : 열(세로줄)', size=12, col=G)
    s.text(470, 80, "drop(['코드'], axis=1)", size=12, font=MONO, col=G, anchor='middle')
    s.text(470, 100, '→ 초록 세로줄 삭제', size=11, col=M)
    s.text(470, 130, 'drop([0], axis=0)', size=12, font=MONO, col=B)
    s.text(470, 150, '→ 파란 가로줄 삭제', size=11, col=M)
    s.text(470, 178, 'axis를 안 쓰면 0(행)!', size=12, col=P)
    return s.svg(640)

def d_groupby():
    s = S(700, 275)
    rows = [('소설', 12), ('과학', 7), ('소설', 20), ('과학', 9), ('소설', 16)]
    cl = {'소설': B, '과학': O}
    x0, y0 = 20, 40
    s.text(x0 + 70, 18, '① 원래 표', size=12, col=Y)
    for k, (g, v) in enumerate(rows):
        s.rect(x0, y0 + k * 30, 70, 30, fill=cl[g], op=.25, stroke=cl[g]); s.text(x0 + 35, y0 + 15 + k * 30, g, size=13)
        s.rect(x0 + 70, y0 + k * 30, 60, 30, fill=C['cell'], stroke=C['line']); s.text(x0 + 100, y0 + 15 + k * 30, v, size=13, font=MONO)
    s.line(160, 115, 205, 115, col=M, arrow=True)
    s.text(320, 18, "② 나누기 (split)", size=12, col=Y)
    for gi, (g, vals) in enumerate([('과학', [7, 9]), ('소설', [12, 20, 16])]):
        yy = 40 + gi * 100
        s.rect(220, yy - 6, 210, 30 * len(vals) + 12, fill='none', stroke=cl[g], dash='5 4', rx=8)
        for k, v in enumerate(vals):
            s.rect(232, yy + k * 30, 70, 30, fill=cl[g], op=.25, stroke=cl[g]); s.text(267, yy + 15 + k * 30, g, size=13)
            s.rect(302, yy + k * 30, 60, 30, fill=C['cell'], stroke=C['line']); s.text(332, yy + 15 + k * 30, v, size=13, font=MONO)
        s.text(398, yy + 15 * len(vals), 'mean', size=12, font=MONO, col=G)
    s.line(440, 115, 485, 115, col=M, arrow=True)
    s.text(570, 18, '③ 계산 후 합치기', size=12, col=Y)
    s.text(530, 52, '장르', size=12, col=M)
    for k, (g, v) in enumerate([('과학', '8.0'), ('소설', '16.0')]):
        s.rect(500, 66 + k * 34, 70, 34, fill=cl[g], op=.25, stroke=cl[g]); s.text(535, 83 + k * 34, g, size=13)
        s.rect(570, 66 + k * 34, 70, 34, fill=G, op=.2, stroke=G); s.text(605, 83 + k * 34, v, size=14, font=MONO, weight='700')
    s.text(570, 160, '결과 인덱스 = 장르 값', size=11, col=M)
    s.text(570, 178, '가나다순 정렬 (과→소)', size=11, col=M)
    s.text(350, 260, "book.groupby('장르')['대출'].mean()  :  누구끼리 묶고 → 어떤 열을 → 어떻게 계산", size=12, col=M, font=SANS)
    return s.svg(700)

def d_nan():
    s = S(640, 160)
    v = ['10', 'NaN', '30', '20']
    s.text(150, 18, 'mean() : NaN은 빼고', size=13, col=G)
    for k, t in enumerate(v):
        col = P if t == 'NaN' else G
        s.rect(40 + k * 56, 36, 56, 34, fill=col, op=.22, stroke=col, dash='4 3' if t == 'NaN' else None)
        s.text(68 + k * 56, 53, t, size=13, font=MONO, col=P if t == 'NaN' else C['text'])
    s.text(150, 96, '(10 + 30 + 20) ÷ 3 = 20.0', size=13, font=MONO, col=G)
    s.text(150, 120, 'count() = 3,  len() = 4', size=12, font=MONO, col=M)
    s.text(480, 18, 'fillna(0).mean()', size=13, col=O, font=MONO)
    v2 = ['10', '0', '30', '20']
    for k, t in enumerate(v2):
        col = O
        s.rect(370 + k * 56, 36, 56, 34, fill=col, op=.22, stroke=col)
        s.text(398 + k * 56, 53, t, size=13, font=MONO)
    s.text(480, 96, '(10 + 0 + 30 + 20) ÷ 4 = 15.0', size=13, font=MONO, col=O)
    s.text(480, 120, '0도 하나로 세서 평균이 내려감', size=12, col=M)
    return s.svg(640)

# ---------- 4부 ----------
def d_subplot():
    s = S(600, 190)
    s.text(130, 18, 'plt.subplot(2, 3, 5)', size=13, font=MONO, col=Y)
    for i in range(2):
        for j in range(3):
            n = i * 3 + j + 1
            col = B if n == 5 else None
            s.rect(30 + j * 70, 34 + i * 52, 66, 48, fill=col or C['cell'], op=.3 if col else 1, stroke=col or C['line'])
            s.text(63 + j * 70, 58 + i * 52, n, size=16, font=MONO, weight='700' if col else '400', col=C['text'] if col else M)
    s.text(130, 160, '2행 3열 중 5번 → 2행 2열', size=12, col=B)
    s.text(440, 18, 'plt.subplot(3, 2, 5)', size=13, font=MONO, col=Y)
    for i in range(3):
        for j in range(2):
            n = i * 2 + j + 1
            col = O if n == 5 else None
            s.rect(370 + j * 74, 34 + i * 40, 70, 36, fill=col or C['cell'], op=.3 if col else 1, stroke=col or C['line'])
            s.text(405 + j * 74, 52 + i * 40, n, size=15, font=MONO, weight='700' if col else '400', col=C['text'] if col else M)
    s.text(444, 170, '3행 2열 중 5번 → 3행 1열', size=12, col=O)
    return s.svg(600)

def d_listvsarr():
    s = S(640, 110)
    s.text(150, 18, '파이썬 리스트', size=13, col=B)
    s.text(150, 52, '[5, 25, 25, 13]', size=18, font=MONO)
    s.text(150, 84, '쉼표 있음', size=12, col=B)
    s.text(470, 18, 'NumPy 배열', size=13, col=G)
    s.text(470, 52, '[ 5 10 15 20 25]', size=18, font=MONO)
    s.text(470, 84, '쉼표 없음 · 자릿수 맞추려고 앞에 공백', size=12, col=G)
    return s.svg(640)

def d_shape():
    s = S(640, 160)
    s.text(110, 18, '1차원  shape (4,)', size=13, font=MONO, col=B)
    s.grid(30, 40, [[7, 2, 9, 4]], cs=36, hl={(0, j): B for j in range(4)})
    s.text(110, 100, '쉼표 꼭! (4,)', size=12, col=B)
    s.text(420, 18, '2차원  shape (2, 3) = (행, 열)', size=13, font=MONO, col=G)
    s.grid(380, 62, [[1, 2, 3], [4, 5, 6]], cs=36, hl={(i, j): G for i in range(2) for j in range(3)}, rlab=['행0', '행1'], clab=['열0', '열1', '열2'])
    return s.svg(640)

ALL = {k: v for k, v in globals().items() if k.startswith('d_')}
def build():
    return {k: f() for k, f in ALL.items()}

# SVG diagram helpers (dark theme)
import html as _h
C = dict(bg='#12141a', card='#1b1f28', cell='#232834', line='#3a4152', text='#e8eaf0', mute='#97a0b3',
         blue='#5ab0ff', green='#4fd18b', orange='#ffad5a', pink='#ff6b8b', purple='#b58cff', yellow='#ffd75e')
MONO = "'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace"
SANS = "'Noto Sans CJK KR',sans-serif"

def tint(col, a=0.28):
    return col, a

class S:
    def __init__(s, w, h):
        s.w, s.h, s.el = w, h, []
        s.mid = 0
    def raw(s, x): s.el.append(x); return s
    def rect(s, x, y, w, h, fill=C['cell'], stroke=C['line'], sw=1.2, rx=4, op=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
        return s
    def text(s, x, y, t, size=13, col=C['text'], anchor='middle', font=SANS, weight='400', ital=False):
        st = ' font-style="italic"' if ital else ''
        s.el.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" dominant-baseline="central"{st}>{_h.escape(str(t))}</text>')
        return s
    def line(s, x1, y1, x2, y2, col=C['mute'], sw=1.6, arrow=False, dash=None):
        m = ''
        if arrow:
            s.mid += 1
            mid = f'ah{id(s)}_{s.mid}'
            s.el.append(f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker></defs>')
            m = f' marker-end="url(#{mid})"'
        d = f' stroke-dasharray="{dash}"' if dash else ''
        s.el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{m}{d}/>')
        return s
    def path(s, d, col=C['mute'], sw=1.6, fill='none', arrow=False):
        m = ''
        if arrow:
            s.mid += 1
            mid = f'ah{id(s)}_{s.mid}'
            s.el.append(f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker></defs>')
            m = f' marker-end="url(#{mid})"'
        s.el.append(f'<path d="{d}" stroke="{col}" stroke-width="{sw}" fill="{fill}"{m}/>')
        return s
    def grid(s, x, y, arr, cs=34, hl=None, rlab=None, clab=None, dim=None, fs=14, dash=None, cw=None):
        """arr: list of rows. hl: {(i,j): color}. rlab/clab: lists of labels."""
        hl = hl or {}
        cw = cw or cs
        for i, row in enumerate(arr):
            for j, v in enumerate(row):
                col = hl.get((i, j))
                fill = col if col else C['cell']
                op = 0.30 if col else 1
                st = col if col else C['line']
                s.rect(x + j * cw, y + i * cs, cw, cs, fill=fill, op=op, stroke=st, sw=1.8 if col else 1.1, rx=3, dash=dash)
                tc = C['text'] if (dim is None or (i, j) not in dim) else C['mute']
                if v is not None and v != '':
                    s.text(x + j * cw + cw / 2, y + i * cs + cs / 2, v, size=fs, font=MONO, col=tc,
                           weight='700' if col else '400')
        if rlab:
            for i, l in enumerate(rlab):
                s.text(x - 12, y + i * cs + cs / 2, l, size=11, col=C['mute'], font=MONO, anchor='end')
        if clab:
            for j, l in enumerate(clab):
                s.text(x + j * cw + cw / 2, y - 11, l, size=11, col=C['mute'], font=MONO)
        return s
    def svg(s, maxw=None):
        mw = f'max-width:{maxw}px;' if maxw else ''
        return (f'<svg viewBox="0 0 {s.w} {s.h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;{mw}display:block;margin:0 auto">'
                + ''.join(s.el) + '</svg>')


def label(s, x, y, t, col=C['mute'], size=12, anchor='middle', mono=False, weight='400'):
    s.text(x, y, t, size=size, col=col, anchor=anchor, font=MONO if mono else SANS, weight=weight)

from sc import *
PR = []   # 문제 목록 (답지에서 사용)
def prob(no, text, src='', n=3, lv='기본', ans='', sol=(), run=None, extra='', ns_setup=''):
    """src: 문제에 보이는 코드, run: 답지에서 실행할 코드(None이면 src, ''이면 실행 안 함)"""
    PR.append(dict(no=no, text=text, src=src, lv=lv, ans=ans, sol=list(sol), run=src if run is None else run, extra=extra, setup=ns_setup))
    body = (code(src) if src else '') + extra
    return Q(no, text, body, n, lv)

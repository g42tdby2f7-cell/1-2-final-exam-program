import io, contextlib, json, sys
import numpy as np, pandas as pd
pd.set_option('future.infer_string', False)
from items import I
def run(src):
    ns = {'np': np, 'pd': pd}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(src, ns)
    return '\n'.join(l.rstrip() for l in buf.getvalue().rstrip('\n').split('\n'))
for i, it in enumerate(I):
    it['id'] = f"{it['t']}{i:03d}"
    if it['k'] == 'out':
        it['a'] = run(it['code'])
if __name__ == '__main__':
    for it in I:
        if it['k'] == 'out': print('==', it['id']); print(it['a'])
    print(len(I), {k: sum(1 for x in I if x['t'] == k) for k in ['py','np','pd','viz']})

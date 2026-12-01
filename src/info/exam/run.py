import io, os, contextlib, warnings
import numpy as np, pandas as pd
pd.set_option('future.infer_string', False)
DATA = '/tmp/exam_data'
FILES = {
'lab.csv': """이름,학년,분야,점수,시간
가윤,1,물리,85,40
나래,2,화학,90,55
다솜,1,생명,,35
라온,2,물리,70,60
마루,1,지구,95,45
바다,2,화학,80,50
사랑,1,생명,75,30
아라,2,물리,86,65
""",
'patients.csv': """d1,d2,d3,d4,d5
0,2,3,1,0
1,3,5,2,1
0,1,4,6,2
""",
'temp.csv': "날짜,기온\n\t2015-07-01,27.5\n\t2015-12-31,-1.5\n\t2016-01-01,\n\t2016-08-15,30.0\n\t,\n",
}
os.makedirs(DATA, exist_ok=True)
for k, v in FILES.items(): open(os.path.join(DATA, k), 'w', encoding='utf-8').write(v)
LOG = []
def R(src, setup=''):
    ns = {}; exec('import numpy as np\nimport pandas as pd\nimport math', ns)
    cwd = os.getcwd(); os.chdir(DATA); buf = io.StringIO(); err = None
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        with contextlib.redirect_stdout(buf):
            try:
                if setup: exec(setup, ns)
                exec(src, ns)
            except Exception as e: err = f'{type(e).__name__}: {str(e).splitlines()[0]}'
    os.chdir(cwd)
    o = buf.getvalue().rstrip('\n')
    LOG.append((src, o, err))
    return (o + ('\n' + err if err else '')) if err else o
def L(src, setup=''):
    """출력 줄 리스트"""
    return R(src, setup).split('\n')

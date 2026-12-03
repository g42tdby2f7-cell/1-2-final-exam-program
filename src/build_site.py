import yaml, json, base64, glob, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
QS=[]
import figs
FIG={k:f() for k,f in figs.FIGS.items()}
FIG.update(json.load(open('past_figs.json')))  # 임용·xEET 기출 변형 그림 (past_src/gen_past.py)
for s,f in [('phys','q_phys'),('chem','q_chem'),('bio','q_bio'),('earth','q_earth'),('chem','x_chem'),('bio','x_bio'),(None,'x_ep'),('phys','q_qm'),('phys','s_phys'),('chem','s_chem'),('bio','s_bio'),('earth','s_earth'),(None,'h_all'),('phys','s_pw'),(None,'s_bogi'),('bio','q_bio7'),('bio','s_bio2'),('phys','s_tr'),('phys','s_qn'),('earth','s_kn'),('chem','s_ct'),('chem','s_cb'),('earth','s_sw'),(None,'s_ge'),('chem','s_mx'),('earth','s_c3'),('earth','s_c4'),('earth','s_ox'),('phys','s_ts'),(None,'s_add'),(None,'s_b2'),('phys','s_p25'),(None,'s_bt'),(None,'x_past')]:
    for q in yaml.safe_load(open(f+'.yaml')):
        if s: q['s']=s
        assert q.get('s') in ('phys','chem','bio','earth'), q['id']
        if q.get('fig'): assert q['fig'] in FIG, q['id']
        if q['t']!='essay' and 'lv' not in q: raise SystemExit('no lv '+q['id'])
        if q['t']=='essay': q['lv']=0
        for k in ('q','ex','sol'):
            if k in q and isinstance(q[k],str): q[k]=q[k].rstrip('\n')
        if q.get('bg'):
            L='ㄱㄴㄷㄹ'[:len(q['bg'])]; truth=[bool(x[1]) for x in q['bg']]
            corr=', '.join(L[i] for i in range(len(L)) if truth[i])
            std=['ㄱ','ㄷ','ㄱ, ㄴ','ㄴ, ㄷ','ㄱ, ㄴ, ㄷ']
            if corr not in std: std=['ㄱ','ㄴ','ㄷ','ㄱ, ㄷ','ㄱ, ㄴ, ㄷ']
            if corr not in std: std=['ㄱ','ㄴ','ㄱ, ㄴ','ㄴ, ㄷ','ㄱ, ㄴ, ㄷ']
            assert corr in std, q['id']
            q['c']=std; q['a']=std.index(corr); q['t']='mc'; q['fix']=1
            q['tb']=q.get('tb','')+'<div class="bogi"><div class="bt">&lt; 보 기 &gt;</div>'+''.join(f'<div>{L[i]}. {x[0]}</div>' for i,x in enumerate(q['bg']))+'</div>'
            cx=[]
            for ch in std:
                S=set(ch.split(', '))
                if ch==corr: cx.append('옳은 보기만 정확히 골랐어요. '+' / '.join(f"{L[i]} {'O' if truth[i] else 'X'}" for i in range(len(L)))+'.')
                else:
                    m=[]
                    for i in range(len(L)):
                        if L[i] in S and not truth[i]: m.append(f"{L[i]}은(는) 틀린 보기예요: {q['bg'][i][2]}")
                        if L[i] not in S and truth[i]: m.append(f"{L[i]}도 옳은 보기예요: {q['bg'][i][2]}")
                    cx.append(' / '.join(m))
            q['cx']=cx
            q['ex']=(q.get('ex','')+' ' if q.get('ex') else '')+' '.join(f"{L[i]}({'O' if truth[i] else 'X'}) {x[2]}" for i,x in enumerate(q['bg']))
            del q['bg']
        if q['t']=='mc':
            assert isinstance(q['a'],int) and 0<=q['a']<len(q['c']), q['id']
            q['c']=[str(c) for c in q['c']]
        if q['t']=='num': q['a']=float(q['a'])
        if q['t']=='txt': q['a']=[str(x) for x in q['a']]
        if q['t']=='set':
            q.setdefault('lv',3); assert q['parts'], q['id']
            for p in q['parts']:
                assert p['t'] in ('num','txt','essay') and 'pt' in p and 'sol' in p, q['id']
                if p['t']=='num': p['a']=float(p['a']); p.setdefault('tol',0.02)
                if p['t']=='txt': p['a']=[str(x) for x in p['a']]
                if p['t']=='essay': assert p.get('kp'), q['id']
        q['ref']=[str(r) for r in q.get('ref',[])]
        QS.append(q)
CX=yaml.safe_load(open('cx.yaml'))
for q in QS:
    if q['t']=='mc':
        if q.get('cx'): q['cx']=[str(x) for x in q['cx']]; assert len(q['cx'])==len(q['c']),'cx '+q['id']; continue
        assert q['id'] in CX and len(CX[q['id']])==len(q['c']), 'cx '+q['id']
        q['cx']=[str(x) for x in CX[q['id']]]
from mathify import mathify
for q in QS:
    for k in ('q','ex'): q[k]=mathify(q.get(k)) if q.get(k) else q.get(k)
    if q.get('sol'): q['sol']=mathify(q['sol'],True)
    if q['t']=='mc': q['c']=[mathify(c) for c in q['c']]; q['cx']=[mathify(c) for c in q['cx']]
    if q.get('kp'): q['kp']=[mathify(str(x)) for x in q['kp']]
    if q.get('tb'): q['tb']=mathify(q['tb'],True)
    for p in q.get('parts',[]):
        p['p']=mathify(str(p['p'])); p['sol']=mathify(str(p['sol']),True)
        if p.get('kp'): p['kp']=[mathify(str(x)) for x in p['kp']]
ids=[q['id'] for q in QS]; assert len(ids)==len(set(ids)),'dup id'
KB=yaml.safe_load(open('kb.yaml'))
for k in KB: k['b']=mathify(k['b'],True)
for k in KB: k['kw']=[str(x) for x in k['kw']]; k['ref']=[str(r) for r in k.get('ref',[])]
NB={'n1':'생물 1차시 필기 (유전자와 단백질·비들테이텀·헤모글로빈)','n2':'생물 1차시 백신 수업 (영양요구성·원핵 RNA 중합효소·σ·rho)','n3':'1학기 중심원리 필기 (전사·번역·tRNA·리보솜)','n4':'생물 2차시 필기 (중심원리 보충·진핵/원핵 조절)','n5':'젖당 오페론 정리 (구조·알로락토오스·cis/trans)','n6':'박신 학원: 유도/구성/불능 판정·생장 그래프','n7':'심화 1~4 (알로락토오스·more/less·Oᶜ·보조작동자)','n8':'서술형 기출 (작동자 실험·도메인)','n9':'3차시 lac: 조절유전자 돌연변이·포도당 효과·이중생장','n10':'3차시 trp 오페론·감쇠'}
SRC={
 'bio5':dict(n='생물 5차시 PPT 「유전자와 단백질」',short='생물 5차시 PPT',s='bio',ic='📘'),
 'bx':dict(n='박신학원 「유전자 발현의 조절 2」 (trp·lac 연습·심층문제)',short='학원 발현조절 2',s='bio',ic='📒'),
 'bio7':dict(n='생물 7차시 PPT 「lac 오페론, trp 오페론」',short='생물 7차시 PPT',s='bio',ic='📘'),
 'bio6':dict(n='생물 6차시 PPT 「유전자 발현의 조절」',short='생물 6차시 PPT',s='bio',ic='📘'),
 'nb':dict(n='내 필기 · 생물 (1-2 기말 복습노트)',short='내 필기',s='bio',note=True,labels=NB),
 'e4':dict(n='지학 「04) 케플러 3법칙, 궤도역학」 — 인공위성·탐사선의 궤도',short='지학 궤도역학',s='earth',ic='📗'),
 'c1':dict(n='지학 행성우주과학 III-1 「성단」',short='지학 III-1 성단',s='earth',ic='📗'),
 'c2':dict(n='지학 행성우주과학 III-2 「우리은하의 규모와 구조」',short='지학 III-2 우리은하',s='earth',ic='📗'),
 'ne':dict(n='내 필기 · 지학 (성단)',short='내 필기',s='earth',note=True,labels={'n1':'지학 성단 필기 (분류·색지수·전향점·기출)'}),
 'q':dict(n='화학 Ch.3 「열화학과 반응의 자발성」 학습지',short='화학 Ch.3 학습지',s='chem',ic='📙'),
 'r1':dict(n='화학 「2. 액체와 고체」 학습지 (고체·상평형·문제)',short='화학 고체 학습지',s='chem',ic='📙'),
 'r2':dict(n='화학 CHEMTAK 손필기본 (Solids · Phase Transitions)',short='CHEMTAK',s='chem',ic='📙'),
 'nc':dict(n='내 필기 · 화학 (열역학·열화학)',short='내 필기',s='chem',note=True,labels={'n1':'화학 열역학 필기 (제1법칙·Cp/Cv·가역/비가역)','n2':'화학 열화학 필기 (열량계·헤스·반응 엔탈피)'}),
 's2':dict(n='물리 「6. 다이오드」 수업 PPT',short='물리 다이오드 PPT',s='phys',ic='📕'),
 'tr':dict(n='물리 「트랜지스터」 문제집 (박신학원)',short='물리 트랜지스터',s='phys',ic='📕'),
 'qw':dict(n='물리 「전자기와 양자 문제 part Ⅰ」 학습지',short='물리 양자 문제지',s='phys',ic='📕'),
 'qm':dict(n='물리 「양자역학」 수업 PPT·필기 (흑체 복사 ~ 양자 컴퓨터)',short='물리 양자역학',s='phys',ic='📕'),
 'ts':dict(n='물리 「7. 트랜지스터」 학교 PPT (Part 3: 구조·바이어스·스위칭·증폭)',short='물리 트랜지스터 PPT',s='phys',ic='📕'),
 'ox':dict(n='지학 내 오답 (KNR 은하 학습지 채점본)',short='지학 내 오답',s='earth',ic='📗'),
 'c4':dict(n='지학 행성우주과학 III-4 「우리은하의 질량과 암흑 물질」 (학교 PPT)',short='지학 III-4 암흑 물질',s='earth',ic='📗'),
 'c3':dict(n='지학 행성우주과학 III-3 「성간 물질」 (학교 PPT·필기)',short='지학 III-3 성간 물질',s='earth',ic='📗'),
 'mx':dict(n='화학 물질과 에너지 2회 고사 · 대비 연습 문항 (문제·해설·내 풀이)',short='화학 2회 고사',s='chem',ic='📙'),
 'bio8':dict(n='생물 8차시 PPT 「유전자 발현 조절」 (진핵생물 · 발생)',short='생물 8차시 PPT',s='bio',ic='📘'),
 'nt':dict(n='생물 「1-2 기말 나띠」 필기 PDF (5~8차시 슬라이드 + 손필기)',short='나띠 필기',s='bio',ic='✍️'),
 'b8n':dict(n='내 필기 · 생물 8차시 「진핵생물의 유전자 발현 조절」 (손필기)',short='생물 8차시 필기',s='bio',ic='📝'),
 'p25':dict(n='물리 2025 (전자기와 양자) 2회 고사 기출 1~3쪽 (내 풀이)',short='물리 작년 2회 고사',s='phys',ic='📕'),
 'rs':dict(n='지학 III-5 「은하의 적색 이동 탐사」 PPT (분광 관측 · 허블–르메트르 · 전천 탐사)',short='지학 III-5 적색 이동',s='earth',ic='📗'),
 'tk':dict(n='화학 TAK 심층면접 05 「액체와 고체 / 물질의 상태 변화」 (문제 + 모범 답안)',short='화학 TAK 심층면접',s='chem',ic='📙'),
 'tm':dict(n='화학 물질과 에너지 「열역학 심화 모의고사」 10문항',short='화학 열역학 모의고사',s='chem',ic='📙'),
 'gc':dict(n='부산과학고 1-2 기출 모음 (2024 물리Ⅱ·화학Ⅱ·생명Ⅱ·지구Ⅱ, 2025 생물 2회·행성우주 2회)',short='1-2 기출 모음',s='earth',ic='🗂️'),
 'ks':dict(n='화학 2단원 「고체 · 상변화 핵심 정리 (보완판)」 (★★ 시험 출제 예고)',short='화학 고체·상변화 핵심',s='chem',ic='📙'),
 'pe':dict(n='행성우주과학 III 「우리은하와 우주 — 예상 서답형 10문항」',short='지학 예상 서답형',s='earth',ic='📗'),
 'b2':dict(n='생물 필기 캔버스 2 (유전자 발현 조절 · lac/trp 학원 학습지 · 진핵생물 조절)',short='생물 필기 2',s='bio',ic='📘',labels={'1':'lac·trp 정리합시다 (음·양의 조절, POS, 그래프 해석, 주·보조작동자)','2':'Trp 오페론 정리 (종류·구조 POLA S·조절방식)','3':'trp 연습문제 1 (어테뉴에이션 서술)','4':'trp 연습문제 2·3 (RHO 의존성, trpR⁻/trpL⁻ 억제 효과)','5':'lac 연습문제 1·2 (부분 2배체, 생장곡선)','6':'lac 연습문제 5·6 (구간 해석, β-gal 활성)','7':'lac 연습문제 7·8 (Iˢ/Oᶜ 발현량, cAMP)','8':'김나리T 2nd 수업 복습 (유도성·상시성·불능 판정, 심화 1~4)','9':'젖당 오페론 논술 [문제 2] · 제시문 문제','10':'진핵생물 발현 조절 필기 1 (전사 전·염색질·히스톤)','11':'진핵생물 발현 조절 필기 2 (메틸화·Xist·스플라이싱)','12':'진핵생물 발현 조절 필기 3 (miRNA·siRNA·SRP·유비퀴틴)','13':'세포 분화·MyoD·Hox·ABC 모델 필기','14':'젖당 오페론(원핵) 필기','15':'유전공학 필기 1 (cDNA)','16':'유전공학 필기 2 (블롯팅)','17':'유전공학 필기 3 (도네가와·qPCR·DNA칩)'}),
 'ge':dict(n='생물 「유전자에서 단백질까지」 유전공학 (cDNA · 벡터 · 블롯팅 · RT-PCR)',short='생물 유전공학',s='bio',ic='📘'),
 'qy':dict(n='물리 작년 양자역학 PPT 사진·판서 (광전 효과 · 콤프턴 · 보어)',short='물리 작년 양자 PPT',s='phys',ic='📕'),
 'sw':dict(n='지학 02 「태양 활동 및 우주 위험 감시」 (우주 기상 · 우주 물체)',short='지학 우주 기상',s='earth',ic='📗'),
 'cb':dict(n='화학 교재 「2. 액체와 고체」 (고체 구조 · 증기 압력 · 상평형)',short='화학 교재 액체와 고체',s='chem',ic='📙'),
 'ct':dict(n='화학 학원(KNR 최석곤T) 열역학 계산 SET · 물질과 에너지 과제 · 열역학과 열화학 · 반응의 자발성',short='화학 학원 열역학',s='chem',ic='📙'),
 'kn':dict(n='지학 학원(KNR) 「성간물질 · 은하」 학습지·필기',short='지학 KNR 학습지',s='earth',ic='📗'),
 'qn':dict(n='물리 양자역학 수업 사진·손필기 (흑체 ~ 양자 컴퓨터)',short='물리 양자 필기',s='phys',ic='📕'),
 's1':dict(n='물리 「다이오드 추가」 PPT (근사 모델·예제)',short='물리 다이오드 추가',s='phys',ic='📕'),
 'bt1':dict(n='생물 생명공학 기술 ① 「유전자 재조합 기술 — X-Gal blue-white screening」 PPT·필기',short='생명공학 ① 유전자 재조합',s='bio',ic='🧬'),
 'pcr':dict(n='생물 생명공학 기술 ① 「PCR (중합효소 연쇄 반응)」 PPT·필기',short='생명공학 ① PCR',s='bio',ic='🧬'),
 'bt2':dict(n='생물 생명공학 기술 ② 「핵치환 · 조직배양 · 세포융합」 PPT·필기',short='생명공학 ② 핵치환·조직배양·세포융합',s='bio',ic='🧬'),
 'gel':dict(n='생물 생명공학 기술 ③ 「전기영동」 PPT·필기',short='생명공학 ③ 전기영동',s='bio',ic='🧬'),
 'stem':dict(n='생물 생명공학 기술 「줄기세포」 PPT·필기',short='생명공학 줄기세포',s='bio',ic='🧬'),
 'dfp':dict(n='생물 생명공학 기술 ④ 「DNA 지문 · 모세관 전기영동 · 염기서열 결정」 PPT·필기',short='생명공학 ④ DNA 지문',s='bio',ic='🧬'),
 'xp':dict(n='지학 행성우주과학 I-05 「외계 행성계 탐사」 PPT (교과서 37~43p · 시선 속도 · 식 현상 · 미세 중력 렌즈 · 직접 촬영 · 문제 풀이 · 2025/2026 수능)',short='지학 05 외계 행성계',s='earth',ic='📗'),
}
IMG={}
import shutil as _sh
for _f in ('katex.min.js','contrib/auto-render.min.js'): None  # katex files are kept in docs/
import shutil
SITE=os.path.join(HERE,'..','docs'); os.makedirs(SITE+'/img',exist_ok=True)
for f in sorted(glob.glob(os.path.join(HERE,'..','docs','img','*.webp'))):
    key=os.path.basename(f)[:-5]
    IMG[key]='img/'+key+'.webp'
    dst=SITE+'/img/'+key+'.webp'
    if not os.path.exists(dst) or os.path.getsize(dst)!=os.path.getsize(f): shutil.copy(f,dst)
def pkey(p):
    if p.isdigit(): return (0,int(p),0)
    import re as _r
    m=_r.match(r'n(\d+)(?:-(\d+))?$',p); return (1,int(m.group(1)),int(m.group(2) or 0))
for k,S in SRC.items():
    ps=[key.split('_',1)[1] for key in IMG if key.split('_',1)[0]==k]
    S['pages']=sorted(ps,key=pkey)
    if S.get('note'):
        for pg in S['pages']:
            if '-' in pg:
                base,i=pg.split('-'); N=sum(1 for q in S['pages'] if q.startswith(base+'-'))
                S['labels'][pg]=S['labels'][base]+f' · 확대 {i}/{N}'
    assert S['pages'],k
# validate refs
bad=[]
for x in QS+KB:
    for r in x['ref']:
        src,pg=r.split(':')
        if src+'_'+pg not in IMG: bad.append((x['id'],r))
if bad: print('BAD REFS',bad); sys.exit(1)
import datetime
UPD=(datetime.datetime.utcnow()+datetime.timedelta(hours=9)).strftime('%m/%d %H:%M')
data='const UPDATED='+json.dumps(UPD)+';\nconst QS='+json.dumps(QS,ensure_ascii=False)+';\nconst KB='+json.dumps(KB,ensure_ascii=False)+';\nconst SRC='+json.dumps(SRC,ensure_ascii=False)+';\nconst FIG='+json.dumps(FIG,ensure_ascii=False)+';\nconst IMG='+json.dumps(IMG)+';'
open(SITE+'/data.js','w').write(data)
t=open('template.html').read().replace('<script>\n/*__DATA__*/\n</script>','<script src="data.js"></script>')
assert 'data.js' in t
out=SITE+'/index.html'
open(out,'w').write(t)
from collections import Counter
print('figQ',sum(1 for q in QS if q.get('fig')));print('Q',len(QS),Counter((q['s'],q['t']) for q in QS)); print('KB',len(KB),'IMG',len(IMG)); print('data KB',os.path.getsize(SITE+'/data.js')/1e3,'index KB',os.path.getsize(out)/1e3)
shutil.copy(os.path.join(HERE,'nomen.html'),os.path.join(SITE,'nomen.html'))
exec(open(os.path.join(HERE,'build_memo.py'),encoding='utf-8').read())

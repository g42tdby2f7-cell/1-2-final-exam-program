"""학습자료 렌더러: study/days/<날짜>/<과목>.md  →  docs/study/<날짜>/<파일>.pdf
사용: python3 study/render.py 2026-12-01   → 그 날짜의 과목 md를 모두 렌더링해 표지와 함께
      docs/study/<날짜>/<날짜>_학습자료_전과목.pdf 하나로 합친다 (과목별 PDF는 /tmp/study_parts)
md 문법: 일반 마크다운 + 표 + ==형광펜== + $수식$ / $$수식$$ +
  !!! key "제목"   (핵심)   !!! warn (헷갈림 주의)   !!! mem (암기)   !!! tip   !!! ex (예시)   !!! q (확인 문제)
  (블록 내용은 4칸 들여쓰기)
  맨 위 front-matter:  ---\ntitle: ...\npart: ...\n---
"""
import sys, os, re, json, subprocess, yaml, markdown, datetime, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PLAN = yaml.safe_load(open(os.path.join(HERE, 'plan.yaml')))
KATEX = '/opt/npm-tools/node_modules/katex/dist'
PLAN['days'] = {str(k): v for k, v in PLAN['days'].items()}
for v in PLAN['subjects'].values(): v['exam'] = str(v['exam'])
SUBJ = PLAN['subjects']

CSS = r"""
@page{size:A4;margin:14mm 13mm 16mm}
body{font-family:'Noto Sans CJK KR','Pretendard',sans-serif;font-size:10.6pt;line-height:1.72;color:#1d2230;word-break:keep-all;margin:0}
.hd{border-radius:12px;padding:14px 18px 12px;color:#fff;margin-bottom:14px}
.hd .s{font-size:10pt;opacity:.92;letter-spacing:1px}
.hd h1{font-size:19pt;margin:2px 0 4px;line-height:1.3}
.hd .meta{display:flex;gap:8px;flex-wrap:wrap;font-size:9pt}
.hd .meta span{background:rgba(255,255,255,.2);border-radius:10px;padding:1px 9px}
.prog{height:6px;background:rgba(255,255,255,.3);border-radius:4px;margin-top:9px;overflow:hidden}.prog i{display:block;height:100%;background:#fff}
h2{font-size:14.5pt;margin:20px 0 6px;padding-bottom:4px;border-bottom:2px solid var(--c);color:var(--c);break-after:avoid}
h3{font-size:12pt;margin:14px 0 4px;color:#222;break-after:avoid}
p{margin:5px 0}
ul,ol{margin:4px 0;padding-left:20px}li{margin:2px 0}
strong{color:var(--c)}
mark{background:#fff1a8;padding:0 2px;border-radius:3px}
code{font-family:'DejaVu Sans Mono',monospace;font-size:9.3pt;background:#f1f3f7;border-radius:4px;padding:0 4px}
pre{background:#f6f7fa;border:1px solid #e3e6ee;border-radius:8px;padding:8px 12px;font-size:9.2pt;line-height:1.5;overflow:hidden;white-space:pre-wrap;break-inside:avoid}
pre code{background:none;padding:0}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:9.7pt;break-inside:avoid}
th{background:var(--cl);color:#222;border:1px solid #cfd5e2;padding:5px 8px;text-align:left}
td{border:1px solid #cfd5e2;padding:5px 8px;vertical-align:top}
tr:nth-child(even) td{background:#fafbfd}
.admonition{border-radius:9px;padding:7px 13px 8px;margin:10px 0;border:1.3px solid}
.admonition-title{break-after:avoid}
.admonition-title{font-weight:800;margin:0 0 2px;font-size:10.4pt}
.admonition p:last-child{margin-bottom:0}
.key{background:#eef4ff;border-color:#9db8f5}.key .admonition-title{color:#2453c6}.key .admonition-title:before{content:'🔑 핵심  '}
.warn{background:#fff0f1;border-color:#f3a3ac}.warn .admonition-title{color:#c4243a}.warn .admonition-title:before{content:'⚠️ 헷갈림 주의  '}
.mem{background:#fff8e1;border-color:#f0cf6b}.mem .admonition-title{color:#9a6b00}.mem .admonition-title:before{content:'📌 꼭 암기  '}
.tip{background:#ecfaf2;border-color:#94d8b2}.tip .admonition-title{color:#16794a}.tip .admonition-title:before{content:'💡 '}
.ex{background:#f6f3ff;border-color:#c3b5f2}.ex .admonition-title{color:#5a3fc0}.ex .admonition-title:before{content:'✏️ 예시  '}
.q{background:#f7f8fa;border-color:#c9cfdb}.q .admonition-title{color:#333}.q .admonition-title:before{content:'✅ 확인 문제  '}
.ans{break-before:page}
.ans h2{border-color:#666;color:#444}
.foot{margin-top:18px;font-size:8.5pt;color:#888;border-top:1px solid #ddd;padding-top:6px}
img{max-width:100%}
.katex{font-size:1.04em}
"""

def md2html(src):
    maths = []
    def keep(m):
        maths.append(m.group(0)); return f'@@M{len(maths)-1}@@'
    src = re.sub(r'\$\$.+?\$\$', keep, src, flags=re.S)
    src = re.sub(r'(?<![\\$])\$[^$\n]+?\$', keep, src)
    src = re.sub(r'==(.+?)==', r'<mark>\1</mark>', src)
    h = markdown.markdown(src, extensions=['tables', 'admonition', 'md_in_html', 'attr_list', 'pymdownx.superfences', 'sane_lists', 'nl2br'])
    h = re.sub(r'@@M(\d+)@@', lambda m: html.escape(maths[int(m.group(1))], quote=False), h)
    return h

def build(day, subj):
    path = os.path.join(HERE, 'days', day, f'{subj}.md')
    raw = open(path, encoding='utf-8').read()
    fm = {}
    m = re.match(r'---\n(.*?)\n---\n', raw, re.S)
    if m: fm = yaml.safe_load(m.group(1)); raw = raw[m.end():]
    info = SUBJ[subj]
    days = [d for d in PLAN['days'] if subj in PLAN['days'][d]]
    k = days.index(day) + 1; n = len(days)
    exam = datetime.date.fromisoformat(info['exam']); dd = (exam - datetime.date.fromisoformat(day)).days
    body, _, ans = raw.partition('\n<!--ANSWERS-->\n')
    h = md2html(body)
    if ans.strip(): h += '<div class="ans">' + md2html(ans) + '</div>'
    hd = (f'<div class="hd" style="background:{info["color"]}"><div class="s">{info["name"]} 복습 · {day} ({"월화수목금토일"[datetime.date.fromisoformat(day).weekday()]})</div>'
          f'<h1>{html.escape(fm.get("title", PLAN["days"][day][subj]))}</h1>'
          f'<div class="meta"><span>{k} / {n}일차</span><span>시험 {info["exam"][5:].replace("-", "월 ")}일 · D-{dd}</span>'
          + (f'<span>{html.escape(fm["part"])}</span>' if fm.get('part') else '') + '</div>'
          f'<div class="prog"><i style="width:{k/n*100:.0f}%"></i></div></div>')
    foot = '<div class="foot">자동 생성 학습자료 · 수업 PPT·학습지·필기 기반 · 1-2 기말 복습 프로그램: g42tdby2f7-cell.github.io/1-2-final-exam-program</div>'
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{KATEX}/katex.min.css">
<script src="file://{KATEX}/katex.min.js"></script><script src="file://{KATEX}/contrib/auto-render.min.js"></script>
<style>:root{{--c:{info["color"]};--cl:{info["light"]}}}{CSS}</style></head><body>{hd}{h}{foot}
<script>renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],throwOnError:false}});document.title='done'</script></body></html>'''
    outdir = os.path.join('/tmp', 'study_parts', day); os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join('/tmp', f'study_{day}_{subj}.html'); open(tmp, 'w').write(doc)
    pdf = os.path.join(outdir, f'{day}_{info["file"]}_{k}일차.pdf')
    js = f"""const {{chromium}}=require('/opt/npm-tools/node_modules/playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto('file://{tmp}');await p.waitForFunction(()=>document.title==='done');await p.waitForTimeout(300);
const bad=await p.evaluate(()=>[...document.querySelectorAll('.katex-error')].map(e=>e.textContent));
await p.pdf({{path:{json.dumps(pdf)},format:'A4',printBackground:true,margin:{{top:'14mm',bottom:'16mm',left:'13mm',right:'13mm'}},displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#999"><span class=pageNumber></span> / <span class=totalPages></span></div>'}});
console.log(JSON.stringify({{bad,errs}}));await b.close()}})();"""
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True)
    print(subj, '→', pdf, r.stdout.strip(), r.stderr.strip()[:300])
    return pdf, fm.get('title', PLAN['days'][day][subj]), k, n

def cover(day, parts):
    d = datetime.date.fromisoformat(day)
    rows = ''
    for subj, (pdf, title, k, n, start) in parts.items():
        info = SUBJ[subj]; dd = (datetime.date.fromisoformat(info['exam']) - d).days
        rows += (f'<tr><td><span class="dot" style="background:{info["color"]}"></span><b>{info["name"]}</b></td>'
                 f'<td>{html.escape(title)}</td><td class="c">{k}/{n}일차</td><td class="c">D-{dd}</td><td class="c">{start}쪽</td></tr>')
    sched = ' · '.join(f'{SUBJ[s]["exam"][5:].replace("-", "/")} {SUBJ[s]["name"]}' for s in SUBJ)
    doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:A4;margin:16mm 14mm}}body{{font-family:'Noto Sans CJK KR',sans-serif;color:#1d2230;margin:0}}
.top{{background:linear-gradient(135deg,#1e3a8a,#7c3aed);color:#fff;border-radius:14px;padding:22px 24px}}
.top .s{{font-size:11pt;opacity:.9;letter-spacing:2px}}.top h1{{font-size:24pt;margin:6px 0 4px}}.top .m{{font-size:10.5pt;opacity:.92}}
table{{width:100%;border-collapse:collapse;margin-top:18px;font-size:10.5pt}}th{{background:#eef2ff;padding:7px 9px;text-align:left;border-bottom:2px solid #c7d2fe}}
td{{padding:8px 9px;border-bottom:1px solid #e5e7eb;vertical-align:top}}td.c{{text-align:center;white-space:nowrap}}td:first-child{{white-space:nowrap}}
.dot{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px}}
.box{{margin-top:18px;background:#fff8e1;border:1.3px solid #f0cf6b;border-radius:10px;padding:10px 14px;font-size:10pt;line-height:1.7}}
.foot{{margin-top:14px;font-size:9pt;color:#888}}</style></head><body>
<div class="top"><div class="s">1-2 기말 · 매일 학습자료</div><h1>{d.month}월 {d.day}일 ({"월화수목금토일"[d.weekday()]}) 전과목 복습</h1>
<div class="m">시험 일정: {sched}</div></div>
<table><tr><th>과목</th><th>오늘 범위</th><th>진도</th><th>시험</th><th>시작</th></tr>{rows}</table>
<div class="box">📌 읽는 법: 🔑 핵심 → ⚠️ 헷갈림 주의 → 📌 꼭 암기 순서로 강조돼 있어요.{" 🙋 박스는 네가 전에 물어보거나 헷갈렸던 내용이에요." if any("🙋" in open(os.path.join(HERE, "days", day, f"{s}.md"), encoding="utf-8").read() for s in parts) else ""}<br>과목마다 끝에 확인 문제가 있고, 정답과 풀이는 바로 다음 쪽에 있어요.</div>
<div class="foot">g42tdby2f7-cell.github.io/1-2-final-exam-program/study/</div></body></html>'''
    tmp = f'/tmp/study_cover_{day}.html'; open(tmp, 'w').write(doc)
    out = f'/tmp/study_parts/{day}/_cover.pdf'
    js = f"""const {{chromium}}=require('/opt/npm-tools/node_modules/playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{tmp}');await p.waitForTimeout(200);await p.pdf({{path:{json.dumps(out)},format:'A4',printBackground:true,margin:{{top:'16mm',bottom:'16mm',left:'14mm',right:'14mm'}}}});await b.close()}})();"""
    subprocess.run(['node', '-e', js], check=True)
    return out

def merge(day, built):
    from pypdf import PdfReader, PdfWriter
    parts = {}; page = 2
    for subj, (pdf, title, k, n) in built.items():
        parts[subj] = (pdf, title, k, n, page); page += len(PdfReader(pdf).pages)
    cov = cover(day, parts)
    w = PdfWriter(); w.append(cov)
    for subj, (pdf, title, k, n, start) in parts.items():
        w.append(pdf, outline_item=f'{SUBJ[subj]["name"]} — {title}')
    outdir = os.path.join(ROOT, 'docs', 'study', day); os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        if f.endswith('.pdf'): os.remove(os.path.join(outdir, f))
    out = os.path.join(outdir, f'{day}_학습자료_전과목.pdf')
    w.write(out); print('MERGED →', os.path.relpath(out, ROOT), page - 1, 'pages')
    return out

def index():
    out = os.path.join(ROOT, 'docs', 'study'); rows = ''
    for day in sorted(os.listdir(out), reverse=True):
        dp = os.path.join(out, day)
        if not os.path.isdir(dp): continue
        fs = sorted(f for f in os.listdir(dp) if f.endswith('.pdf'))
        rows += f'<h2>{day}</h2>' + ''.join(f'<a href="{day}/{f}">📄 {f[11:-4].replace("_", " ")} PDF</a>' for f in fs)
    plan = ''.join(f'<tr><td>{d}</td>' + ''.join(f'<td>{html.escape(PLAN["days"][d].get(s, ""))}</td>' for s in SUBJ) + '</tr>' for d in PLAN['days'])
    head = ''.join(f'<th>{SUBJ[s]["name"]}<br><small>시험 {SUBJ[s]["exam"][5:]}</small></th>' for s in SUBJ)
    open(os.path.join(out, 'index.html'), 'w').write(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>매일 학습자료</title>
<style>body{{font-family:system-ui,sans-serif;max-width:900px;margin:0 auto;padding:16px;line-height:1.6;color:#222}}a{{display:block;padding:9px 12px;margin:6px 0;border:1px solid #dde;border-radius:10px;text-decoration:none;color:#2453c6}}
table{{border-collapse:collapse;font-size:12px;display:block;overflow-x:auto}}td,th{{border:1px solid #ddd;padding:5px 7px;vertical-align:top;min-width:90px}}h2{{margin:22px 0 4px;font-size:17px}}</style></head>
<body><a href="../index.html" style="display:inline-block;border:0;padding:0">← 1-2 기말 홈</a><h1>📚 매일 학습자료 (매일 아침 6시)</h1>{rows}<h2>전체 계획</h2><table><tr><th>날짜</th>{head}</tr>{plan}</table></body></html>''')

if __name__ == '__main__':
    day = sys.argv[1]; subs = sys.argv[2:] or [s for s in SUBJ if s in PLAN['days'].get(day, {})]
    built = {}
    for s in [x for x in SUBJ if x in subs]:
        if os.path.exists(os.path.join(HERE, 'days', day, f'{s}.md')): built[s] = build(day, s)
        else: print('missing', s)
    if built: merge(day, built)
    index()

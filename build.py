#!/usr/bin/env python3
"""build.py — data/*.py 의 문구를 모아 HTML 페이지를 만든다.  python3 build.py"""
import json, importlib, html, re, datetime, sys, os, hashlib
sys.path.insert(0,'data')
from common import *
from figures import ALT, COVER_ALT, EXTRA
TODAY=datetime.date.today().isoformat()
E=html.escape
def spr(who,mood,cls='',alt=''):
    return f'<img class="px {cls}" data-spr="{who}:{mood}" alt="{alt}" aria-hidden="true" width="64" height="64">'
def say(who,mood,text):
    return f'<div class="say {who}">{spr(who,mood)}<div><span class="who">{CAST[who]["label"]}</span>{text}</div></div>'
def dialog(lines,cls='dialog'):
    return f'<div class="{cls}">'+''.join(say(*l) for l in lines)+'</div>'
def nav(cur):
    items=[('index.html','목차')]+[(p['file'],p['navname']) for p in PARTS]+[('practice/index.html','실전 연습장')]
    pre='../' if cur=='practice' else ''
    return '<nav class="topnav" aria-label="시리즈 목차"><div class="wrap"><b>과적합 연구실</b>'+''.join(
        f'<a href="{pre}{f}" class="{"on" if f.startswith(cur) else ""}">{n}</a>' for f,n in items)+'</div></nav>'
STATUS=[('sia','12차 곡선','훈련 오차 최저'),('moa','시험 점수 최고 설정','시험 데이터로 60번 비교'),('haru','운 좋은 한 번','한 번 나눠 1.27')]
def claimboard(upto):
    """세 발표의 진행 상황: upto 파트 전까지는 판정이 끝남"""
    out='<div class="claims">'
    for i,(w,t,d) in enumerate(STATUS):
        st='done' if i<upto else ('now' if i==upto else 'wait')
        lab={'done':'재검토 판정 → 위로받고 다시 도전','now':'오늘 발표','wait':'발표 대기'}[st]
        out+=f'<div class="claim {st}">{spr(w,"sad" if st=="done" else ("spark" if st=="now" else "smile"))}<div><div class="nm">{CAST[w]["label"]} · 파트 {i+1}</div><div class="t">"{t}"</div><div class="note">{d} · <b>{lab}</b></div></div></div>'
    return out+'</div>'
def cast_html():
    out='<div class="cast">'
    for k in ['sia','moa','haru','robo','x1','x2','x3','doc','fly']:
        c=CAST[k];g=c['grp']
        out+=f'<div class="c {g}">{spr(k,c["mood"],alt="")}<div><b>{c["label"]}</b></div><span class="tag {g}">{GRP[g]}</span><div class="r">{c["role"]}</div></div>'
    return out+'</div>'
def bigmap(cur):
    out='<div class="map">'
    for i,p in enumerate(PARTS):
        out+=f'<a href="{p["file"]}" class="{"here" if p["slug"]==cur else ""}"><div class="n">파트 {i+1} · {p["chs"]}</div><div class="t">{p["navname"][2:]}</div><div class="d">{p["oneline"]}</div></a>'
    return out+'</div>'
def mathbox(m):
    rows=''.join(f'<tr><td class="eqc">{a}</td><td>{b}</td></tr>' for a,b in m['rows'])
    return f'''<div class="ez-math"><h3>수학 수식을 어려워하는 하루가 대신 물어봅니다</h3>
<div class="ask">{spr('haru','shock')}<p><b>하루:</b> {m['ask']}</p></div>
<p><b>학교 수학으로 보면:</b> {m['school']}</p>
<div class="eqn">{m['eq']}</div>
<div class="tbl"><table><tr><th>식 조각</th><th>읽는 법과 뜻</th></tr>{rows}</table></div>
<div class="try"><b>숫자로 한 번 해 보기</b><br>{m['try_']}</div>
<div class="ask">{spr('haru','spark')}<p><b>하루:</b> {m['comment']}</p></div></div>'''
def whybox(w,model=True):
    return f'''<div class="ez-why"><h3>왜 이 {'모델' if model else '방법'}을 쓰나</h3>
<p><b>문제 상황</b> — {w[0]}</p><p><b>앞 방법의 한계</b> — {w[1]}</p><p><b>해법</b> — <b>{w[2]}</b></p><p class="note">쉽게 말하면: {w[3]}</p></div>'''
def fig(name,pre='',cls=''):
    """GPT로 받은 그림 하나. anim_* 은 움직이는 WebP + 멈춤/프레임 넘기기 단추"""
    alt,cap=ALT[name]
    if name.startswith('anim_'):
        if not os.path.exists(f'assets/img/anim/{name}.webp'): return ''
        return (f'<figure class="ofig anim {cls}" data-anim="{pre}assets/img/anim/{name}.webp" data-still="{pre}assets/img/anim/{name}_f" data-n="6">'
                f'<img src="{pre}assets/img/anim/{name}.webp" alt="{E(alt)}" width="496" height="279" loading="lazy">'
                f'<figcaption><span class="tag">움직이는 그림</span> {cap} <span class="btns"><button type="button" class="ap">멈춤</button><button type="button" class="an">다음 장면 ▶</button></span></figcaption></figure>')
    if not os.path.exists(f'assets/img/scenes/{name}.webp'): return ''
    w,h=(1200,800) if name.startswith(('scene_','judge_','comfort_')) else (1600,900)
    return f'<figure class="ofig {cls}"><img src="{pre}assets/img/scenes/{name}.webp" alt="{E(alt)}" width="{w}" height="{h}" loading="lazy">'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def chapter(c):
    h=f'<section class="level" id="{c["id"]}"><div class="wrap stack">'
    h+=f'<div class="lvhead"><div class="num">{c["num"]}</div><h2>{c["title"]}</h2><div class="tags">'+''.join(f'<span class="tag">{t}</span>' for t in c['tags'])+'</div></div>'
    n=int(c['id'][2:]);h+=fig(f'scene_ch{n:02d}',cls='chscene')
    h+=dialog(c['open'])
    if c.get('review'): h+=f'<div class="review"><b>30초 복습 — {c["review"][0]}</b><br>{c["review"][1]}</div>'
    if c.get('why') or c.get('math'):
        h+='<div class="easy">'+(whybox(c['why'],c.get('model',True)) if c.get('why') else '')+(mathbox(c['math']) if c.get('math') else '')+'</div>'
    ex=[fig(x) for x in EXTRA.get(c['id'],[])]
    if any(ex): h+='<div class="figrow"><div class="figh">그림으로 한 번 더</div>'+''.join(ex)+'</div>'
    if c.get('pair'): h+=f'<div class="pair"><div><h3>일상으로 치면</h3>{c["pair"][0]}</div><div><h3>실제로는 이런 곳에</h3>{c["pair"][1]}</div></div>'
    h+=dialog(c['talk'],'dialog lvtalk')
    h+=f'<div class="panel" id="{c["id"]}-panel"><div class="ptitle">🧪 실험 — {c["panel_title"]}</div>{c["panel"]}</div>'
    if c.get('aicheck'): h+=f'<div class="aicheck"><div class="h">🤖 AI 판단 코너 — 이 결과, 그대로 믿어도 될까?</div>{c["aicheck"]}</div>'
    h+=f'<div class="explain"><h3>풀이</h3>{c["explain"]}</div>'
    if c.get('more'): h+=f'<details class="more"><summary>{c["more"][0]}</summary>{c["more"][1]}</details>'
    h+=f'<div class="limit"><b>이 챕터의 한계</b> — {c["limit"]}</div>'
    if c.get('code'): h+='<details class="code"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다)</summary><dl class="codemap">'+''.join(f'<dt>{E(a)}</dt><dd>{b}</dd>' for a,b in c['code'])+'</dl></details>'
    q=c['quiz'];h+=f'<div class="quiz" id="{c["id"]}-quiz" data-ans="{q["ans"]}" data-ok="{E(q["ok"])}" data-no="{E(q["no"])}"><div class="q">확인 퀴즈 · {q["q"]}</div><div class="opts">'+''.join(f'<button type="button">{o}</button>' for o in q['opts'])+'</div><div class="fb" aria-live="polite"></div></div>'
    return h+'</div></section>'
def judge(b):
    """평가단 판정: 발표 → 예측 → 결과 열기 → 평가위원 셋의 확인 → 평가단장 판정"""
    checks=''.join(f'<div class="chk {w}">{spr(w,"think",cls="cj")}<div><div class="nm">{CAST[w]["label"]} · {t}</div><div class="res">{r}</div></div></div>' for w,t,r in b['checks'])
    return f'''<section class="sec judge" id="judge"><div class="wrap stack">
<div><div class="kicker">평가단 판정 · {b['round']}</div><h2>{b['title']}</h2></div>
{fig('judge_part'+b['id'][1:],cls='wide')}
{dialog(b['before'])}
<div class="stage" id="{b['id']}" data-ans="{b['ans']}">
 <div class="pres">{spr(b['who'],'spark',cls='lead')}<div><div class="nm">{CAST[b['who']]['label']}의 발표</div><div class="claimtxt">{b['claim']}</div><div class="big">{b['claim_score']}</div></div></div>
 <div class="predict"><b>평가단이 열기 전에 먼저 골라 보세요:</b><button type="button" data-p="pass">통과</button><button type="button" data-p="redo">재검토</button></div>
 <button class="go open" type="button">평가단장 주판봇: 확인 결과 열기</button>
 <div class="checks hidden">{checks}</div>
</div>
<p class="predres note" aria-live="polite"></p>
<div class="after hidden stack">{dialog(b['after'])}<div class="verdict">{b['verdict']}</div></div>
</div></section>'''
def comfort(c):
    return f'''<section class="sec comfort" id="comfort"><div class="wrap stack"><div><div class="kicker">위로와 원리</div><h2>{c['title']}</h2></div>
{fig(c['img'],cls='wide')}
{dialog(c['lines'])}<div class="principle"><div class="h">오늘 꼭 가져갈 원리</div><ol>{''.join(f'<li>{p}</li>' for p in c['principles'])}</ol></div></div></section>'''
def kg_section(P,nodes,edges):
    return f'''<section class="sec" id="kg"><div class="wrap stack"><div><div class="kicker">지식 색인</div><h2>이 페이지에 나온 개념 지도</h2>
<p class="note">항목을 누르면 본문의 그 자리로 갑니다. 개념 {len(nodes)}개, 관계 {len(edges)}개.</p></div>
<div class="kgwrap" id="kg-list"></div><details id="kg-edges" class="kgedges"></details></div></section>'''
def export_section(P,pre=''):
    return f'''<section class="sec" id="export"><div class="wrap stack"><div><div class="kicker">꾸러미</div><h2>내려받기 — 개념 지도·참고 자료·페이지 정보</h2>
<p class="note">다른 도구(온톨로지 편집기, 문헌 관리기)로 옮길 때 씁니다. 같은 파일이 저장소 <code>kg/</code> 폴더에도 있습니다.</p></div>
<div class="btns"><button data-dl="kg-raw" data-name="{P['slug']}.kg.json">개념 지도 (kg.json)</button><button data-dl="kg-ld" data-name="{P['slug']}.jsonld">연결 데이터 (JSON-LD)</button><button data-dl="refs-csl" data-name="{P['slug']}.refs.json">참고 자료 (CSL-JSON)</button><button data-dl="page-meta" data-name="{P['slug']}.meta.json">페이지 정보</button></div>
<div class="say haru">{spr('haru','smile')}<div><span class="who">조수 하루</span>참고 자료 목록도 꾸러미에 넣어 두었어요. 원자료 학습 노트와, 처음 제안된 논문·교과서예요.</div></div>
<div class="tbl"><table><tr><th>참고 자료</th><th>쓰인 곳</th></tr>{''.join(f"<tr><td>{r['cite']}</td><td>{r['use']}</td></tr>" for r in P['refs'])}</table></div></div></section>'''
def jsonld(P,nodes,edges):
    g=[{'@id':n['id'],'@type':'lab:'+n['type'],'name':n['label']['ko'],**({'description':n['definition']['ko']} if n.get('definition') else {})} for n in nodes]
    return {'@context':{'lab':SITE+'ns#','name':'http://schema.org/name','description':'http://schema.org/description'},'@graph':g,
            'lab:edges':[{'s':e['s'],'p':e['p'],'o':e['o']} for e in edges]}
def build_kg(P):
    nodes=[];edges=[]
    for (i,t,ko,en,anchor,lv,df,fam) in P['nodes']:
        n={'id':i,'type':t,'label':{'ko':ko,'en':en},'page':P['slug'],'anchor':anchor,'level':lv,'status':'known','confidence':'high','coverage':'explained','family':fam,'match':[],'domain':['ai']}
        if df: n['definition']={'ko':df}
        nodes.append(n)
    for c in P.get('chapters',[]):
        nodes.append({'id':f"lab:simulation/{P['slug']}-{c['id']}",'type':'Simulation','label':{'ko':c['panel_title'],'en':c['id']+' experiment'},'page':P['slug'],'anchor':'#'+c['id']+'-panel','level':1,'status':'known','confidence':'high','coverage':'explained','match':[]})
        nodes.append({'id':f"lab:quiz/{P['slug']}-{c['id']}-1",'type':'QuizItem','label':{'ko':c['quiz']['q'],'en':c['id']+' quiz'},'page':P['slug'],'anchor':'#'+c['id']+'-quiz','level':1,'status':'known','confidence':'high','coverage':'explained','match':[]})
        edges.append({'s':c['concept'],'p':'lab:demonstratedBy','o':f"lab:simulation/{P['slug']}-{c['id']}",'anchor':'#'+c['id']+'-panel','confidence':'high'})
        edges.append({'s':f"lab:quiz/{P['slug']}-{c['id']}-1",'p':'lab:assesses','o':c['concept'],'anchor':'#'+c['id']+'-quiz','confidence':'high'})
    for r in P['refs']:
        nodes.append({'id':'lab:work/'+r['id'],'type':'Work','label':{'ko':r['short'],'en':r['csl']['title']},'page':P['slug'],'anchor':'#export','level':2,'status':'known','confidence':'high','coverage':'explained','match':[]})
    for (s,p,o,a) in P['edges']: edges.append({'s':s,'p':p,'o':o,'anchor':a,'confidence':'high'})
    ids={n['id'] for n in nodes}
    for e in edges: assert e['s'] in ids or e['o'] in ids, e
    refs_=[dict(r['csl'],id=r['id'],lab={'work':'lab:work/'+r['id'],'role':r['role'],'supports':[],'locs':[],'verified':r['verified'],'checkedBy':r['checked'],'checkedSource':'author-memory'}) for r in P['refs']]
    meta={'title':P['title'],'number':P['num'],'series':SERIES,'about':P['about'],'basedOn':[r['id'] for r in P['refs'] if r['role']=='primary'],'educationalLevel':'입문',
          'creator':[{'name':AUTHOR,'role':'author','url':AUTHOR_URL}],'contributor':[{'name':'AI 보조 제작','role':'assistant'}],'date':TODAY,'version':'1.0','language':['ko'],'license':'','url':SITE+P['file'],
          'registry':'KG_00_registry 0.2','learningResourceType':'interactive explainer','skill':SKILL,'suggestedCitation':f"{AUTHOR} ({TODAY[:4]}). {P['title']}. {SERIES} {P['num']}, v1.0."}
    kgd={'version':'1.0','page':P['slug'],'nodes':nodes,'edges':edges}
    for nm,obj in [('kg',kgd),('refs',refs_),('meta',meta)]:
        json.dump(obj,open(f"kg/{P['slug']}.{nm}.json",'w'),ensure_ascii=False,indent=1)
    return kgd,refs_,meta
def kg_scripts(kgd,refs_,meta,P):
    return (f'<script type="application/json" id="kg-raw">{json.dumps(kgd,ensure_ascii=False)}</script><script type="application/ld+json" id="kg-ld">{json.dumps(jsonld(P,kgd["nodes"],kgd["edges"]),ensure_ascii=False)}</script>'
            f'<script type="application/json" id="refs-csl">{json.dumps(refs_,ensure_ascii=False)}</script><script type="application/json" id="page-meta">{json.dumps(meta,ensure_ascii=False)}</script>')
def head(P,pre=''):
    ld={'@context':'https://schema.org','@type':'LearningResource','name':P['title'],'description':P['desc'],'inLanguage':'ko','educationalLevel':'입문',
        'creator':{'@type':'Person','name':AUTHOR,'url':AUTHOR_URL,'affiliation':AFFIL},'isPartOf':SERIES,'url':SITE+P['file']}
    return f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(P['title'])} · {SERIES}</title><meta name="description" content="{E(P['desc'])}"><meta name="author" content="{AUTHOR}">
<meta name="ahnboat:skill" content="{SKILL}">
<meta property="og:title" content="{E(P['title'])}"><meta property="og:description" content="{E(P['desc'])}"><meta property="og:type" content="article">
<meta property="og:image" content="{SITE}{P['og']}"><meta property="og:url" content="{SITE}{P['file']}"><meta name="twitter:card" content="summary_large_image">
<meta name="citation_title" content="{E(P['title'])}"><meta name="citation_author" content="{AUTHOR}"><meta name="citation_publication_date" content="{TODAY.replace('-','/')}">
<link rel="stylesheet" href="{pre}assets/engine.css?v=3"><link rel="stylesheet" href="{pre}assets/ofl.css?v=1"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>'''
def footer(P,pre=''):
    return f'''<footer><div class="wrap stack" style="gap:16px">{P.get('nextprev','')}
<p>글 · {AUTHOR} (<a href="{AUTHOR_URL}">{AUTHOR_URL}</a>) · {AFFIL}</p>
<p class="note">숫자는 원자료와 같은 규칙으로 만든 교육용 합성 데이터(120개, 씨앗 17)와 원자료의 공부 시간 표로 계산했습니다. 실제 학생·가게와 관계없어요.</p></div></footer>
<script src="{pre}assets/sprites.js"></script><script src="{pre}assets/reg.js"></script><script src="{pre}assets/data.js"></script><script src="{pre}assets/engine.js"></script><script src="{pre}assets/ofl.js"></script>'''
def page(P,idx):
    kgd,refs_,meta=build_kg(P)
    h=head(P)+nav(P['file'])
    h+=f'<figure class="cover"><img src="{P["cover"]}" alt="{E(COVER_ALT[P['cover'].split('cover_')[1].split('.')[0]])}" width="1600" height="900"></figure>'
    h+=f'<header class="hero" id="top"><div class="wrap"><div class="kicker">{SERIES} · {P["num"]}</div><h1>{P["title"]}</h1><p class="sub">{P["sub"]}</p>{claimboard(idx)}<div style="margin-top:24px">{dialog(P["hero"])}</div></div></header>'
    w,y,u=P['plain']
    h+=f'''<section class="sec" id="plain"><div class="wrap stack"><h2>처음 오신 분께 — 이 페이지를 3줄로</h2>
<div class="three"><div><b>무엇을</b>{w}</div><div><b>왜 중요한가</b>{y}</div><div><b>실제로는</b>{u}</div></div>
<p class="note">코드나 수식을 몰라도 됩니다. 그림을 움직이고, 작은 숫자로 한 번씩 같이 계산하면 충분해요. 처음엔 다들 "훈련 점수가 좋으면 좋은 모델"이라고 생각해요. 그 생각을 천천히 바꿔 가면 됩니다.</p>
<details class="abbr"><summary>이 페이지에 나오는 영어 약어 풀이</summary><dl class="abbr">{''.join(f"<dt>{a}</dt><dd><b>{ABBR[a][0]}</b> — {ABBR[a][1]}</dd>" for a in P['abbr'])}</dl></details></div></section>'''
    h+=f'<section class="sec" id="cast"><div class="wrap stack"><h2>등장인물</h2>{cast_html()}</div></section>'
    h+=f'<section class="sec" id="why"><div class="wrap stack"><h2>왜 이 파트를 배우나</h2>{P["why"]}</div></section>'
    h+=f'<section class="sec" id="map"><div class="wrap stack"><h2>큰 그림 — 지금 어디쯤?</h2>{bigmap(P["slug"])}<p>{P["where"]}</p></div></section>'
    for c in P['chapters']: h+=chapter(c)
    h+=judge(P['judge'])+comfort(dict(P['comfort'],img='comfort_part'+str(idx+1)))
    h+=f'<section class="sec" id="exam"><div class="wrap stack"><div><div class="kicker">{P["num"]} 쪽지시험</div><h2>박사의 쪽지시험 — 5문항</h2><p class="note">처음 고른 답으로 채점해요. 틀려도 다시 눌러 해설을 볼 수 있어요. 기록은 저장하지 않습니다.</p></div>'
    h+=dialog([('doc','smile','계산기는 필요 없어요. 작은 숫자로 손계산 한 번이면 됩니다. 막히면 문항 아래 챕터 링크로 돌아가도 괜찮아요.')])
    h+='<div class="exam">'+''.join(f'<div class="quiz" id="exam-{i+1}" data-ans="{q["ans"]}" data-ok="{E(q["ok"])}" data-no="{E(q["no"])}" data-ref="{q["ref"]}" data-refname="{E(q["refname"])}"><div class="q">{i+1}. {q["q"]}</div><div class="opts">'+''.join(f'<button type="button">{o}</button>' for o in q['opts'])+f'</div><div class="fb" aria-live="polite"></div><div class="note">관련: <a href="{q["ref"]}">{q["refname"]}</a></div></div>' for i,q in enumerate(P['exam']))
    h+='<p class="exam-score" aria-live="polite">아직 푼 문항이 없어요.</p></div></div></section>'
    h+=f'<section class="sec" id="summary"><div class="wrap stack"><h2>정리</h2>{P["summary"]}</div></section>'
    h+=f'<section class="sec" id="outro"><div class="wrap stack"><h2>아웃트로</h2>{dialog(P["outro"])}</div></section>'
    h+=kg_section(P,kgd['nodes'],kgd['edges'])+export_section(P)+kg_scripts(kgd,refs_,meta,P)
    h+='<div class="floatscore" id="floatscore" aria-live="polite"><span>내 판정 예측 <b class="fs-me">아직</b></span></div>'
    h+=footer(P)+f'<script src="{P["js"]}"></script></body></html>'
    open(P['file'],'w').write(h)
    return len(kgd['nodes']),len(kgd['edges'])
def finish_images(files):
    """그림 주소에 내용 해시를 붙이고, 웹피를 못 여는 브라우저를 위한 PNG 대체 그림을 단다"""
    def _v(m):
        f=m.group(2);hh=hashlib.md5(open(f.replace('../',''),'rb').read()).hexdigest()[:8]
        return f'{m.group(1)}{f}?v={hh}'
    for fn in files:
        if not os.path.exists(fn): continue
        t=open(fn).read()
        t=re.sub(r'<img src="((?:\.\./)?)assets/img/(cover_[a-z0-9]+)\.webp(?:\?v=[0-9a-f]+)?"',lambda m:f'<picture><source type="image/webp" srcset="{m.group(1)}assets/img/{m.group(2)}.webp"><img src="{m.group(1)}assets/img/{m.group(2)}.png"',t)
        t=re.sub(r'(<picture>.*?<img [^>]*>)(?!</picture>)',r'\1</picture>',t,flags=re.S)
        t=re.sub(r'(srcset="|src="(?:\.\./)?|content="'+re.escape(SITE)+r')((?:\.\./)?assets/img/[a-z0-9_]+\.(?:webp|png))(?:\?v=[0-9a-f]+)?',_v,t)
        open(fn,'w').write(t)
if __name__=='__main__':
    for i,p in enumerate(PARTS):
        try: m=importlib.import_module(p['slug'])
        except ModuleNotFoundError: print('skip',p['slug']); continue
        P=dict(p,**m.PAGE)
        print(P['file'],page(P,i))
    for _m in ['index_page','practice_page']:
        try: importlib.import_module(_m).build(globals())
        except ModuleNotFoundError: print('skip',_m)
    finish_images(['index.html','practice/index.html']+[p['file'] for p in PARTS])

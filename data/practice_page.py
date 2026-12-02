# practice_page.py — 마지막 장 실전 연습장 (문구)
from common import *
SCENES=[
 ('school','sc1','<b>과외 학원</b>이에요. 학생마다 주당 숙제 시간(0~12시간)과 모의고사 향상 점수가 있어요. 숙제가 적당할 때 가장 많이 오르고, 너무 많으면 지쳐서 덜 올라요. 곡선의 차수와 릿지 세기를 정해, 다음 학기 학생(검증 60명)의 향상 점수를 맞혀야 해요.',
   [('sc1-s1','모은 학생 수 n (명)',20,200,5,40,''),('sc1-s2','점수의 들쭉날쭉함(잡음 표준편차)',1,3,0.2,1.6,'')],[('sc1-s3','곡선 차수',1,12,1,12,''),('sc1-s4','릿지 세기 log₁₀ α (−4 = 0.0001, 2 = 100)',-4,2,1,-4,'')],'',
   '<a href="../part1_sia.html#ch4">챕터 4 과적합</a> · <a href="../part2_moa.html#ch8">챕터 8 릿지</a> · <a href="../part2_moa.html#ch10">챕터 10 학습 곡선</a>'),
 ('bakery','sc2','<b>동네 빵집</b>이에요. 지난 120일의 하루 판매량으로 앞으로 30일을 예측해요. 예측 방법은 "가까운 날 k일의 평균"이에요. 손님이 꾸준히 늘고 있다면(추세), 어떻게 나눠 검증해야 미래 오차를 정직하게 미리 알 수 있을까요?',
   [('sc2-s1','하루에 늘어나는 손님(추세, 명/일)',0,2,0.25,1,'')],[('sc2-s2','이웃 날 수 k',1,28,1,7,'')],'<div class="btns"><button type="button" id="sc2-b1" class="on">무작위 5겹으로 검증</button><button type="button" id="sc2-b2">시간 순서로 검증</button></div>',
   '<a href="../part3_haru.html#ch14">챕터 14 그룹·시간 나누기</a> · <a href="../part3_haru.html#ch11">챕터 11 나누기의 흔들림</a>'),
 ('walk','sc3','<b>걷기 앱</b>이에요. 사용자 30명이 6번씩 기록한 걸음 수·키로 소모 열량을 맞혀요. 예측 방법은 "가장 비슷한 기록 k개의 평균"이에요. 앱은 내일 <b>새로 가입하는 사용자</b>에게 쓰여요. 사람마다 체질 차이가 클수록 같은 사람의 기록끼리 닮아요.',
   [('sc3-s1','사람마다 체질 차이(표준편차, kcal)',3,12,1,8,'')],[('sc3-s2','비슷한 기록 수 k',1,20,1,1,'')],'<div class="btns"><button type="button" id="sc3-b1" class="on">기록 단위로 섞어 5겹</button><button type="button" id="sc3-b2">사용자 단위로 5겹</button></div>',
   '<a href="../part3_haru.html#ch14">챕터 14 그룹 나누기</a> · <a href="../part3_haru.html#ch12">챕터 12 K겹 교차검증</a>'),
]
def rng(i,lab,mn,mx,st,val,unit):
    return f'<label>{lab} = <span id="{i.replace("-s","-v")}"></span>{unit}<input type="range" id="{i}" min="{mn}" max="{mx}" step="{st}" value="{val}"></label>'
def build(g):
    dialog,head,nav,footer=g['dialog'],g['head'],g['nav'],g['footer']
    sc=''
    for key,p,situ,env,dec,extra,links in SCENES:
        envh=''.join(rng(*e) for e in env); dech=''.join(rng(*d) for d in dec)+extra
        sc+=f'''<section class="scene" id="sc-{key}"><div class="stack" style="gap:22px">
<div class="situ"><b>상황</b> — {situ}</div>
<div class="board"><div class="env"><div class="lbl">🟢 환경 조건 (바깥 사정)</div>{envh}</div><div class="dec"><div class="lbl">🔵 내 결정</div>{dech}</div></div>
<div class="stat four" id="{p}-score"></div>
<div class="row"><div class="plot" id="{p}-p"></div><div class="plot" id="{p}-c"></div></div>
<div class="dialog" id="{p}-talk"></div>
<div class="missions"><b>미션</b> <span class="note">(손잡이를 움직이면 판정을 시작해요)</span><ol id="{p}-ms"></ol></div>
<div class="review"><b>배운 곳 다시 보기</b> — {links}</div></div></section>'''
    P=dict(slug='practice',file='practice/index.html',num='마지막 장',title='실전 연습장 — 세 사업장에서 정직하게 검증하기',
      desc='과적합·정규화·교차검증을 가상 사업장(과외 학원·동네 빵집·걷기 앱)에서 직접 조작하는 시뮬레이터. 사업장마다 미션 3개, 자동 판정.',og='assets/img/og_practice.webp')
    h=head(P,'../').replace('href="../assets/ofl.css?v=1">','href="../assets/ofl.css?v=1"><link rel="stylesheet" href="practice.css?v=1">')+nav('practice')
    h+='<figure class="cover"><img src="../assets/img/cover_practice.webp" alt="픽셀아트 연구실 조종실. 벽의 화면 세 개에 SCHOOL·BAKERY·WALK라는 이름과 그래프가 떠 있고, 그 아래 색깔 단추가 달린 조종대가 있다. 박사와 초파리가 가운데에 서 있고, 시아·모아·하루와 주판봇·X1이 둘러서 지켜본다" width="1600" height="900"></figure>'
    h+=f'''<header class="hero"><div class="wrap"><div class="kicker">{SERIES} · 마지막 장</div><h1>실전 연습장</h1><p class="sub">세 파트에서 배운 손잡이를 가상 사업장에서 직접 돌려 봅니다. 사업장마다 "실제"로 쓰일 데이터(다음 학기 학생, 다음 30일, 새 사용자)를 미리 만들어 두었어요. 여러분의 검증 방법이 그 실제 오차를 얼마나 정직하게 미리 알려 주는지가 핵심이에요. 주소 끝에 #school, #bakery, #walk를 붙이면 그 사업장이 바로 열려요.</p>
<div style="margin-top:18px">{dialog([('doc','smile','사업장마다 미션이 세 개예요. ① 정직한 검증으로 좋은 선택 찾기 ② 함정 직접 보기 ③ 조건을 바꿔도 결론이 유지되는지 확인.'),('robo','firm','평가단도 지켜본다. 이번엔 너무 좋은 숫자가 나오면 내가 먼저 의심하겠다.')])}</div></div></header>
<main class="wrap stack" style="padding-bottom:40px"><div class="tabs" role="tablist" aria-label="사업장 고르기"><button data-t="school">① 과외 학원 (차수·릿지)</button><button data-t="bakery">② 동네 빵집 (시간 순서)</button><button data-t="walk">③ 걷기 앱 (사용자 단위)</button></div>
{sc}
<div class="limit"><b>마무리 질문</b> — 세 사업장 모두에서 "가장 좋아 보이는 검증 점수"와 "실제로 쓸 때의 오차"가 같았나요? 학원에서는 학생 수와 차수가, 빵집에서는 시간 순서가, 걷기 앱에서는 사람 단위가 둘 사이를 벌렸어요. 실제 일에서는 "실제" 오차를 미리 볼 수 없으니, 처음부터 쓰임에 맞게 나누고 여러 번 검증하는 수밖에 없어요.<br><span class="note">모형의 한계: 모든 데이터는 단서 몇 개로 단순하게 만든 교육용 예시입니다. 실제 학원·가게·앱 운영이나 투자 판단의 근거가 아닙니다.</span></div></main>'''
    P['nextprev']='<div class="nextprev"><a href="../part3_haru.html">← 파트 3 하루의 운 좋은 한 번</a><a href="../index.html">목차로 →</a></div>'
    h+=footer(P,'../').replace('<script src="../assets/ofl.js"></script>','<script src="../assets/ofl.js"></script><script src="core.js"></script>')+'<script src="practice.js"></script></body></html>'
    open('practice/index.html','w').write(h);print('practice/index.html')

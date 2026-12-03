# index_page.py — 목차 페이지
from figures import COVER_ALT
def build(g):
    spr,dialog,nav,claimboard,cast_html,head,footer=[g[k] for k in ['spr','dialog','nav','claimboard','cast_html','head','footer']]
    P=dict(slug='index',file='index.html',num='목차',title='과적합 연구실 — "제 모델이 최적이에요!"의 함정',
      desc='머신러닝을 처음 배우는 분을 위한 과적합·교차검증 해설 시리즈. 시아·모아·하루가 각자 "최적화했다"고 발표했다가 평가단(주판봇·X1·X2·X3)에게 재검토 판정을 받고, 박사와 초파리에게 위로받으며 왜 훈련 데이터에 지나치게 맞추면 안 되는지, 왜 여러 번 검증하는지 배웁니다.',og='assets/img/og_index.webp')
    h=head(P)+nav('index.html')
    h+='<figure class="cover"><img src="assets/img/cover_index.webp" alt="'+COVER_ALT['index']+'" width="1600" height="900"></figure>'
    h+=f'''<header class="hero" id="top"><div class="wrap"><div class="kicker">연구실 해설 시리즈 · 목차</div><h1>과적합 연구실</h1>
<p class="sub">세 인턴이 차례로 "제 모델이 최적이에요!"라고 발표합니다. 평가단은 매번 <b>재검토</b>를 외치고, 박사와 초파리는 혼난 인턴을 위로하며 원리를 알려 줘요. 세 발표를 따라가면, 머신러닝을 처음 배우는 분도 <b>왜 훈련 데이터에 지나치게 맞추면 안 되는지</b>, <b>왜 여러 번 검증하는지</b> 스스로 설명할 수 있게 됩니다.</p>
{claimboard(0)}<div style="margin-top:24px">{dialog([('doc','smile','어서 와요. 오늘은 인턴들의 모델 발표회예요. 저는 발표가 끝나면 인턴들과 이야기를 나누는 역할이에요.'),('robo','firm','평가단장 주판봇이다. X1·X2·X3와 함께, 발표된 숫자가 정말 믿을 만한지 확인한다.'),('x1','smile','저는 "처음 보는 데이터에서도?", X2는 "다르게 나눠도?", X3는 "답이 새어 들어간 곳은?"을 확인해요.'),('fly','point','나는 혼난 인턴들 옆에 있을 거야. 나도 다 해 본 실수거든.'),('haru','smile','평소에는 수식이 나오면 여러분 대신 물어보는 조수인데, 파트 3에서는 제가 발표자예요!')])}</div></div></header>'''
    h+='''<section class="sec" id="plain"><div class="wrap stack"><h2>처음 오신 분께 — 이 시리즈를 3줄로</h2>
<div class="three"><div><b>무엇을</b>모델이 데이터를 <b>외운 것</b>(과적합)인지 <b>규칙을 배운 것</b>(일반화)인지 구별하고, 그것을 정직하게 재는 법(검증·시험 나누기, 교차검증)을 배웁니다.</div><div><b>왜 중요한가</b>훈련 점수만 보고, 시험 데이터로 여러 번 고르고, 한 번 나눈 결과를 믿으면 숫자가 부풀려져요. 배포한 뒤에야 실망하게 됩니다.</div><div><b>실제로는</b>모델을 만드는 모든 곳에서 "검증 점수는? 몇 겹 교차검증? 시험 데이터는 봉인했나? 새는 곳은?"을 먼저 묻습니다.</div></div>
<p class="note">중학교 수학(평균, 제곱, 일차·이차함수, 집합)이면 충분해요. 표준편차와 절댓값은 나올 때 하루의 질문 상자에서 하나씩 풀어 드려요. 코드는 몰라도 되고, 궁금한 분을 위해 접어 둔 상자에만 넣었어요.</p></div></section>'''
    h+=f'<section class="sec" id="cast"><div class="wrap stack"><h2>등장인물 — 발표자 · 평가단 · 지도·위로</h2>{cast_html()}</div></section>'
    h+='''<section class="sec" id="rule"><div class="wrap stack"><h2>발표회 진행 방식</h2><ol style="display:flex;flex-direction:column;gap:10px;margin:0;padding-left:22px">
<li>파트마다 인턴 한 명이 "최적화했다"며 숫자 하나를 발표합니다.</li><li>챕터를 지나며 그 숫자를 확인하는 데 필요한 개념을 하나씩 직접 실험해요.</li>
<li>파트 끝 <b>평가단 판정</b>에서 "통과"와 "재검토" 중 하나를 먼저 골라 보세요. 그다음 평가위원 셋의 확인 결과가 열립니다.</li>
<li>판정 뒤 <b>박사와 초파리의 위로</b>에서 실수의 원리를 정리하고, 다음 파트로 넘어가요.</li>
<li>숫자는 원자료와 같은 규칙으로 만든 교육용 합성 데이터예요. 실제 학생·가게와 관계없어요.</li></ol></div></section>'''
    fig=g['fig']
    h+='<section class="sec" id="journey"><div class="wrap stack"><h2>데이터의 여행 — 나뉘고, 배우고, 검증되기</h2><p class="note">글을 읽기 전에 그림 네 장으로 전체 흐름을 먼저 보세요. 파랑 = 훈련, 노랑 = 검증, 빨강 = 시험(봉인).</p><div class="figrow two">'+''.join(fig(n) for n in ['journey_split','journey_train','journey_validate','journey_kfold'])+'</div><div class="figrow two">'+fig('anim_split')+fig('anim_overfit')+'</div></div></section>'
    cards=[('part1_sia.html','part1','파트 1 · 챕터 1~5','시아의 12차 곡선','일반화 → MSE → 과소적합 → 과적합 → 편향과 분산. 발표: "훈련 오차 최저 12차가 최적!"','약 35분 · 실험 5개 · 판정 1'),
     ('part2_moa.html','part2','파트 2 · 챕터 6~10','모아의 시험지 미리 보기','훈련·검증·시험 → 고르는 과정의 과적합 → 릿지(L2) → 라쏘(L1)·조기 종료 → 학습 곡선. 발표: "시험 점수 최고 설정!"','약 40분 · 실험 5개 · 판정 2'),
     ('part3_haru.html','part3','파트 3 · 챕터 11~16','하루의 운 좋은 한 번','나누기의 흔들림 → K겹 교차검증 → 층화 → 그룹·시간 → 정보 새기·파이프라인 → 그리드 탐색. 발표: "1.27과 0.43!"','약 45분 · 실험 6개 · 판정 3'),
     ('practice/index.html','practice','마지막 장','실전 연습장','과외 학원 · 동네 빵집 · 걷기 앱에서 차수·벌점·나누기 방법을 직접 정해 봅니다','사업장 3곳 · 미션 9개 자동 판정')]
    h+=f'''<section class="sec" id="map"><div class="wrap stack"><h2>차례 — 세 발표, 열여섯 챕터</h2><div class="cards">{''.join(f'<a href="{f}"><img src="assets/img/thumb_{k}.webp" alt="" width="960" height="420" loading="lazy"><div class="n">{n}</div><div class="t">{t}</div><div class="d">{d}</div><div class="m">{m}</div></a>' for f,k,n,t,d,m in cards)}</div>
<div class="tbl"><table><tr><th>발표</th><th>믿은 숫자</th><th>평가단이 찾은 문제</th><th>배우는 원리</th></tr>
<tr><td>1 시아</td><td>훈련 MSE 2.615</td><td>훈련 데이터로 골랐다(처음 보는 데이터에선 2차가 나음)</td><td>실력은 처음 보는 데이터에서 · 과소적합과 과적합 · 편향과 분산</td></tr>
<tr><td>2 모아</td><td>시험 MSE 2.458</td><td>시험 데이터로 60번 골랐다(실제 2.578)</td><td>훈련·검증·시험 역할 · 고르는 과정의 과적합 · 정규화 세기는 검증으로</td></tr>
<tr><td>3 하루</td><td>검증 1.27 · 교차검증 0.43</td><td>운 좋은 한 번 · 답이 새어 들어감</td><td>K겹 교차검증 평균 ± 흔들림 · 층화·그룹·시간 · 파이프라인</td></tr></table></div>
<div class="principle" style="border:2px solid #ddd3f6;border-radius:16px;padding:16px 20px"><b>세 파트를 하나로 잇는 질문</b> — "이 점수를 낸 데이터가, 고르거나 배우는 데 쓰인 적이 있나?" 있었다면 그 점수는 부풀려져 있어요.</div></div></section>'''
    h+='''<section class="sec" id="how"><div class="wrap stack"><h2>읽는 법</h2><div class="three"><div><b>① 그림부터</b>챕터마다 실험 패널이 있어요. 손잡이를 돌려 본 뒤 설명을 읽으면 훨씬 쉬워요.</div><div><b>② 하루의 질문 상자</b>수식이 나오면 하루가 대신 묻고, 기호 하나씩 읽는 법과 뜻을 붙였어요. 작은 숫자로 한 번씩 같이 계산해요.</div><div><b>③ 판정 먼저 맞히기</b>평가단이 결과를 열기 전에 "통과/재검토"를 골라 보세요. 맞히려고 생각하는 동안 개념이 정리돼요.</div></div>
<details open><summary>기호 사전 — 막히면 여기로 돌아오세요</summary><div class="tbl"><table><tr><th>기호</th><th>읽는 법</th><th>뜻</th><th>처음 나오는 곳</th></tr>
<tr><td>y, ŷ</td><td>와이, 와이 햇</td><td>실제 값, 모델의 예측</td><td><a href="part1_sia.html#ch1">챕터 1</a></td></tr>
<tr><td>MSE, Σ</td><td>엠에스이, 시그마</td><td>빗나감 제곱의 평균, 모두 더하기</td><td><a href="part1_sia.html#ch2">챕터 2</a></td></tr>
<tr><td>xᵏ, 차수</td><td>엑스의 k제곱</td><td>곡선이 몇 번 구부러질 수 있나</td><td><a href="part1_sia.html#ch4">챕터 4</a></td></tr>
<tr><td>편향², 분산</td><td>편향 제곱, 분산</td><td>늘 같은 쪽으로 빗나감, 데이터마다 흔들림</td><td><a href="part1_sia.html#ch5">챕터 5</a></td></tr>
<tr><td>α, Σw², Σ|w|</td><td>알파</td><td>벌점 세기, 릿지(L2) 벌점, 라쏘(L1) 벌점</td><td><a href="part2_moa.html#ch8">챕터 8</a>·<a href="part2_moa.html#ch9">9</a></td></tr>
<tr><td>K, SD</td><td>케이, 표준편차</td><td>겹의 수, 겹마다 점수가 퍼진 정도</td><td><a href="part3_haru.html#ch11">챕터 11</a>·<a href="part3_haru.html#ch12">12</a></td></tr>
<tr><td>∩</td><td>교집합</td><td>두 집합에 모두 들어 있는 것</td><td><a href="part3_haru.html#ch14">챕터 14</a></td></tr>
<tr><td>neg MSE</td><td>음수 MSE</td><td>−를 붙인 MSE(클수록 좋음)</td><td><a href="part3_haru.html#ch16">챕터 16</a></td></tr></table></div></details>
<details><summary>원자료에서 바로잡은 곳</summary><ul>
<li><b>13쪽 학습 곡선:</b> 실선(training)이 높게 시작해 내려오고 점선(validation)이 낮게 시작해 올라가요. 보통은 반대여서 두 이름표가 바뀐 것으로 보고, 이 시리즈에서는 바꿔서 그립니다 → <a href="part2_moa.html#ch10">챕터 10</a></li>
<li><b>19쪽 K겹 그림:</b> 돌아가며 떼어 내는 묶음에 "Test"라고 적혀 있지만 본문은 검증(validation)이라고 불러요. 마지막 시험 데이터와 헷갈리지 않게 "검증"으로 바꿉니다 → <a href="part3_haru.html#ch12">챕터 12</a></li>
<li><b>25쪽 코드:</b> 크기 맞춤(StandardScaler)이 빠져 있어, 그대로 돌리면 12차 결과가 2.627 / 2.840으로 표(2.615 / 2.937)와 달라요. 크기 맞춤을 넣으면 표와 정확히 같아져서 넣은 값으로 바꿉니다 → <a href="part1_sia.html#ch4">챕터 4</a></li>
<li><b>26쪽 표:</b> 모든 차수에 릿지(alpha=1)를 썼다는 설명이 본문에 없어요. 이 시리즈는 그 설정을 밝혀 둡니다 → <a href="part3_haru.html#ch12">챕터 12</a></li>
<li><b>32쪽 11번 풀이 "−(−2 −3 −4)/3":</b> 표기가 어색해 −((−2) + (−3) + (−4)) ÷ 3 = 3으로 바꿉니다 → <a href="part3_haru.html#ch16">챕터 16</a></li>
<li>나머지 계산(73.7, 3.75, 70.6, 9, 24/96, [24×5], [1, 1], 2.984, 20, 75 등)은 모두 다시 계산해 맞음을 확인했어요.</li></ul></details>
<details><summary>참고한 자료</summary><ul><li>EzTechExplains, 「Overfitting, Underfitting &amp; Cross-Validation — Machine Learning Study Notes」(원자료 40쪽)</li><li>James 외 (2013) <i>An Introduction to Statistical Learning</i> · Hastie 외 (2009) <i>The Elements of Statistical Learning</i></li><li>Stone (1974) 교차검증 · Kohavi (1995) K겹·층화 비교 · Cawley &amp; Talbot (2010) 고르는 과정의 과적합 · Kaufman 외 (2012) 정보 새기</li><li>Hoerl &amp; Kennard (1970) 릿지 · Tibshirani (1996) 라쏘 · Pedregosa 외 (2011) scikit-learn</li></ul></details></div></section>'''
    P['nextprev']='<div class="nextprev"><span></span><a href="part1_sia.html">→ 파트 1 시아의 12차 곡선부터 시작</a></div>'
    h+=footer(P)+'</body></html>'
    open('index.html','w').write(h)
    print('index.html')

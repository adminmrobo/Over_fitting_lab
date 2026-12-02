/* practice.js — 실전 연습장: 세 사업장 시뮬레이터 (과외 학원 · 동네 빵집 · 걷기 앱). 계산은 core.js */
(function(){const {Plot,f1,f2,f3}=LAB,C=PRC;const $=id=>document.getElementById(id);
const say=(who,mood,txt)=>`<div class="say ${who}"><img class="px" data-spr="${who}:${mood}" alt="" aria-hidden="true"><div><span class="who">${({doc:'박사',fly:'초파리',robo:'주판봇',haru:'조수 하루',sia:'인턴1 시아',moa:'인턴2 모아',x1:'X1',x2:'X2',x3:'X3'})[who]}</span>${txt}</div></div>`;
function talk(id,lines){const h=$(id);h.innerHTML=lines.map(l=>say(...l)).join('');SPR.paint(h);}
function score(id,items){$(id).innerHTML=items.map(([n,v,good])=>`<div><span>${n}</span><b class="${good===true?'good':(good===false?'badc':'')}">${v}</b></div>`).join('');}
function missions(id,ms,st){$(id).innerHTML=ms.map((m,i)=>{const ok=st.touched&&m.test(st);if(ok)m.done=true;return `<li class="${m.done?'pass':''}"><b>${m.done?'✅ 통과':'⬜ 미션 '+(i+1)}</b> ${m.text}</li>`;}).join('');}
const T={};
/* ───── 1. 과외 학원 ───── */
T.school=(function(){const st={n:40,noise:1.6,d:12,la:-4,touched:false,smallOK:false,bigOK:false};let P,Q,D,G;
 const ms=[{text:'내 설정의 검증 MSE를, 차수 1~12 × 릿지 세기 7가지 중 <b>검증 최저의 5% 안</b>으로 맞추기',test:s=>s.va<=s.bestVa*1.05},
  {text:'함정 관찰: 훈련 MSE가 <b>잡음 바닥(잡음²) 아래</b>로 내려갔는데, 실제(다음 학기 2,000명) MSE는 가능한 최저보다 <b>20% 이상 나쁜</b> 설정 만들어 보기',test:s=>s.tr<s.noise**2&&s.re>=s.bestRe*1.2},
  {text:'조건 바꾸기: 학생 수 <b>30명 이하</b>와 <b>150명 이상</b> 두 경우 모두에서 미션 1을 해내기',test:s=>s.smallOK&&s.bigOK}];
 function regen(){D=C.genA(st.n,st.noise,42);G=C.gridA(D);}
 function draw(){const a=10**st.la,e=C.evalA(D,st.d,a),bv=G.reduce((b,r)=>r.va<b.va?r:b),bestRe=Math.min(...G.map(r=>r.re));
  $('sc1-v1').textContent=st.n;$('sc1-v2').textContent=f1(st.noise);$('sc1-v3').textContent=st.d;$('sc1-v4').textContent=st.la+' (α = '+(+a.toPrecision(2))+')';
  Object.assign(st,{tr:e.tr,va:e.va,re:e.re,bestVa:bv.va,bestRe});if(st.touched&&e.va<=bv.va*1.05){if(st.n<=30)st.smallOK=true;if(st.n>=150)st.bigOK=true;}
  P.clear('main');P.clear('over');P.clear('under');D.va.X.forEach((x,i)=>P.dot('under',x,D.va.Y[i],1,{r:2.6,fill:'#f3b9ad',stroke:'none'}));D.tr.X.forEach((x,i)=>P.dot('main',x,D.tr.Y[i],0,{r:3.8}));
  P.fn('under',C.truthA,{stroke:'#22a45d','stroke-width':1.5,'stroke-dasharray':'5 4'});P.fn('over',x=>Math.max(-12,Math.min(9,e.f(x))),{stroke:'#7b4fd6','stroke-width':3},240);
  Q.clear('main');Q.clear('over');const row=[];for(let d=1;d<=12;d++)row.push(G.find(r=>r.d===d&&Math.abs(Math.log10(r.a)-st.la)<1e-6));
  Q.line('main',0.5,st.noise**2,12.5,st.noise**2,{stroke:'#22a45d','stroke-dasharray':'5 4','stroke-width':1.5});
  Q.poly('main',row.map(r=>[r.d,Math.min(Q.o.yr[1],r.tr)]),{stroke:'#3d7bd9'});Q.poly('main',row.map(r=>[r.d,Math.min(Q.o.yr[1],r.va)]),{stroke:'#e0533d','stroke-dasharray':'7 4'});
  Q.line('over',st.d,Q.o.yr[0],st.d,Q.o.yr[1],{stroke:'#7b4fd6','stroke-width':1.5});Q.text('over',1,Q.o.yr[1]*0.94,'실선 훈련 · 점선 검증 (지금 릿지 세기에서)',{'font-size':10.5,fill:'#4a475a'});
  score('sc1-score',[['훈련 MSE',f2(e.tr),e.tr<st.noise**2?false:null],['검증 MSE (60명)',f2(e.va),e.va<=bv.va*1.05],['검증 최저 (격자)',f2(bv.va)+` · ${bv.d}차, α ${+bv.a.toPrecision(2)}`],['실제 MSE (2,000명)',f2(e.re),e.re<=bestRe*1.1?true:(e.re>=bestRe*1.2?false:null)]]);
  const gap=e.va/bv.va-1;
  talk('sc1-talk',[['doc',gap<0.05?'happy':'think',gap<0.05?`좋아요. 검증 최저와 거의 같아요(차이 ${f1(gap*100)}%). 실제 MSE ${f2(e.re)}로 확인돼요.`:`검증 MSE가 최저보다 ${f1(gap*100)}% 커요. 차수와 릿지 세기를 함께 바꿔 보세요.`],
   ['sia',e.tr<st.noise**2?'shock':'smile',e.tr<st.noise**2?`훈련 MSE ${f2(e.tr)}… 잡음 바닥 ${f2(st.noise**2)}보다 낮아요. 제가 했던 실수예요!`:'훈련 MSE는 참고만 할게요. 고르는 건 검증 MSE로!'],
   ['fly','point',st.n<=30?'학생이 적으면 12차는 한 명 한 명을 따라 휘어. 릿지를 세게 하거나 차수를 낮춰 봐.':'학생이 많아지면 12차도 덜 휘어. 오른쪽 그래프에서 두 선의 간격을 봐.'],
   ['robo',st.d>=10&&st.la<=-3?'happy':'firm',st.d>=10&&st.la<=-3?'차수 12, 벌점 0에 가깝게! 가장 정교하다!':'평가단은 검증 MSE와 실제 MSE를 같이 본다.']]);
  missions('sc1-ms',ms,st);}
 return {init(){P=Plot($('sc1-p'),{xr:[0,12],yr:[-12,9],ticks:2,yticks:3,xlab:'주당 숙제 시간',ylab:'모의고사 향상 점수',aria:'숙제 시간과 향상 점수'});
   Q=Plot($('sc1-c'),{xr:[0.5,12.5],yr:[0,12],ticks:1,yticks:2,xlab:'곡선 차수',ylab:'MSE',aria:'차수별 훈련·검증 MSE'});
   const hook=(id,k,re)=>{$(id).oninput=()=>{st[k]=+$(id).value;st.touched=true;if(re)regen();draw();};};hook('sc1-s1','n',1);hook('sc1-s2','noise',1);hook('sc1-s3','d');hook('sc1-s4','la');regen();draw();},st,ms,draw,get grid(){return G;}};})();
/* ───── 2. 동네 빵집 ───── */
T.bakery=(function(){const st={trend:1,k:7,how:'random',touched:false,lowOK:false,highOK:false};let P,D;
 const ms=[{text:'내 검증 방법의 추정 MSE가 <b>실제 다음 30일 MSE의 ±35% 안</b>에 들게 하기',test:s=>Math.abs(s.est/s.real-1)<=0.35},
  {text:'함정 관찰: <b>무작위 5겹</b> 추정이 실제 미래 MSE의 <b>3분의 1 이하</b>로 나오는 경우 찾기',test:s=>s.how==='random'&&s.est<=s.real/3},
  {text:'조건 바꾸기: 추세 <b>0.5 이하</b>와 <b>1.5 이상</b> 두 경우 모두에서 미션 1을 해내기',test:s=>s.lowOK&&s.highOK}];
 function draw(){D=C.genB(st.trend,6,5);const cv=C.cvB(D,st.k,st.how),real=C.realB(D,st.k),p=C.knnT(D.T.slice(0,120),D.Y.slice(0,120),st.k);
  $('sc2-v1').textContent=f2(st.trend);$('sc2-v2').textContent=st.k;Object.assign(st,{est:cv.est,real});
  if(st.touched&&Math.abs(cv.est/real-1)<=0.35){if(st.trend<=0.5)st.lowOK=true;if(st.trend>=1.5)st.highOK=true;}
  const ymin=Math.min(...D.Y)-10,ymax=Math.max(...D.Y)+10;P=Plot($('sc2-p'),{xr:[0,150],yr:[ymin,ymax],ticks:30,yticks:Math.max(10,Math.round((ymax-ymin)/50)*10),xlab:'날짜(일)',ylab:'판매량(개)',aria:'판매량과 예측'});
  P.rect('under',120,ymin,150,ymax,{fill:'rgba(242,201,76,0.15)'});P.text('under',122,ymax-(ymax-ymin)*0.05,'실제 미래 30일',{'font-size':10.5,fill:'#9a5d0c','font-weight':700});
  D.T.forEach((t,i)=>P.dot('main',t,D.Y[i],t<120?0:1,{r:2.4}));P.poly('over',[...Array(30).keys()].map(i=>[120+i,p(120+i)]),{stroke:'#7b4fd6','stroke-width':3});
  OFL.bars($('sc2-c'),[cv.est,real],{labels:[st.how==='random'?'무작위 5겹 추정':'시간 순서 추정','실제 다음 30일'],ymax:Math.max(real,cv.est)*1.25,ylab:'MSE',hl:i=>i?'#d98a1c':(st.how==='random'?'#e0533d':'#22a45d'),fmt:v=>f1(v),aria:'추정과 실제'});
  const ratio=cv.est/real;
  score('sc2-score',[['검증 방법',st.how==='random'?'무작위 5겹':'시간 순서(과거 → 다음 30일)'],['추정 MSE',f1(cv.est)],['실제 미래 MSE',f1(real)],['추정 ÷ 실제',f2(ratio),Math.abs(ratio-1)<=0.35?true:(ratio<0.5?false:null)]]);
  talk('sc2-talk',[['doc',Math.abs(ratio-1)<=0.35?'happy':'think',Math.abs(ratio-1)<=0.35?`추정이 실제와 ${f1(Math.abs(ratio-1)*100)}% 차이예요. 미래를 정직하게 미리 봤어요.`:`추정이 실제의 ${f2(ratio)}배예요. ${ratio<1?'너무 낙관적이에요.':'조금 비관적이에요.'}`],
   ['haru','smile',st.how==='random'?'무작위로 섞으면 검증 날의 앞뒤 날이 모두 훈련에 있어서, 사이를 메우기만 하면 돼요. 쉬운 시험이에요.':'시간 순서로 나누면 늘 "지금까지의 날"로 "그다음 30일"을 맞혀요. 실제와 같은 시험이에요.'],
   ['fly','point',st.trend>=1?'손님이 늘고 있으면 미래는 과거보다 높아. 섞어서 검증하면 그 차이를 못 봐.':'추세가 없으면 두 방법이 비슷해. 추세를 올려서 다시 비교해 봐.'],
   ['robo',st.how==='random'&&ratio<0.5?'happy':'firm',st.how==='random'&&ratio<0.5?`무작위 5겹 추정 ${f1(cv.est)}! 훌륭한 모델이다!`:'평가단은 실제 미래 30일과 비교한다.']]);
  missions('sc2-ms',ms,st);}
 return {init(){const s1=$('sc2-s1'),s2=$('sc2-s2');s1.oninput=()=>{st.trend=+s1.value;st.touched=true;draw();};s2.oninput=()=>{st.k=+s2.value;st.touched=true;draw();};
   $('sc2-b1').onclick=()=>{st.how='random';$('sc2-b1').classList.add('on');$('sc2-b2').classList.remove('on');st.touched=true;draw();};
   $('sc2-b2').onclick=()=>{st.how='time';$('sc2-b2').classList.add('on');$('sc2-b1').classList.remove('on');st.touched=true;draw();};draw();},st,ms,draw};})();
/* ───── 3. 걷기 앱 ───── */
T.walk=(function(){const st={spread:8,k:1,how:'record',touched:false};let D,cache={};
 const ms=[{text:'<b>사용자 단위</b> 5겹 추정이 실제(새 사용자 20명) MSE의 <b>±20% 안</b>에 들게 하기',test:s=>s.how==='group'&&Math.abs(s.est/s.real-1)<=0.2},
  {text:'함정 관찰: <b>기록 단위로 섞은</b> 5겹 추정이 실제의 <b>65% 이하</b>로 나오는 경우 찾기',test:s=>s.how==='record'&&s.est<=s.real*0.65},
  {text:'사용자 단위 추정이 <b>가장 낮은 k</b>를 찾아 고르고, 그 k의 실제 MSE가 가능한 최저의 <b>15% 안</b>인지 확인하기',test:s=>s.how==='group'&&s.k===s.bestK&&s.real<=s.bestReal*1.15}];
 function draw(){if(!cache[st.spread]){const DD=C.genC(st.spread,9),rows=[];for(let k=1;k<=20;k++)rows.push({k,rec:C.cvC(DD.tr,k,'record').est,grp:C.cvC(DD.tr,k,'group').est,real:C.realC(DD,k)});cache[st.spread]={DD,rows};}
  const {rows}=cache[st.spread],r=rows[st.k-1],est=st.how==='record'?r.rec:r.grp,bestK=rows.reduce((b,q)=>q.grp<b.grp?q:b).k,bestReal=Math.min(...rows.map(q=>q.real));
  $('sc3-v1').textContent=st.spread;$('sc3-v2').textContent=st.k;Object.assign(st,{est,real:r.real,bestK,bestReal});
  const top=Math.max(...rows.map(q=>Math.max(q.rec,q.grp,q.real)))*1.1;
  const P=Plot($('sc3-p'),{xr:[1,20],yr:[0,top],ticks:2,yticks:+(top/5).toPrecision(1),xlab:'비슷한 기록 수 k',ylab:'MSE',aria:'k에 따른 추정과 실제'});
  P.poly('main',rows.map(q=>[q.k,q.rec]),{stroke:'#e0533d','stroke-dasharray':'6 4'});P.poly('main',rows.map(q=>[q.k,q.grp]),{stroke:'#22a45d'});P.poly('main',rows.map(q=>[q.k,q.real]),{stroke:'#d98a1c','stroke-width':3});
  P.line('over',st.k,0,st.k,top,{stroke:'#7b4fd6','stroke-width':1.5});P.text('over',1.3,top*0.95,'빨강 점선 기록 단위 · 초록 사용자 단위 · 주황 실제',{'font-size':10.5,fill:'#4a475a'});
  OFL.bars($('sc3-c'),[est,r.real],{labels:[st.how==='record'?'기록 단위 추정':'사용자 단위 추정','실제(새 사용자)'],ymax:top,ylab:'MSE',hl:i=>i?'#d98a1c':(st.how==='record'?'#e0533d':'#22a45d'),fmt:v=>f1(v),aria:'추정과 실제'});
  const ratio=est/r.real;
  score('sc3-score',[['검증 방법',st.how==='record'?'기록 단위로 섞어서':'사용자 단위(그룹)'],['추정 MSE',f1(est)],['실제 MSE (새 사용자)',f1(r.real)],['추정 ÷ 실제',f2(ratio),Math.abs(ratio-1)<=0.2?true:(ratio<0.7?false:null)]]);
  talk('sc3-talk',[['doc',Math.abs(ratio-1)<=0.2?'happy':'think',Math.abs(ratio-1)<=0.2?'추정이 실제와 가까워요. 새 사용자에게 쓸 때의 오차를 정직하게 미리 봤어요.':`추정이 실제의 ${f2(ratio)}배예요.`],
   ['x3','firm',st.how==='record'?'기록 단위로 섞으면 검증 기록의 주인이 훈련에도 있어요. 키가 똑같은 그 사람의 다른 기록이 "가장 비슷한 기록"으로 뽑혀요. 답이 새는 거예요.':'사용자 단위로 나누면 검증 사용자는 훈련에 한 번도 없었던 사람이에요. 새 가입자와 같은 조건이에요.'],
   ['fly','point',st.k===1?'k = 1은 가장 닮은 한 사람을 그대로 따라 해. 같은 사람이 훈련에 있으면 아주 잘 맞아 보이지.':'k를 바꿔 가며 세 선(빨강·초록·주황)이 어떻게 움직이는지 봐.'],
   ['robo',st.how==='record'&&ratio<0.7?'happy':'firm',st.how==='record'&&ratio<0.7?`기록 단위 추정 ${f1(est)}! 이 정도면 출시다!`:'평가단은 새 사용자 오차와 비교한다.']]);
  missions('sc3-ms',ms,st);}
 return {init(){const s1=$('sc3-s1'),s2=$('sc3-s2');s1.oninput=()=>{st.spread=+s1.value;st.touched=true;draw();};s2.oninput=()=>{st.k=+s2.value;st.touched=true;draw();};
   $('sc3-b1').onclick=()=>{st.how='record';$('sc3-b1').classList.add('on');$('sc3-b2').classList.remove('on');st.touched=true;draw();};
   $('sc3-b2').onclick=()=>{st.how='group';$('sc3-b2').classList.add('on');$('sc3-b1').classList.remove('on');st.touched=true;draw();};draw();},st,ms,draw};})();
/* 탭 */
const inited={};function open(name){if(!T[name])name='school';document.querySelectorAll('.scene').forEach(s=>s.classList.toggle('hidden',s.id!=='sc-'+name));
 document.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.t===name));if(!inited[name]){T[name].init();inited[name]=true;}if(location.hash!=='#'+name)history.replaceState(null,'','#'+name);}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>open(b.dataset.t));window.addEventListener('hashchange',()=>open(location.hash.slice(1)));
open(location.hash.slice(1)||'school');window.__PR=T;
})();

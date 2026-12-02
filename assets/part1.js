/* part1.js — 파트 1 실험 (일반화 · MSE · 과소적합 · 과적합 · 편향과 분산) */
(function(){const {Plot,f1,f2,f3}=LAB,D=DS,{bars,sub}=OFL;const $=id=>document.getElementById(id);
const S=D.syn,TRX=sub(S.x,S.tr),TRY=sub(S.y,S.tr),TEX=sub(S.x,S.te),TEY=sub(S.y,S.te);
const grid=S.gx.map((x,i)=>[x,0]);
const curve=c=>S.gx.map((x,i)=>[x,c[i]]);
const synPlot=(id,aria)=>Plot($(id),{xr:[-3.2,3.2],yr:[-15,10],ticks:1,yticks:5,xlab:'단서 x',ylab:'결과 y',aria});
const dotsSyn=(P,showTest)=>{P.clear('main');TRX.forEach((x,i)=>P.dot('main',x,TRY[i],0,{r:3.6}));if(showTest!==false)TEX.forEach((x,i)=>P.dot('main',x,TEY[i],1,{r:3.6}));};
const btnGroup=(sel,cb)=>{const bs=[...document.querySelectorAll(sel)];bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.classList.toggle('on',x===b));cb(b);}));};
/* ── 챕터 1: 직선 대 9차 보간 ── */
(function(){const X=D.study.x,Y=D.study.y,NX=D.study_new.x,NY=D.study_new.y,b0=D.study_fit.b0,b1=D.study_fit.b1;
 const lag=x=>{let s=0;for(let i=0;i<X.length;i++){let p=Y[i];for(let j=0;j<X.length;j++)if(j!==i)p*=(x-X[j])/(X[i]-X[j]);s+=p;}return s;};
 const line=x=>b0+b1*x;const P=Plot($('p1'),{xr:[0,11.5],yr:[30,115],ticks:1,yticks:10,xlab:'공부 시간',ylab:'시험 점수',aria:'공부 시간과 점수'});
 let mode='line',showNew=false;
 function draw(){const f=mode==='line'?line:lag;P.clear('main');P.clear('over');P.clear('under');
  P.fn('under',f,{stroke:mode==='line'?'#7b4fd6':'#d98a1c','stroke-width':2.5},300);
  X.forEach((x,i)=>{P.line('under',x,Y[i],x,f(x),{stroke:'#e0533d','stroke-width':1.5});P.dot('main',x,Y[i],0);});
  const trm=X.reduce((s,x,i)=>s+(Y[i]-f(x))**2,0)/X.length;let txt=`<b>${mode==='line'?'직선 ŷ = 39.6 + 6.2x':'9차 곡선(10명을 모두 지남)'}</b><br>훈련 10명 MSE <b>${f2(trm)}</b>`;
  if(showNew){NX.forEach((x,i)=>{P.line('over',x,NY[i],x,Math.max(30,Math.min(115,f(x))),{stroke:'#9a97aa','stroke-width':1.5,'stroke-dasharray':'3 3'});P.dot('over',x,NY[i],'star',{fill:'#9a97aa'});});
   const nm=NX.reduce((s,x,i)=>s+(NY[i]-f(x))**2,0)/NX.length;txt+=`<br>새 학생 4명 MSE <b class="${nm>20?'badc':'good'}">${f2(nm)}</b><br><span class="note">10.5시간 학생 예상: ${f1(f(10.5))}점 (실제 99점, 교육용 예시)</span>`;}
  else txt+='<br><span class="note">"새 학생 포함"을 눌러 보세요.</span>';
  $('r1').innerHTML=txt;}
 $('b1a').onclick=()=>{mode='line';$('b1a').classList.add('on');$('b1b').classList.remove('on');draw();};
 $('b1b').onclick=()=>{mode='p9';$('b1b').classList.add('on');$('b1a').classList.remove('on');draw();};
 $('b1c').onclick=()=>{showNew=!showNew;$('b1c').classList.toggle('on',showNew);draw();};draw();})();
/* ── 챕터 2: 기울기와 MSE ── */
(function(){const X=D.study.x,Y=D.study.y,xm=5.5,ym=73.7;const P=Plot($('p2'),{xr:[0,11],yr:[30,110],ticks:1,yticks:10,xlab:'공부 시간',ylab:'시험 점수',aria:'직선과 빗나감'});
 const mse=b=>X.reduce((s,x,i)=>s+(Y[i]-(ym+b*(x-xm)))**2,0)/X.length;
 const C=Plot($('p2b'),{xr:[3,9],yr:[0,60],W:360,H:190,ticks:1,yticks:20,xlab:'기울기',ylab:'MSE',aria:'기울기에 따른 MSE'});C.fn('main',mse,{stroke:'#7b4fd6'});
 C.dot('under',6.2,mse(6.2),'star',{fill:'#22a45d'});
 function draw(){const b=+$('s2').value;$('v2').textContent=f1(b);P.clear('main');P.clear('under');
  P.fn('under',x=>ym+b*(x-xm),{stroke:'#7b4fd6','stroke-width':2.5});X.forEach((x,i)=>{P.line('under',x,Y[i],x,ym+b*(x-xm),{stroke:'#e0533d','stroke-width':2});P.dot('main',x,Y[i],0);});
  C.clear('over');C.dot('over',b,Math.min(60,mse(b)),0,{fill:'#e0533d',r:6});
  const m=mse(b);$('r2').innerHTML=`5시간 학생 예상 <b>${f1(ym+b*(5-xm))}점</b><div class="big">MSE ${f2(m)}</div>${Math.abs(b-6.2)<0.05?'<b class="good">바닥! 최소제곱 직선이에요.</b>':'<span class="note">초록 별(기울기 6.2, MSE 2.88)이 바닥이에요.</span>'}`;}
 $('s2').oninput=draw;draw();})();
/* ── 챕터 3: 기준선 → 직선 → 2차 ── */
(function(){const P=synPlot('p3','합성 데이터와 단순한 모델');dotsSyn(P);P.poly('under',curve(S.truth),{stroke:'#22a45d','stroke-width':1.5,'stroke-dasharray':'5 4'});
 const M=[{n:'기준선(평균)',c:S.gx.map(()=>D.base.mean),tr:D.base.tr,te:D.base.te},{n:'직선(1차)',c:D.deg[0].curve,tr:D.deg[0].tr,te:D.deg[0].te},{n:'2차 곡선',c:D.deg[1].curve,tr:D.deg[1].tr,te:D.deg[1].te}];
 const show=k=>{const m=M[k];P.clear('over');P.poly('over',curve(m.c),{stroke:'#7b4fd6','stroke-width':3});
  $('r3').innerHTML=`<b>${m.n}</b><br>훈련 90개 MSE <b>${f2(m.tr)}</b> · 처음 보는 30개 MSE <b>${f2(m.te)}</b><br><span class="note">잡음 바닥 2.56 · 초록 점선 = 데이터를 만든 참 규칙</span>`;
  bars($('p3b'),[M[0].tr,M[0].te,M[1].tr,M[1].te,M[2].tr,M[2].te],{labels:['기준 훈련','기준 처음','직선 훈련','직선 처음','2차 훈련','2차 처음'],ymax:24,yticks:5,ylab:'MSE',H:210,
   hl:i=>(Math.floor(i/2)===k?(i%2?'#e0533d':'#3d7bd9'):(i%2?'#f3c2b8':'#c3d5f7')),ref:{v:2.56,label:'잡음 바닥 2.56'},aria:'세 모델의 MSE'});};
 btnGroup('#ch3-panel [data-m]',b=>show(+b.dataset.m));show(0);})();
/* ── 챕터 4: 차수 1~12 ── */
(function(){const P=synPlot('p4','차수에 따른 곡선');dotsSyn(P);P.poly('under',curve(S.truth),{stroke:'#22a45d','stroke-width':1.5,'stroke-dasharray':'5 4'});
 const C=Plot($('p4b'),{xr:[0.5,12.5],yr:[2.4,3.2],W:360,H:210,ticks:1,yticks:0.2,xlab:'다항식 차수',ylab:'MSE',aria:'차수별 두 MSE'});
 C.line('under',0.5,2.56,12.5,2.56,{stroke:'#22a45d','stroke-dasharray':'5 4','stroke-width':1.5});
 C.poly('main',D.deg.map(r=>[r.d,r.tr]),{stroke:'#3d7bd9'});C.poly('main',D.deg.map(r=>[r.d,r.te]),{stroke:'#e0533d'});
 D.deg.forEach(r=>{C.dot('main',r.d,r.tr,0,{r:3.5});C.dot('main',r.d,r.te,1,{r:3.5});});
 function draw(){const d=+$('s4').value,r=D.deg[d-1];$('v4').textContent=d;P.clear('over');P.poly('over',curve(r.curve),{stroke:'#7b4fd6','stroke-width':3});
  C.clear('over');C.line('over',d,2.4,d,3.2,{stroke:'#7b4fd6','stroke-width':1.5,'stroke-dasharray':'3 3'});
  const bestTe=Math.min(...D.deg.map(q=>q.te)),bestTr=Math.min(...D.deg.map(q=>q.tr));
  $('r4').innerHTML=`<b>${d}차 곡선</b> (계수 ${d+1}개)<br>훈련 MSE <b>${f3(r.tr)}</b>${r.tr===bestTr?' <span class="tag">훈련 최저</span>':''}<br>처음 보는 MSE <b>${f3(r.te)}</b>${r.te===bestTe?' <span class="tag">처음 보는 데이터 최저</span>':''}<br><span class="note">2차와 비교: 처음 보는 MSE ${r.te>=D.deg[1].te?'+':''}${f3(r.te-D.deg[1].te)}</span>`;}
 $('s4').oninput=draw;draw();})();
/* ── 챕터 5: 편향과 분산 ── */
(function(){const B=D.bv,P=Plot($('p5'),{xr:[-3,3],yr:[-15,10],ticks:1,yticks:5,xlab:'단서 x',ylab:'예측 y',aria:'다시 맞춘 곡선 30개'});
 const show=d=>{const v=B.by[d];P.clear('main');P.clear('over');v.curves.forEach(c=>P.poly('main',B.gx.map((x,i)=>[x,c[i]]),{stroke:'rgba(123,79,214,0.28)','stroke-width':1.3}));
  P.poly('over',B.gx.map((x,i)=>[x,B.truth[i]]),{stroke:'#22a45d','stroke-width':3});P.line('over',B.x0,-15,B.x0,10,{stroke:'#9a97aa','stroke-dasharray':'3 3','stroke-width':1});
  v.p0.forEach(p=>P.dot('over',B.x0,Math.max(-15,Math.min(10,p)),1,{r:3,fill:'#e0533d'}));P.dot('over',B.x0,B.t0,'star');
  $('r5').innerHTML=`<b>${d==='1'?'직선':d+'차'}</b>, x = 2.5에서 30번 다시 맞춘 예측(빨간 점)<br>참값(초록 별) ${f2(B.t0)} · 편향² <b>${f2(v.bias2)}</b> · 분산 <b>${f2(v.var)}</b><br><span class="note">아래 막대: x 전체 평균 편향² ${f2(v.bias2_all)}, 분산 ${f2(v.var_all)}, 잡음 2.56</span>`;
  bars($('p5b'),[v.bias2_all,v.var_all,B.noise,v.bias2_all+v.var_all+B.noise],{labels:['편향²','분산','잡음','합'],ymax:7,yticks:1,ylab:'제곱 빗나감',H:200,hl:i=>['#d98a1c','#7b4fd6','#9a97aa','#e0533d'][i],aria:'편향 분산 잡음'});};
 btnGroup('#ch5-panel [data-d]',b=>show(b.dataset.d));show('2');})();
})();

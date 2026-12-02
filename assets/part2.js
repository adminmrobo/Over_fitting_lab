/* part2.js — 파트 2 실험 (세 가지 역할 · 고르는 과정의 과적합 · 릿지 · 라쏘 · 학습 곡선) */
(function(){const {Plot,f1,f2,f3}=LAB,D=DS,{bars,sub}=OFL;const $=id=>document.getElementById(id);
const S=D.syn,curve=c=>S.gx.map((x,i)=>[x,c[i]]);
const btnGroup=(sel,cb)=>{const bs=[...document.querySelectorAll(sel)];bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.classList.toggle('on',x===b));cb(b);}));};
const fa=a=>a>=1?(+a.toPrecision(3)).toLocaleString('ko-KR'):(+a.toPrecision(2)).toString();
/* ── 챕터 6: 비율과 역할 ── */
(function(){function draw(){const n=+$('s6n').value,v=+$('s6v').value,t=+$('s6t').value;$('v6n').textContent=n;$('v6v').textContent=v;$('v6t').textContent=t;
  const nt=Math.round(n*t/100),nv=Math.round(n*v/100),nr=n-nt-nv;
  $('bar6').innerHTML=`<div style="display:flex;height:42px;border-radius:10px;overflow:hidden;border:1.5px solid #d9d6e3;font-size:.85rem;font-weight:700;text-align:center;line-height:42px">
   <div style="flex:${nr};background:#dbe7fb">훈련 ${nr}</div>${nv?`<div style="flex:${nv};background:#fff4d6">검증 ${nv}</div>`:''}<div style="flex:${nt};background:#f6dcd6">시험 ${nt}</div></div>`;
  $('r6').innerHTML=`시험 = ${n} × ${(t/100).toFixed(2)} = <b>${nt}개</b>, 검증 = ${n} × ${(v/100).toFixed(2)} = <b>${nv}개</b>, 훈련 = <b>${nr}개</b>`+(nv===0?'<br><b class="badc">검증이 0개예요.</b> 그럼 설정은 무엇으로 고르죠? 시험으로 고르면 모아의 실수가 돼요. 데이터가 적으면 파트 3의 교차검증을 써요.':'')+(nr<40?'<br><span class="note">훈련이 너무 적으면 모델이 규칙을 배우기 어려워요.</span>':'');}
 ['s6n','s6v','s6t'].forEach(k=>$(k).oninput=draw);draw();
 const J=[['직선·곡선의 계수 맞추기','train','계수는 훈련 데이터로 맞춰요.'],['크기 맞춤(평균·표준편차) 정하기','train','전처리 값도 훈련 데이터로만 정해요. 검증·시험 값을 섞으면 정보가 새요(원자료 17쪽).'],['다항식 차수 고르기','val','고르는 일은 검증의 몫이에요(원자료 17쪽).'],['릿지 세기 α 고르기','val','세기도 고르는 값이라 검증으로 정해요(원자료 16쪽 4번).'],['팀장에게 보고할 마지막 성적','test','모든 선택이 끝난 뒤 시험 데이터로 한 번만 재요.']];
 const NM={train:'훈련',val:'검증',test:'시험'};
 $('roles6').innerHTML=J.map((j,i)=>`<div class="read" data-i="${i}"><b>${i+1}. ${j[0]}</b> → <span class="btns" style="display:inline-flex">${['train','val','test'].map(k=>`<button type="button" data-k="${k}">${NM[k]}</button>`).join('')}</span><div class="fb note" aria-live="polite"></div></div>`).join('');
 $('roles6').querySelectorAll('[data-i]').forEach(r=>{const j=J[+r.dataset.i];r.querySelectorAll('button').forEach(b=>b.onclick=()=>{r.querySelectorAll('button').forEach(x=>x.classList.remove('right','wrong'));const ok=b.dataset.k===j[1];b.classList.add(ok?'right':'wrong');
  r.querySelector('.fb').innerHTML=ok?'<b class="good">맞아요.</b> '+j[2]:(b.dataset.k==='test'?'<b class="badc">그건 모아의 실수예요.</b> 시험 데이터로 고르면 성적표가 부풀려져요.':'<b class="badc">다시 볼까요?</b> '+j[2]);});});})();
/* ── 챕터 7: 시도 횟수와 부풀림 ── */
(function(){const M=D.moa,rep=[],real=[],pick=[];let best=null;M.forEach((c,i)=>{if(!best||c.test<best.test)best=c;rep.push([i+1,best.test]);real.push([i+1,best.fresh]);pick.push(best);});
 const P=Plot($('p7'),{xr:[1,60],yr:[2.4,2.85],ticks:10,yticks:0.1,xlab:'비교한 설정 수',ylab:'MSE',aria:'보고 점수와 실제 점수'});
 P.line('under',1,2.56,60,2.56,{stroke:'#22a45d','stroke-dasharray':'5 4','stroke-width':2});P.text('under',2,2.567,'잡음 바닥 2.56',{fill:'#22a45d','font-size':11,'font-weight':700});
 P.poly('main',rep,{stroke:'#e0533d'});P.poly('main',real,{stroke:'#7b4fd6'});
 M.forEach((c,i)=>P.dot('under',i+1,Math.min(2.85,c.test),0,{r:2.2,fill:'#d7d2e8',stroke:'none'}));
 function draw(){const k=+$('s7').value,c=pick[k-1];$('v7').textContent=k;P.clear('over');P.line('over',k,2.4,k,2.85,{stroke:'#9a97aa','stroke-dasharray':'3 3','stroke-width':1});
  P.dot('over',k,c.test,1,{r:6});P.dot('over',k,c.fresh,0,{r:6,fill:'#7b4fd6'});
  $('r7').innerHTML=`고른 설정: <b>${c.d}차 + 릿지 세기 ${fa(c.a)}</b><br>보고한 시험 MSE <b>${f3(c.test)}</b> · 실제 MSE(새 데이터 2만 개) <b>${f3(c.fresh)}</b><div class="big">부풀림 ${f3(c.fresh-c.test)}</div>${c.test<2.56?'<b class="badc">보고 점수가 잡음 바닥보다 낮아요. 운이 섞였다는 신호!</b>':'<span class="note">연한 점 = 설정마다의 시험 점수</span>'}`;}
 $('s7').oninput=draw;draw();})();
/* ── 챕터 8: 릿지 세기 ── */
(function(){const RV=D.ridge,TR=D.tv.tr,VA=D.tv.va;const P=Plot($('p8'),{xr:[-3.2,3.2],yr:[-15,10],ticks:1,yticks:5,xlab:'단서 x',ylab:'결과 y',aria:'릿지 12차 곡선'});
 TR.forEach(i=>P.dot('main',S.x[i],S.y[i],0,{r:3.6}));VA.forEach(i=>P.dot('main',S.x[i],S.y[i],1,{r:3.6}));
 const C=Plot($('p8b'),{xr:[-4,3],yr:[0,12],W:360,H:210,ticks:1,yticks:2,xlab:'릿지 세기 log₁₀ α (−4 = 0.0001, 0 = 1, 3 = 1000)',ylab:'MSE',aria:'검증 곡선'});
 const lx=a=>Math.log10(a);C.poly('main',RV.map(r=>[lx(r.a),Math.min(12,r.tr)]),{stroke:'#3d7bd9'});C.poly('main',RV.map(r=>[lx(r.a),Math.min(12,r.va)]),{stroke:'#e0533d'});
 const B=D.ridge_best;C.dot('under',lx(B.a),B.va,'star');
 function draw(){const r=RV[+$('s8').value];$('v8').textContent=fa(r.a);P.clear('over');P.poly('over',curve(r.curve),{stroke:'#7b4fd6','stroke-width':3});
  C.clear('over');C.line('over',lx(r.a),0,lx(r.a),12,{stroke:'#7b4fd6','stroke-dasharray':'3 3','stroke-width':1.5});
  const st=r.va-r.tr>2?'<b class="badc">훈련은 좋은데 검증이 나빠요 — 과적합 쪽</b>':(r.tr>4?'<b class="badc">둘 다 나빠요 — 과소적합 쪽</b>':'<b class="good">균형이 잡혔어요</b>');
  $('r8').innerHTML=`훈련 60개 MSE <b>${f3(r.tr)}</b> · 검증 30개 MSE <b>${f3(r.va)}</b><br>가장 큰 계수 크기 ${f2(r.wmax)}<br>${st}${Math.abs(r.a-B.a)<1e-6?`<br>⭐ 검증 최저! 이 선택을 고정한 뒤 시험 30개로 <b>한 번만</b> 재면 ${f3(B.te)}`:''}`;}
 $('s8').oninput=draw;draw();})();
/* ── 챕터 9: 라쏘 ── */
(function(){const LA=D.lasso,TR=D.tv.tr,VA=D.tv.va;
 const P=Plot($('p9b'),{xr:[-3.2,3.2],yr:[-15,10],W:360,H:240,ticks:1,yticks:5,xlab:'단서 x',ylab:'결과 y',aria:'라쏘 곡선'});
 TR.forEach(i=>P.dot('main',S.x[i],S.y[i],0,{r:3}));VA.forEach(i=>P.dot('main',S.x[i],S.y[i],1,{r:3}));
 const best=LA.reduce((b,r)=>r.va<b.va?r:b);
 function draw(){const r=LA[+$('s9').value];$('v9').textContent=fa(r.a);
  const mx=Math.max(4,...r.w.map(Math.abs));bars($('p9'),r.w.map(Math.abs),{labels:r.w.map((_,i)=>'x'+(i+1>1?['','','²','³','⁴','⁵','⁶','⁷','⁸','⁹','¹⁰','¹¹','¹²'][i+1]:'')),ymax:Math.ceil(mx*1.15),ylab:'계수 크기 |w|',xlab:'단서(크기 맞춘 x의 거듭제곱)',hl:i=>Math.abs(r.w[i])>1e-8?'#7b4fd6':'#e3e1ea',fmt:v=>v>1e-8?f1(v):'0',aria:'라쏘 계수'});
  P.clear('over');P.poly('over',curve(r.curve),{stroke:'#7b4fd6','stroke-width':3});
  $('r9').innerHTML=`남은 계수 <b>${r.nz}개</b> / 12개<br>훈련 60개 MSE <b>${f3(r.tr)}</b> · 검증 30개 MSE <b>${f3(r.va)}</b>${r===best?'<br>⭐ 검증 최저':''}${r.nz<=1?'<br><b class="badc">꼭 필요한 단서까지 빠졌어요 — 과소적합</b>':''}`;}
 $('s9').oninput=draw;draw();})();
/* ── 챕터 10: 학습 곡선 ── */
(function(){
 const show=d=>{const R=D.lc[d],top=d==='12'?80:8;const P=Plot($('p10'),{xr:[6,62],yr:[0,top],ticks:10,yticks:top/8,xlab:'훈련 개수 n',ylab:'MSE (50번 뽑은 가운데 값)',aria:'학습 곡선'});
  P.line('under',6,2.56,62,2.56,{stroke:'#22a45d','stroke-dasharray':'5 4','stroke-width':1.5});
  P.poly('main',R.map(r=>[r.n,Math.min(top,r.tr)]),{stroke:'#3d7bd9'});P.poly('main',R.map(r=>[r.n,Math.min(top,r.va)]),{stroke:'#e0533d','stroke-dasharray':'7 4'});
  R.forEach(r=>{P.dot('main',r.n,Math.min(top,r.tr),0,{r:4});P.dot('main',r.n,Math.min(top,r.va),1,{r:4});});
  const off=R.filter(r=>r.va>top);if(off.length)P.text('over',off[off.length-1].n+2,top*0.93,'← 여기까지 검증 MSE '+Math.round(off[off.length-1].va)+'~1만 이상(그래프 밖)',{fill:'#e0533d','font-size':10.5,'font-weight':700});
  const a=R[0],b=R[R.length-1];$('r10').innerHTML=`<b>${d}차 곡선</b><br>n = ${a.n}: 훈련 <b>${f3(a.tr)}</b> / 검증 <b>${a.va>=1e4?'1만 이상':f2(a.va)}</b><br>n = ${b.n}: 훈련 <b>${f3(b.tr)}</b> / 검증 <b>${f2(b.va)}</b><br><span class="note">실선 = 훈련, 점선 = 검증. ${d==='12'?'세로축을 0~80으로 넓혔어요.':'두 선이 만나 엇갈려요.'}</span>`;};
 btnGroup('#ch10-panel [data-d]',b=>show(b.dataset.d));show('2');})();
})();

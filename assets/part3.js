/* part3.js — 파트 3 실험 (나누기의 흔들림 · K겹 · 층화 · 그룹·시간 · 정보 새기 · 그리드 탐색) */
(function(){const {Plot,f1,f2,f3}=LAB,D=DS,{bars}=OFL;const $=id=>document.getElementById(id);
const btnGroup=(sel,cb)=>{const bs=[...document.querySelectorAll(sel)];bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.classList.toggle('on',x===b));cb(b);}));};
const FC=['#3d7bd9','#22a45d','#d98a1c','#7b4fd6','#d9568f'];
/* ── 챕터 11: 나누기 50가지 ── */
(function(){const L=D.luck,P=Plot($('p11'),{xr:[-1,50],yr:[0,6],ticks:10,yticks:1,xlab:'나누기 씨앗(0~49)',ylab:'처음 보는 30개 MSE (2차)',aria:'나누기 50가지의 MSE'});
 const m=L.reduce((s,r)=>s+r['2'],0)/L.length,sd=Math.sqrt(L.reduce((s,r)=>s+(r['2']-m)**2,0)/L.length);
 P.rect('under',-1,m-sd,50,m+sd,{fill:'rgba(123,79,214,0.08)'});P.line('under',-1,m,50,m,{stroke:'#7b4fd6','stroke-dasharray':'5 4','stroke-width':1.5});
 P.line('under',-1,2.56,50,2.56,{stroke:'#22a45d','stroke-dasharray':'3 3','stroke-width':1.5});
 L.forEach(r=>P.dot('main',r.s,r['2'],0,{r:3.6,fill:r['5']<r['2']?'#d98a1c':'#3d7bd9'}));
 function draw(){const s=+$('s11').value,r=L[s];$('v11').textContent=s;P.clear('over');P.dot('over',r.s,r['2'],0,{r:6,fill:'#e0533d',ring:'#e0533d'});
  const w=[1,2,5,12].reduce((b,d)=>r[d]<r[b]?d:b,2);
  $('r11').innerHTML=`씨앗 ${s}${s===17?' (원자료 9쪽의 나눔)':''}${s===13?' (하루의 나눔)':''}<br>2차 MSE <b>${f3(r['2'])}</b> · 5차 <b>${f3(r['5'])}</b> · 12차 <b>${f3(r['12'])}</b><br>이 나눔의 승자: <b>${w}차</b><br><span class="note">보라 띠 = 50가지 평균 ${f3(m)} ± 표준편차 ${f3(sd)} · 주황 점 = 5차가 2차를 이긴 나눔(17개)</span>`;
  bars($('p11b'),[r['1'],r['2'],r['5'],r['12']],{labels:['1차','2차','5차','12차'],ymax:10,yticks:2,ylab:'MSE',H:180,hl:i=>[1,2,5,12][i]===w?'#e0533d':'#c9bff0',ref:{v:2.56,label:'잡음 바닥'},aria:'이 나눔의 차수별 MSE'});}
 $('s11').oninput=draw;draw();})();
/* ── 챕터 12: 5겹 ── */
(function(){const CV=D.cv;let d='2';
 function draw(){const c=CV[d];$('fg12').innerHTML='<div class="r"><b></b>'+[1,2,3,4,5].map(i=>`<b style="text-align:center">묶음 ${i}</b>`).join('')+'<b style="text-align:center">검증 MSE</b></div>'+[0,1,2,3,4].map(k=>`<div class="r"><b>${k+1}번째</b>${[0,1,2,3,4].map(j=>`<div class="b ${j===k?'v':''}">${j===k?'검증 24':'훈련 24'}</div>`).join('')}<b style="text-align:center">${f2(c.folds[k])}</b></div>`).join('');
  bars($('p12'),c.folds,{labels:['1번째','2번째','3번째','4번째','5번째'],ymax:10,yticks:2,ylab:'검증 MSE',xlab:'몇 번째 나눔',H:220,hl:()=>'#7b4fd6',ref:{v:c.mean,label:'평균 '+f3(c.mean),color:'#e0533d'},aria:'겹별 검증 MSE'});
  $('r12').innerHTML=`<b>${d}차 곡선</b> (원자료 26쪽 설정: 릿지 1)<br>겹별 MSE ${c.folds.map(f2).join(', ')}<div class="big">${f3(c.mean)} ± ${f3(c.sd)}</div><span class="note">평균 ± 표준편차. 2차와 5차의 차이(0.03)는 표준편차(약 1)보다 훨씬 작아요.</span>`;}
 btnGroup('#ch12-panel [data-d]',b=>{d=b.dataset.d;draw();});draw();})();
/* ── 챕터 13: 층화 ── */
(function(){const S=D.strat;
 function draw(m){const a=S['a_'+m],cnt=S[m];
  $('dots13').innerHTML=a.map((f,i)=>`<span title="${f+1}겹" style="background:${FC[f]};${i>=40?'outline:2px solid #1d1b26;outline-offset:-2px;':'opacity:.45;'}">${i>=40?'양':''}</span>`).join('');
  $('r13').innerHTML=`색 = 겹(1~5), "양" = 양성<br>겹마다 양성 수: <b>${cnt.join(', ')}</b>${m==='plain'?'<br><b class="badc">네 겹에는 양성이 하나도 없어요.</b>':(m==='shuf'?'<br><span class="note">고르지 않아요. 1개뿐인 겹도 있어요.</span>':'<br><b class="good">겹마다 2개씩, 비율 20%를 지켜요.</b>')}`;
  bars($('p13'),cnt,{labels:['1겹','2겹','3겹','4겹','5겹'],ymax:11,yticks:2,ylab:'양성 수',H:200,hl:i=>FC[i],fmt:v=>String(v),ref:{v:2,label:'고르게 = 2',color:'#22a45d'},aria:'겹마다 양성 수'});}
 btnGroup('#ch13-panel [data-m]',b=>draw(b.dataset.m));draw('strat');})();
/* ── 챕터 14: 그룹·시간 ── */
(function(){const G=D.group;let m='kfold',k=0;
 $('fold14').innerHTML=[0,1,2,3].map(i=>`<button type="button" data-f="${i}" class="${i?'':'on'}">${i+1}겹을 검증으로</button>`).join('');
 function draw(){const va=new Set(m==='kfold'?G.kfold_va[k]:G.gkf_va[k]);const stu=i=>Math.floor(i/3);
  const trStu=new Set([...Array(36).keys()].filter(i=>!va.has(i)).map(stu));let both=new Set();
  let h='<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(78px,1fr));gap:6px">';
  for(let s=0;s<12;s++){h+=`<div style="border:1px solid #e3e1ea;border-radius:8px;padding:4px;text-align:center;font-size:.78rem"><b>학생 ${s+1}</b><div style="display:flex;gap:3px;justify-content:center;margin-top:3px">`;
   for(let r=0;r<3;r++){const i=s*3+r,v=va.has(i),lk=v&&trStu.has(s);if(lk)both.add(s);
    h+=`<span style="width:18px;height:18px;border-radius:5px;display:inline-block;background:${v?'#fff4d6':'#dbe7fb'};border:2px solid ${v?'#e8c46a':'#c3d5f7'};position:relative">${lk?'<i style="position:absolute;right:-3px;top:-3px;width:8px;height:8px;border-radius:50%;background:#e0533d"></i>':''}</span>`;}
   h+='</div></div>';}
  $('grid14').innerHTML=h+'</div>';
  const per=m==='kfold'?G.kfold_both:G.gkf_both;
  $('r14').innerHTML=`노란 네모 = 검증 기록, 파란 네모 = 훈련 기록<br>이 겹에서 훈련에도 나온 검증 학생: <b class="${both.size?'badc':'good'}">${both.size}명</b><br><span class="note">네 겹 모두: ${per.join(', ')}명</span>`;}
 btnGroup('#ch14-panel [data-m]',b=>{m=b.dataset.m;draw();});btnGroup('#fold14 [data-f]',b=>{k=+b.dataset.f;draw();});draw();
 $('ts14').innerHTML=G.ts.map((t,i)=>`<div style="margin-top:8px"><div class="note">${i+1}번째: 훈련 ${t.tr[0]+1}~${t.tr[1]+1}월 → 검증 ${t.va[0]+1}~${t.va[1]+1}월</div><div style="display:flex;gap:1px;margin-top:3px">${[...Array(24).keys()].map(mo=>`<span style="flex:1;height:16px;border-radius:2px;background:${mo<=t.tr[1]?'#dbe7fb':(mo>=t.va[0]&&mo<=t.va[1]?'#f2c94c':'#f3f2f8')}"></span>`).join('')}</div></div>`).join('')+'<p class="note">파랑 = 훈련(과거), 노랑 = 검증(그 뒤), 회색 = 아직 안 씀(미래)</p>';})();
/* ── 챕터 15: 정보 새기 ── */
(function(){let m='leak',k='10';
 function draw(){const L=D.leak[k],v=m==='leak'?L.leak:L.ok,mean=m==='leak'?L.leak_mean:L.ok_mean;
  bars($('p15'),v,{labels:['1겹','2겹','3겹','4겹','5겹'],ymax:3,yticks:0.5,ylab:'검증 MSE',H:220,hl:()=>m==='leak'?'#e0533d':'#7b4fd6',ref:{v:D.leak_base,label:'기준선(평균만 답하기) '+f2(D.leak_base)},aria:'겹별 MSE'});
  $('r15').innerHTML=`<b>${m==='leak'?'새는 순서':'올바른 순서(파이프라인)'}</b>, 단서 ${k}개<div class="big">5겹 MSE ${f3(mean)}</div>${m==='leak'?`<b class="badc">무작위 단서로 기준선(${f2(D.leak_base)})을 이겼어요. 새는 곳이 있다는 신호!</b>`:`<b class="good">기준선보다 나빠요. 무작위 단서로는 맞힐 수 없다는 진짜 결과예요.</b>`}<br><span class="note">새는 순서 ${f3(L.leak_mean)} · 올바른 순서 ${f3(L.ok_mean)}</span>`;}
 btnGroup('#ch15-panel [data-m]',b=>{m=b.dataset.m;draw();});btnGroup('#ch15-panel [data-k]',b=>{k=b.dataset.k;draw();});draw();})();
/* ── 챕터 16: 그리드 탐색 ── */
(function(){const G=D.grid;let neg=true;
 function table(){const ds=[2,5,12],as=[0.01,0.1,1,10,100];
  let h='<table class="minitable"><tr><th>차수 \\ 릿지 세기</th>'+as.map(a=>`<th>${a}</th>`).join('')+'</tr>';
  ds.forEach(d=>{h+=`<tr><th>${d}차</th>`+as.map(a=>{const r=G.rows.find(q=>q.d===d&&Math.abs(q.a-a)<1e-9),best=r.d===G.best.d&&Math.abs(r.a-G.best.a)<1e-9;
   return `<td style="${best?'background:#e6f6ec;font-weight:800':''}">${neg?f3(r.neg):f3(-r.neg)}${best?' ⭐':''}</td>`;}).join('')+'</tr>';});
  $('t16').innerHTML=h+'</table>'+`<p class="note">${neg?'neg MSE: <b>클수록(0에 가까울수록) 좋아요.</b>':'MSE: <b>작을수록 좋아요.</b>'} ⭐ = 고른 설정(2차 + 릿지 1, 교차검증 MSE ${f3(-G.best.neg)}) → 봉인한 시험 30개로 한 번: <b>${f3(G.test)}</b></p>`;}
 $('b16').onclick=()=>{neg=true;$('b16').classList.add('on');$('b16b').classList.remove('on');table();};$('b16b').onclick=()=>{neg=false;$('b16b').classList.add('on');$('b16').classList.remove('on');table();};table();
 function fits(){const a=+$('s16a').value,b=+$('s16b').value;$('v16a').textContent=a;$('v16b').textContent=b;
  $('r16').innerHTML=`맞추는 횟수 = 후보 ${a} × ${b}겹 = <div class="big">${a*b}번</div>+ 고른 설정을 훈련 데이터 전체로 다시 맞추기 1번<br><span class="note">원자료 32쪽 10번: 4 × 5 = 20 · 이 페이지 표: 15 × 5 = 75</span>`;}
 ['s16a','s16b'].forEach(k=>$(k).oninput=fits);fits();})();
})();

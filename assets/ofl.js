/* ofl.js — 과적합 연구실 공용 동작: 평가단 판정, 작은 그래프 도우미 */
(function(G){const {Plot,el,f2,f3}=LAB;
function judge(){document.querySelectorAll('.stage').forEach(s=>{const ans=s.dataset.ans,btn=s.querySelector('.open');let pick=null;
  const NM={pass:'통과',redo:'재검토'};
  s.querySelectorAll('.predict button').forEach(b=>b.addEventListener('click',()=>{if(btn.disabled)return;pick=b.dataset.p;s.querySelectorAll('.predict button').forEach(x=>x.classList.toggle('pick',x===b));}));
  btn.addEventListener('click',()=>{const sec=s.closest('section'),res=sec.querySelector('.predres'),fs=document.querySelector('.fs-me');
    s.querySelector('.checks').classList.remove('hidden');s.querySelectorAll('img.cj').forEach(im=>{im.dataset.spr=im.dataset.spr.split(':')[0]+':firm';});
    const lead=s.querySelector('img.lead');lead.dataset.spr=lead.dataset.spr.split(':')[0]+':sad';SPR.paint(s);
    sec.querySelectorAll('.after').forEach(x=>x.classList.remove('hidden'));SPR.paint(sec);
    res.innerHTML=pick?`내 예측: <b>${NM[pick]}</b> → ${pick===ans?'<b class="good">적중!</b>':'<b class="badc">빗나감</b> (판정: '+NM[ans]+')'}`:'예측 없이 결과를 열었어요. 다음 판정에서는 먼저 골라 보세요.';
    if(fs)fs.textContent=pick?(pick===ans?'적중 1/1':'빗나감 0/1'):'예측 안 함';
    btn.disabled=true;btn.textContent='확인 결과를 열었습니다';});});}
/* 막대그래프: vals 배열, opt={labels,ymax,color,hl(i)→색,ref:{v,label}} */
function bars(host,vals,o){o=Object.assign({W:360,H:200,ymax:Math.max(...vals)*1.15,xlab:'',ylab:''},o||{});
  const P=Plot(host,{xr:[0,vals.length],yr:[0,o.ymax],W:o.W,H:o.H,ticks:1e9,yticks:o.yticks||Math.max(0.5,+(o.ymax/4).toPrecision(1)),xlab:o.xlab,ylab:o.ylab,aria:o.aria||'막대그래프'});
  P.clear('grid');const yt=o.yticks||Math.max(0.5,+(o.ymax/4).toPrecision(1));
  for(let v=0;v<=o.ymax+1e-9;v+=yt){P.add('grid','line',{x1:P.L,x2:P.W-P.R,y1:P.sy(v),y2:P.sy(v),stroke:'#f0eef5'});const t=P.add('grid','text',{x:P.L-6,y:P.sy(v)+4,'text-anchor':'end','font-size':11,fill:'#77748a'});t.textContent=+v.toFixed(2);}
  const xl=P.add('grid','text',{x:(P.L+P.W-P.R)/2,y:P.H-4,'text-anchor':'middle','font-size':12,fill:'#4a475a','font-weight':600});xl.textContent=o.xlab;
  const yl=P.add('grid','text',{x:12,y:(P.T+P.H-P.B)/2,'text-anchor':'middle','font-size':12,fill:'#4a475a','font-weight':600,transform:`rotate(-90 12 ${(P.T+P.H-P.B)/2})`});yl.textContent=o.ylab;
  vals.forEach((v,i)=>{const c=o.hl?o.hl(i):(o.color||'#7b4fd6');P.rect('main',i+0.15,0,i+0.85,Math.min(v,o.ymax),{fill:c,rx:3});
    if(o.labels){const t=P.add('over','text',{x:P.sx(i+0.5),y:P.H-P.B+15,'text-anchor':'middle','font-size':11,fill:'#4a475a'});t.textContent=o.labels[i];}
    if(o.show!==false){const t=P.add('over','text',{x:P.sx(i+0.5),y:P.sy(Math.min(v,o.ymax))-4,'text-anchor':'middle','font-size':10.5,fill:'#1d1b26','font-weight':700});t.textContent=o.fmt?o.fmt(v):f2(v);}});
  if(o.ref){P.line('over',0,o.ref.v,vals.length,o.ref.v,{stroke:o.ref.color||'#22a45d','stroke-dasharray':'5 4','stroke-width':2});if(o.ref.label){const t=P.add('over','text',{x:P.W-P.R-4,y:P.sy(o.ref.v)-5,'text-anchor':'end','font-size':10.5,fill:o.ref.color||'#22a45d','font-weight':700});t.textContent=o.ref.label;}}
  return P;}
const sub=(a,idx)=>idx.map(i=>a[i]);
function anims(){const reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 document.querySelectorAll('figure.anim').forEach(f=>{const img=f.querySelector('img'),bp=f.querySelector('.ap'),bn=f.querySelector('.an'),n=+f.dataset.n;let playing=!reduce,k=1;
  const still=()=>{img.src=f.dataset.still+k+'.webp';};const set=()=>{bp.textContent=playing?'멈춤':'재생';if(playing)img.src=f.dataset.anim;else still();};
  bp.onclick=()=>{playing=!playing;set();};bn.onclick=()=>{playing=false;k=k%n+1;set();};if(reduce)set();});}
document.addEventListener('DOMContentLoaded',()=>{judge();anims();});
G.OFL={bars,sub};
})(window);

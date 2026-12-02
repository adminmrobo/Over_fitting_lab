/* core.js — 실전 연습장 계산부(화면과 무관, node에서도 돈다). 세 사업장의 데이터 만들기·맞추기·검증 */
(function(G){const R=G.REG;const mean=a=>a.reduce((s,v)=>s+v,0)/a.length,mse=(a,b)=>mean(a.map((v,i)=>(v-b[i])**2));
const ALPHAS=[1e-4,1e-3,1e-2,1e-1,1,10,100];
/* ── A. 과외 학원: 숙제 시간 → 성적 향상(뒤집힌 U자) ── */
const truthA=x=>{const u=(x-6)/2;return 3+2*u-0.7*u*u;};
function genA(n,noise,seed){const r=R.mulberry32(seed);const mk=k=>{const X=[],Y=[];for(let i=0;i<k;i++){const x=12*r();X.push(x);Y.push(truthA(x)+noise*R.gauss(r));}return {X,Y};};
  return {tr:mk(n),va:mk(60),fr:mk(2000),noise};}
function fitPoly(X,Y,d,a){const F=x=>{const u=(x-6)/2,f=[];let p=1;for(let k=1;k<=d;k++){p*=u;f.push(p);}return f;};
  const M=X.map(F),mu=[],sd=[];for(let j=0;j<d;j++){const c=M.map(r=>r[j]),m=mean(c);mu.push(m);sd.push(Math.sqrt(mean(c.map(v=>(v-m)**2)))||1);}
  const Z=M.map(r=>r.map((v,j)=>(v-mu[j])/sd[j])),ym=mean(Y),yc=Y.map(v=>v-ym);
  const A=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>Z.reduce((s,r)=>s+r[i]*r[j],0)+(i===j?a:0))),b=Array.from({length:d},(_,i)=>Z.reduce((s,r,k)=>s+r[i]*yc[k],0));
  const w=R.solve(A,b);return x=>{const f=F(x);return ym+f.reduce((s,v,j)=>s+w[j]*(v-mu[j])/sd[j],0);};}
function evalA(D,d,a){const f=fitPoly(D.tr.X,D.tr.Y,d,a);return {f,tr:mse(D.tr.X.map(f),D.tr.Y),va:mse(D.va.X.map(f),D.va.Y),re:mse(D.fr.X.map(f),D.fr.Y)};}
function gridA(D){const out=[];for(let d=1;d<=12;d++)for(const a of ALPHAS){const e=evalA(D,d,a);out.push({d,a,tr:e.tr,va:e.va,re:e.re});}return out;}
/* ── B. 동네 빵집: 날짜 → 판매량(추세 + 요일 + 잡음), 이웃 k일의 평균으로 예측 ── */
function genB(trend,noise,seed){const r=R.mulberry32(seed),T=[],Y=[];for(let t=0;t<150;t++){T.push(t);Y.push(200+trend*t+6*Math.sin(2*Math.PI*t/7)+noise*R.gauss(r));}return {T,Y};}
function knnT(Tt,Yt,k){return t=>{const idx=Tt.map((v,i)=>[Math.abs(v-t)+i*1e-9,i]).sort((p,q)=>p[0]-q[0]).slice(0,k);return mean(idx.map(p=>Yt[p[1]]));};}
function cvB(D,k,how){const n=120,T=D.T.slice(0,n),Y=D.Y.slice(0,n),sc=[];
  if(how==='random'){const r=R.mulberry32(7),idx=[...Array(n).keys()];for(let i=n-1;i>0;i--){const j=Math.floor(r()*(i+1));[idx[i],idx[j]]=[idx[j],idx[i]];}
    for(let f=0;f<5;f++){const va=new Set(idx.slice(f*24,(f+1)*24)),tI=[...Array(n).keys()].filter(i=>!va.has(i)),p=knnT(tI.map(i=>T[i]),tI.map(i=>Y[i]),k);sc.push(mse([...va].map(i=>p(T[i])),[...va].map(i=>Y[i])));}}
  else{for(let f=0;f<3;f++){const end=30+f*30,p=knnT(T.slice(0,end),Y.slice(0,end),k),vi=[...Array(30).keys()].map(i=>end+i);sc.push(mse(vi.map(i=>p(T[i])),vi.map(i=>Y[i])));}}
  return {folds:sc,est:mean(sc)};}
function realB(D,k){const p=knnT(D.T.slice(0,120),D.Y.slice(0,120),k),vi=[...Array(30).keys()].map(i=>120+i);return mse(vi.map(i=>p(D.T[i])),vi.map(i=>D.Y[i]));}
/* ── C. 걷기 앱: 걸음 수·키 → 소모 열량, 사용자마다 체질 차이. 이웃 k개 평균 ── */
function genC(spread,seed){const r=R.mulberry32(seed);const users=(m,uid0)=>{const X=[],H=[],Y=[],U=[];for(let u=0;u<m;u++){const h=170+8*R.gauss(r),off=0.3*(h-170)+spread*R.gauss(r);
   for(let j=0;j<6;j++){const x=3+12*r();X.push(x);H.push(h);U.push(uid0+u);Y.push(40+4*x+off+2*R.gauss(r));}}return {X,H,Y,U};};
  return {tr:users(30,0),nw:users(20,100)};}
function knnXH(D,idx,k){const xs=idx.map(i=>D.X[i]),hs=idx.map(i=>D.H[i]);const mx=mean(xs),sx=Math.sqrt(mean(xs.map(v=>(v-mx)**2))),mh=mean(hs),sh=Math.sqrt(mean(hs.map(v=>(v-mh)**2)));
  return (x,h)=>{const dd=idx.map((i,j)=>[((x-xs[j])/sx)**2+((h-hs[j])/sh)**2+j*1e-12,i]).sort((p,q)=>p[0]-q[0]).slice(0,k);return mean(dd.map(p=>D.Y[p[1]]));};}
function cvC(D,k,how){const n=D.X.length,sc=[];let folds;
  if(how==='record'){const r=R.mulberry32(11),idx=[...Array(n).keys()];for(let i=n-1;i>0;i--){const j=Math.floor(r()*(i+1));[idx[i],idx[j]]=[idx[j],idx[i]];}folds=[0,1,2,3,4].map(f=>idx.slice(f*36,(f+1)*36));}
  else{folds=[0,1,2,3,4].map(f=>[...Array(n).keys()].filter(i=>D.U[i]%5===f));}
  folds.forEach(va=>{const s=new Set(va),tI=[...Array(n).keys()].filter(i=>!s.has(i)),p=knnXH(D,tI,k);sc.push(mse(va.map(i=>p(D.X[i],D.H[i])),va.map(i=>D.Y[i])));});
  return {folds:sc,est:mean(sc)};}
function realC(D,k){const p=knnXH(D.tr,[...Array(D.tr.X.length).keys()],k),N=D.nw;return mse(N.X.map((x,i)=>p(x,N.H[i])),N.Y);}
G.PRC={ALPHAS,truthA,genA,fitPoly,evalA,gridA,genB,knnT,cvB,realB,genC,cvC,realC,mse,mean};
})(typeof window!=='undefined'?window:globalThis);

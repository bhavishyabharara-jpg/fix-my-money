window.__an=async(buf)=>{const ac=new OfflineAudioContext(1,16000,16000);const d=await ac.decodeAudioData(buf);const o=new OfflineAudioContext(1,Math.ceil(d.duration*16000),16000);const s=o.createBufferSource();s.buffer=d;s.connect(o.destination);s.start();const x=(await o.startRendering()).getChannelData(0);
const H=160,W=640,N=Math.floor((x.length-W)/H);const f=new Float32Array(N),e=new Float32Array(N);
for(let i=0;i<N;i++){const p=i*H;let m=0;for(let k=0;k<W;k++)m+=x[p+k]**2;e[i]=10*Math.log10(m/W+1e-9)}
const se=[...e].sort((a,b)=>a-b),top=se[Math.floor(N*.95)],flo=se[Math.floor(N*.05)];
for(let i=0;i<N;i++){if(e[i]<top-22)continue;const p=i*H;let best=0,bl=0,e0=0;for(let k=0;k<400;k++)e0+=x[p+k]**2;const R=[];for(let L=45;L<=213;L++){let c=0,e1=0;for(let k=0;k<400;k++){const b=x[p+k+L]||0;c+=x[p+k]*b;e1+=b*b}const r=c/Math.sqrt(e0*e1+1e-12);R.push(r);if(r>best){best=r;bl=L}}
if(best>.8){for(let L=45;L<bl*.6;L++)if(R[L-45]>best*.95&&R[L-45]>=(R[L-46]||0)&&R[L-45]>=(R[L-44]||0)){bl=L;break}f[i]=16000/bl}}
const v=[...f].filter(a=>a>0).sort((a,b)=>a-b),med=v[v.length>>1],q=p=>12*Math.log2(v[Math.floor(v.length*p)]/med);
// phrases split by dips
const thr=top-(top-flo>25?20:Math.max(8,(top-flo)*.75));let g=[],st=-1,ph=[],ps=0;for(let i=0;i<=N;i++){const quiet=i<N&&e[i]<thr;if(quiet&&st<0)st=i;if((!quiet||i==N)&&st>=0){if(i-st>=12){g.push([st/100,(i-st)/100]);if(st-ps>30)ph.push([ps,st]);ps=i}st=-1}}if(N-ps>30)ph.push([ps,N]);
const P=ph.map(([a,b])=>{const z=[];let en=0;for(let i=a;i<b;i++){if(f[i]>0)z.push(f[i]);en+=e[i]}const w=z.slice().sort((a,b)=>a-b);if(!w.length)return null;const tail=z.slice(-12).sort((a,b)=>a-b);return [+(a/100).toFixed(1),+((b-a)/100).toFixed(1),+(12*Math.log2(w[w.length>>1]/med)).toFixed(1),+(12*Math.log2(w[Math.floor(w.length*.95)]/med)).toFixed(1),+(en/(b-a)-top).toFixed(1),+(12*Math.log2(tail[tail.length>>1]/med)).toFixed(1)]}).filter(Boolean);
// syllable-like peaks
let sy=0;const sm=[...e].map((_,i)=>{let a=0,c=0;for(let k=-3;k<=3;k++)if(e[i+k]!==undefined){a+=e[i+k];c++}return a/c});let lastMin=99,lastPk=-99;for(let i=1;i<N-1;i++){lastMin=Math.min(lastMin,sm[i]);if(sm[i]>sm[i-1]&&sm[i]>=sm[i+1]&&sm[i]>top-18&&sm[i]-lastMin>2&&i-lastPk>8){sy++;lastPk=i;lastMin=sm[i]}}
const sd=a=>{const m=a.reduce((x,y)=>x+y,0)/a.length;return Math.sqrt(a.reduce((x,y)=>x+(y-m)**2,0)/a.length)};
const gl=g.map(x=>x[1]);const r=a=>+a.toFixed(2);
return {dur:r(d.duration),noise:r(top-flo),med:Math.round(med),p5:r(q(.05)),p95:r(q(.95)),p99:r(q(.99)),sd:r(sd(v.map(a=>12*Math.log2(a/med)).filter(a=>Math.abs(a)<14))),phr:P.length,phrMedSd:r(sd(P.map(p=>p[2]))),phrPkSd:r(sd(P.map(p=>p[3]))),endFall:r(P.filter(p=>p[5]<p[2]).length/P.length),syl:r(sy/d.duration),gaps:gl.length,gapSum:r(gl.reduce((a,b)=>a+b,0)/d.duration),gapMed:r(gl.slice().sort((a,b)=>a-b)[gl.length>>1]||0),gapMax:r(Math.max(0,...gl)),P}}

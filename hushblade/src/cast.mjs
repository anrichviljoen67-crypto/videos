// The people. One 3D skeleton, drawn as outlined hulls so any camera angle works.
import {add,sub,mul,dot,cross,len,norm,mix,clamp,lin,ss,eout,sin,cos,PI,rnd,rr,mixc,rgba,C,rotX,rotY,rotZ} from './engine.mjs'
const P0={h:[0,.8,0],lean:0,twist:0,bend:0,hy:0,hp:0,hr:0,R:[.33,.74,.05],L:[-.33,.74,.05],fR:[.12,0,0,0],fL:[-.12,0,.02,0],sw:[.25,-.5,.8]}
export const pose=o=>({...P0,...o})
export const blend=(a,b,k)=>{const o={};for(const q in P0)o[q]=mix(a[q],b[q],k);return o}
// keys: [[time,pose],...]
export function keys(t,K,e=ss){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0])return blend(K[i-1][1],K[i][1],(K[i][2]||e)(t,K[i-1][0],K[i][0]));return K[K.length-1][1]}
export const STAND=pose({})
export const breathe=(t,p=STAND)=>({...p,h:add(p.h,[0,sin(t*3)*.012,0]),R:add(p.R,[0,sin(t*3+.4)*.02,0]),L:add(p.L,[0,sin(t*3+.4)*.02,0])})
export function run(t,{sp=2.6,amp=1,lean=.38,arms=1}={}){const p=t*sp*2*PI,ft=(q,x)=>{const s=sin(q),c=cos(q);return[x,Math.max(0,c)*.34*amp+.02,s*.5*amp-.05,Math.max(0,-s)*-.9+Math.max(0,c)*-.3]}
  return pose({h:[0,.74+Math.abs(sin(p))*.09,0],lean,twist:sin(p)*.3,fR:ft(p,.1),fL:ft(p+PI,-.1),R:arms?[.34,.98-.1*sin(p),-.34*sin(p)+.12]:P0.R,L:arms?[-.34,.98+.1*sin(p),.34*sin(p)+.12]:P0.L,hp:-.15})}
export function walk(t,{sp=1.1}={}){const p=t*sp*2*PI,ft=(q,x)=>[x,Math.max(0,cos(q))*.13,sin(q)*.3,Math.max(0,-sin(q))*-.35];return pose({h:[0,.78+Math.abs(sin(p))*.03,0],lean:.06,twist:sin(p)*.15,fR:ft(p,.11),fL:ft(p+PI,-.11),R:[.36,.74,-.2*sin(p)+.05],L:[-.36,.74,.2*sin(p)+.05]})}
export const FALL=t=>pose({h:[0,.8,0],lean:-.5+sin(t*3)*.15,R:[.5,1.35+sin(t*7)*.1,.2],L:[-.52,1.3+cos(t*6)*.1,.05],fR:[.24,.18+sin(t*8)*.1,-.32,-.8],fL:[-.2,.25+cos(t*7)*.1,.25,-.3],hp:.2,sw:[.2,1,.1]})
export const CROUCH=pose({h:[0,.42,0],lean:.55,fR:[.2,0,.18,0],fL:[-.2,0,-.22,-.3],R:[.36,.4,.36],L:[-.3,.3,.3],hp:-.35,sw:[.6,.1,-.9]})
export const KNEEL=pose({h:[0,.46,-.05],lean:.3,fR:[.14,0,.26,0],fL:[-.13,0,-.42,-1.1],R:[.12,.78,.4],L:[-.08,.74,.42],hp:-.05,sw:[0,1,0]})
export const LIMBO=pose({h:[0,.56,.1],lean:-1.15,fR:[.2,0,.2,0],fL:[-.2,0,-.15,-.4],R:[.5,.45,-.4],L:[-.5,.5,-.3],hp:.5,sw:[.8,-.1,-.6]})
// two-handed swings: up (overhead), side (wide), thrust
export const UP=pose({h:[0,.8,-.05],lean:-.3,twist:.3,R:[.12,1.62,-.02],L:[-.02,1.56,.02],fR:[.16,0,-.25,0],fL:[-.14,0,.25,0],sw:[.1,.75,-.65]})
export const DOWN=pose({h:[0,.62,.12],lean:.7,twist:-.2,R:[.06,.6,.52],L:[-.08,.56,.48],fR:[.18,0,-.36,-.4],fL:[-.16,0,.4,0],hp:-.45,sw:[0,-.28,.96]})
export const SIDE1=pose({h:[0,.66,0],lean:.15,twist:1.0,R:[.44,.86,-.2],L:[.2,.88,-.02],fR:[.3,0,-.2,0],fL:[-.22,0,.25,0],hy:-.7,sw:[.86,.12,-.5]})
export const SIDE2=pose({h:[0,.64,.08],lean:.3,twist:-.9,R:[-.2,.9,.45],L:[-.4,.9,.2],fR:[.28,0,-.3,-.4],fL:[-.2,0,.35,0],hy:.6,sw:[-.9,.15,.4]})
export const SIDEM=pose({h:[0,.62,.06],lean:.35,twist:0,R:[.1,.88,.5],L:[-.1,.88,.46],fR:[.3,0,-.25,-.2],fL:[-.2,0,.32,0],sw:[.05,.1,1]})
export const GUARD=pose({h:[0,.68,-.05],lean:.05,twist:.2,R:[.16,1.12,.36],L:[-.06,1.0,.36],fR:[.2,0,-.28,0],fL:[-.18,0,.28,0],sw:[-.75,.62,.15]})
export const POINT=pose({h:[0,.76,.06],lean:.18,twist:.55,L:[-.3,.98,.6],R:[.42,.72,-.2],fR:[.18,0,-.28,-.2],fL:[-.14,0,.28,0],sw:[.4,-.35,-.85]})
export const CARRY=pose({h:[0,.76,0],lean:.12,R:[.22,1.12,.16],L:[-.36,.76,.05],sw:[.18,.55,-.82],fR:[.18,0,-.12,0],fL:[-.16,0,.14,0]})

const ring=(ctr,ax,rad,n=10)=>{const u=norm(ax),a=norm(Math.abs(u[1])<.9?cross(u,[0,1,0]):cross(u,[1,0,0])),b=cross(u,a);return[...Array(n)].map((_,i)=>add(ctr,add(mul(a,rad*cos(i/n*2*PI)),mul(b,rad*sin(i/n*2*PI)))))}
function ik(S,T,a,b,pole){let d=sub(T,S),l=len(d);const m=(a+b)*.998;if(l>m){T=add(S,mul(norm(d),m));d=sub(T,S);l=m}const u=norm(d),x=clamp((a*a-b*b+l*l)/(2*l),-a,a),h=Math.sqrt(Math.max(0,a*a-x*x));let n=sub(pole,mul(u,dot(pole,u)));n=norm(n);return[add(add(S,mul(u,x)),mul(n,h)),T]}
const STY={
 girl:{k:1,fill:C.ink,fill2:'#1a1524',rim:C.line,inn:'#5d5278',glow:1},
 twin:{k:1,fill:C.ink,fill2:'#4a405f',rim:C.line,inn:'#5d5278',glow:0},
 knight:{k:1.18,fill:'#cbc1df',fill2:'#8277a0',rim:'#0d0a14',inn:'#2c2540',glow:0,plume:3},
 captain:{k:1.42,fill:'#e4dcf3',fill2:'#8e82ac',rim:'#0d0a14',inn:'#2c2540',glow:0,plume:6,horns:1,medal:1,cape:1},
 baker:{k:1.02,fill:'#e4dcf3',fill2:'#a699c2',rim:'#0d0a14',inn:'#2c2540',glow:0,belly:1},
 giant:{k:9.5,fill:'#6b3350',fill2:'#3a1a2e',rim:'#14060f',inn:'#2a1020',glow:0,horns:1},
 shade:{k:1,fill:'#1d0813',fill2:'#48142c',rim:'#ff9db6',inn:'#1d0813',glow:0,child:1,shade:1},
 kid:{k:.72,fill:'#e4dcf3',fill2:'#a699c2',rim:'#0d0a14',inn:'#2c2540',glow:0,child:1},
}
// a hair ribbon in world space
function strand(r,p,{dir,wind,n=9,l=.8,w=.05,t,seed,curl=1}){const pts=[p];let d=norm(dir);const st=l/n,ph=rnd(seed)*6
  for(let i=0;i<n;i++){const k=i/n,wv=sin(t*6.5-k*5+ph)*.42*curl*k,wv2=cos(t*5.1-k*4.2+ph*2)*.32*curl*k;let g=add([wv,-1,wv2],mul(wind,.55+k*.9));g=add(g,[sin(k*8.5+ph)*.62*curl*(.4+k),0,cos(k*8.5+ph)*.45*curl*(.4+k)]);d=norm(mix(d,norm(g),.42));pts.push(add(pts[i],mul(d,st)))}
  const A=[],B=[];for(let i=0;i<=n;i++){const q=r.p(pts[i]);if(!q)return null;const a=r.p(pts[Math.max(0,i-1)]),b=r.p(pts[Math.min(n,i+1)]);if(!a||!b)return null;let nx=-(b[1]-a[1]),ny=b[0]-a[0];const m=Math.hypot(nx,ny)||1,k=i/n,ww=w*q[3]*(k<.5?.75+.5*k:1-(k-.5)**1.6*3.02);const e=Math.max(0,ww);A.push([q[0]+nx/m*e,q[1]+ny/m*e]);B.unshift([q[0]-nx/m*e,q[1]-ny/m*e])}
  return{poly:A.concat(B),mid:pts}}
function smooth(c,P){c.beginPath();const n=P.length;for(let i=0;i<n;i++){const a=P[i],b=P[(i+1)%n],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;i?c.quadraticCurveTo(a[0],a[1],mx,my):c.moveTo(mx,my)}c.quadraticCurveTo(P[0][0],P[0][1],(P[0][0]+P[1][0])/2,(P[0][1]+P[1][1])/2);c.closePath()}

/* SWORD. L = blade length. The rose core is the secret. */
export function blade(r,o,dir,L,{w=.1+L*.05,dark=1,core=1,crack=0,t=0,guard=1,gone=0,k=1,half=0,ghost=0}={}){
  const D=norm(dir);let S=cross(D,sub(r.pos,add(o,mul(D,L*.3))));S=norm(S);const q=(a,b)=>add(o,add(mul(D,a),mul(S,b))),c=r.c;const z=Math.max(.5,r.v(add(o,mul(D,Math.min(L*.3,1))))[2]),px=r.f/z
  const rim=dark?C.line:'#0d0a14',fill=dark?C.ink:'#e4dcf3',lw=clamp((.018+L*.0012)*px,2,10),h=w/2,L0=.13*k,Lx=L*(1-gone)
  r.line(q(-.2*k,0),q(L0,0),rim,.075*k);r.line(q(-.18*k,0),q(L0,0),dark?'#2b2438':'#4a405f',.045*k);
  const G=()=>{if(guard){const g=(.17*k+h*.35)*guard;r.line(q(L0,-g),q(L0,g),rim,.11*k);r.line(q(L0,-g),q(L0,g),dark?C.ink:'#8e82ac',.07*k)}}
  // a shared secret: only one side of the sword, with a glowing broken edge
  if(half){const J=[...Array(15)].map((_,i)=>[L0+Lx*(.02+.9*i/14),(i%2?.2:-.14)*h*(.6+.8*rnd('jg'+i))]),out=sd=>sd>0?[[L0+Lx,h*.55],[L0+Lx*.86,h],[L0+Lx*.3,h*.86],[L0+Lx*.29,h*1.12],[L0,h*.9]]:[[L0+Lx*.97,h*.3],[L0+Lx*.8,-h],[L0+Lx*.17,-h*.78],[L0+Lx*.16,-h],[L0,-h*.8]],pu=.75+.25*sin(t*9),pt=sd=>J.concat(out(sd)).map(v=>q(...v))
    if(ghost>0){r.poly(pt(-half),rgba(C.rose,.16*ghost),rgba(C.roseHi,.75*ghost*pu),Math.max(3,lw*.7))}
    if(dark)for(const[m,al]of[[7,.07],[4,.13]])r.poly(pt(half),null,rgba(C.line,al),lw*m);r.poly(pt(half),fill,rim,lw)
    for(const[m,al]of[[.34,.16],[.2,.4],[.1,1]])for(let i=0;i<14;i++)r.line(q(...J[i]),q(...J[i+1]),rgba(m<.15?mixc(C.rose,'#ffffff',clamp(core-1)*.5):C.rose,al*Math.min(1,core*.8)),h*m*1.5,m<.15?2:3)
    G();return{tip:q(L0+L,0),mid:q(L0+L*.5,0)}}
  const P=[q(L0,-h*.8),q(L0+Lx*.16,-h),q(L0+Lx*.17,-h*.78),q(L0+Lx*.8,-h),q(L0+Lx,h*.55),q(L0+Lx*.86,h),q(L0+Lx*.3,h*.86),q(L0+Lx*.29,h*1.12),q(L0,h*.9)]
  if(dark)for(const[m,a]of[[7,.07],[4,.13]])r.poly(P,null,rgba(C.line,a),lw*m);r.poly(P,fill,rim,lw)
  r.poly([q(L0,-h*.8),q(L0+Lx*.16,-h),q(L0+Lx*.17,-h*.78),q(L0+Lx*.8,-h),q(L0+Lx*.8,-h*.45),q(L0,-h*.3)],dark?'#262033':'#b5a9cf')
  if(core>0){const pu=.75+.25*sin(t*9),cw=h*.2*(1+core*.3),K=[q(L0+.03*k,-cw),q(L0+Lx*.78,-cw*.5),q(L0+Lx*.87,cw*.4),q(L0+Lx*.72,cw),q(L0+.03*k,cw)];for(const[m,a]of[[1,.10],[.45,.2]])r.poly(K,null,rgba(C.rose,a*pu*Math.min(1.5,core)),Math.max(4,h*px*m));r.poly(K,mixc(C.rose,'#ffffff',clamp(core-1)*.6));r.line(q(L0+Lx*.03,0),q(L0+Lx*.7,0),rgba(C.roseHi,.85*pu),Math.max(.008,cw*.35))}
  if(crack>0){const N=14;for(let i=0;i<N;i++){if(rnd('ck'+i)>crack*1.3)continue;let a=L0+Lx*(i+.5)/N,b=0;for(let j=0;j<4;j++){const s=i%2?1:-1,a2=a+(rnd('c'+i+j)-.5)*Lx*.08,b2=b+s*h*.3;r.line(q(a,b),q(a2,b2),C.rose,.008+h*.03,2);a=a2;b=b2}}}
  if(guard){const g=(.17*k+h*.35)*guard;r.line(q(L0,-g),q(L0,g),rim,.11*k);r.line(q(L0,-g),q(L0,g),dark?C.ink:'#8e82ac',.07*k)}
  return{tip:q(L0+L,0),mid:q(L0+L*.5,0)}}
/* glowing arc left by a swinging blade: f(t)->[hilt,dir] */
export function trail(r,f,t,L,{d=.13,n=9,col='#efe6ff',a=.55,from=.35}={}){for(let i=0;i<n;i++){const A=f(t-d*i/n),B=f(t-d*(i+1)/n),p=(X,k)=>add(X[0],mul(norm(X[1]),L*k));r.poly([p(A,from+.4*i/n),p(A,1.03),p(B,1.03),p(B,from+.4*(i+1)/n)],rgba(col,a*(1-i/n)**1.4))}}

// Hush's opposite: the same drawing with light and dark swapped, colour kept
const FL=new Map(),inv=v=>{if(typeof v!=='string')return v;if(FL.has(v))return FL.get(v);let a=1,p;if(v[0]==='#'){const h=v.length===4?[...v.slice(1)].map(x=>x+x).join(''):v.slice(1);p=[0,2,4].map(i=>parseInt(h.slice(i,i+2),16))}else{const m=v.match(/[\d.]+/g).map(Number);p=m.slice(0,3);a=m[3]??1}const d=255-Math.max(...p)-Math.min(...p),o=`rgba(${p.map(x=>clamp(Math.round(x+d),0,255)).join(',')},${a})`;FL.set(v,o);return o}
function flip(c){const find=k=>{let o=Object.getPrototypeOf(c);while(o){const d=Object.getOwnPropertyDescriptor(o,k);if(d)return d;o=Object.getPrototypeOf(o)}},D={fillStyle:find('fillStyle'),strokeStyle:find('strokeStyle')},lg=c.createLinearGradient
  const on=()=>{for(const k in D)Object.defineProperty(c,k,{configurable:true,get(){return D[k].get.call(c)},set(v){D[k].set.call(c,inv(v))}});c.createLinearGradient=(...a)=>{const g=lg.apply(c,a),f=g.addColorStop.bind(g);g.addColorStop=(o,v)=>f(o,inv(v));return g}},off=()=>{for(const k in D)delete c[k];delete c.createLinearGradient};on();return{on,off}}
export const hilt=(po,{pos=[0,0,0],yaw=0,sty='girl',scale=1}={})=>{const k=STY[sty].k*scale;return[add(rotY(mul(po.R,k),yaw),pos),rotY(po.sw,yaw)]}
/* opts: pos, yaw, sty, t, wind, sword:{L,...}, eyes:{open,ang,x,y}, look */
export function figure(r,po,{pos=[0,0,0],yaw=0,sty='girl',t=0,wind=[0,0,0],sword=null,eyes={},pitch=0,roll=0,shadow=true,scale=1,rim=null,glow=1}={}){
  const st=STY[sty],k=st.k*scale,c=r.c,girl=sty==='girl'||sty==='twin',un=sty==='twin'?flip(c):null
  const M=p=>{let q=mul(p,k);if(pitch||roll){q=add(rotZ(rotX(sub(q,[0,.9*k,0]),pitch),roll),[0,.9*k,0])}return add(rotY(q,yaw),pos)},Dv=d=>{let q=d;if(pitch||roll)q=rotZ(rotX(q,pitch),roll);return rotY(q,yaw)}
  const ctr=M(po.h),qz=r.p(ctr);if(!qz){un&&un.off();return null};const s=qz[3]*k;if(s<1){un&&un.off();return null};if(shadow)r.shadow([pos[0],pos[1],pos[2]],.42*k,.42)
  const parts=[];const pt=(poly,z,o={})=>{if(poly)parts.push({poly,z,...o})};const dz=p=>r.v(p)[2],cap=(S,o={})=>pt(r.hull(S.map(([p,q])=>[M(p),q*k]).concat((o.pts||[]).map(p=>[M(p),.012*k]))),o.z??dz(M(mul(S.reduce((a,b)=>add(a,b[0]),[0,0,0]),1/S.length)))+(o.b||0),o)
  // spine
  const sp=p=>add(rotY(rotX(rotZ(p,po.bend),po.lean),po.twist),po.h),spd=p=>rotY(rotX(rotZ(p,po.bend),po.lean),po.twist)
  const big=girl?1:sty==='baker'||sty==='kid'?1:1.12,sw=girl?.135:.19*big
  const neck=sp([0,girl?.41:.37,0]),hd=p=>{let q=rotZ(p,po.hr);q=rotX(q,po.hp+po.lean*.45);return rotY(q,po.hy+po.twist*.5)},HR=girl?.225:sty==='kid'?.24:.165,hc=add(neck,hd([0,HR*.86,girl?.02:.01])),HP=p=>M(add(hc,hd(p)))
  // legs
  for(const[sd,f,x]of[['R',po.fR,1],['L',po.fL,-1]]){const hip=add(po.h,rotY([x*.085*big,-.03,0],po.twist*.4)),an=[f[0]*(girl?1:1.15),f[1]+.11,f[2]],[kn,an2]=ik(hip,an,.38,.38,[x*.12,.15,1]);const ry=p=>add(an2,rotX(p,-f[3]))
    const legw=girl?[.108,.118,.158]:st.belly?[.1,.085,.075]:[.095,.085,.075]
    cap(girl?[[ry([0,.01,.1]),.075]]:[[ry([0,-.02,-.07]),.07],[ry([0,-.045,.13]),.065],[ry([0,-.02,.05]),.07]],{b:.02,pts:girl?[[-.1,-.11,-.13],[.1,-.11,-.13],[-.105,-.11,.2],[.105,-.11,.2],[-.06,-.11,.25],[.06,-.11,.25],[-.095,-.01,.21],[.095,-.01,.21],[-.09,.08,-.1],[.09,.08,-.1]].map(ry):null,sole:girl?[ry([-.1,-.055,.21]),ry([.1,-.055,.21]),ry([x*.11,-.055,-.12])]:null})
    cap([[hip,legw[0]],[kn,legw[1]]],{b:.045,g:'leg'+x});cap(girl?[[kn,legw[1]]]:[[kn,legw[1]],[mix(kn,an2,.93),legw[2]]],{g:'leg'+x,b:girl?-.01:0,pts:girl?ring(mix(kn,an2,.99),sub(an2,kn),.168).concat(ring(mix(kn,an2,.62),sub(an2,kn),.158)):null,fold:girl?[kn,an2,x]:null})
    if(!girl&&!st.belly&&!st.child)cap([[kn,.1]],{b:-.06})}
  // torso
  if(girl){cap([[po.h,.122],[sp([0,.12,0]),.092]],{belt:1,b:-.01});cap([[sp([0,.19,0]),.088],[sp([sw*.62,.33,0]),.07],[sp([-sw*.62,.33,0]),.07]],{b:.0,chest:1})}
  else cap(st.belly?[[po.h,.16],[sp([0,.12,.07]),.21],[sp([0,.3,0]),.15]]:st.child?[[po.h,.13],[sp([0,.28,0]),.09]]:[[po.h,.115],[sp([.09,.27,.02]),.13],[sp([-.09,.27,.02]),.13]],{armor:1})
  // cape
  if(st.cape||sty==='knight'){const cp=[];const w=wind,n=6;for(const x of[-1,1]){const col=[];for(let i=0;i<=n;i++){const u=i/n;col.push(add(M(sp([x*(.17+.1*u),.36-u*.95,-.13-.1*u])),add(mul(w,u*u*.55*k),[sin(t*7+u*4+x)*.09*u*k,0,cos(t*6+u*4)*.08*u*k])))}cp.push(...(x<0?col:col.reverse()))}const pr=cp.map(p=>r.p(p));if(pr.every(Boolean))pt(pr,dz(M(sp([0,.0,-.24])))+.02,{cape:1})}
  // arms
  const hands={};for(const[sd,T,x]of[['R',po.R,1],['L',po.L,-1]]){const S=sp([x*sw,girl?.34:.31,0]),[el,wr]=ik(S,T,girl?.23:.26,girl?.23:.26,add(spd([x*.55,-.35,-.8]),[0,-.2,0]));hands[sd]=wr
    if(girl){cap([[S,.062],[mix(S,el,.5),.058]],{skin:1,b:.0});cap([[mix(S,el,.45),.066],[el,.078]],{g:'arm'+x,b:-.005});cap([[el,.078]],{b:-.01,g:'arm'+x,pts:ring(mix(el,wr,.95),sub(wr,el),.122).concat(ring(mix(el,wr,.5),sub(wr,el),.105)),cuff:[ring(mix(S,el,.5),sub(el,S),.07,12)]});const hd2=add(wr,mul(norm(sub(wr,el)),.045));cap([[wr,.092],[hd2,.088]],{b:girl?.004:0})}
    else{cap([[S,st.belly?.085:.07],[el,.065]],{g:'arm'+x});cap([[el,.065],[wr,.07]],{b:-.01,g:'arm'+x});cap([[wr,.075]],{b:-.03});if(!st.belly&&!st.child)cap([[S,.115],[add(S,spd([x*.05,.03,0])),.1]],{b:-.05})}}
  // sword
  let sinfo=null;const hR=M(hands.R),sD=Dv(po.sw);if(sword)parts.push({z:dz(hR)+(sword.zb??.0),sword:1})
  // hair
  const lwpx=clamp(.0095*s,1.6,11);let fz=dz(M(hc)),face=hd([0,0,1]);const toCam=norm(sub(r.pos,M(hc))),facing=dot(norm(Dv(face)),toCam)
  if(girl){const w=wind,root=HP([0,.17,-.17]),back=Dv(hd([0,.35,-1]));const N=s<90?5:15
    for(let i=0;i<N;i++){const a=(i/(N-1)-.5)*2,o=HP([a*.1,.17-Math.abs(a)*.05,-.2]);const st2=strand(r,o,{dir:add(back,mul(Dv(hd([1,0,0])),a*.7)),wind:w,l:(i%3==2?rr('hl'+i,.4,.62):rr('hl'+i,.78,1.12))*k,w:rr('hw'+i,.04,.066)*k,t,seed:'hs'+i,curl:1.35+.5*rnd('hc'+i),n:s<90?8:12});if(st2)pt(st2.poly,dz(o)+.1+.02*Math.abs(a),{hair:1})}
    cap([[add(hc,hd([0,.17,-.13])),.1],[add(hc,hd([0,.215,-.23])),.085],[add(hc,hd([0,.12,-.29])),.08]],{hairb:1,b:.03})
    // locks at both sides of the face
    for(const x of[-1,1])for(let j=0;j<2;j++){const o=HP([x*(.195-.02*j),.05,.1-.12*j]);const q=strand(r,o,{dir:Dv(hd([x*.25,-1,.1])),wind:mul(w,.45),l:(.33+.1*j)*k,w:.036*k,t,seed:'lk'+x+j,n:6,curl:.6});if(q)pt(q.poly,dz(o)-.02,{hair:1})}}
  if(st.plume){for(let i=0;i<st.plume;i++){const o=HP([0,.17-.02*i,-.02-.03*i]);const q=strand(r,o,{dir:Dv(hd([0,1,-.5])),wind,l:.55*k,w:.045*k,t,seed:'pl'+i,n:7,curl:.6});if(q)pt(q.poly,dz(o)+.03,{plume:1})}}
  if(st.horns)for(const x of[-1,1]){const b=HP([x*.13,.09,0]),m=HP([x*.27,.17,-.02]),e=HP([x*.27,.38,.03]);const pr=[[b,.055],[m,.045]].map(([p,q])=>[p,q*k]);pt(r.hull(pr),dz(b));pt(r.hull([[m,.045*k],[e,.006*k]]),dz(b))}
  cap(girl?[[hc,HR],[add(hc,hd([0,.03,-.03])),HR*1.03]]:sty==='kid'||sty==='baker'?[[hc,HR*1.05]]:[[hc,HR],[add(hc,hd([0,-.1,.05])),HR*.72]],{head:1,z:fz-.02})
  if(st.shade){cap([[sp([0,.3,0]),.15],[sp([0,.05,.03]),.2],[[po.h[0],.24,po.h[2]+.02],.27]],{b:-.12});cap([[add(hc,hd([0,.02,-.02])),.215],[add(hc,hd([0,.2,-.16])),.09],[add(hc,hd([0,.24,-.3])),.02],[sp([0,.34,0]),.17]],{z:fz-.03});cap([[add(hc,hd([0,-.01,.13])),.125]],{z:fz-.2,hole:1})}
  if(sty==='baker'){cap([[add(hc,hd([0,.15,0])),.13],[add(hc,hd([0,.2,0])),.125]],{b:-.02});cap([[add(hc,hd([-.09,.32,0])),.12],[add(hc,hd([.09,.33,0])),.12],[add(hc,hd([0,.38,0])),.12]],{b:.0})}
  if(sty==='kid')for(let i=0;i<5;i++){const o=HP([(i-2)*.05,.22,0]);const q=strand(r,o,{dir:Dv(hd([(i-2)*.4,1,0])),wind:[0,0,0],l:.13*k,w:.05*k,t,seed:'kd'+i,n:4,curl:.2});if(q)pt(q.poly,dz(o)+.1)}
  parts.sort((a,b)=>b.z-a.z)
  // pass 1: glow + rim round the whole silhouette
  const rimc=rim||st.rim,shp=parts.filter(p=>p.poly),pp=p=>p.hair||p.plume||p.cape?smooth(c,p.poly):r.path(p.poly)
  if(st.glow&&glow&&s>40)for(const[m,a]of[[11,.035],[6,.06]]){c.strokeStyle=rgba(C.line,a*glow);c.lineWidth=lwpx*m;for(const p of shp){if(p.hair&&m>8)continue;pp(p);c.stroke()}}
  c.strokeStyle=rimc;c.lineWidth=lwpx*2;for(const p of shp){pp(p);c.stroke()}
  const seen=new Set(),order=[];for(const p of parts){if(!p.g||s<70){order.push([p]);continue}if(seen.has(p.g))continue;seen.add(p.g);order.push(parts.filter(q=>q.g===p.g))}
  // pass 2
  const bb=poly=>{let a=1e9,b=-1e9;for(const q of poly){a=Math.min(a,q[0]);b=Math.max(b,q[0])}return[a,b]}
  for(const G of order){if(G.length>1){c.strokeStyle=st.inn;c.lineWidth=lwpx*(girl?.9:1.4);for(const p of G){pp(p);c.stroke()}}for(const p of G){if(p.sword){un&&un.off();sinfo=blade(r,hR,sD,sword.L,{t,k,...sword});un&&un.on();continue}
    pp(p);const[a,b]=bb(p.poly);let f1=st.fill,f2=st.fill2;if(p.skin){f1='#6f6488';f2='#b9adcf'}if(p.plume||p.cape){f1=girl?C.ink:'#2c2540';f2='#4b4166'}if(s>45){const g=c.createLinearGradient(a,0,b,0);if(girl){g.addColorStop(0,f2);g.addColorStop(.3,f1);g.addColorStop(1,f1)}else{g.addColorStop(0,f1);g.addColorStop(.58,f1);g.addColorStop(.62,f2);g.addColorStop(1,f2)}c.fillStyle=g}else c.fillStyle=f1
    c.fill();if(s>60&&G.length<2){c.strokeStyle=p.hair?rgba(st.inn,.75):st.inn;c.lineWidth=lwpx*(girl?.42:.7);c.stroke()}
    if(s<70)  { if(!p.head&&!p.hole) continue }
    const L=(A,B,col,w)=>r.line(M(A),M(B),col,w*k)
    if(p.hole){c.fillStyle='#0a0308';c.fill()}
    if(p.belt){const fr=(x,y)=>{const a=x*1.25;return M(add(po.h,rotY([sin(a)*.122,y,cos(a)*.122],po.twist*.6)))};const vis=dot(Dv(rotY([0,0,1],po.twist*.6)),toCam)
      const band=(y,h,col)=>{const A=[],B=[];for(let i=-6;i<=6;i++){const a=i/6*1.5+ (vis>0?0:PI);const q=yy=>r.p(M(add(sp([sin(a)*.112,yy,cos(a)*.112]),[0,0,0])));const u=q(y),v=q(y+h);if(!u||!v)return;A.push(u);B.unshift(v)}r.path(A.concat(B));c.fillStyle=col;c.fill()}
      band(.115,.035,'#b9adcf');band(.055,.045,'#2b2438');if(vis>.05){const q=r.p(M(sp([0,.08,.12])));if(q){c.strokeStyle=C.line;c.lineWidth=lwpx*.8;const e=.022*s;c.strokeRect(q[0]-e*1.2*vis,q[1]-e*.8,e*2.4*vis,e*1.6)}}
      for(let j=0;j<2;j++){const A=sp([.1,.06,.06]),B=sp([.13,.05,-.07]);let pr=null;for(let i=0;i<=9;i++){const u=i/9,p3=M(add(mix(A,B,u),[.03+.02*sin(t*5+j),-(.12+.06*j)*sin(u*PI),.03]));if(pr&&i%1===0)r.line(pr,p3,i%2?C.line:'#8a7ea6',.011*k,1.5);pr=p3}}}
    if(p.chest){const n=spd([0,0,1]),v=dot(norm(Dv(n)),toCam);if(v>.12){const S=[];for(let i=0;i<10;i++){const a=i*PI/5,q=i%2?.019:.045;S.push(M(sp([sin(a)*q,.22+cos(a)*q,.092])))}r.poly(S,eyes.heart?mixc(C.skin,C.rose,eyes.heart):'#b3a7c9',null);if(eyes.heart){r.poly(S,null,rgba(C.rose,eyes.heart*.3),lwpx*6)}
        L(sp([.095,.34,.055]),sp([.088,.1,.07]),C.dim,.012);L(sp([-.095,.34,.055]),sp([-.088,.1,.07]),C.dim,.012);L(sp([-.085,.325,.07]),sp([.085,.325,.07]),'#3a3249',.008)}}
    if(p.cuff)for(const q of p.cuff){const near=q.filter(a=>true);for(let i=0;i<12;i++){const A=M(q[i]),B=M(q[(i+1)%12]);if(r.v(mix(A,B,.5))[2]<dz(M(mul(q.reduce(add),1/12))))r.line(A,B,'#9f93b9',.014*k)}}
    if(p.fold){const[a1,b1,x]=p.fold;const o=norm(sub(b1,a1));L(add(mix(a1,b1,.15),[x*.05,0,.09]),add(mix(a1,b1,.75),[x*.08,0,.12]),'#2f2840',.008);L(add(mix(a1,b1,.12),[x*.11,0,.03]),add(mix(a1,b1,.4),[x*.13,0,.03]),'#4a405f',.014);L(add(mix(a1,b1,.12),[x*.11,0,-.05]),add(mix(a1,b1,.4),[x*.13,0,-.05]),'#4a405f',.014)}
    if(p.sole){L(p.sole[0],p.sole[1],'#4a405f',.012);L(p.sole[1],p.sole[2],'#4a405f',.012)}
    if(p.armor&&st.medal){const v=dot(norm(Dv(spd([0,0,1]))),toCam);if(v>.1){const m=sp([-.08,.2,.17]);L(sp([-.11,.3,.155]),m,'#1a1524',.03);L(sp([-.05,.3,.155]),m,'#1a1524',.03);const S=[];for(let i=0;i<16;i++){const a=i*PI/8,q=i%2?.036:.055;S.push(M(add(m,spd([sin(a)*q,cos(a)*q-.03,0]))))}r.poly(S,'#fbf8ff','#17131f',lwpx*.8)}}
    if(p.armor&&!st.medal&&!st.belly&&!st.child){L(sp([0,.36,.14]),sp([0,.1,.13]),st.inn,.01)}
    if(p.armor&&st.belly){for(let i=0;i<3;i++){const q=r.p(M(sp([0,.24-i*.08,.27-.02*Math.abs(i-1)])));if(q){c.fillStyle=st.inn;c.beginPath();c.arc(q[0],q[1],.014*s,0,7);c.fill()}}}
    if(eyes.pip&&p.armor){c.save();r.path(p.poly);c.clip();for(let i=0;i<4;i++){const A=r.p(M(sp([-.2,.05+i*.08,.1]))),B=r.p(M(sp([.2,.05+i*.08,.1])));if(A&&B){c.strokeStyle='#4b4166';c.lineWidth=.03*s;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()}}c.restore()}
    if(p.head)head()}}
  function head(){const sph=(y,p,R=1)=>HP([sin(y)*cos(p)*HR*R,sin(p)*HR*R,cos(y)*cos(p)*HR*R]),vis=(y,p)=>dot(norm(Dv(hd([sin(y)*cos(p),sin(p),cos(y)*cos(p)]))),toCam)
    if(girl){const e=eyes,op=e.open??1
      for(const x of[-1,1]){const cy=x*.31+(e.x||0)*.12,cp=-.13+(e.y||0)*.12;if(vis(cy,cp)<.12)continue;const Q=[],hw=.135*(e.big||1),hh=.255*(e.big||1);for(let i=0;i<22;i++){const a=i/22*2*PI;let ex=sin(a)*hw,ey=cos(a)*hh;const lid=hh*(1-2*(e.lid||0))-(e.ang||0)*(ex*-x/hw*.5+.5)*hh*1.1;ey=Math.min(ey,Math.max(-hh*.9,lid));if(e.low)ey=Math.max(ey,-hh*(1-2*e.low));const q=r.p(sph(cy+ex,cp+ey*op));if(!q)return;Q.push(q)}
        r.path(Q);c.strokeStyle='rgba(240,230,255,.12)';c.lineWidth=lwpx*3;c.stroke();c.fillStyle=C.white;c.fill()}
      if(facing>-.25&&s>70){// swept fringe
        const F=[[.95,.95],[1.25,.3],[1.32,-.28],[1.08,.05],[.86,.36],[.62,.16],[.45,.42],[.1,.18],[-.2,.36],[-.62,.02],[-.72,.24],[-1.12,-.3],[-1.22,.2],[-1.05,.75],[-.3,1.2],[.4,1.25]];const Q=F.map(([y,p])=>r.p(sph(clamp(y,-1.45,1.45),p,1.075)));if(Q.every(Boolean)){r.path(Q);c.fillStyle='#120e19';c.fill();c.strokeStyle=st.inn;c.lineWidth=lwpx*.5;c.stroke()
          for(const[a,b]of[[[.42,1.15],[.1,.32]],[[.42,1.15],[-.5,.22]],[[.42,1.15],[.7,.4]],[[.3,1.2],[-.95,.1]],[[.45,1.1],[1.1,.3]]]){const q=[];for(let i=0;i<=6;i++){const u=i/6;q.push(r.p(sph(mix(a[0],b[0],u**1.3),mix(a[1],b[1],u)+.12*sin(u*PI),1.08)))}if(q.every(Boolean)){r.path(q,false);c.strokeStyle='#3d3451';c.lineWidth=lwpx*.45;c.stroke()}}}}
      // crown
      if(e.bare)return   // no crown on her head
      const N=10,zig=[],bs=[];for(let i=0;i<N;i++){const a=i/N*2*PI,tp=i%2===0,h=tp?(i===0?.19:.15):.055,rad=.098+(tp?.028:.008);zig.push([rad*sin(a),HR*.93+h,rad*cos(a)-.0]);bs.push([.098*sin(a),HR*.93,.098*cos(a)])}
      const z3=zig.map(HP),b3=bs.map(HP),fs=[];for(let i=0;i<N;i++){const j=(i+1)%N;fs.push([dz(mix(z3[i],b3[j],.5)),[b3[i],b3[j],z3[j],z3[i]],z3[i],z3[j],b3[i],b3[j]])}fs.sort((a,b)=>b[0]-a[0]);const cl=e.crown?mixc('#ece4ff',C.rose,e.crown):'#ece4ff'
      const zm=dz(HP([0,HR,0]));for(const f of fs){const q=f[0]>zm?mixc(cl,'#3d3451',.65):cl;r.poly(f[1],'#120e19',null);r.line(f[2],f[3],q,.0095*k,1.5);r.line(f[4],f[5],q,.0095*k,1.5)}return}
    if(sty==='baker'||sty==='kid'){for(const x of[-1,1]){const cy=x*.36,cp=.02;if(vis(cy,cp)<.1)continue;const q=r.p(sph(cy,cp));c.fillStyle='#17131f';c.beginPath();if(eyes.happy){c.arc(q[0],q[1],.03*s,PI,0);c.strokeStyle='#17131f';c.lineWidth=.013*s;c.stroke()}else{c.ellipse(q[0],q[1],.019*s,.028*s*(eyes.open??1),0,0,7);c.fill()}
          if(sty==='baker'){const Q=[[.02,-.18],[.42,-.12],[.75,-.05],[.45,-.38],[.02,-.32]].map(([a,b])=>r.p(sph(a*x,b,1.07)));r.path(Q);c.fillStyle='#2c2540';c.fill()}
          if(eyes.tear){const y2=q[1]+(.05+(t*1.3%1)*.13)*s;c.fillStyle='#fff';c.beginPath();c.arc(q[0],y2,.018*s,0,7);c.fill();c.strokeStyle='#17131f';c.lineWidth=2;c.stroke()}}
      if(eyes.pip){const y=r.p(sph(0,-.42));if(vis(0,-.35)>.1){c.strokeStyle='#17131f';c.lineWidth=.014*s;const m=eyes.mouth??1,cw=eyes.chew?sin(t*18):0;c.beginPath();if(eyes.chew){c.ellipse(y[0],y[1]-.01*s,.035*s,(.012+.014*(cw+1))*s,0,0,7);c.fillStyle='#17131f';c.fill()}else if(m>1.2){c.ellipse(y[0],y[1]-.01*s,.04*s,.045*s*(m-1),0,0,7);c.fillStyle='#17131f';c.fill()}else{const b=m*.032*s;c.moveTo(y[0]-.045*s,y[1]-.01*s-b*.5);c.quadraticCurveTo(y[0],y[1]-.01*s+b*1.2,y[0]+.045*s,y[1]-.01*s-b*.5);c.stroke()}}
          for(const x of[-1,1])for(let i=0;i<3;i++){const a=x*(.62+(i-1)*.13),b=-.2-(i===1?.09:0);if(vis(a,b)<.2)continue;const q=r.p(sph(a,b));c.fillStyle='#8e82ac';c.beginPath();c.arc(q[0],q[1],.009*s,0,7);c.fill()}
          if(eyes.brow)for(const x of[-1,1]){if(vis(x*.36,.3)<.1)continue;const A=r.p(sph(x*.22,.3+eyes.brow*.1)),B=r.p(sph(x*.5,.3-eyes.brow*.1));c.strokeStyle='#17131f';c.lineWidth=.014*s;c.beginPath();c.moveTo(A[0],A[1]);c.lineTo(B[0],B[1]);c.stroke()}return}
      if(sty==='kid'&&vis(0,-.35)>.1){const q=r.p(sph(0,-.42));c.strokeStyle='#17131f';c.lineWidth=.014*s;c.beginPath();c.arc(q[0],q[1]+.03*s,.04*s,PI*1.1,PI*1.9);c.stroke()}return}
    if(st.shade)return
    // helmet visor
    if(facing>-.05){const Q=[[-.85,.16],[0,.2],[.85,.16],[.8,-.1],[.15,-.12],[.1,-.85],[-.1,-.85],[-.15,-.12],[-.8,-.1]].map(([y,p])=>r.p(sph(y,p,1.04)));if(Q.every(Boolean)){r.path(Q);c.fillStyle='#0d0a14';c.fill()}
      for(const x of[-1,1]){const q=r.p(sph(x*.36+(eyes.x||0)*.1,.03,1.05));if(q&&vis(x*.36,.03)>.1){c.fillStyle='#fff';const z=.017*s*(eyes.fear||1);c.beginPath();c.ellipse(q[0],q[1],z*(eyes.fear?.8:1.6),z*.8,0,0,7);c.fill()}}}}
  un&&un.off();return{hand:hR,dir:sD,head:M(hc),sword:sinfo,M,s}}

/* THE CONFESSOR: a very tall white listener on stilt legs, with a ring of silent bells. */
export function confessor(r,{pos=[0,0,0],yaw=0,t=0,lean=0,legs=2.6,phase=0,stride=0,tilt=0,open=0,hands=null,ring=1,scale=1,wind=[0,0,0],px=0}={}){
  const c=r.c,k=scale,M=p=>add(rotY(mul(p,k),yaw),pos),q0=r.p(M([0,legs,0]));if(!q0)return null;const s=q0[3]*k,rim='#0d0a14',lw=clamp(.018*s,2,12),fillH=(poly,f1,f2,l=lw)=>{if(!poly)return;let a=1e9,b=-1e9;for(const q of poly){a=Math.min(a,q[0]);b=Math.max(b,q[0])}r.path(poly);const g=c.createLinearGradient(a,0,b,0);g.addColorStop(0,f1);g.addColorStop(.55,f1);g.addColorStop(.6,f2);g.addColorStop(1,f2);c.fillStyle=g;c.fill();c.strokeStyle=rim;c.lineWidth=l;c.stroke()}
  const hip=[0,legs,0],up=p=>add(rotX(p,lean),hip)
  if(s>16){const g=c.createRadialGradient(q0[0],q0[1]-s,0,q0[0],q0[1]-s,s*3.2);g.addColorStop(0,'rgba(245,238,255,.34)');g.addColorStop(1,'rgba(245,238,255,0)');c.fillStyle=g;c.beginPath();c.arc(q0[0],q0[1]-s,s*3.2,0,7);c.fill()}
  for(const x of[-1,1]){const f=[x*.28,Math.max(0,cos(phase*2*PI+(x>0?PI:0)))*.7*stride,sin(phase*2*PI+(x>0?PI:0))*1.2*stride],[kn,fo]=ik([x*.16,legs+.1,0],f,legs*.52,legs*.52,[x*.3,0,1]);r.line(M([x*.16,legs+.1,0]),M(kn),rim,.13*k);r.line(M(kn),M(fo),rim,.12*k);r.line(M([x*.16,legs+.1,0]),M(kn),'#efe8fb',.075*k);r.line(M(kn),M(fo),'#efe8fb',.06*k)}
  // robe tiers with wavy hems
  const hc=up([0,1.86,.1]),hd=p=>rotX(rotZ(p,tilt),lean*.5+px),HP=p=>M(add(hc,hd(p)))
  // halo
  const halo=(front)=>{for(let i=0;i<26;i++){const a=i/26*2*PI,b=(i+1)/26*2*PI,A=HP([sin(a)*.62,.12+cos(a)*.62,-.16]),B=HP([sin(b)*.62,.12+cos(b)*.62,-.16]);r.line(A,B,rim,.06*k);}for(let i=0;i<26;i++){const a=i/26*2*PI,b=(i+1)/26*2*PI;r.line(HP([sin(a)*.62,.12+cos(a)*.62,-.16]),HP([sin(b)*.62,.12+cos(b)*.62,-.16]),'#fff',.03*k)}
    for(let i=0;i<9;i++){const a=(i-4)*.52+PI*0,p=HP([sin(a)*.62,.12+cos(a)*.62,-.16]),sw=sin(t*5+i)*.05*ring,b=add(p,[sw*k,-.17*k,0]);r.line(p,b,rim,.02*k);const q=r.p(b);if(!q)continue;const z=.065*q[3]*k;c.beginPath();c.moveTo(q[0]-z,q[1]+z);c.quadraticCurveTo(q[0]-z*.7,q[1]-z*1.3,q[0],q[1]-z*1.3);c.quadraticCurveTo(q[0]+z*.7,q[1]-z*1.3,q[0]+z,q[1]+z);c.closePath();c.fillStyle='#fff';c.fill();c.strokeStyle=rim;c.lineWidth=lw*.6;c.stroke()}};if(ring!==null)halo()
  for(let j=2;j>=0;j--){const y0=1.35,y1=[.75,.2,-.62][j],w1=[.36,.5,.68][j];const top=[up([-.17,y0,0]),up([.17,y0,0])].map(M).map(p=>r.p(p)),hem=[];for(let i=0;i<=12;i++){const a=i/12*2-1;const p=M(up([a*w1,y1+sin(i*1.7+t*4+j)*.05-(i%2)*.09,Math.sqrt(1-a*a)*w1*.5]));hem.push(r.p(add(p,mul(wind,.25*(j+1)*k))))}if(top.every(Boolean)&&hem.every(Boolean)){const P=[top[0],...hem,top[1]];fillH(P,'#fbf8ff','#bdb0d6')
      if(s>60)for(let i=2;i<11;i+=2)if(hem[i]){c.strokeStyle='rgba(90,76,120,.45)';c.lineWidth=lw*.5;c.beginPath();c.moveTo(mix(top[0][0],top[1][0],i/12),top[0][1]);c.lineTo(hem[i][0],hem[i][1]-lw*2);c.stroke()}}}
  const hs=hands||[[.75,.2,.35],[-.75,.2,.35]],out=[]
  hs.forEach((h,i)=>{const x=i?-1:1,S=up([x*.2,1.3,.02]),T=add(h,hip),[el,wr]=ik(S,T,.8,.8,[x*.6,-.3,-.5]);fillH(r.hull([[M(S),.1*k],[M(el),.13*k]]),'#fbf8ff','#bdb0d6');fillH(r.hull([[M(el),.12*k],[M(mix(el,wr,.8)),.19*k]]),'#fbf8ff','#bdb0d6');const d=norm(sub(wr,el));for(let f=0;f<4;f++){const o=[(f-1.5)*.05,0,0],a=M(add(mix(el,wr,.86),o)),b=M(add(add(wr,mul(d,.13)),mul(o,1.6))),e=M(add(add(wr,mul(d,.27)),add(mul(o,2.1),[0,-.05,.05])));r.line(a,b,rim,.055*k);r.line(b,e,rim,.045*k);r.line(a,b,'#fff',.03*k);r.line(b,e,'#fff',.022*k)}out.push(M(wr))})
  // neck, head
  r.line(M(up([0,1.35,0])),M(hc),rim,.15*k);r.line(M(up([0,1.35,0])),M(hc),'#d9d0ea',.1*k)
  for(const x of[-1,1])fillH(r.hull([[HP([x*.2,.02,-.02]),.05*k],[HP([x*.36,.17,-.06]),.055*k],[HP([x*.45,.3,-.08]),.012*k]]),'#fbf8ff','#cdbfe4')
  fillH(r.hull([[HP([0,.08,0]),.215*k],[HP([0,-.13,.03]),.12*k]]),'#ffffff','#d3c8e8')
  const f=dot(norm(rotY(hd([0,0,1]),yaw)),norm(sub(r.pos,M(hc))));if(f>-.1&&s>25){for(const x of[-1,1]){const y=x*.42,at=(a,b)=>r.p(HP([sin(y+a)*.215,.03+b,cos(y+a)*.215]));const q=at(0,0);if(!q||sin(0)>1)continue;const vv=dot(norm(rotY(hd([sin(y),0,cos(y)]),yaw)),norm(sub(r.pos,M(hc))));if(vv<.12)continue;const w=.085*s,wx=w*clamp(vv,.3,1)
      c.strokeStyle=rim;c.lineWidth=.018*s;if(open>.05){c.fillStyle='#09060d';c.beginPath();c.ellipse(q[0],q[1],wx*.8,w*1.15*open,0,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(q[0],q[1],w*.14,0,7);c.fill()}else{c.beginPath();c.ellipse(q[0],q[1]-w*.2,wx,w*.6,0,.15*PI,.85*PI);c.stroke();for(let i=0;i<3;i++){const a=(.28+.22*i)*PI;c.beginPath();c.moveTo(q[0]+cos(a)*wx,q[1]-w*.2+sin(a)*w*.6);c.lineTo(q[0]+cos(a)*wx*1.3,q[1]-w*.2+sin(a)*w*.95);c.stroke()}}
      const a=at(0,-.09),b=at(0,-.24);if(a&&b){c.strokeStyle='rgba(20,15,30,.6)';c.lineWidth=.01*s;c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}}}
  return{head:M(hc),hands:out,HP}}

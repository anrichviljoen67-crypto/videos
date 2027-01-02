// shared by the episodes: camera, places, props and helpers
import {C,W,H,add,sub,mul,mix,norm,clamp,lin,ss,eout,ein,rnd,rr,rgba,mixc,sin,cos,PI} from './engine.mjs'
import * as K from './cast.mjs'
import {city,castleAt,bell,MOON,ROSE,CITY} from './sets.mjs'
export const {figure,confessor,blade,trail,hilt,pose,keys,blend,breathe,run,walk}=K
export const ZOOM={v:1},cam=(r,t,u,p,l,o={})=>{const v=x=>Array.isArray(x)?mix(x[0],x[1],u):x??undefined;r.cam(mix(p[0],p[1],u),mix(l[0],l[1],u),{roll:v(o.roll)??0,f:(v(o.f)??1500)*ZOOM.v,shake:v(o.shake)??0,t,cy:o.cy??.45})}
export const kick=(t,at,a=60,d=.4)=>t<at?0:a*(1-lin(t,at,at+d))**2
export const wind=(x=1.1,y=.05,z=.2)=>[x,y,z]
export const ANG={ang:.55,lid:.12},WIDE={big:1.18},SAD={ang:-.55,lid:.18}
export const word=(r,p,s,size,a=1,rot=0,col=C.roseHi)=>{const q=r.p(p);if(!q)return;const c=r.c;c.save();c.translate(q[0],q[1]);c.rotate(rot);c.globalAlpha=clamp(a);c.font=`${Math.max(4,size*q[3])|0}px Hand`;c.textAlign='center';c.lineWidth=size*q[3]*.16;c.strokeStyle='rgba(40,4,18,.85)';c.strokeText(s,0,0);c.fillStyle=col;c.fillText(s,0,0);c.restore()}
export const petals=(r,t,o={})=>r.motes(t,{col:C.rose,n:60,size:.035,v:[.2,.9,0],box:[6,5,6],seed:'pt',...o})
export const swing=(a,b,m,t0,d=.16)=>t=>keys(t,[[t0-.35,a],[t0-d,a],[t0-d*.4,m,lin],[t0+d*.25,b,lin],[t0+.6,{...b,h:add(b.h,[0,-.03,0])}]])
export const MIDUP=pose({...K.UP,lean:.3,R:[.1,1.3,.5],L:[-.05,1.26,.46],sw:[.05,.7,.7]})
export const G0={col:'#4a1530',line:'#ff9db6'}
export const rose=r=>{r.sky(ROSE);r.ground(G0)}
export const still=(r,o={})=>r.rain(0,{freeze:46,n:200,a:.5,...o})
export const rings=(r,p,t,{n=3,col=C.rose,v=1.4,r0=40,r1=480,a=.55,lw=8,a0=0,a1=7}={})=>{const q=r.p(p);if(!q)return;for(let i=0;i<n;i++){const k=(t*v+i/n)%1;r.c.strokeStyle=rgba(col,a*(1-k));r.c.lineWidth=lw;r.c.beginPath();r.c.arc(q[0],q[1],r0+k*r1,a0,a1);r.c.stroke()}}
// ---- places
export const box=(r,x,y,z,W_,H_,D,col,o={})=>r.at([x,y,z-D/2],()=>r.box(x,y,z,W_,H_,D,col,{line:C.line,...o}))
export function cake(r,x,y,z,k=1,spin=0){const c=r.c,tier=(yy,rad,h,a,b)=>{const top=r.p([x,yy+h,z]),bot=r.p([x,yy,z]);if(!top||!bot)return;const R1=rad*top[3],R2=rad*bot[3],e=clamp((r.pos[1]-yy-h)/Math.max(.4,Math.hypot(r.pos[0]-x,r.pos[2]-z)),.08,.7);c.lineWidth=Math.max(2,.012*k*top[3]);c.strokeStyle='#17131f';c.beginPath();c.ellipse(bot[0],bot[1],R2,R2*e,0,0,PI);c.lineTo(top[0]-R1,top[1]);c.ellipse(top[0],top[1],R1,R1*e,0,PI,2*PI);c.closePath();const g=c.createLinearGradient(top[0]-R1,0,top[0]+R1,0);g.addColorStop(0,a);g.addColorStop(.6,a);g.addColorStop(.62,b);g.addColorStop(1,b);c.fillStyle=g;c.fill();c.stroke();c.beginPath();c.ellipse(top[0],top[1],R1,R1*e,0,0,7);c.fillStyle='#fbf8ff';c.fill();c.stroke();c.fillStyle='#fbf8ff';for(let i=0;i<9;i++){const an=i/8*PI,xx=top[0]+cos(an)*R1*.95,yy2=top[1]+sin(an)*R1*e*.95;c.beginPath();c.ellipse(xx,yy2+R1*.07,R1*.12,R1*(.12+.1*rnd('ic'+i)),0,0,7);c.fill()}}
  tier(y,.3*k,.17*k,'#c4b6e0','#8e82ac');tier(y+.17*k,.2*k,.14*k,'#e4dcf3','#a699c2');for(let i=0;i<5;i++){const a=i/5*2*PI+spin,p=[x+sin(a)*.12*k,y+.31*k,z+cos(a)*.12*k];r.line(p,add(p,[0,.09*k,0]),'#17131f',.03*k);r.line(p,add(p,[0,.09*k,0]),'#fff',.018*k);r.hit(add(p,[0,.115*k,0]),.5,.05*k)}}
export function bakery(r,t,{hole=0,eye=0}={}){r.sky({top:'#17131f',mid:'#2b2438',hor:'#4a405f',blocks:0});r.ground({col:'#352c47',tile:1,line:'#7a6d98'});
  r.at(8,()=>{r.box(0,0,4.2,14,5,.3,'#3a3149',{line:C.dim});// window
    r.poly([[-2.6,1.3,4.0],[-.6,1.3,4.0],[-.6,3.0,4.0],[-2.6,3.0,4.0]],'#8a7da8',C.line,8);
    if(eye){const q=r.p([-1.6,2.15,3.98]),k=q[3];const c=r.c;c.save();r.path([[-2.6,1.3,4],[-.6,1.3,4],[-.6,3,4],[-2.6,3,4]].map(p=>r.p(p)));c.clip();c.fillStyle='#fbf8ff';c.fillRect(q[0]-2*k,q[1]-k,4*k,2*k);c.fillStyle='#09060d';c.beginPath();c.ellipse(q[0]+sin(t*7)*.12*k,q[1],.42*k,.66*k*eye,0,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(q[0]+sin(t*7)*.12*k,q[1],.09*k,0,7);c.fill();c.restore()}
    r.line([-1.6,1.3,3.95],[-1.6,3,3.95],C.line,.06);r.line([-2.6,2.15,3.95],[-.6,2.15,3.95],C.line,.06)
    for(const y of[1.3,2.1,2.9]){r.box(1.9,y,3.7,3,.08,.6,'#5b5077',{line:C.line})}});
  for(let i=0;i<9;i++){const y=1.38+(i/3|0)*.8,x=.9+(i%3)*1;r.at([x,y,3.6],()=>i%2?cake(r,x,y,3.6,.8):r.box(x,y,3.6,.6,.24,.3,'#a699c2',{line:'#17131f'}))}}
export const counter=(r,z=.9)=>{r.at([0,0,z-.3],()=>{r.box(0,0,z,4.4,.92,.6,'#4a405f',{line:C.line});r.box(0,.92,z,4.6,.07,.75,'#8e82ac',{line:C.line})})}
// a flat roof high over the city; its top is y=0
export function roof(r,{D=9,z=2,bells=0,sw=0,moon=MOON,w:WW=17}={}){r.sky({moon});r.ground({y:-15,range:60,tile:4});for(const b of CITY)r.at([b.x,0,b.z],()=>{if(b.z<0&&Math.hypot(b.x,b.z)<24||r.v([b.x,0,b.z])[2]<4)return;r.box(b.x,-15,b.z+5,b.w,b.h+5,b.d,C.near,{line:C.line,win:.4,seed:'b'+b.i});if(b.sp)r.spire(b.x,b.h-10,b.z+5,b.w*1.12,b.sp,C.near,{line:C.line})});castleAt(r,110,14);r.flush()
  r.box(0,-15,z,WW,15,D,'#352c47',{line:C.line});const x0=-WW/2,z0=z-D/2;for(let i=1;i<WW;i++)r.line([x0+i,.01,z0],[x0+i,.01,z0+D],rgba(C.dim,.5),.03);for(let i=1;i<D;i++)r.line([x0,.01,z0+i],[-x0,.01,z0+i],rgba(C.dim,.5),.03)
  for(let i=0;i<WW/1.6;i++){const x=x0+.5+i*1.6;box(r,x,0,z0+D-.2,.9,.75,.4,'#3a3149')}
  if(bells)belfry(r,bells===1?3.4:bells,3.2,sw)}
export function belfry(r,x,z,sw=0,k=1.5){r.at([x,0,z],()=>{for(const s of[-1,1])r.box(x+s*2,0,z,.45,5.4,.5,C.near,{line:C.line});r.box(x,5.2,z,5.2,.5,.6,C.near,{line:C.line});bell(r,[x,4.4,z-.2],sw,k)})}
export function dungeon(r,t){r.sky({top:'#0a080e',mid:'#120e19',hor:'#241d31',blocks:0});r.ground({col:'#1d1828',tile:1,line:'#4a405f'});r.at(14,()=>{r.box(0,0,5,16,9,.5,'#1c1727',{line:C.dim});for(let i=0;i<26;i++){const x=rr('dx'+i,-6,6),y=rr('dy'+i,.3,7);r.box(x,y,4.7,rr('dw'+i,.7,1.6),.5,.1,'#282136',{line:C.dim})}});for(const s of[-1,1])box(r,s*4,0,2.6,1.1,8,1.1,'#282136')}
export const bars=(r,z=-1)=>{for(let i=-5;i<=5;i++)r.at([i*.62,0,z],()=>{r.line([i*.62,0,z],[i*.62,6,z],C.line,.13);r.line([i*.62,0,z],[i*.62,6,z],'#0a080e',.09)})}
export const HALF={half:1,core:1.6}
export const crumb=(r,k,o,D,L,w0,seed='cs')=>{if(k<=0)return;for(let i=0;i<46;i++){const a=rnd(seed+i),e=k,p=add(add(o,mul(D,L*a)),[-.1-w0*.3-e*rr(seed+'v'+i,.2,1.4),e*rr(seed+'u'+i,-.2,1)-e*e*3,-.12-e*rnd(seed+'z'+i)*.5]);const s=rr(seed+'s'+i,.03,.11)*(w0/.5)*(1-lin(e,.6,1.3));if(s>.002)r.at(p,()=>r.box(p[0],p[1],p[2],s,s,s,i%4?'#241d31':C.rose,{line:C.line,yaw:e*6+i,rx:e*5}))}}
export const win=(r,k,z=2)=>{r.at([0,0,z],()=>{r.box(0,0,z+.4,9,7,.5,'#5a1a38',{line:'#ffd0dc'});r.poly([[-1,1.6,z],[1,1.6,z],[1,3.4,z],[0,4.5,z],[-1,3.4,z]],k>0?'#1d0813':'#fbe9f1','#ffd0dc',9);if(k<=0){r.line([0,1.6,z-.02],[0,4.5,z-.02],'#c2587d',.07);r.line([-1,2.6,z-.02],[1,2.6,z-.02],'#c2587d',.07);const q=r.p([0,3.35,z-.03]);if(q){r.c.fillStyle='#c2587d';r.path([[-.3,3.2],[-.36,3.65],[-.16,3.42],[0,3.8],[.16,3.42],[.36,3.65],[.3,3.2]].map(p=>r.p([p[0],p[1],z-.04])));r.c.fill()}}else{const c=r.c;c.fillStyle='#fbe9f1';for(let i=0;i<9;i++){const a=i/9*2*PI,e=(x)=>[clamp(sin(x)*1.5,-1,1),2.7+clamp(cos(x)*1.5,-1.1,1.2),z-.01];r.path([e(a),e(a+.5),[sin(a+.25)*.62,2.7+cos(a+.25)*.75,z-.01]].map(p=>r.p(p)));c.fill()}}})}
export function beat(t){const p=(t*1.9)%1;return Math.exp(-p*7)+.6*Math.exp(-Math.abs(p-.28)*14)}
// a list of shots: each one starts "pre" seconds into its action, with a zoom for its size
export const reel=()=>{const S=[],shot=(from,size,draw,o={})=>S.push({from,size,pre:.12,...o,draw:(r,t,u)=>{ZOOM.v=o.z??{CU:1.25,M:1.12}[size]??1;draw(r,t,u)}});return{S,shot,done:T=>{S.sort((a,b)=>a.from-b.from);S[0].from=0;S.forEach((s,i)=>s.to=i+1<S.length?S[i+1].from:T);return S}}}

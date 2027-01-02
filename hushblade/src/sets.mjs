import {add,sub,mul,mix,rnd,rr,sin,cos,PI,C,mixc,rgba,clamp,lin} from './engine.mjs'
export const MOON={dir:[.22,.42,1],r:150}
const B=[];for(let i=0;i<64;i++){const a=i/64*2*PI*3+rnd('ca'+i)*.2,ring=i%3,d=[17,27,43][ring]+rr('cd'+i,0,7);const w=rr('cw'+i,4,7.5),h=[rr('ch'+i,6,12),rr('ch'+i,10,20),rr('ch'+i,14,30)][ring];const x=sin(a)*d,z=cos(a)*d;if(Math.abs(x)<5.5&&z>0)continue;B.push({x,z,w,h,d:rr('ce'+i,4,7),sp:rnd('cs'+i)<.62?rr('ct'+i,3,9):0,i,yaw:0})}
export const CITY=B
export function city(r,{win=.42,line=C.line,castle=1,skip=()=>false}={}){for(const b of B){if(skip(b))continue;r.at([b.x,0,b.z],()=>{if(r.v([b.x,0,b.z])[2]<-6)return;r.box(b.x,0,b.z,b.w,b.h,b.d,C.near,{line,win,seed:'b'+b.i});if(b.sp)r.spire(b.x,b.h,b.z,b.w*1.12,b.sp,C.near,{line});else for(const s of[-1,1])r.box(b.x+s*b.w*.38,b.h,b.z-b.d*.4,b.w*.2,.8,.7,C.near,{line})})}if(castle)castleAt(r)}
export const CASTLE=[[0,0,16,38,12],[-11,-2,9,28,10],[11,-2,9,30,9],[-19,3,7,20,7],[19,3,7,22,8],[-4.5,-7,4,44,9],[5,-7,4,50,11]]
export function castleAt(r,z0=120,x0=0){for(const[x,z,w,h,s]of CASTLE)r.at([x0+x,0,z0+z],()=>{r.box(x0+x,0,z0+z,w,h,w,C.near,{line:C.line,win:.25,seed:'k'+x});r.spire(x0+x,h,z0+z,w*1.15,s,C.near,{line:C.line})})}
export function plaza(r,o={}){r.sky({moon:MOON,...o.sky});r.ground(o.ground);city(r,o)}
// secrets and memories: the same world in rose
export const ROSE={top:'#2a0a1a',mid:'#7a1c41',hor:'#e0708f',moon:null}
export function bell(r,p,sw,k=1){const q=r.p(p);if(!q)return;const c=r.c,s=q[3]*k;c.save();c.translate(q[0],q[1]);c.rotate(sw);const pr=(m)=>{c.beginPath();c.moveTo(-.12*s*m,0);c.bezierCurveTo(-.5*s*m,.05*s,-.42*s*m,.75*s,-.72*s*m,1.12*s);c.lineTo(.72*s*m,1.12*s);c.bezierCurveTo(.42*s*m,.75*s,.5*s*m,.05*s,.12*s*m,0);c.closePath()}
  c.strokeStyle='#17131f';c.lineWidth=.1*s;c.beginPath();c.moveTo(0,-.6*s);c.lineTo(0,0);c.stroke();c.save();c.rotate(-sw*.8);c.beginPath();c.arc(sin(sw)*.5*s,1.16*s,.15*s,0,7);c.fillStyle='#17131f';c.fill();c.strokeStyle=C.line;c.lineWidth=.02*s;c.stroke();c.restore()
  pr(1);const g=c.createLinearGradient(-.7*s,0,.7*s,0);g.addColorStop(0,'#5a4e74');g.addColorStop(.3,'#cfc3e6');g.addColorStop(.42,'#5a4e74');g.addColorStop(1,'#1c1727');c.fillStyle=g;c.fill();c.strokeStyle=C.line;c.lineWidth=.03*s;c.stroke();for(const y of[.78,.9]){c.beginPath();c.moveTo(-.5*s,y*s);c.quadraticCurveTo(0,(y+.07)*s,.5*s,y*s);c.strokeStyle='rgba(20,15,30,.7)';c.lineWidth=.025*s;c.stroke()}c.restore()}
// bell tower with its top cut off along a slope. k: 0 whole .. 1 fallen
export function tower(r,x,z,k,{w=6,h=30,cut=19}={}){const sl=3.2,L=C.line,c4=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>[a*w/2,b*w/2]),yc=a=>cut-a/w*sl*2
  r.at([x,0,z],()=>r.solid([...c4.map(([a,b])=>[x+a,0,z+b]),...c4.map(([a,b])=>[x+a,yc(a),z+b])],'#231d30',{line:L,win:.35,seed:'tw'}))
  const kk=k*k,dx=kk*13+k*1.5,dy=-kk*18-k*1.2,rot=-kk*1.15,cx=x,cy=cut+5,T=(a,y,b)=>{const p=[a,y-cy],q=[p[0]*cos(rot)-p[1]*sin(rot),p[0]*sin(rot)+p[1]*cos(rot)];return[cx+q[0]+dx,cy+q[1]+dy,z+b]}
  r.at([x,0,z-w*.2],()=>{const top=h;r.solid([...c4.map(([a,b])=>T(a,yc(a),b)),...c4.map(([a,b])=>T(a,top-5,b))],'#2a2339',{line:L,win:.3,seed:'tu'});for(const[a,b]of c4)r.solid([...[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>T(a*.86+i*.4,top-5,b*.86+j*.4)),...[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>T(a*.86+i*.4,top-1,b*.86+j*.4))],'#2a2339',{line:L});const bp=T(0,top-1.2,0);bell(r,bp,rot+sin(k*14)*.3,2)
    r.solid([...c4.map(([a,b])=>T(a*1.1,top-1,b*1.1)),...c4.map(([a,b])=>T(a*.02,top+6,b*.02))],'#231d30',{line:L})})
  if(k>0&&k<.35){const g=1-k/.35;r.at([x,0,z-w],()=>{const A=[x-w*.8,yc(-w*.8),z-w/2-.1],B=[x+w*.8,yc(w*.8),z-w/2-.1];r.line(A,B,rgba('#ffffff',g),.5*g,3);r.line(A,B,rgba(C.rose,g*.5),1.6*g,6)})}}

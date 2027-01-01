// 3D camera + painter on a 2D canvas. Units: metres, x right, y up, z forward.
import { createCanvas } from '@napi-rs/canvas'
export const W = 1080, H = 1920
export const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]]
export const mul=(a,k)=>[a[0]*k,a[1]*k,a[2]*k], dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
export const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
export const len=a=>Math.hypot(a[0],a[1],a[2]), norm=a=>{const l=len(a)||1;return[a[0]/l,a[1]/l,a[2]/l]}
export const mix=(a,b,k)=>Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*k):a+(b-a)*k
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x
export const lin=(t,a,b)=>clamp((t-a)/(b-a)), ss=(t,a,b)=>{const k=lin(t,a,b);return k*k*(3-2*k)}
export const eout=(t,a,b)=>1-(1-lin(t,a,b))**3, ein=(t,a,b)=>lin(t,a,b)**3
export const sin=Math.sin, cos=Math.cos, PI=Math.PI
export function rnd(seed){let h=2166136261;const s=String(seed);for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)
  h^=h>>>15;h=Math.imul(h,2246822507);h^=h>>>13;h=Math.imul(h,3266489909);h^=h>>>16;return(h>>>0)/4294967296}
export const rr=(s,a,b)=>a+(b-a)*rnd(s)
const hx=c=>[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)]
const memo=new Map()
export function mixc(a,b,k){k=Math.round(clamp(k)*40)/40;const id=a+b+k;let v=memo.get(id);if(!v){const A=hx(a),B=hx(b);v='#'+A.map((x,i)=>Math.round(x+(B[i]-x)*k).toString(16).padStart(2,'0')).join('');memo.set(id,v)}return v}
export const rgba=(c,a)=>{const[r,g,b]=hx(c);return`rgba(${r},${g},${b},${clamp(a)})`}
export const C={ink:'#0a080e',ink2:'#17131f',line:'#c9bde6',dim:'#574c70',skin:'#a79bbd',white:'#fbf8ff',rose:'#ff2e63',roseHi:'#ffb3c7',
  pale:'#d9d0ea',paleSh:'#8f83aa',fog:'#8a7da8',top:'#1b1626',near:'#1c1727',stone:'#3a3249'}
export const rotY=(p,a)=>{const c=cos(a),s=sin(a);return[p[0]*c+p[2]*s,p[1],-p[0]*s+p[2]*c]}
export const rotX=(p,a)=>{const c=cos(a),s=sin(a);return[p[0],p[1]*c-p[2]*s,p[1]*s+p[2]*c]}
export const rotZ=(p,a)=>{const c=cos(a),s=sin(a);return[p[0]*c-p[1]*s,p[0]*s+p[1]*c,p[2]]}
const NEAR=.12, CIRC=[...Array(26)].map((_,i)=>[cos(i/26*2*PI),sin(i/26*2*PI)])
export function hull2(P){P.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=[];const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
  for(const p of P){while(h.length>1&&cr(h[h.length-2],h[h.length-1],p)<=0)h.pop();h.push(p)}
  const l=h.length+1;for(let i=P.length-2;i>=0;i--){const p=P[i];while(h.length>=l&&cr(h[h.length-2],h[h.length-1],p)<=0)h.pop();h.push(p)}h.pop();return h}

export class R{
  constructor(ctx){this.c=ctx;this.q=[];this.f=1500}
  begin(){const c=this.c;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';this.q=[];this.fogc=C.fog;this.fogN=10;this.fogF=140;this.post={};c.lineJoin='round';c.lineCap='round'}
  // roll in radians, shake in px
  cam(pos,look,{roll=0,f=1500,shake=0,t=0,cy=.46}={}){this.pos=pos;this.f=f;this.cx=W/2;this.cy=H*cy
    const F=norm(sub(look,pos));let X=norm(cross([0,1,0],F));if(!isFinite(X[0])||len(X)<.1)X=[1,0,0];this.F=F;this.X=X;this.Y=cross(F,X)
    const fr=this.fr??Math.floor(t*30),sx=shake*(rnd('sx'+fr)*2-1),sy=shake*(rnd('sy'+fr)*2-1)
    this.c.setTransform(1,0,0,1,0,0);this.c.translate(W/2+sx,H/2+sy);this.c.rotate(roll+shake*.0004*(rnd('sr'+fr)*2-1));this.c.translate(-W/2,-H/2)
    this.hor=this.cy+this.f*Math.tan(clamp(Math.asin(clamp(F[1],-1,1)),-1.45,1.45))}
  v(p){const d=sub(p,this.pos);return[dot(d,this.X),dot(d,this.Y),dot(d,this.F)]}
  s(v){const k=this.f/v[2];return[this.cx+v[0]*k,this.cy-v[1]*k]}
  p(p){const v=this.v(p);if(v[2]<NEAR)return null;const k=this.f/v[2];return[this.cx+v[0]*k,this.cy-v[1]*k,v[2],k]}
  fog(c,z){return mixc(c,this.fogc,clamp((z-this.fogN)/(this.fogF-this.fogN))**.8*.96)}
  at(p,fn){const z=typeof p==='number'?p:this.v(p)[2];this.q.push([z,fn])}
  flush(){this.q.sort((a,b)=>b[0]-a[0]);const q=this.q;this.q=[];for(const x of q)x[1](x[0])}
  path(pts,close=true){const c=this.c;c.beginPath();for(let i=0;i<pts.length;i++)i?c.lineTo(pts[i][0],pts[i][1]):c.moveTo(pts[i][0],pts[i][1]);if(close)c.closePath()}
  // clip a world polygon against the near plane and project it
  clip(P){const V=P.map(p=>this.v(p)),o=[];for(let i=0;i<V.length;i++){const a=V[i],b=V[(i+1)%V.length],ia=a[2]>=NEAR,ib=b[2]>=NEAR
      if(ia)o.push(this.s(a));if(ia!==ib){const k=(NEAR-a[2])/(b[2]-a[2]);o.push(this.s(mix(a,b,k)))}}return o.length>2?o:null}
  poly(P,fill,stroke,lw=2){const o=this.clip(P);if(!o)return;this.path(o);if(fill){this.c.fillStyle=fill;this.c.fill()}if(stroke){this.c.strokeStyle=stroke;this.c.lineWidth=lw;this.c.stroke()}}
  line(a,b,col,w,min=1){let A=this.v(a),B=this.v(b);if(A[2]<NEAR&&B[2]<NEAR)return;if(A[2]<NEAR)A=mix(B,A,(B[2]-NEAR)/(B[2]-A[2]));if(B[2]<NEAR)B=mix(A,B,(A[2]-NEAR)/(A[2]-B[2]))
    const c=this.c,a2=this.s(A),b2=this.s(B);c.beginPath();c.moveTo(a2[0],a2[1]);c.lineTo(b2[0],b2[1]);c.strokeStyle=col;c.lineWidth=Math.max(min,w*this.f/((A[2]+B[2])/2));c.stroke()}
  full(fill,a=1,op){const c=this.c;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=a;if(op)c.globalCompositeOperation=op;c.fillStyle=fill;c.fillRect(0,0,W,H);c.restore()}
  // spheres -> outline polygon. S: [[p,r],...]
  hull(S){const P=[];for(const[p,r]of S){const q=this.p(p);if(!q)return null;const k=r*q[3],st=k<14?3:1;for(let i=0;i<26;i+=st){const[a,b]=CIRC[i];P.push([q[0]+a*k,q[1]+b*k])}}return hull2(P)}
  sky({top=C.top,mid='#4a4060',hor=C.fog,moon=null,glow=1,blocks=1,t=0}={}){const c=this.c,h=this.hor;this.fogc=hor
    const g=c.createLinearGradient(0,h-2300,0,h+60);g.addColorStop(0,top);g.addColorStop(.52,mid);g.addColorStop(1,hor);c.fillStyle=g;c.fillRect(-700,-700,W+1400,H+1400)
    if(moon&&!this.nomoon){const q=this.p(add(this.pos,mul(norm(moon.dir),500)));if(q){const r=moon.r*this.f/1500;const m=c.createRadialGradient(q[0],q[1],r*.5,q[0],q[1],r*3.4);m.addColorStop(0,'rgba(233,222,255,.75)');m.addColorStop(.3,'rgba(190,172,226,.3)');m.addColorStop(1,'rgba(190,172,226,0)');c.fillStyle=m;c.fillRect(q[0]-r*4,q[1]-r*4,r*8,r*8)
        c.fillStyle='#efe7ff';c.beginPath();c.arc(q[0],q[1],r,0,7);c.fill();c.fillStyle='rgba(160,145,195,.35)';for(let i=0;i<7;i++){const a=rnd('ma'+i)*7,d=rnd('md'+i)*r*.75,s=r*rr('ms'+i,.1,.3);c.fillRect(q[0]+cos(a)*d-s/2,q[1]+sin(a)*d-s/2,s,s)}}}
    if(blocks)for(let i=0;i<46;i++){const a=rnd('ba'+i)*2*PI,e=rr('be'+i,.02,1.1),w=rr('bw'+i,60,300)*this.f/1500,hh=rr('bh'+i,30,120)*this.f/1500
        const q=this.p(add(this.pos,mul([sin(a+t*.012)*cos(e),sin(e),cos(a+t*.012)*cos(e)],400)));if(!q)continue;c.fillStyle=i%3?'rgba(20,15,30,.16)':'rgba(205,190,240,.07)';c.fillRect(q[0]-w/2,q[1]-hh/2,w,hh)}}
  ground({y=0,col='#2a2438',tile=2,line='#5b5077',range=34,far=60}={}){const c=this.c,h=this.hor;if(this.pos[1]<=y)return
    c.fillStyle=this.fogc;c.fillRect(-700,h,W+1400,H+1500-h);const hgt=this.pos[1]-y,yAt=d=>h+this.f*hgt/d
    const g=c.createLinearGradient(0,h,0,Math.max(h+10,Math.min(yAt(6),h+2600)));g.addColorStop(0,this.fogc);g.addColorStop(.25,mixc(col,this.fogc,.55));g.addColorStop(1,col);c.fillStyle=g;c.fillRect(-700,h,W+1400,H+1500-h)
    const X0=Math.round(this.pos[0]/tile),Z0=Math.round(this.pos[2]/tile),n=Math.ceil(range/tile)
    for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const u=rnd((X0+i)+'t'+(Z0+j));if(u<.34){const x=(X0+i)*tile,z=(Z0+j)*tile;const d=Math.hypot(x-this.pos[0],z-this.pos[2]);if(d>range)continue;this.poly([[x,y,z],[x+tile,y,z],[x+tile,y,z+tile],[x,y,z+tile]],u<.17?`rgba(10,7,16,${.34*(1-d/range)})`:`rgba(178,160,220,${.13*(1-d/range)})`)}}
    c.globalAlpha=.34;for(let i=-n;i<=n;i++){const k=1-Math.abs(i)/n;c.globalAlpha=.4*k+.03;const x=(X0+i)*tile,z=(Z0+i)*tile;this.line([x,y,this.pos[2]-range],[x,y,this.pos[2]+range],line,.03);this.line([this.pos[0]-range,y,z],[this.pos[0]+range,y,z],line,.03)}c.globalAlpha=1}
  shadow(p,r,a=.5){const q=this.p([p[0],p[1]+.01,p[2]]);if(!q)return;const c=this.c,k=Math.max(.06,Math.abs(this.pos[1]-p[1])/Math.max(.3,len(sub(this.pos,p))));c.fillStyle=`rgba(6,4,10,${a})`;c.beginPath();c.ellipse(q[0],q[1],r*q[3],r*q[3]*k,0,0,7);c.fill()}
  // 8 corners: bottom 4 then top 4, both going round
  solid(K,col,{line=null,win=0,seed='',fog=true,lw=0}={}){const mid=mul(K.reduce(add),1/8),z=this.v(mid)[2],faces=[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[3,2,1,0]],sh=[.1,.32,.1,.32,-.18,.5]
    faces.forEach((f,i)=>{const P=f.map(k=>K[k]);const n=cross(sub(P[1],P[0]),sub(P[3],P[0])),ctr=mul(P.reduce(add),.25);let nn=n;if(dot(n,sub(ctr,mid))<0)nn=mul(n,-1);if(dot(nn,sub(this.pos,ctr))<=0)return
      let cc=sh[i]<0?mixc(col,'#cabde4',-sh[i]):mixc(col,'#07050b',sh[i]);if(fog)cc=this.fog(cc,z);this.poly(P,cc,line?rgba(line,clamp(1.1-z/90)*.75):cc,line?(lw?clamp(lw*this.f/Math.max(z,.3),1,5):Math.max(1,.03*this.f/Math.max(z,1))):1)
      if(win&&i<4&&z<150&&z>1){const w=len(sub(P[1],P[0])),h=len(sub(P[3],P[0])),nx=Math.max(1,Math.floor(w/2.2)),ny=Math.max(1,Math.floor(h/3));const e=norm(sub(P[1],P[0])),u=norm(sub(P[3],P[0]))
        for(let a=0;a<nx;a++)for(let b=0;b<ny;b++){if(rnd(seed+i+'w'+a+'_'+b)>win)continue;const o=add(P[0],add(mul(e,(a+.5)*w/nx-.38),mul(u,(b+.4)*h/ny)));this.poly([o,add(o,mul(e,.76)),add(o,add(mul(e,.76),mul(u,1.1))),add(o,add(mul(e,.38),mul(u,1.55))),add(o,mul(u,1.1))],this.fog('#f0e6ff',z*.9))}}})}
  box(x,y,z,w,h,d,col,o={}){let K=[[-w/2,0,-d/2],[w/2,0,-d/2],[w/2,0,d/2],[-w/2,0,d/2]];K=K.concat(K.map(p=>[p[0],h,p[2]]));if(o.rx)K=K.map(p=>rotX(p,o.rx));if(o.rz)K=K.map(p=>rotZ(p,o.rz));if(o.yaw)K=K.map(p=>rotY(p,o.yaw));this.solid(K.map(p=>add(p,[x,y,z])),col,o)}
  spire(x,y,z,w,h,col,o={}){const A=[x,y+h,z],B=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>[x+a*w/2,y,z+b*w/2]);const dz=this.v([x,y,z])[2]
    for(let i=0;i<4;i++){const P=[B[i],B[(i+1)%4],A];let n=cross(sub(P[1],P[0]),sub(P[2],P[0]));const m=mul(P.reduce(add),1/3);if(dot(n,sub(m,[x,y+h*.3,z]))<0)n=mul(n,-1);if(dot(n,sub(this.pos,m))<=0)continue;const cc=this.fog(mixc(col,'#07050b',i%2?.4:.15),dz);this.poly(P,cc,o.line?rgba(o.line,clamp(1.1-dz/90)*.75):cc,Math.max(1,.03*this.f/Math.max(dz,1)))}}
  // ---- overlays
  hit(p,k,size=1){if(k<=0||k>=1)return;const q=this.p(p);if(!q)return;const c=this.c,s=q[3]*size,a=1-k;c.save();c.translate(q[0],q[1]);const g=c.createRadialGradient(0,0,0,0,0,s*(.7+k));g.addColorStop(0,`rgba(255,250,255,${a})`);g.addColorStop(.35,`rgba(220,205,250,${a*.5})`);g.addColorStop(1,'rgba(200,180,240,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,s*(.7+k),0,7);c.fill()
    c.fillStyle=`rgba(255,252,255,${a})`;for(let i=0;i<9;i++){const an=i*.698+rnd('h'+i),l=s*(.5+1.1*rnd('hl'+i))*(.4+eout(k,0,.5)),w=s*.055*a;c.save();c.rotate(an);c.beginPath();c.moveTo(s*.15*k,-w);c.lineTo(l,0);c.lineTo(s*.15*k,w);c.fill();c.restore()}
    c.strokeStyle=`rgba(230,218,255,${a*.8})`;c.lineWidth=s*.05*a;c.beginPath();c.arc(0,0,s*1.5*eout(k,0,1),0,7);c.stroke();c.restore()}
  debris(p,t,{n=26,v=5,seed='d',size=.14,col='#4a405f',g=9.8,up=1,life=1.6}={}){if(t<0||t>life)return;for(let i=0;i<n;i++){const a=rnd(seed+'a'+i)*2*PI,e=rr(seed+'e'+i,.1,1.3),sp=v*rr(seed+'v'+i,.35,1.2);const q=add(p,[cos(a)*cos(e)*sp*t,sin(e)*sp*t*up-g*t*t/2,sin(a)*cos(e)*sp*t]);if(q[1]<p[1]-20||this.v(q)[2]<1.1)continue;const s=size*rr(seed+'s'+i,.35,1.5)*(1-t/life*.5);this.at(q,()=>this.box(q[0],q[1],q[2],s,s,s,col,{yaw:a+t*7,rx:t*9*e,line:C.line,lw:s*.07}))}}
  sparks(p,t,{n=22,v=7,seed='s',col='#fff',life=.45,g=6}={}){if(t<0||t>life)return;const at=u=>i=>{const a=rnd(seed+'a'+i)*2*PI,e=rr(seed+'e'+i,-.6,1.4),sp=v*rr(seed+'v'+i,.3,1.2);return add(p,[cos(a)*cos(e)*sp*u,sin(e)*sp*u-g*u*u/2,sin(a)*cos(e)*sp*u])};this.c.globalAlpha=1-t/life;for(let i=0;i<n;i++){const z=this.v(p)[2];if(z>.4)this.line(at(Math.max(0,t-.05))(i),at(t)(i),col,Math.min(.022,7*z/this.f),2)};this.c.globalAlpha=1}
  dust(p,t,{n=14,r=1.4,seed='u',col='#a597c4',life=1.1,a=.42}={}){if(t<0||t>life)return;const c=this.c,k=t/life;for(let i=0;i<n;i++){const an=i/n*2*PI+rnd(seed+i),d=r*eout(k,0,1)*rr(seed+'d'+i,.5,1.3),q=this.p(add(p,[cos(an)*d,.1+rnd(seed+'y'+i)*r*.5*k,sin(an)*d]));if(!q)continue;const s=r*q[3]*(.12+.26*k)*rr(seed+'q'+i,.6,1.3),g=c.createRadialGradient(q[0],q[1],0,q[0],q[1],s);g.addColorStop(0,rgba(col,a*1.1*(1-k)));g.addColorStop(.5,rgba(col,a*.6*(1-k)));g.addColorStop(1,rgba(col,0));c.fillStyle=g;c.beginPath();c.arc(q[0],q[1],s,0,7);c.fill()}}
  motes(t,{n=46,col=C.line,seed='m',box=[9,6,9],v=[.3,.5,0],size=.03,at=[0,0,0],star=0,a=.8}={}){const c=this.c;for(let i=0;i<n;i++){const w=(k,s)=>{const L=box[k],b=at[k]-(k===1?0:L/2);return b+(((rnd(seed+s+i)*L+v[k]*t*rr(seed+'v'+i,.5,1.5))%L)+L)%L};const q=this.p([w(0,'x'),w(1,'y'),w(2,'z')]);if(!q||q[2]<.5)continue;const s=Math.min(18,size*q[3]*rr(seed+'s'+i,.5,1.4)),al=a*(.45+.55*sin(t*3+i));if(al<=0)continue;c.fillStyle=rgba(col,al)
      if(star&&i%star===0){const S=s*4.2;c.beginPath();for(let j=0;j<8;j++){const rad=j%2?S*.14:S,an=j*PI/4;c.lineTo(q[0]+sin(an)*rad*.8,q[1]-cos(an)*rad)}c.fill()}else c.fillRect(q[0]-s/2,q[1]-s/2,s,s)}}
  rain(t,{n=120,at=this.pos,freeze=null,col='#d6caf0',a=.38}={}){const c=this.c;c.globalAlpha=a;const T=freeze!=null?freeze:t,l=freeze!=null?.07:.75;for(let i=0;i<n;i++){const x=at[0]+rr('rx'+i,-7,7),z=at[2]+rr('rz'+i,-7,7),y=at[1]-5+(((rnd('ry'+i)*11-T*15*rr('rv'+i,.8,1.2))%11)+11)%11;if(this.v([x,y,z])[2]>1.2)this.line([x,y,z],[x+l*.08,y+l,z],col,.011,1.2)}c.globalAlpha=1}
  speed(k,{col='#fff',n=44,cx=W/2,cy=H*.44,seed=0,inner=430}={}){if(k<=0)return;const c=this.c;c.save();c.setTransform(1,0,0,1,0,0);c.fillStyle=rgba(col,.55*k);for(let i=0;i<n;i++){const a=i/n*2*PI+rnd('p'+i+seed)*.15,r0=inner*rr('q'+i+seed,.95,1.8),w=rr('o'+i+seed,.004,.017);c.beginPath();c.moveTo(cx+cos(a)*r0,cy+sin(a)*r0*1.35);c.lineTo(cx+cos(a-w)*1500,cy+sin(a-w)*1500);c.lineTo(cx+cos(a+w)*1500,cy+sin(a+w)*1500);c.fill()}c.restore()}
  flash(k,col='#fff'){if(k>0)this.full(col,clamp(k))}
  invert(on){if(on)this.full('#fff',1,'difference')}
}

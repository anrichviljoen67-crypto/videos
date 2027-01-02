// Facebook page cover, 2460x1640 (3:2, as the phone app shows it).
// Phone: the profile circle covers x 28-72% from y 48% down. Desktop: only about y 22-78% shows. So the name lives in y 23-46%.
import {createCanvas,GlobalFonts,loadImage} from '@napi-rs/canvas';import fs from 'fs'
import {R,C,rgba} from './engine.mjs';import {figure,confessor,STAND} from './cast.mjs';import {plaza} from './sets.mjs'
const A=new URL('../assets/',import.meta.url).pathname;GlobalFonts.registerFromPath(A+'GrenzeGotisch.ttf','Title');GlobalFonts.registerFromPath(A+'LilitaOne-Regular.ttf','Cap')
const W=2460,H=1640,cv=createCanvas(W,H),c=cv.getContext('2d'),S=1.1,set=c.setTransform.bind(c);c.setTransform=()=>set(S,0,0,S,W/2-540*S,760-960*S)
const r=new R(c);r.begin();r.cam([0,1.42,-2.7],[0,1.42,0],{cy:.5,t:1});plaza(r,{sky:{moon:{dir:[0,.2,1],r:250}}})
r.at([2.2,1,1.3],()=>confessor(r,{pos:[2.05,-1.45,1.3],yaw:Math.PI+.3,t:.4,legs:1,open:1,tilt:.1,scale:.95,hands:[[.8,.5,.7],[-.6,.55,.6]]}))
r.at([-1.2,1.4,0],()=>figure(r,{...STAND,R:[.42,.95,.3],hp:.03,sw:[.1,1,.05]},{scale:.86,pos:[-1.2,.1,0],yaw:Math.PI-.2,t:.9,wind:[-.9,.1,.2],eyes:{ang:.5,lid:.1,big:1.1,crown:1},sword:{L:9,w:.4,core:1.2,zb:.3}}))
r.flush();r.rain(1,{n:160});r.motes(1,{star:1,n:40,size:.014,box:[5,3,2]})
set(1,0,0,1,0,0);const X=W/2,Y=600;let g=c.createRadialGradient(X,Y,60,X,Y,760);g.addColorStop(0,'rgba(10,8,14,.6)');g.addColorStop(1,'rgba(10,8,14,0)');c.fillStyle=g;c.fillRect(0,0,W,H)
g=c.createRadialGradient(X,H/2,700,X,H/2,1500);g.addColorStop(0,'rgba(8,5,14,0)');g.addColorStop(1,'rgba(8,5,14,.55)');c.fillStyle=g;c.fillRect(0,0,W,H)
c.textAlign='center';c.lineJoin=c.lineCap='round';c.font='900 262px Title';for(const[w,s]of[[36,'rgba(201,189,230,.18)'],[16,'#e9e0ff']]){c.lineWidth=w;c.strokeStyle=s;c.strokeText('Hushblade',X,Y)}c.fillStyle='#0a080e';c.fillText('Hushblade',X,Y)
for(const[w,a]of[[34,.16],[16,.4],[6,1]]){c.lineWidth=w;c.strokeStyle=rgba(C.rose,a);c.beginPath();c.moveTo(X-530,Y+66);c.lineTo(X+530,Y+56);c.stroke()}
c.font='62px Cap';const a='SWORDS MADE OF ',b='SECRETS',wa=c.measureText(a).width,x0=X-(wa+c.measureText(b).width)/2;c.textAlign='left';c.lineWidth=16;c.strokeStyle='#0a080e';c.strokeText(a+b,x0,Y+140);c.fillStyle='#fff';c.fillText(a,x0,Y+140);c.fillStyle=C.rose;c.fillText(b,x0+wa,Y+140)
fs.writeFileSync('ep1/out/facebook-cover.png',cv.toBuffer('image/png'))
if(process.argv[2]){// phone view built from the user's screenshot measurements, and the desktop crop
  const p=createCanvas(1860,760),q=p.getContext('2d');q.fillStyle='#fff';q.fillRect(0,0,1860,760);q.drawImage(cv,0,0,924,616);q.beginPath();q.roundRect(0,559,924,300,70);q.fill();q.beginPath();q.arc(462,494,204,0,7);q.fill()
  q.save();q.beginPath();q.arc(462,494,194,0,7);q.clip();q.drawImage(await loadImage('ep1/out/profile-picture.png'),268,300,388,388);q.restore()
  const h=W*312/820;q.drawImage(cv,0,(H-h)/2,W,h,950,0,900,342);fs.writeFileSync(process.argv[2],p.toBuffer('image/png'))}

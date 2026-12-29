// YouTube banner, 2560x1440. Everything important stays in the centre 1546x423 that phones show.
import {createCanvas,GlobalFonts} from '@napi-rs/canvas';import fs from 'fs'
import {R,C,rgba} from './engine.mjs';import {figure,confessor,run,STAND} from './cast.mjs';import {plaza} from './sets.mjs'
const A=new URL('../assets/',import.meta.url).pathname;GlobalFonts.registerFromPath(A+'GrenzeGotisch.ttf','Title');GlobalFonts.registerFromPath(A+'LilitaOne-Regular.ttf','Cap')
const cv=createCanvas(2560,1440),c=cv.getContext('2d'),S=1.1,set=c.setTransform.bind(c)
c.setTransform=()=>set(S,0,0,S,1280-540*S,720-960*S)   // the engine thinks in 1080x1920: centre it here
const r=new R(c);r.begin();r.cam([0,1.42,-2.7],[0,1.42,0],{cy:.5,t:1})
plaza(r,{sky:{moon:{dir:[.02,.12,1],r:250}}})
for(const[x,z,i]of[[-4.6,4.6,1],[5.4,6,4]])r.at([x,0,z],()=>figure(r,{...run(i*.17,{arms:0}),R:[.3,1.45,.2],sw:[.1,.8,.5]},{pos:[x,0,z],yaw:Math.PI+(x<0?-.4:.4),sty:i==1?'captain':'knight',t:i,wind:[.8,.1,.5],sword:{L:1.3,dark:0}}))
r.at([2.5,1,1.3],()=>confessor(r,{pos:[2.6,-1.42,1.3],yaw:Math.PI+.35,t:.4,legs:1,open:1,tilt:.12,hands:[[.8,.6,.7],[-.95,1.0,.7]]}))
r.at([-.98,1.4,0],()=>figure(r,{...STAND,R:[.42,.95,.3],hp:.03,sw:[.55,1,.1]},{scale:.84,pos:[-.9,.155,0],yaw:Math.PI-.15,t:.9,wind:[-1.2,.15,.2],eyes:{ang:.5,lid:.1,big:1.1,crown:1},sword:{L:9,w:.62,core:1.2,zb:.3}}))
r.flush();r.rain(1,{n:160});r.motes(1,{star:1,n:40,size:.014,at:[0,0,0],box:[5,3,2]})
set(1,0,0,1,0,0);const v=c.createRadialGradient(1280,720,600,1280,720,1500);v.addColorStop(0,'rgba(8,5,14,0)');v.addColorStop(1,'rgba(8,5,14,.7)');c.fillStyle=v;c.fillRect(0,0,2560,1440)
const X=1480,Y=728,g=c.createRadialGradient(X,720,60,X,720,640);g.addColorStop(0,'rgba(10,8,14,.72)');g.addColorStop(1,'rgba(10,8,14,0)');c.fillStyle=g;c.fillRect(700,200,1600,1040)
c.textAlign='center';c.lineJoin='round';const line=x=>Y+62-(x-X)*.012,txt=()=>{c.font='900 262px Title';for(const[w,s]of[[36,'rgba(201,189,230,.18)'],[16,'#e9e0ff']]){c.lineWidth=w;c.strokeStyle=s;c.strokeText('Hushblade',X,Y)}c.fillStyle='#0a080e';c.fillText('Hushblade',X,Y)}
txt()
for(const[w,a]of[[34,.16],[16,.4],[6,1]]){c.lineWidth=w;c.lineCap='round';c.strokeStyle=rgba(C.rose,a);c.beginPath();c.moveTo(X-540,line(X-540));c.lineTo(X+540,line(X+540));c.stroke()}
c.font='64px Cap';const a='SWORDS MADE OF ',b='SECRETS',wa=c.measureText(a).width,wb=c.measureText(b).width,x0=X-(wa+wb)/2;c.textAlign='left';c.lineWidth=16;c.strokeStyle='#0a080e';c.strokeText(a+b,x0,Y+148);c.fillStyle='#fff';c.fillText(a,x0,Y+148);c.fillStyle=C.rose;c.fillText(b,x0+wa,Y+148)
const png=cv.toBuffer('image/png');fs.writeFileSync('ep1/out/youtube-banner.png',png);console.log((png.length/1e6).toFixed(2),'MB')
// preview: full banner on top, then the desktop strip and the phone crop
const S2=process.argv[2];if(S2){const p=createCanvas(1280,1160),q=p.getContext('2d');q.drawImage(cv,0,0,1280,720);q.drawImage(cv,0,508,2560,423,0,728,1280,212);q.drawImage(cv,507,508,1546,423,0,948,773,212);fs.writeFileSync(S2,p.toBuffer('image/png'))}

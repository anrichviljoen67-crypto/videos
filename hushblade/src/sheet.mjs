// contact sheet: node src/sheet.mjs out.jpg fromShot toShot [cols]
import {createCanvas} from '@napi-rs/canvas';import fs from 'fs';import {frame} from './film.mjs';import {SHOTS} from './shots.mjs'
const[,,out,a,b,cols=8]=process.argv,L=SHOTS.slice(+a,+b),k=.225,cw=1080*k|0,ch=1920*k|0,n=L.length*2,cv=createCanvas(cw*cols,Math.ceil(n/cols)*ch),c=cv.getContext('2d');let i=0
for(const[j,s]of L.entries())for(const u of[.12,.72]){const t=s.from+(s.to-s.from)*u;try{c.drawImage(frame(Math.ceil(t*30),1),(i%cols)*cw,Math.floor(i/cols)*ch,cw,ch)}catch(e){console.log('shot',+a+j,s.size,e.stack.split('\n').slice(0,4).join('|'))}c.fillStyle='#fff';c.font='20px Cap';c.fillText(`${+a+j} ${s.size} ${t.toFixed(2)}`,(i%cols)*cw+6,Math.floor(i/cols)*ch+20);i++}
fs.writeFileSync(out,cv.toBuffer('image/jpeg',86))

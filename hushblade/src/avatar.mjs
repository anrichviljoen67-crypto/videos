import {createCanvas} from '@napi-rs/canvas';import fs from 'fs';import {W,H,R,C} from './engine.mjs';import {figure,STAND} from './cast.mjs';import {MOON} from './sets.mjs'
const c=createCanvas(W,H),r=new R(c.getContext('2d'));r.begin();r.cam([-.25,1.5,-1.55],[0,1.5,0],{f:1950,cy:.5,roll:-.04});r.sky({moon:{dir:[.16,.12,1],r:330}});figure(r,{...STAND,hp:.05},{yaw:Math.PI,t:.9,wind:[1.3,.15,.2],eyes:{ang:.5,lid:.1,big:1.1,crown:1}})
const o=createCanvas(1080,1080);o.getContext('2d').drawImage(c,0,-420);fs.writeFileSync('ep1/out/profile-picture.png',o.toBuffer('image/png'))

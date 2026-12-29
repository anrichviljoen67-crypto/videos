import {createCanvas} from '@napi-rs/canvas';import fs from 'fs'
import {R,W,H,C,add} from './engine.mjs';import * as K from './cast.mjs'
const out=process.argv[2],cv=createCanvas(W*4,H*2),X=cv.getContext('2d')
const T=[[K.STAND,PI(1.15)],[K.walk(.2),PI(.65)],[K.run(.12),PI(.6)],[K.STAND,0],[K.SIDE1,PI(1.1),3],[K.CROUCH,PI(.8)]];function PI(k){return k*Math.PI}
let n=0;const cell=fn=>{const c=createCanvas(W,H),r=new R(c.getContext('2d'));r.begin();fn(r);X.drawImage(c,(n%4)*W,Math.floor(n/4)*H);n++}
for(const[p,y,L]of T.slice(0,5))cell(r=>{r.cam([0,1.1,-4],[0,.95,0],{f:2300,cy:.5});r.sky({});r.ground();K.figure(r,p,{yaw:y,t:1.3,wind:n==2?[-1.5,.2,0]:[0,0,0],sword:L?{L}:null})})
cell(r=>{r.cam([.3,1.45,-1.6],[0,1.36,0],{f:2300,cy:.45});r.sky({});K.figure(r,K.STAND,{yaw:PI(1.12),t:.4})})
cell(r=>{r.cam([0,1.2,-5],[0,1.1,0],{f:2300,cy:.5});r.sky({});r.ground();K.figure(r,K.UP,{yaw:PI(1.1),t:.4,sty:'captain',sword:{L:2,dark:0},pos:[-.6,0,1]});K.figure(r,K.STAND,{yaw:PI(1.1),sty:'knight',pos:[.9,0,0],sword:{L:1,dark:0}});K.figure(r,K.STAND,{yaw:PI(1),sty:'baker',pos:[0,0,-1.5]});K.figure(r,K.STAND,{yaw:PI(1),sty:'kid',pos:[-.8,0,-1.5]})})
cell(r=>{r.cam([0,2,-9],[0,2.5,0],{f:2300,cy:.5});r.sky({});r.ground();K.confessor(r,{yaw:PI(1.1),t:.3});K.figure(r,K.STAND,{yaw:PI(.2),pos:[1.2,0,-1]})})
const s=createCanvas(W*4*.45|0,H*2*.45|0);s.getContext('2d').drawImage(cv,0,0,s.width,s.height);fs.writeFileSync(out,s.toBuffer('image/jpeg',88))

import {createCanvas,GlobalFonts} from '@napi-rs/canvas'
import {R,W,H,C,rnd,clamp,lin,eout,rgba} from './engine.mjs'
import {SHOTS,TIM,TITLE,TOTAL,w,VOTE,COLD} from './ep.mjs'
const A=new URL('../assets/',import.meta.url).pathname
GlobalFonts.registerFromPath(A+'LilitaOne-Regular.ttf','Cap');GlobalFonts.registerFromPath(A+'PatrickHand-Regular.ttf','Hand');GlobalFonts.registerFromPath(A+'GrenzeGotisch.ttf','Title')
export const FPS=30
export const shotAt=s=>{let i=SHOTS.length-1;while(i&&SHOTS[i].from>s+1e-6)i--;return SHOTS[i]}
// captions: up to 3 words, broken at punctuation
const HOT=/^(secret|secrets|ran|grows|queen|crown|medal|heartbeat|remember|scared|castle|half|thoughts)$/
export const CAPS=[];for(const l of TIM.lines){let g=[];const push=()=>{if(g.length)CAPS.push({ws:g,s:g[0].s,e:g[g.length-1].e+.12,id:l.id});g=[]};l.words.forEach((x,i)=>{g.push(x);if(g.length===3||/[.,?!]$/.test(x.w)||g.map(q=>q.w).join(' ').length>15)push()});push()}
CAPS.forEach((c,i)=>{const n=CAPS[i+1];if(n&&n.s-c.e<.35)c.e=n.s})
const cv=createCanvas(W,H),x=cv.getContext('2d',{willReadFrequently:true}),r=new R(x),out=createCanvas(W,H),o=out.getContext('2d',{willReadFrequently:true}),sm=createCanvas(68,120),sx=sm.getContext('2d'),sm2=createCanvas(68,120),s2=sm2.getContext('2d')
const GR=[...Array(4)].map((_,k)=>{const c=createCanvas(W/2,H/2),g=c.getContext('2d'),d=g.createImageData(W/2,H/2);let s=k*7919+1;for(let i=0;i<d.data.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=16}g.putImageData(d,0,0);return c})
const acc=new Uint16Array(W*H*4)
export function frame(f,N=8){const s0=f/FPS,sh=shotAt(s0+.001);r.fr=f;
  const draw=s=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;r.begin();const t=Math.max(0,s-sh.from)+sh.pre;x.save();sh.draw(r,t,clamp((s-sh.from)/(sh.to-sh.from)));x.restore()}
  if(N>1){acc.fill(0);for(let k=0;k<N;k++){draw(Math.min(sh.to-.001,s0+k/N*.55/FPS));const d=new Uint32Array(0),p=x.getImageData(0,0,W,H).data;for(let i=0,n=p.length;i<n;i+=4){acc[i]+=p[i];acc[i+1]+=p[i+1];acc[i+2]+=p[i+2]}}
    const im=o.createImageData(W,H),q=im.data;for(let i=0,n=q.length;i<n;i+=4){q[i]=acc[i]/N;q[i+1]=acc[i+1]/N;q[i+2]=acc[i+2]/N;q[i+3]=255}o.putImageData(im,0,0)}else{draw(s0);o.setTransform(1,0,0,1,0,0);o.globalCompositeOperation='source-over';o.globalAlpha=1;o.drawImage(cv,0,0)}
  post(f,s0,sh);return out}
function post(f,s,sh){o.setTransform(1,0,0,1,0,0);o.globalAlpha=1
  sx.globalCompositeOperation='source-over';sx.drawImage(out,0,0,68,120);sx.globalCompositeOperation='multiply';s2.drawImage(sm,0,0);sx.drawImage(sm2,0,0);o.globalCompositeOperation='screen';o.globalAlpha=.42;o.imageSmoothingEnabled=true;o.imageSmoothingQuality='high';o.drawImage(sm,0,0,W,H);o.globalAlpha=1
  o.globalCompositeOperation='source-over';const g=o.createRadialGradient(W/2,H*.45,500,W/2,H*.47,1250);g.addColorStop(0,'rgba(8,5,14,0)');g.addColorStop(1,'rgba(8,5,14,.62)');o.fillStyle=g;o.fillRect(0,0,W,H)
  o.globalCompositeOperation='overlay';o.drawImage(GR[f%4],0,0,W,H);o.globalCompositeOperation='source-over'
  if(s>=TITLE[0]-.02&&s<TITLE[1])return
  const c=CAPS.find(c=>s>=c.s-.03&&s<c.e);if(c){const ws=c.ws.map(q=>q.w.replace(/[.,]$/,'').toUpperCase());o.textAlign='left';o.textBaseline='alphabetic';let fs=122;const vo=TIM.lines.find(l=>l.id===c.id).voice,q=vo!=='af_heart';o.font=`${fs}px ${'Cap'}`;const full=ws.join(' ');const mw=o.measureText(full).width;if(mw>900)fs*=900/mw;o.font=`${fs}px Cap`;const k=eout(s,c.s-.03,c.s+.11),z=.8+.2*k+Math.sin(k*Math.PI)*.06;o.save();o.translate(W/2,1392);o.scale(z,z);o.rotate((rnd('cr'+c.s)-.5)*.045);let X=-o.measureText(full).width/2;ws.forEach((v,i)=>{const on=s>=c.ws[i].s-.03,vl=v.toLowerCase().replace(/[^a-z]/g,''),hot=HOT.test(vl)&&!COLD.test(vl),col=hot?C.rose:q?(vo.includes('+')?'#cbb8f2':C.roseHi):'#fff';o.globalAlpha=on?1:.38;o.lineJoin='round';o.lineWidth=fs*.2;o.strokeStyle='#0a080e';o.strokeText(v,X,0);o.fillStyle=col;o.fillText(v,X,0);X+=o.measureText(v+' ').width});o.restore();o.globalAlpha=1}
  // the vote
  const[a,b]=VOTE.at;if(s>a){const tag=(t0,l,txt,y)=>{const k=eout(s,t0,t0+.18);if(k<=0)return;o.save();o.translate(W/2-(1-k)*900,y);o.rotate(-.02);o.fillStyle='#0a080e';o.strokeStyle=C.line;o.lineWidth=6;o.beginPath();o.roundRect(-410,-58,820,116,24);o.fill();o.stroke();o.fillStyle=C.rose;o.beginPath();o.roundRect(-392,-42,96,84,16);o.fill();o.fillStyle='#fff';o.font='70px Cap';o.textAlign='center';o.textBaseline='middle';o.fillText(l,-344,3);o.textAlign='left';o.font='60px Cap';o.fillText(txt,-268,3);o.restore()};tag(a,'A',VOTE.A,205);tag(b,'B',VOTE.B,335)}}

// checks the user's editing rules
import {SHOTS,TIM} from './shots.mjs'
let bad=0;const say=m=>{bad++;console.log('BREAKS RULE:',m)}
SHOTS.forEach((s,i)=>{const d=s.to-s.from;if(d>2.0)say(`shot ${i} at ${s.from.toFixed(2)} lasts ${d.toFixed(2)}s`);if(d<.3)say(`shot ${i} at ${s.from.toFixed(2)} only ${d.toFixed(2)}s`);if(i&&SHOTS[i-1].size===s.size)say(`shots ${i-1},${i} are both ${s.size}`);if(!(s.pre>0))say(`shot ${i} does not start mid-action`)})
for(const l of TIM.lines){if(l.end-l.start<.7)continue;if(!SHOTS.some(s=>s.from>l.words[0].e-.02&&s.from<l.end-.1))say(`line "${l.id}" has no cut inside it`)}
console.log(SHOTS.length,'shots, average',(TIM.total/SHOTS.length).toFixed(2)+'s, longest',Math.max(...SHOTS.map(s=>s.to-s.from)).toFixed(2)+'s,',bad,'rule breaks')

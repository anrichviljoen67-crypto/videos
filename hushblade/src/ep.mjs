// which episode to draw: EP=2 node src/render.mjs ... (default 1)
const n=process.env.EP||'1',m=await import(n==='1'?'./shots.mjs':`./shots${n}.mjs`)
export const {SHOTS,TIM,TITLE,TOTAL,w}=m
export const VOTE=m.VOTE||{at:[m.w('vote',5),m.w('vote',9)],A:'STOLE THE CROWN',B:'IS THE QUEEN'}
export const COLD=m.COLD||/^$/

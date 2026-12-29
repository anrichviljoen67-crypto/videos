// which episode to draw: EP=2 node src/render.mjs ... (default 1)
const m=process.env.EP==='2'?await import('./shots2.mjs'):await import('./shots.mjs')
export const {SHOTS,TIM,TITLE,TOTAL,w}=m
export const VOTE=m.VOTE||{at:[m.w('vote',5),m.w('vote',9)],A:'STOLE THE CROWN',B:'IS THE QUEEN'}

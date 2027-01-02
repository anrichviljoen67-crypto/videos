// node src/render.mjs from to out.mp4  (frames, end excluded)
import {spawn} from 'child_process';import {frame,FPS} from './film.mjs'
const[,,a,b,out]=process.argv;const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','30',out],{stdio:['pipe','inherit','inherit']})
for(let f=+a;f<+b;f++){const d=frame(f).getContext('2d').getImageData(0,0,1080,1920).data;if(!ff.stdin.write(Buffer.from(d.buffer,d.byteOffset,d.length)))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',a,b)

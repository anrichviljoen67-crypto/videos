#!/bin/bash
# bash tools/render.sh N   full render, three copies in epN/out, then the blank/frozen/flash scan and loudness
set -e
N=$1; P=$(cd "$(dirname "$0")/.." && pwd); cd $P; W=${TMPDIR:-/tmp}/hush-r$N; mkdir -p $W ep$N/out; O=ep$N/out/HUSHBLADE-ep$N
F=$(python3 -c "import json;print(round(json.load(open('ep$N/timing.json'))['total']*30))")
[ -n "$REUSE" ] || { for i in 0 1 2 3; do EP=$N node src/render.mjs $((F*i/4)) $((F*(i+1)/4)) $W/p$i.mp4 & p[$i]=$!; done; for i in 0 1 2 3; do wait ${p[$i]}; done; }   # REUSE=1 keeps the drawn pictures, for a new sound mix
for i in 0 1 2 3; do echo "file '$W/p$i.mp4'"; done > $W/l
ffmpeg -y -loglevel error -f concat -safe 0 -i $W/l -i ep$N/audio/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $W/master.mp4
c(){ ffmpeg -y -loglevel error -i $W/master.mp4 -i ep$N/audio/mix.wav -map 0:v -map 1:a $1 -c:v libx264 -preset fast -pix_fmt yuv420p -b:v $2 -maxrate $3 -bufsize $3 -c:a aac -b:a $4 -movflags +faststart $O-$5.mp4; }
c "-vf scale=720:-2:flags=lanczos" 2800k 4200k 160k phone & a=$!; c "" 5000k 7500k 192k tiktok & b=$!; c "" 10000k 15000k 256k post & d=$!
bash scan.sh $W/master.mp4 > $W/scan.log 2>&1 & wait $a; wait $b; wait $d; wait
for x in phone tiktok post; do ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of csv=p=0 $O-$x.mp4; done
for x in phone tiktok post; do echo $x; ffmpeg -hide_banner -i $O-$x.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I|Peak):"; done
ffmpeg -y -loglevel error -i $O-post.mp4 -vf "fps=1,scale=170:-2,tile=16x5" -frames:v 1 $W/frames.jpg
cat $W/scan.log; echo "expected frames $F"; echo "LOOK AT $W/frames.jpg"; echo DONE

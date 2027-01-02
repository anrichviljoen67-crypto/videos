#!/bin/bash
# blank, frozen and very dark stretches, and one-frame flashes
f=$1
ffmpeg -hide_banner -i "$f" -vf "scale=180:-2,blackdetect=d=0.03:pic_th=0.97,freezedetect=n=0.0008:d=0.2" -an -f null - 2>&1 | grep -E "black_start|freeze_start|freeze_dur|Duration|Video:" | sed 's/^ *//' | head -20
ffmpeg -v error -i "$f" -vf "scale=90:-2,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -an -f null - | grep YAVG | cut -d= -f2 | awk '{v[NR]=$1;s+=$1;if(!m||$1<m){m=$1;mi=NR}} END{print "frames",NR,"mean luma",s/NR,"darkest",m,"at",(mi-1)/30;for(i=2;i<NR;i++)if((v[i]-v[i-1])*(v[i]-v[i+1])>0&&(v[i]-v[i-1])^2>900&&(v[i]-v[i+1])^2>900)print "one-frame flash at",(i-1)/30,v[i-1],v[i],v[i+1]}'

#!/bin/bash
# ./render_all.sh rakaman.mp4 out.mp4 — latar + 4 proses render serentak + gabung
set -e; cd "$(dirname "$0")"; W=$(mktemp -d); python3 bg.py "$1" $W/bg.mp4 klip.json
for k in 0 1 2 3; do node render.js v1.html $W/p$k 30 $(python3 -c "print(','.join(f'{i/30:.5f}' for i in range($k*150,($k+1)*150)))") & done; wait
mkdir $W/f; for k in 0 1 2 3; do for i in $(seq 0 149); do mv $W/p$k/$(printf %04d $i).png $W/f/$(printf %04d $((k*150+i))).png; done; done
ffmpeg -v error -y -i $W/bg.mp4 -framerate 30 -i $W/f/%04d.png -f lavfi -t 20 -i anullsrc=r=44100:cl=stereo \
 -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -t 20 -c:v libx264 -crf 19 -preset fast -c:a aac -movflags +faststart "$2"
rm -rf "$W"

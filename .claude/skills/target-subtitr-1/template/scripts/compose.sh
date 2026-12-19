#!/bin/bash
# Видео + арткы текст (ovb) + адам (маска) + алдыңкы текст (ovf) -> out/final.mp4
# bash scripts/compose.sh ../../input/video.mp4 out/final.mp4 [crf=22]
SRC=$1; OUT=$2; CRF=${3:-22}
ffmpeg -v error -y -i "$SRC" -i media/mask.mkv -framerate 30 -i media/ovb/%05d.png -framerate 30 -i media/ovf/%05d.png \
 -filter_complex "[0:v]scale=1080:1920:flags=lanczos,fps=30,format=rgba,split[a][b];[1:v]format=gray[m];[b][m]alphamerge[p];[a][2:v]overlay[ab];[ab][p]overlay[c];[c][3:v]overlay=shortest=1,format=yuv420p[vo];[0:a]aresample=44100,volume=-7.5dB,alimiter=limit=0.89:level=false[ao]" \
 -map "[vo]" -map "[ao]" -c:v libx264 -crf $CRF -preset slow -c:a aac -b:a 160k -movflags +faststart "$OUT" && ls -la "$OUT"

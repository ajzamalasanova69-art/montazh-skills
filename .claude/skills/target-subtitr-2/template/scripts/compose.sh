#!/bin/bash
# bash scripts/compose.sh ВИДЕО out/final.mp4 [CROP]
# CROP — ылдыйда керексиз нерсе (байпак ж.б.) көрүнсө, 4K видеону кесүү: мисалы 1980:3520:90:0 (9% чоңойтот)
SRC=$1; OUT=$2; CROP=${3:+crop=$3,}
ffmpeg -v error -y -i "$SRC" -framerate 30 -i media/ovf/%05d.png \
 -filter_complex "[0:v]${CROP}scale=1080:1920:flags=lanczos,fps=30[v];[v][1:v]overlay=eof_action=pass,format=yuv420p[vo]" \
 -map "[vo]" -map 0:a -c:v libx264 -crf 20 -preset slow -c:a copy -movflags +faststart "$OUT" && ls -la "$OUT"

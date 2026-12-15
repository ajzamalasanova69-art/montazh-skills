#!/bin/bash
# Instagram Reels стандарты: 1080x1920, 30 fps, H.264 High, 14 Мбит/с, AAC 320k, -14 LUFS.
# Колдонуу: bash scripts/reels_export.sh <кирүүчү.mp4> <атау>   -> output/<атау>_v1.mp4
# Эгер output/<атау>_v1.mp4 бар болсо -> _v2, _v3 ...
set -e
IN="$1"; NAME="$2"
[ -f "$IN" ] && [ -n "$NAME" ] || { echo "Колдонуу: bash scripts/reels_export.sh видео.mp4 атау"; exit 1; }
cd "$(dirname "$0")/.."; mkdir -p output
v=1; while [ -e "output/${NAME}_v${v}.mp4" ]; do v=$((v+1)); done
OUT="output/${NAME}_v${v}.mp4"
VF="scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p"

# 1-өтүү: үндүн катуулугун өлчөө
M=$(ffmpeg -hide_banner -i "$IN" -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
AF="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000"

# 2-өтүү: видео + үн
ffmpeg -hide_banner -v error -stats -y -i "$IN" -map 0:v:0 -map 0:a:0? -vf "$VF" -r 30 \
  -c:v libx264 -profile:v high -preset slow -b:v 14M -minrate 14M -maxrate 14M -bufsize 28M -x264-params nal-hrd=cbr \
  -g 60 -c:a aac -b:a 320k -ar 48000 -ac 2 -af "$AF" -movflags +faststart "$OUT"

SIZE=$(du -m "$OUT" | cut -f1)
echo "Даяр: $OUT ($SIZE МБ)"
ffmpeg -hide_banner -i "$OUT" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | tail -1
[ "$SIZE" -lt 90 ] || echo "ЭСКЕРТҮҮ: файл 90 МБдан чоң — GitHub'га батпайт."

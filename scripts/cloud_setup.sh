#!/bin/bash
# Montazh setup: tools, Python packages, models, ready project folders.
set -e
export DEBIAN_FRONTEND=noninteractive
if ! command -v ffmpeg >/dev/null; then
  apt-get update -y && apt-get install -y ffmpeg fonts-dejavu fonts-liberation
fi
PKGS="faster-whisper numpy soundfile pillow opencv-python-headless mediapipe sherpa-onnx gdown rembg onnxruntime"
python3 -m pip install -q --break-system-packages $PKGS || python3 -m pip install -q $PKGS
python3 -c "from rembg import new_session; new_session('u2net_human_seg')" || true
R=montazh-skills
[ -d "$R" ] || { echo "no $R, skip project setup"; exit 0; }
M="$PWD/$R/work/_models"; mkdir -p "$M"
ASR=sherpa-onnx-zipformer-ru-2024-09-18
GH=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
if [ ! -f "$M/$ASR/tokens.txt" ]; then
  curl -sSL "$GH/$ASR.tar.bz2" | tar xj -C "$M" || echo "ASR model download failed"
fi
YU=https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet
[ -s "$M/yunet.onnx" ] && [ $(stat -c%s "$M/yunet.onnx") -gt 100000 ] || curl -sSL -o "$M/yunet.onnx" "$YU/face_detection_yunet_2023mar.onnx" || true
for s in clean-cut reels-motion-titles expert-split red-collage my-style nurserik-studio-hook editorial-motion nurs-shym-trip clean-premium motion-graphic room-windows cartoon-3d; do
  T="$R/.claude/skills/$s/template"; P="$R/work/$s"
  [ -d "$T" ] || continue
  [ -d "$P" ] || cp -r "$T" "$P"
  (cd "$P" && npm install --silent --no-audit --no-fund) || echo "npm install failed in $s"
  case $s in reels-motion-titles|my-style|clean-cut|room-windows) ;; *) continue;; esac
  mkdir -p "$P/models"
  [ -e "$P/models/$ASR" ] || ln -s "$M/$ASR" "$P/models/$ASR"
  case $s in reels-motion-titles|my-style) [ -e "$P/models/yunet.onnx" ] || ln -s "$M/yunet.onnx" "$P/models/yunet.onnx";; esac
  case $s in reels-motion-titles|my-style) mkdir -p "$P/public/media" "$P/out";; esac
done
PH="$R/.claude/skills/paper-history/setup.sh"
[ -f "$PH" ] && { bash "$PH" || echo "paper-history setup failed"; }
ffmpeg -version | head -1
echo "Montazh environment ready"

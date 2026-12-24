#!/bin/bash
# Орусча үндөн сөздөрдүн убактысы, HuggingFace жок (sherpa-onnx модели GitHub'дан).
# Колдонуу: bash scripts/words_ru.sh <үн.mp3> > media/words.json        (red-collage: [["сөз", башы], ...])
#           bash scripts/words_ru.sh <видео.mp4> --se > media/words.json (nurserik-studio-hook: [["сөз", башы, аягы], ...])
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
M=$(ls -d "$R"/work/_models/sherpa-onnx-zipformer-ru-2024-09-18 "$R"/work/clean-cut/models/sherpa-onnx-zipformer-ru-2024-09-18 2>/dev/null | head -1)
[ -n "$M" ] || { echo "Орусча модель табылган жок (work/_models же work/clean-cut/models)" >&2; exit 1; }
python3 "$R/.claude/skills/clean-cut/template/scripts/transcribe.py" "$1" "$M" \
 | python3 -c "import json,sys; d=json.load(sys.stdin); se='$2'=='--se'; print(json.dumps([[w['w'],w['s']]+([w['e']] if se else []) for w in d['words']],ensure_ascii=False))"

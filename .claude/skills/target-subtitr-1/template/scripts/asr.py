# python3 scripts/asr.py media/voice16.wav large-v3 kk media/words_raw.json "подсказка: редкие слова из текста"
import sys, json, soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=4)
audio,_ = sf.read(sys.argv[1], dtype="float32")
segs,_ = m.transcribe(audio, language=sys.argv[3], word_timestamps=True, vad_filter=True, beam_size=5,
    condition_on_previous_text=False, initial_prompt=(sys.argv[5] if len(sys.argv)>5 else None))
out=[[round(w.start,2),round(w.end,2),w.word.strip()] for s in segs for w in s.words]
json.dump(out,open(sys.argv[4],"w"),ensure_ascii=False); print(len(out),'words')

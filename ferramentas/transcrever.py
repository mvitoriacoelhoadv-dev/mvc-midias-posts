import sys
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
import numpy as np,wave
w=wave.open(sys.argv[1]);aud=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
segs,info=m.transcribe(aud,language="pt",word_timestamps=True)
out=open(sys.argv[2],"w")
for s in segs:
    out.write(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}\n")
    out.write("   W: "+" ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words)+"\n")
    out.flush()

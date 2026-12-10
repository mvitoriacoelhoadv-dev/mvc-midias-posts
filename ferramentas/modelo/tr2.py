import sys,json,numpy as np,wave
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
w=wave.open(sys.argv[1]);aud=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(aud,language="pt",word_timestamps=True,vad_filter=False)
words=[{"w":x.word.strip(),"s":round(x.start,3),"e":round(x.end,3)} for s in segs for x in s.words]
json.dump(words,open(sys.argv[2],"w"),ensure_ascii=False)

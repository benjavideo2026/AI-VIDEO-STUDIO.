import sys,wave,numpy as np
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3)
for f in sys.argv[1:]:
    w=wave.open(f);x=np.frombuffer(w.readframes(10**9),np.int16).astype(np.float32)/32768
    print(f,' '.join(g.text for g in M.transcribe(x,language='es',beam_size=1)[0]),flush=True)

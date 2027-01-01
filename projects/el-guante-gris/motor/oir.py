import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
for g in WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2).transcribe(x,language='es',beam_size=1)[0]:print(round(g.start),g.text)

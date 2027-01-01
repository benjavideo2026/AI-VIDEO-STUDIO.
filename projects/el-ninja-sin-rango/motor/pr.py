from kokoro_onnx import Kokoro
import wave,numpy as np
k=Kokoro('kok.onnx','voices.bin')
for n,t,v,s in(('nona0','Vení, sentate acá conmigo. Te voy a contar algo que no le conté a nadie. Hace muchos años, cuando yo era chiquita como vos, pasó algo increíble.','ef_dora',.85),('gig0','Hace mil años que duermo. Escuché tu voz, y abrí los ojos. Ahora escuchame bien, porque no hay mucho tiempo.','em_alex',.88)):
    x,sr=k.create(t,voice=v,speed=s,lang='es-419');w=wave.open(f'a/p_{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32000).astype(np.int16).tobytes());w.close()

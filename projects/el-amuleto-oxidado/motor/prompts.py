from kokoro_onnx import Kokoro
import wave,numpy as np
k=Kokoro('kok.onnx','voices.bin')
T='¿Sabés qué fue lo más increíble de todo? Que nadie, pero nadie, se lo esperaba. ¡Ni siquiera yo! Y lo que pasó después, me cambió la vida para siempre.'
G='Escuchame bien, hijo. Hay cosas que uno aprende con los años. Esto perteneció a mi padre, y antes, al padre de mi padre. Guardalo cerca del corazón.'
B='¡Mirá lo que trajo este! ¿Eso es todo lo que tenés? ¡Dale, no me hagas reír! Mi dragón te gana con los ojos cerrados.'
L='Esperá un segundo, fijate bien. Acá hay algo raro. Creo que nadie lo vio nunca. ¿Y si es importante?'
for n,t,v,s in(('teo',T,'em_santa',.88),('abuelo',G,'em_alex',.9),('bruno',B,'em_alex',.98),('luna',L,'ef_dora',.95)):
    x,sr=k.create(t,voice=v,speed=s,lang='es-419');w=wave.open(f'a/p_{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(x,-1,1)*32000).astype(np.int16).tobytes());w.close()

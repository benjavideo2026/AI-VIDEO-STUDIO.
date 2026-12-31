"""Envejece la foto y tacha la cara del amigo. Uso: python foto.py <cuadro.jpg>"""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert("RGB");X,Y,W=0,600,1080;H=int(W*.651);im=im.crop((X,Y,X+W,Y+H)).resize((1536,1000),Image.LANCZOS)
a=np.asarray(im).astype(float)/255;g=a@[.3,.59,.11];s=np.stack([g*1.0+.08,g*.86+.06,g*.64+.05],-1);a=np.clip(s*.62+a*np.array([1.05,.95,.72])*.42,0,1);rng=np.random.default_rng(3)
yy,xx=np.mgrid[0:1000,0:1536];r=np.hypot((xx-768)/768,(yy-500)/500);a*=(1-.28*np.clip(r-.6,0,1))[...,None];a+=rng.normal(0,.018,a.shape[:2])[...,None]
im=Image.fromarray((np.clip(a,0,1)*255).astype("uint8"));d=ImageDraw.Draw(im);cx,cy=float(sys.argv[2])*1536,float(sys.argv[3])*1000
for k in range(26):
    t=rng.uniform(0,np.pi);l=rng.uniform(60,92);o=rng.normal(0,13,2);p=[(cx+o[0]+np.cos(t+.9*u)*l*u,cy+o[1]+np.sin(t+.9*u)*l*u*1.15) for u in np.linspace(-1,1,14)];d.line(p,fill=(246,238,218) if k%4 else (60,44,34),width=int(rng.integers(7,15)))
for q in[[(1130,0),(1075,310),(1100,640),(1040,1000)]]:d.line(q,fill=(240,228,200),width=5)
im.filter(ImageFilter.GaussianBlur(.6)).save("foto.jpg",quality=92)

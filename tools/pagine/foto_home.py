"""Foto della Home: le tre di Catania scelte da Francesco (29 dicembre 2026). Sorgenti fuori dal repo.
Uso: python3 tools/pagine/foto_home.py <via> <porto> <elefante> <mercato>"""
import sys,os
from PIL import Image,ImageOps
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site','img')
def f(p,n,box=None,m=(1300,1600)):
    i=ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    if box: w,h=i.size;i=i.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    i.thumbnail(m,Image.LANCZOS);i.save(os.path.join(O,n),quality=82,method=6);print(n,i.size)
v,p,e,m=sys.argv[1:]
f(v,'home-via.webp');f(p,'home-porto.webp');f(e,'home-elefante.webp');f(m,'home-mercato.webp')
f(p,'esp/t-catania.webp',(0.0,.4,.45,1))  # Catania in barca: il porto turistico

"""La montagna del Catalogo fatta di luci (versione C): stessa geometria di spaccato.svg, cosi' i punti dei tour restano al loro posto. Scrive site/img/montagna.json"""
import subprocess,json,io,colorsys
from PIL import Image
im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w','2400','-h','1200','site/img/spaccato.svg'],capture_output=True,check=True).stdout)).convert('RGBA')
# tipi: 0 neve 1 roccia 2 bosco 3 campagna 4 costa 5 mare 6 lava 7 finestre 8 colline lontane
o=[];P=13;r=0;y=0
while y<1200:
    x=P/2 if r%2 else 0
    while x<2400:
        R,G,B,A=im.getpixel((min(2399,int(x)),y));t=None
        if A>90 and y>240 and not(2030<x<2200 and 570<y<660) and not(1820<x<2100 and 280<y<560 and R>240):
            h,s,v=colorsys.rgb_to_hsv(R/255,G/255,B/255);h*=360
            if R>190 and G<200 and B<110 and s>.6 and 240<y<545 and 1200<x<1310: t=6
            elif R>235 and G>235 and B>230: t=0 if 240<y<440 and 1140<x<1410 else None
            elif y>960 and h>160 and h<210 and s>.25: t=5
            elif A<200 or (110<h<170 and s<.2 and v>.6): t=8
            elif 800<y<965 and ((980<x<1130)or(1328<x<1416)or(265<x<395)) and (R>150): t=7
            elif h<30 and v<.5: t=1
            elif 60<h<170: t=2 if v<.42 else 3
            elif 30<=h<=60: t=4
            else: t=4
        if t is not None: o.append([round(x),y,t])
        x+=P
    y+=round(P*.866);r+=1
json.dump(o,open('site/img/montagna.json','w'),separators=(',',':'));print(len(o))

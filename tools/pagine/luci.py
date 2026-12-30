"""Punti luce della mappa di Sicilia (versione C). Contorno: Natural Earth 1:10m, pubblico dominio. Scrive site/img/sicilia.json"""
import json,math
P=json.load(open('tools/pagine/dati/sicilia-contorno.json'))
W,E,N,S=12.3,15.72,38.62,36.6;K=math.cos(math.radians(37.6));LARG=(E-W)*K;ALT=N-S
xy=lambda lo,la:((lo-W)*K/LARG,(N-la)/ALT)
CITTA=[(13.36,38.11,1,.16),(15.087,37.503,1,.15),(15.55,38.19,.7,.1),(15.28,37.07,.6,.1),(12.52,38.0,.5,.09),(12.44,37.8,.45,.09),(13.58,37.31,.5,.09),(14.72,36.92,.55,.11),(14.06,37.49,.4,.08),(14.25,37.07,.45,.08),(14.28,37.57,.35,.07),(12.84,37.65,.3,.07),(15.29,37.85,.35,.07)]
def dentro(x,y,r):
    c=False;j=len(r)-1
    for i in range(len(r)):
        (a,b),(d,e)=r[i],r[j]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
        j=i
    return c
if __name__=='__main__':
    o=[];p=.0335;r=0;la=N
    while la>S:
        lo=W+(p/K/2 if r%2 else 0)
        while lo<E:
            if any(dentro(lo,la,g) for g in P):
                l=.16+sum(f*math.exp(-(((lo-a)*K)**2+(la-b)**2)/(2*s*s)) for a,b,f,s in CITTA)
                e=math.exp(-(((lo-14.994)*K)**2+(la-37.751)**2)/(2*.075**2))
                x,y=xy(lo,la);o.append([round(x*1000),round(y*1000),round(min(1,l)*100),round(e*100)])
            lo+=p/K
        la-=p*.866;r+=1
    json.dump({'r':round(LARG/ALT,4),'p':o},open('site/img/sicilia.json','w'),separators=(',',':'));print(len(o),LARG/ALT)

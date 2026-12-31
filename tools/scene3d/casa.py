from lib import *
def coppo(): return mat('coppo','#c9764a',.88,.5,22,.16,vc=True)
def casa(per='#3f6b5d',intonaco='#ecd2a4',luce=0,ap=165,fiori=True,x0=0,y0=0,spoglia=False):
    """casa siciliana 8x5, due piani, terrazza a destra. Fronte verso -y"""
    I=mat('intonaco'+intonaco,intonaco,.92,.6,7,.13);P=mat('pietra','#d9c6a1',.9,.8,9,.18);m=Mt();fe=m['ferro'];t=.32
    W1,Dp,H1,H2=7.2,5,3.1,2.8;Wa=4.7                      # corpo basso largo, corpo alto a sinistra
    a=1.0
    muro((x0,y0,0),0,W1,H1,t,[(1.75,0.02,1.25,2.45,'a'),(4.05,.95,1.0,1.4,'r'),(5.65,.95,1.0,1.4,'r')],I)
    muro((x0,y0+Dp,0),0,W1,H1,t,[],I);muro((x0+.0,y0,0),0,Dp,H1,t,[(1.9,1,1,1.4,'r')],I,math.pi/2);muro((x0+W1,y0,0),0,Dp,H1,t,[(1.9,1,1,1.4,'r')],I,math.pi/2)
    box((x0+W1/2,y0+Dp/2,H1-.05),(W1+.25,Dp+.25,.16),P,.03)
    muro((x0,y0,H1+.1),0,Wa,H2,t,[(.55,.55,1.0,1.5,'r'),(2.55,.02,1.1,2.2,'r')],I);muro((x0,y0+Dp,H1+.1),0,Wa,H2,t,[],I);muro((x0,y0,H1+.1),0,Dp,H2,t,[(2,.7,1,1.4,'r')],I,math.pi/2);muro((x0+Wa,y0,H1+.1),0,Dp,H2,t,[(1.7,.02,1.1,2.2,'r')],I,math.pi/2)
    # portale e cornici in pietra
    ar=[(x0+1.75+.625+.72*math.cos(q),y0-.17,1.845+.72*math.sin(q)) for q in np.linspace(0,math.pi,20)];tubo([(x0+1.655,y0-.17,0)]+ar[::-1]+[(x0+3.095,y0-.17,0)],.095,P,res=1)
    box((x0+2.375,y0-.17,2.48),(.26,.24,.32),P,.02)
    leg=mat('porta','#2f5d57',.5,.3,12,.15);box((x0+2.375,y0+.04,.02),(1.2,.06,2.4),leg if not luce else leg,.004)
    for i in(-1,1):
        for z,h in((.25,.75),(1.15,.7)): box((x0+2.375+i*.3,y0,z),(.42,.05,h),leg,.02)
    sfera((x0+2.45,y0-.05,1.1),.035,mat('ottone','#c79a3f',.25,met=1,var=0))
    for x in(4.05,5.65): 
        finestra(x0+x,y0,.95,1.0,1.4,per=per,ap=ap,luce=luce);box((x0+x+.5,y0-.2,.86),(1.25,.24,.09),P,.02);box((x0+x+.5,y0-.17,2.35),(1.25,.1,.14),P,.02)
    z=H1+.1;finestra(x0+.55,y0,z+.55,1,1.5,per=per,ap=ap,luce=luce);box((x0+1.05,y0-.2,z+.46),(1.25,.24,.09),P,.02);box((x0+1.05,y0-.17,z+2.05),(1.25,.1,.14),P,.02)
    finestra(x0+2.55,y0,z+.02,1.1,2.2,per=per,ap=ap,luce=luce);box((x0+3.1,y0-.17,z+2.22),(1.35,.1,.14),P,.02)
    # balcone
    box((x0+3.1,y0-.62,z-.02),(1.9,.95,.11),P,.03)
    for q in(2.4,3.1,3.8): box((x0+q,y0-.42,z-.26),(.13,.5,.25),P,.05)
    ringhiera([(x0+2.2,y0-.15),(x0+2.2,y0-1.02),(x0+4.0,y0-1.02),(x0+4.0,y0-.15)],z+.09,.95,fe,.115)
    # finestra laterale destra bassa + porta terrazza
    for (yy,zz,w,h,X) in((1.9,1,1,1.4,W1),(1.7,z+.02,1.1,2.2,Wa)):
        vm=mat('vetro_l' if luce else 'vetro','#ffd79a' if luce else '#8fa9ad',.12,var=0,em=luce,emc='#ffb765');box((x0+X-.08,y0+yy+w/2,zz),(.012,w,h),vm,0)
        f=mat('infisso','#efe6d4',.6,.1,20,.05)
        for q in(.025,w/2,w-.025): box((x0+X-.05,y0+yy+q,zz),(.05,.05,h),f,.004)
        for q in(0,h*.6,h-.05): box((x0+X-.05,y0+yy+w/2,zz+q),(.05,w,.05),f,.004)
        pm=mat('per'+per,per,.55,.15,20,.12)
        if ap:
            persiana((x0+X+.19,y0+yy,zz),w/2,h,pm,-math.pi/2,-6 if ap else 90);persiana((x0+X+.19,y0+yy+w,zz),w/2,h,pm,math.pi/2,6)
        else: persiana((x0+X+.17,y0+yy,zz),w,h,pm,math.pi/2,0)
    for (yy,zz,w,h) in((1.9,1,1,1.4),(2,z+.7,1,1.4)):
        pm=mat('per'+per,per,.55,.15,20,.12);persiana((x0-.2,y0+yy,zz),w/2,h,pm,math.pi/2,0);persiana((x0-.2,y0+yy+w/2,zz),w/2,h,pm,math.pi/2,0);box((x0-.2,y0+yy+w/2,zz-.09),(.2,w+.25,.09),P,.02)
    # tetto a due falde sul corpo alto
    zt=z+H2;sp=.38;alt=1.05;c=coppo();mez=Dp/2+sp;sl=math.hypot(mez,alt)
    for s in(-1,1):
        y=y0+Dp/2+s*mez;tegole((x0-sp if s<0 else x0+Wa+sp,y,zt),(1 if s<0 else -1,0,0),(0,-s*mez,alt),Wa+2*sp,sl,c)
        v=[(x0-sp+.05,y,zt-.03),(x0+Wa+sp-.05,y,zt-.03),(x0+Wa+sp-.05,y0+Dp/2,zt+alt-.03),(x0-sp+.05,y0+Dp/2,zt+alt-.03)];o=mesh('sot',v,[(0,1,2,3)],m['legno']);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.07
    tegole((x0-sp,y0+Dp/2-.12,zt+alt-.02),(0,1,.0001),(1,0,0),.12,Wa+2*sp,c,r=.13)
    for X in(x0,x0+Wa): mesh('tim',[(X-t/2,y0-.16,zt),(X-t/2,y0+Dp+.16,zt),(X-t/2,y0+Dp/2,zt+alt*.93),(X+t/2,y0-.16,zt),(X+t/2,y0+Dp+.16,zt),(X+t/2,y0+Dp/2,zt+alt*.93)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],I)
    box((x0+.9,y0+3.6,zt+.3),(.5,.5,1.25),I,.02);box((x0+.9,y0+3.6,zt+1.55),(.64,.64,.1),P,.02)
    # parapetto terrazza
    for i,(cx,cy,sx,sy) in enumerate(((x0+(Wa+W1)/2+.1,y0,W1-Wa-.4,.2),(x0+(Wa+W1)/2+.1,y0+Dp,W1-Wa-.4,.2),(x0+W1,y0+Dp/2,.2,Dp+.2))): box((cx,cy,H1+.1),(sx,sy,.55),I,.02);box((cx,cy,H1+.65+i*.004),(sx+(.28 if i<2 else .08),sy+.08,.07),P,.02)
    if not spoglia:
        for q in(2.35,3.85): vaso((x0+q,y0-.8,z+.09),.75,'boug' if q>3 else 'verde',.28)
        for i,q in enumerate((W1-.05,W1-.05,5.6)): vaso((x0+q-.0,y0+(1.0,3.6,.02)[i],H1+.72),.8,('verde','boug','verde')[i],.3)
    if fiori: buganvillea([(x0+.25,y0-.32,0),(x0+.3,y0-.36,1.2),(x0+.45,y0-.38,2.2),(x0+.9,y0-.42,2.85),(x0+1.7,y0-.42,2.95),(x0+2.3,y0-.42,2.9)],6800,.3)
    return z

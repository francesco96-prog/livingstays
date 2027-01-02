from cose import *
nome,q,sp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);pulisci();m=Mt();F=f'o/{nome}.png';os.makedirs('o',exist_ok=True)
G1=[(.0,'#f1e2cb'),(.10,'#dfe2d8'),(.28,'#a5cadb'),(.8,'#5f9cc4')];G2=[(.0,'#f0a26c'),(.07,'#e29a86'),(.18,'#a886a3'),(.42,'#566c9c'),(.9,'#2c3f6d')];G3=[(.0,'#f7b06c'),(.08,'#f3bd92'),(.22,'#cbb3bd'),(.55,'#7f9cc0')]
LA=lambda:mat('lastre','#dccba8',.85,.5,12,.12,vc=True)
def base(col='#b7a26c',x0=-3.2,x1=11,y0=-4.5,y1=6.2,h=.45):
    box(((x0+x1)/2,(y0+y1)/2,-h),(x1-x0,y1-y0,h),mat('suolo'+col,col,1,1.2,4,.25),.12)
def giardino():
    lastre(-1.2,-3.6,8.8,-.2,0,LA());limone((-1.9,-1.4,0));limone((10,-2.4,0),1.8,.65);ulivo((9.6,2.8,0));cipresso((-2.4,3.4,0),5);cipresso((-1.9,5.2,0),4.2)
    vaso((1.35,-.62,.05),1.3,'limo',.4);vaso((3.45,-.62,.05),1.3,'limo',.4);E=np.stack([NR.uniform(-3.1,10.9,16000),NR.uniform(-4.4,6.1,16000),np.zeros(16000)],1);E=E[~((E[:,0]>-1.3)&(E[:,0]<8.9)&(E[:,1]>-3.7)&(E[:,1]<5.1))];erba(E,m['verde'],.13)
def cam_fasi(): camera((14.8,-15.6,8.6),(3.95,.5,1.85),36)
if nome.startswith('fase'):
    n=int(nome[4])
    if n==1:
        casa(luce=0,ap=0,fiori=False,spoglia=True,intonaco='#cdb58a',per='#7d7a63');base('#a8925f')
        E=np.stack([NR.uniform(-3.1,10.9,5200),NR.uniform(-4.4,6.1,5200),np.zeros(5200)],1);E=E[~((E[:,0]>-.2)&(E[:,0]<7.4)&(E[:,1]>-.3)&(E[:,1]<5.1))];erba(E,mat('secca','#a89552',.9,vc=True,var=0),.2)
        ulivo((9.6,2.8,0),2.4,.9,4200);cipresso((-2.4,3.4,0),5);cipresso((-1.9,5.2,0),4.2)
        gi=mat('giallo','#e0a92e',.35,var=0);box((5.3,-2.7,0),(.55,.38,.04),gi,.01);box((5.3,-2.7,.04),(.42,.30,.006),m['bianco'],.001);treppiede((6.6,-2.6,0),.8,.95);tubo([(1.0,-1.7,.03),(4.2,-1.7,.03)],.018,gi);cil((4.32,-1.7,0),.11,.07,gi,24)
        mondo(38,-42,.30,sole=3.6,colsole='#ffeccf')
    if n==2:
        casa(luce=0,fiori=False);giardino();w=mat('gesso','#f7f3ea',.95,.15,30,.02);cu=mat('cartone','#e9dcc0',.95,.2,30,.04)
        for o in D.objects:
            if hasattr(o.data,'materials'):
                k=[x.name for x in o.data.materials if x];o.data.materials.clear();o.data.materials.append(cu if any(s in a for a in k for s in('coppo','per#','porta','legno')) else w)
        base('#1d4a57');b=mat('blu','#1d4a57',.9,.1,30,.04)
        for o in D.objects:
            if o.name.startswith('b') and abs(o.location.z+.225)<.01 and o.dimensions.x>13:o.data.materials.clear();o.data.materials.append(b)
        li=mat('riga','#cfe3e4',.9,var=0)
        for x in np.arange(-3,11,.75): box((x,.85,0),(.012,10.6,.004),li,0)
        for y in np.arange(-4,6.2,.75): box((3.9,y,0),(14.1,.012,.004),li,0)
        mondo(42,-42,.32,sole=3.4,colsole='#fff3e2')
    if n==3:
        casa(luce=0);base();giardino();treppiede((3.1,-3.0,.05),.35,1.15);softbox((6.7,-2.9,.05),-.5,4,1.1);scala((7.9,-1.1,.05),1.3,2.1)
        lg=mat('cassa','#c9a067',.7,.4,14,.2)
        for x,y,z,s in((-.3,-2.4,.05,.62),(.45,-2.55,.05,.52),(-.22,-2.42,.67,.44)): box((x,y,z),(s,s,s*.85),lg,.02)
        for i in range(5): box((.47,-2.55,.5+i*.055),(.42,.32,.05),mat('tela%d'%(i%2),('#f5efe3','#2f6360')[i%2],.95,.3,50,.05),.022)
        mondo(34,-42,.28,sole=4.2)
    if n==4:
        SP=nome.endswith('spenta');_p=punto;punto=(lambda *a,**k:None) if SP else _p
        casa(luce=0 if SP else 5);base();giardino();lucine((-1.9,-1.4,2.3),(3.8,-3.4,2.7),16,.4,0 if SP else 60);lucine((3.8,-3.4,2.7),(9.8,-2.4,2.3),16,.4,0 if SP else 60);tubo([(3.8,-3.4,0),(3.8,-3.4,2.7)],.025,m['ferro']);tavolo((6.2,-2.2,.05),.55,sedie=4,tov=m['stoffa']);bottiglia((6.1,-2.1,.84));[calici((6.2+math.cos(a)*.3,-2.2+math.sin(a)*.3,.83)) for a in(0,1.6,3.1,4.7)];punto((6.2,-2.2,2.1),45);punto((2.4,-.9,2.3),60);punto((3.1,-.7,5.0),40);auto((-1.4,-3.2,.0),.35);valigia((1.9,-1.2,.05),'#b8512f',1,.3);valigia((2.35,-1.5,.05),'#2f6360',.85,-.2)
        mondo(6,-50,.55,sole=.8,colsole='#ff9f62',amb='#7f9cc4')
    cam_fasi();rendi(F,1800,1320,sp,trasp=True,q=q,esp=(.1,-.1,.0,.25)[n-1])
VAR=nome.split('_')[1] if '_' in nome else ''   # spac_giorno, spac_sera (luci accese), spac_spenta (sera, luci spente), spac_anim1..6 (la stanza che cambia, fotogramma per fotogramma)
ANIM=int(VAR[4]) if VAR.startswith('anim') else 0
PRE,POST,GA=[],[],[]                            # gruppi che spariscono, che arrivano, che si spostano
def solo(quando,fn,ri=0,da=(0,0,.5)):
    """quando: 'pre' (prima di noi) o 'post' (con noi). Nelle immagini ferme si vede solo il post; nelle animazioni si tengono tutti e due."""
    if not ANIM:
        if quando=='post': fn()
        return
    a=set(D.objects);fn();C.view_layer.update();n=[o for o in set(D.objects)-a if o.parent is None];tutti=[o for o in set(D.objects)-a if getattr(o,'data',None)]
    v=[o.matrix_world@Vector(b) for o in tutti for b in o.bound_box];piv=Vector([(min(x[i] for x in v)+max(x[i] for x in v))/2 for i in range(2)]+[min(x[2] for x in v)])
    e=D.objects.new('piv',None);C.scene.collection.objects.link(e);e.location=piv;C.view_layer.update()
    for o in n: o.parent=e;o.matrix_parent_inverse=e.matrix_world.inverted()
    (PRE if quando=='pre' else POST).append((e,piv.copy(),ri,Vector(da)))
if nome.startswith('spac'):
    OFF=VAR=='spenta';SE=VAR in('sera','spenta');_la=lampada;lampada=lambda c,h=1.55,e=8,**k:_la(c,h,0 if OFF else e*(1.5 if SE else 1),**k);RP=random.Random(8)
    I=mat('intonaco#ecd2a4','#ecd2a4',.92,.6,7,.13);P=mat('pietra','#d9c6a1',.9,.8,9,.18);t=.22;L=11.4;dp=3.7;h=2.9
    cols=['#efe2c8','#d3ded6','#e9c9ab','#dfe3e6','#efdcb0','#cfdcd6'];X=[0,3.8,7.6,11.4]
    for r in(0,1):
        z=r*(h+.2)
        box((L/2,dp/2,z-.2),(L+.5,dp+.3,.2),P,.03)
        for i in range(3):
            c=cols[r*3+i];w=mat('par'+c,c,.95,.25,10,.05);cx=(X[i]+X[i+1])/2;W=3.8;fin=[(1.35,.85,1.1,1.45,'r')] if (r,i) not in((1,1),(1,2)) else [];muro((X[i],dp,z),0,W,h,t,fin,w)
            if fin:
                finestra(X[i]+1.35,dp+.05,z+.85,1.1,1.45,per=None,ap=None);tt=mat('tenda','#fbf6ec',.95,.3,40,.03)
                for s in(-1,1):
                    pt=[(X[i]+1.9+s*(.62+.30*u),dp-.18+.045*math.sin(u*28),0) for u in np.linspace(0,1,40)];V=[(a,b,z+.25) for a,b,_ in pt]+[(a,b,z+2.55) for a,b,_ in pt];mesh('te',V,[(k,k+1,41+k,40+k) for k in range(39)],tt,sm=True)
                tubo([(X[i]+.85,dp-.18,z+2.57),(X[i]+2.95,dp-.18,z+2.57)],.018,m['legno'])
            fl=mat('pav%d%d'%(r,i),('#b98a5c','#c9b48f','#a87850','#b98a5c','#d9cdb6','#a87850')[r*3+i],.45,.2,10,.12,vc=True);lastre(X[i]+.05,.02,X[i+1]-.05,dp-.1,z-.02,fl,.5 if i!=1 else .42,.03,.012)
            box((cx,dp-.13,z),(W-.2,.03,.13),m['bianco'],.005)
        for x in X: box((x,dp/2,z),(t,dp+.02,h),I if x in(0,L) else mat('tram','#efe2c8',.95,.2,10,.04),.01)
    zt=2*(h+.2);box((L/2,dp/2,zt-.2),(L+.6,dp+.5,.2),P,.03);c=coppo();mz=dp/2+.35;al=1.15;sl=math.hypot(mz,al)
    tegole((-.45,dp/2-mz,zt),(1,0,0),(0,mz,al),L+.9,sl,c);tegole((-.45,dp/2-.12,zt+al),(0,1,.0001),(1,0,0),.12,L+.9,c,r=.13)
    mesh('ti',[(-.1,-.2,zt),(-.1,dp+.2,zt),(-.1,dp/2,zt+al),(L+.1,-.2,zt),(L+.1,dp+.2,zt),(L+.1,dp/2,zt+al),],[(0,1,2),(3,5,4),(1,4,5,2)],I);box((2.6,dp/2+.5,zt+.4),(.55,.55,1.2),I,.02);box((2.6,dp/2+.5,zt+1.6),(.7,.7,.1),P,.02)
    pt=mat('petrolio','#2c6067',.8,.3,40,.07);sn=mat('senape','#cf9a34',.85,.3,40,.07);tc=mat('terrac','#b8593a',.85,.3,40,.08);bn=m['bianco'];lg=m['legno'];f=m['ferro']
    def quadro(x,z,w,hh,col,y=dp-.13): box((x,y,z),(w,.035,hh),lg,.005);box((x,y-.022,z+.04),(w-.08,.01,hh-.08),mat('q'+col,col,.8,.2,5,.25),0)
    def tappeto(x,y,z,w,d,col): box((x,y,z+.012),(w,d,.02),mat('tap'+col,col,1,.6,60,.12),.008);box((x,y,z+.014),(w-.25,d-.25,.021),mat('tap2'+col,'#f0e4cb',1,.6,60,.08),.008)
    def cassa(c,s,rz=0): box(c,(s,s*.85,s*.85),mat('cassa','#c9a067',.7,.4,14,.2),.02,rot=(0,0,rz))
    def divano(x,y,z,w,mt):
        box((x,y,z+.12),(w,.85,.3),mt,.06);box((x,y+.36,z+.3),(w,.2,.55),mt,.08)
        for s in(-1,1): box((x+s*(w/2-.09),y,z+.12),(.18,.86,.52),mt,.07)
        for s in(-1,1): box((x+s*(w-.36)/4,y-.04,z+.40),((w-.4)/2,.66,.15),mt,.06)
        solo('post',lambda:box((x-w*.28,y+.18,z+.55),(.42,.15,.4),bn,.06,rot=(-.25,.05,.1)),.25);solo('post',lambda:box((x+w*.27,y+.18,z+.55),(.42,.15,.4),sn,.06,rot=(-.25,-.05,-.1)),.33)
        solo('pre',lambda:box((x-w*.62,y-1.5,z+.0),(.42,.40,.15),bn,.06,rot=(.0,.12,.6)),.1);solo('pre',lambda:box((x+w*.1,y+.05,z+.56),(.42,.15,.4),sn,.06,rot=(-1.2,.3,.7)),.14);solo('pre',lambda:cassa((x+w*.62,y-1.75,z),.55,.2),.1);solo('pre',lambda:cassa((x+w*.60,y-1.72,z+.47),.4,-.25),.0)
    # 1 annunci e foto: salotto con set fotografico (piano alto, sinistra)
    z=h+.2;tappeto(1.9,1.6,z,2.4,1.7,'#2c6067');divano(1.75,2.75,z,2.0,pt);tavolo((1.9,1.55,z),.38,.4);vaso((1.9,1.55,z+.43),.42,'limo',.3);solo('post',lambda:treppiede((3.05,.62,z),2.55+math.pi,1.0),.45,(.9,0,0));solo('post',lambda:softbox((.62,.75,z),.75,0 if OFF else 5,.95),.35,(-.9,0,0));lampada((3.35,2.9,z),1.6,5)
    # 2 prezzi: studio col grafico
    box((5.7,3.0,z),(2.0,.05,.0001),lg,0);box((5.7,2.45,z+.72),(2.0,.8,.05),lg,.012);[box((5.7+s*.9,2.45+u*.32,z),(.06,.06,.72),lg,.008) for s in(-1,1) for u in(-1,1)]
    box((5.55,2.35,z+.77),(.56,.38,.02),mat('allum','#c9ccce',.3,met=.8,var=0),.008);box((5.55,2.56,z+.78),(.56,.02,.37),mat('allum','#c9ccce',.3,met=.8,var=0),.008,rot=(-.22,0,0));box((5.55,2.545,z+.80),(.51,.006,.32),mat('scherm','#fff3d6',.4,var=0,em=1.3),0,rot=(-.22,0,0))
    box((5.7,dp-.15,z+1.38),(2.35,.05,1.12),bn,.01)
    for i,v in enumerate((.18,.24,.33,.46,.62,.80,.86,.70,.50,.34,.22,.28)): (solo('pre',lambda:box((4.72+i*.178,dp-.20,z+1.45),(.115,.05,.20+.05*(i%3==1)),mat('grigio','#aaa69c',.9,.2,20,.05),.008),.02*i,(0,0,0)),solo('post',lambda:box((4.72+i*.178,dp-.20,z+1.45),(.115,.05,v),tc if 4<=i<=7 else (sn if 3<=i<=8 else pt),.008),.12+.035*i,(0,0,0)))
    sedia((5.6,1.65,z),0,'#cf9a34');lampada((7.05,2.85,z),1.5,4);calici((6.25,2.35,z+.77));tappeto(5.7,1.55,z,1.9,1.3,'#cf9a34')
    # 3 ospiti: ingresso con porta, chiave, valigie
    leg=mat('porta','#2f5d57',.5,.3,12,.15);box((9.5,dp-.12,z),(1.25,.10,2.3),lg,.01);box((9.5,dp-.18,z+.02),(1.08,.07,2.2),leg,.01);[box((9.5+a*.25,dp-.225,z+b),(.36,.03,g),leg,.015) for a in(-1,1) for b,g in((.2,.75),(1.1,.95))];sfera((9.92,dp-.27,z+1.05),.04,mat('ottone','#c79a3f',.25,met=1,var=0))
    tappeto(9.5,2.35,z,1.5,.9,'#b8593a');solo('post',lambda:valigia((10.35,2.2,z),'#b8593a',1.05,.25),.1,(0,-1.5,0));solo('post',lambda:valigia((10.75,1.75,z),'#cf9a34',.8,-.2),.25,(0,-1.5,0));solo('pre',lambda:[box((9.3+a,2.3+b,z+.03+k*.004),(.24,.33,.004),(bn,sn,bn)[k%3],0,rot=(0,0,g)) for k,(a,b,g) in enumerate(((0,0,.3),(.35,-.3,-.5),(-.25,-.35,1.2),(.1,-.55,.1)))],.0);box((8.3,3.2,z+.78),(.9,.38,.05),lg,.01);[box((8.3+s*.38,3.2,z),(.05,.05,.78),lg,.006) for s in(-1,1)];vaso((8.12,3.2,z+.83),.5,'boug',.35);box((8.52,3.15,z+.83),(.12,.02,.24),mat('fot','#1c1b1a',.4,var=0),.01,rot=(-.2,0,.2));box((8.52,3.136,z+.835),(.105,.004,.22),mat('scherm','#fff3d6',.4,var=0,em=1.3),0,rot=(-.2,0,.2));quadro(8.3,z+1.5,.62,.8,'#c98a5a');lampada((10.95,3.05,z),1.6,5)
    ot=mat('ottone','#c79a3f',.25,met=1,var=0);box((10.62,dp-.14,z+1.42),(.62,.04,.09),lg,.01)
    def _ch(i): tubo([(10.42+i*.2,dp-.19,z+1.40),(10.42+i*.2,dp-.19,z+1.18)],.012,ot);tubo([(10.42+i*.2+.045*math.cos(a),dp-.19,z+1.42+.045*math.sin(a)) for a in np.linspace(0,6.28,14)],.009,ot)
    for i in range(3): solo('post',lambda:_ch(i),.45+.1*i)
    # 4 pulizie e biancheria: camera
    z=0;box((1.75,2.2,z+.14),(1.75,2.2,.2),lg,.02);box((1.75,2.15,z+.32),(1.66,2.1,.26),bn,.08);
    TELI=[]
    if ANIM==4:
        g=60;U,Vv=np.meshgrid(np.linspace(0,1,g),np.linspace(0,1,g));on=np.sin(U*9+Vv*7)*.05+np.sin(U*17-Vv*13+1)*.035+np.sin(U*5+Vv*21+2)*.03
        def telo(x0,y0,w,d,zz,m,gi,fin):
            Z=zz+on*1.3+.06;X_=x0+U*w;Y_=y0+Vv*d;a=math.cos(gi);b=math.sin(gi);cx,cy=x0+w/2,y0+d/2;X2=cx+(X_-cx)*a-(Y_-cy)*b;Y2=cy+(X_-cx)*b+(Y_-cy)*a;fu=np.maximum(np.maximum(.86-X2,X2-2.64),np.maximum(1.08-Y2,0));Z=np.where(fu>0,np.maximum(Z-fu*2.4,.05+on*.5+.03),Z);i=np.arange(g*g).reshape(g,g);F_=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);V0=np.stack([X2.ravel(),Y2.ravel(),Z.ravel()],1)
            fx0,fy0,fw,fd,fz=fin;e=np.minimum(np.minimum(U,1-U)*fw,np.minimum(Vv*fd,9));V1=np.stack([(fx0+U*fw).ravel(),(fy0+Vv*fd).ravel(),(fz-np.exp(-e/.045)*.19).ravel()],1)
            o=mesh('telo',V0,F_,m,sm=True);s_=o.modifiers.new('s','SOLIDIFY');s_.thickness=.03;TELI.append((o,V0,V1))
        telo(1.15,.85,1.75,1.5,z+.60,mat('coperta','#f1e6d0',.95,.7,30,.07),.35,(.845,1.0,1.81,1.5,z+.64));telo(.75,.75,1.1,.8,z+.66,pt,-.5,(.825,.99,1.85,.62,z+.672))
    else: box((1.75,1.75,z+.42),(1.78,1.5,.20),mat('coperta','#f1e6d0',.95,.7,30,.07),.08);box((1.75,1.3,z+.46),(1.82,.62,.19),pt,.07)
    box((1.75,3.35,z+.1),(1.9,.12,1.2),pt,.05);GUANC=[box((1.75+s*.42,2.95,z+.60),(.62,.38,.18),bn,.08,rot=(.35,0,0)) for s in(-1,1)];zl=z
    for i in range(3): solo('post',lambda:box((1.35+0,1.25,z+.65+i*.07),(.46,.34,.065),(bn,mat('salv','#e3c9a6',.95,.7,60,.06),bn)[i],.03),.5+.09*i,(0,0,.7))
    lathe((3.15,1.0,z),[(0,.02),(.2,.02),(.27,.42),(.25,.42),(.19,.05)],mat('vimini','#c39a5e',.9,1.6,40,.3));[sfera((3.15+a,1.0+b,z+.42),.15,bn,(1,1,.6),2) for a,b in((-.06,0),(.07,.05),(0,-.08))]
    box((.48,3.2,z),(.42,.4,.5),lg,.015);lampada((.48,3.2,z+.5),.42,5);box((3.05,3.2,z),(.42,.4,.5),lg,.015);vaso((3.05,3.2,z+.5),.5,'oliv',.4)
    # 5 manutenzione: cucina con cassetta e scala
    mob=mat('mobile','#3b6d66',.55,.15,20,.07);box((5.7,3.2,z),(3.2,.62,.88),mob,.01);box((5.7,3.18,z+.88),(3.26,.68,.05),mat('top','#efe6d6',.3,.1,6,.08),.01)
    ANTE=[box((4.42+i*.64,2.88,z+.08),(.58,.02,.74),mob,.008) for i in range(5)];ANTA=ANTE[2]
    for i in range(5): sfera((4.42+i*.64,2.855,z+.72),.018,ot,sub=2)
    pi=mat('maiol','#ffffff',.2,var=.02,vc=True,sc=3)
    for i in range(15):
        for j in range(4):
            o=box((4.24+i*.21,dp-.125,z+.95+j*.21),(.2,.02,.2),pi,.004);cc=[(.93,.89,.80),(.16,.38,.42),(.93,.89,.80),(.76,.36,.18)][(i+2*j)%4];a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',[*cc,1]*8)
            if (i,j) in((5,2),(6,2),(6,1),(9,0),(9,1),(1,1),(12,2)): GA.append((o,o.location.copy(),.05+.05*i))
    box((5.9,3.15,z+.925),(.55,.42,.02),mat('allum','#c9ccce',.3,met=.8,var=0),.01);tubo([(5.9,3.4,z+.93),(5.9,3.4,z+1.22),(5.9,3.28,z+1.28),(5.9,3.18,z+1.2)],.014,mat('allum','#c9ccce',.3,met=.8,var=0));vaso((4.6,3.2,z+.93),.45,'limo',.3);[sfera((6.6+a,3.15+b,z+.99),.05,m['lim'],(1.2,1,1),2) for a,b in((0,0),(.1,.03),(.04,-.09),(.05,.02))];
    solo('post',lambda:scala((6.75,1.65,z),1.1,1.75),.05,(.9,0,0));solo('pre',lambda:cil((5.72,1.55,z+.014),.5,.006,mat('acqua','#9fc3c8',.03,var=0),40),.25,(0,0,0));solo('pre',lambda:cil((6.05,1.85,z+.019),.28,.006,mat('acqua','#9fc3c8',.03,var=0),32),.2,(0,0,0))
    ro=mat('cassett','#b83a24',.4,.1,20,.06);
    def _ca(): box((4.9,1.5,z),(.62,.3,.26),ro,.02);box((4.9,1.5,z+.26),(.64,.32,.05),ro,.02);tubo([(4.72,1.5,z+.3),(4.72,1.5,z+.42),(5.08,1.5,z+.42),(5.08,1.5,z+.3)],.018,f);tubo([(5.4,1.15,z+.03),(5.75,1.3,z+.03)],.02,mat('allum','#c9ccce',.3,met=.8,var=0));tubo([(5.55,1.0,z+.03),(5.85,1.05,z+.03)],.026,sn)
    solo('post',_ca,.0,(0,-.9,0))
    tubo([(5.70,1.5,2.88),(5.70,1.5,2.15)],.008,f);lathe((5.70,1.5,1.98),[(.24,0),(.05,.18),(.03,.2)],sn);sfera((5.70,1.5,2.0),.06,mat('bulb','#ffe2a8',.5,var=0,em=0 if OFF else 30),sub=2)
    # 6 burocrazia: archivio
    box((9.5,dp-.32,z),(3.0,.36,2.35),lg,.01)
    for r in range(4):
        box((9.5,dp-.51,z+.1+r*.56),(2.86,.02,.5),mat('fondo','#5f3f27',.8,.3,10,.1),0);x=8.16
        while x<10.75:
            w=R.uniform(.075,.11)
            if R.random()<.86: box((x+w/2,dp-.62,z+.1+r*.56),(w-.008,.26,R.uniform(.34,.43)),(pt,sn,tc,bn,mob)[R.randrange(5)],.006)
            x+=w
    box((9.5,1.75,z+.72),(1.9,.85,.05),lg,.012);[box((9.5+s*.85,1.75+u*.34,z),(.06,.06,.72),lg,.008) for s in(-1,1) for u in(-1,1)]
    for i,(a,b,rr) in enumerate(((-.45,.0,.1),(-.40,.05,-.08),(.25,-.05,.03),(.62,.1,-.2))): box((9.5+a,1.75+b,z+.77+i*.004),(.24,.33,.004),bn,0,rot=(0,0,rr));[box((9.5+a,1.75+b+.1-k*.045,z+.776+i*.004),(.16,.008,.002),f,0,rot=(0,0,rr)) for k in range(4)]
    if ANIM==6:
        gl=mat('giallino','#efdfae',.9,var=0)
        for i in range(60):
            su=i<34;a,b=(RP.uniform(-.85,.8),RP.uniform(-.36,.36)) if su else (RP.uniform(-1.5,1.5),RP.uniform(-1.55,-.35));zz=(z+.785+i*.0065) if su else z+.03+(i-34)*.003;rr=(RP.uniform(-.07,.07),RP.uniform(-.07,.07),RP.uniform(-1.5,1.5));solo('pre',lambda:box((9.5+a,1.75+b,zz),(.24,.33,.005),(bn,bn,gl)[i%3],0,rot=rr),.5*(1-i/60),(RP.uniform(-.5,.5),RP.uniform(-.2,.6),RP.uniform(.5,1.1)))
        for x_,n_ in((8.85,34),(10.05,48)):
            for k in range(0,n_,8):
                J=[(x_+RP.uniform(-.02,.02),1.75+RP.uniform(-.02,.02),z+.80+i*.0085,RP.uniform(-.14,.14),i) for i in range(k,min(n_,k+8))];solo('pre',lambda:[box((a,b,c_),(.25,.34,.008),(bn,tc,sn,bn)[i%4],0,rot=(0,0,g)) for a,b,c_,g,i in J],.5*(1-k/n_),(0,1.1,.5))
    cil((9.95,1.95,z+.77),.05,.03,tc);cil((9.95,1.95,z+.80),.02,.08,lg);sfera((9.95,1.95,z+.9),.032,lg,sub=2);lampada((10.25,2.0,z+.77),.42,5);sedia((9.4,.95,z),math.pi+.2,'#2f6360');tappeto(9.5,1.5,z,2.5,1.7,'#b8593a')
    # giardino e paesaggio (nelle animazioni resta solo il terreno: si vede una stanza sola)
    if ANIM: erba=ulivo=cipresso=limone=buganvillea=colline=etna=fumo=vaso=lucine=foglie=lambda *a,**k:None
    gz=-.2;pra=mat('prato','#6f8a3d',1,1.5,1.2,.25);box((L/2,1.0,-.65),(L+1.6,5.6,.44),P,.06)
    mesh('terreno',[(-200,-40,gz-.05),(212,-40,gz-.05),(212,90,gz-.05),(-200,90,gz-.05)],[(0,1,2,3)],pra)
    lastre(-1.2,-3.3,L+1.2,-.3,gz-.03,LA(),.8);lastre(L/2-1.1,-9,L/2+1.1,-3.3,gz-.03,LA(),.7)
    bo=LA();px,py,pw,pd=-8.2,-4.6,5.9,3.6;ac=mat('pisc','#2fa7b5',.04,var=0);b2=ac.node_tree.nodes['Principled BSDF'];n1=ac.node_tree.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=2.2;bm=ac.node_tree.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.18;ac.node_tree.links.new(n1.outputs[0],bm.inputs['Height']);ac.node_tree.links.new(bm.outputs[0],b2.inputs['Normal'])
    if SE: b2.inputs['Emission Color'].default_value=(*hx('#2cc3d0'),1);b2.inputs['Emission Strength'].default_value=.55
    lastre(px-.7,py-.7,px+pw+.7,py+pd+.7,gz-.04,bo,.7);box((px+pw/2,py+pd/2,gz+.012),(pw,pd,.012),ac,0)
    for a,b,w_,d_ in((px+pw/2,py-.1,pw+.4,.2),(px+pw/2,py+pd+.1,pw+.4,.2),(px-.1,py+pd/2,.2,pd),(px+pw+.1,py+pd/2,.2,pd)): box((a,b,gz),(w_,d_,.05),P,.01)
    for k in range(2):
        X0=px+1.5+k*1.7;Y0=py+pd+.85;box((X0,Y0,gz+.2),(.62,1.7,.06),lg,.01);box((X0,Y0,gz+.26),(.58,1.25,.10),bn,.04);box((X0,Y0+.62,gz+.28),(.58,.62,.10),bn,.04,rot=(.6,0,0));[box((X0+s*.26,Y0+u*.7,gz),(.05,.05,.2),lg,0) for s in(-1,1) for u in(-1,1)]
    lastre(L+1.5,-4.9,L+6.1,-1.3,gz-.03,LA(),.7);tavolo((L+3.8,-3.1,gz+.02),.62,tov=m['stoffa'],sedie=4,rz=.4);bottiglia((L+3.75,-3.0,gz+.79));[calici((L+3.8+math.cos(a)*.34,-3.1+math.sin(a)*.34,gz+.79)) for a in(.3,1.9,3.5,5)]
    for X0 in(L+1.4,L+6.2): tubo([(X0,-1.4,gz),(X0,-1.4,gz+2.7)],.03,m['ferro']);tubo([(X0,-4.8,gz),(X0,-4.8,gz+2.7)],.03,m['ferro'])
    fl_=0 if OFF else (70 if SE else 6);lucine((L+1.4,-1.4,gz+2.65),(L+6.2,-4.8,gz+2.65),16,.3,fl_);lucine((L+6.2,-1.4,gz+2.65),(L+1.4,-4.8,gz+2.65),16,.3,fl_)
    limone((-1.9,-1.5,gz),2.1,.75);limone((L+1.2,-.3,gz),1.9,.62);cipresso((L+2.6,3.2,gz),5.6);cipresso((L+4.0,4.6,gz),6.2);cipresso((-2.6,3.4,gz),5.0);cipresso((-3.7,4.8,gz),5.8)
    ulivo((-9.9,3.2,gz),3.4,1.4,11000);ulivo((-6.4,6.5,gz),3.2,1.3,8000);ulivo((L+9.4,1.4,gz),3.3,1.35,11000);ulivo((L+8,7.5,gz),3.2,1.3,8000);ulivo((-15,8,gz),3.2,1.3,6000);ulivo((L+15,9,gz),3.2,1.3,6000)
    buganvillea([(L+.32,.3,-.2),(L+.35,.35,1.5),(L+.36,.5,2.8),(L+.36,1.4,3.6)],3000,.26);vaso((.0,-.75,-.2),1.3,'limo',.42);vaso((L,-.75,-.2),1.3,'boug',.42);vaso((px+pw+.6,py+pd+.5,gz),1.3,'boug',.4);vaso((px-.4,py+pd+.5,gz),1.3,'limo',.4)
    E=np.stack([NR.uniform(-17,L+17,52000),-9+NR.uniform(0,1,52000)**1.6*20,np.full(52000,gz-.04)],1);X_,Y_=E[:,0],E[:,1];via_=((X_>-1.3)&(X_<L+1.3)&(Y_>-3.4)&(Y_<5))|((abs(X_-L/2)<1.2)&(Y_<-3))|((X_>px-.8)&(X_<px+pw+.8)&(Y_>py-.8)&(Y_<py+pd+.8))|((X_>L+1.4)&(X_<L+6.2)&(Y_>-5)&(Y_<-1.2));erba(E[~via_],m['verde'],.15)
    for X0,Y0 in((-10.2,-2.6),(-2.2,-5.6),(L+7.6,-3.6),(L+.6,-5.6),(-11.5,.5)): foglie(nuvola((X0,Y0,gz+.25),(.75,.5,.42),900,.3),m['limo'],.05,cols=((.6,1.4),));foglie(nuvola((X0+.2,Y0-.1,gz+.45),(.6,.4,.3),260,.6),m['boug'],.04,cols=((.7,1.5),))
    for i in range(16): foglie(nuvola((-26+i*4.2,16+.6*(i%2),.5),(2.4,.9,1.3),700),m['verde'],.13,cols=((.5,1.2),))
    fo='#27385a' if SE else '#c2d0cc';colline((-70,60,-1),190,60,11,'#3a4a44' if SE else '#8a9650',4,.35,fo,0);colline((80,70,-1),190,60,9,'#3a4a44' if SE else '#8a9650',7,.35,fo,0);etna((-78,330,-1),215,50,'#31456c' if SE else '#bccfd6',.62 if SE else .36)
    if not SE: fumo((-78,326,47),5)
    for r in(0,1):
        for i in range(3):
            if not (OFF and SE): punto((X[i]+1.9,1.2,r*(h+.2)+2.5),62 if SE else 38,'#ffc57e' if SE else '#ffd6a0',.25).name=f'luce{(1-r)*3+i+1}'
    if SE:
        if not OFF: punto((L+3.8,-3.1,2.2),70);punto((-1.9,-2.2,.4),25);punto((L+1.2,-1.1,.4),25);punto((px+pw/2,py+pd/2,.5),45,'#6fe3ea',.5)
        mondo(20,-24,.42,sole=.6,colsole='#8fb0e6',grad=[(.0,'#d98f6c'),(.05,'#a9788a'),(.14,'#5a6596'),(.35,'#2d3f70'),(.9,'#16223f')])
    else: mondo(38,-24,.80,sole=3.6,colsole='#ffe7c6',grad=[(.0,'#f6e6cd'),(.05,'#dfe6e0'),(.16,'#a9d0e2'),(.5,'#5fa3cf'),(.9,'#4a8dc2')])
    camera((L/2,-27,5.0),(L/2,1,3.55),37.5);ES=.22 if not SE else .45;WW,HH=2800,1500
    # dove cadono le sei stanze nell'immagine
    from bpy_extras.object_utils import world_to_camera_view as wc
    import json
    C.scene.render.resolution_x,C.scene.render.resolution_y=WW,HH;C.view_layer.update();RE=[]
    for r in(1,0):
        for i in range(3):
            zz=r*(h+.2);a,b=[wc(C.scene,C.scene.camera,Vector(v)) for v in((X[i]+t/2,0,zz+h),(X[i+1]-t/2,0,zz))];RE.append([round(100*a.x,3),round(100*(1-a.y),3),round(100*(b.x-a.x),3),round(100*(a.y-b.y),3)])
    json.dump(RE,open('o/stanze.json','w'))
    if ANIM:
        s=C.scene;x_,y_,w_,h_=RE[ANIM-1];k=(960*100/w_)/WW*q;s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=x_/100,(x_+w_)/100,1-(y_+h_)/100,1-y_/100;s.render.use_persistent_data=True
        NF=int(sys.argv[4]) if len(sys.argv)>4 else 36;FR=[int(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else range(NF);lu=D.objects[f'luce{ANIM}'];co0,co1=np.array(hx('#dfe3ea')),np.array(hx('#ffd6a0'));BS=lambda v:v.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];LP=[(BS(v),BS(v).default_value) for n_,v in MT.items() if n_.startswith('parl') or n_=='bulb'];sb=MT.get('soft5')
        li=lambda a,b,u:min(1,max(0,(u-a)/(b-a)));es=lambda u:u*u*(3-2*u);bk=lambda u:1+2.1*(u-1)**3+1.1*(u-1)**2
        os.makedirs(f'o/a{ANIM}',exist_ok=True);AN0=ANTA.location.copy()
        qui=lambda p_:X[(ANIM-1)%3]<p_.x<X[(ANIM-1)%3+1] and (p_.z>h)==(ANIM<4)
        for e,pv,ri,da in PRE+POST:            # le altre stanze restano ferme
            if not qui(pv) and any(e is a_[0] for a_ in PRE): e.scale=(1e-4,)*3
        PRE[:]=[a_ for a_ in PRE if qui(a_[1])];POST[:]=[a_ for a_ in POST if qui(a_[1])]
        C.view_layer.update();x0_,x1_=X[(ANIM-1)%3]-.5,X[(ANIM-1)%3+1]+.5;z0_,z1_=(h-.1,2*h+.8) if ANIM<4 else (-1,h+.5)
        for o in D.objects:                    # si tiene solo quello che sta dentro o attorno alla stanza
            if getattr(o,'data',None) and o.type in('MESH','CURVE') and not o.name.startswith('terr'):
                b_=[o.matrix_world@Vector(v_) for v_ in o.bound_box];xs=[v_.x for v_ in b_];zs=[v_.z for v_ in b_]
                if max(xs)<x0_ or min(xs)>x1_ or max(zs)<z0_ or min(zs)>z1_: o.hide_render=True
        for o in D.objects:
            if o.type=='LIGHT' and o.name.startswith('luce') and o.name!=f'luce{ANIM}': o.hide_render=True
        for f_ in FR:
            u=f_/(NF-1)
            for e,pv,ri,da in PRE: k_=es(li(ri*.55,ri*.55+.32,u));e.scale=(max(1e-4,1-k_),)*3;e.location=pv+da*k_*1.2
            for e,pv,ri,da in POST: k_=li(.18+ri*.6,.52+ri*.6,u);z_=max(1e-4,bk(k_)) if k_>0 else 1e-4;e.scale=(1,1,z_) if da.length==0 else (min(1,z_*1.4) if da.z==0 else z_,)*3;e.location=pv+da*(1-es(k_))
            for o,lc,ri in GA: k_=li(.12+ri*.5,.34+ri*.5,u);o.scale=(max(1e-4,bk(k_)) if k_>0 else 1e-4,)*3;o.location=lc+Vector((0,-.25*(1-k_),0))
            k_=es(li(.1,.45,u));ANTA.rotation_euler=(0,.16*(1-k_),0);ANTA.location=AN0+Vector((0,-.06*(1-k_),0))
            k_=es(li(.12,.72,u))
            for o,V0,V1 in TELI: o.data.vertices.foreach_set('co',(V0+(V1-V0)*k_+np.array([0,0,.42*math.sin(k_*math.pi)])).astype(np.float32).ravel());o.data.update()
            for o,s_ in zip(GUANC,(-1,1)): j=es(li(.05,.55,u));o.location=(1.75+s_*.42,2.95-(s_>0)*.5*(1-j),zl+.60+.3*math.sin(j*math.pi));o.rotation_euler=(.35,0,(.5 if s_<0 else -.9)*(1-j))
            j=es(li(.45,.95,u));lu.data.energy=15+(38-15)*j;lu.data.color=co0+(co1-co0)*j
            for a_,v_ in LP: a_.default_value=v_*es(li(.5,.75,u))
            if sb: BS(sb).default_value=5*es(li(.6,.7,u))+26*math.exp(-((u-.86)/.03)**2)
            rendi(f'o/a{ANIM}/{f_:03d}.png',WW,HH,sp,q=k,esp=ES)
        sys.exit()
    rendi(F,WW,HH,sp,q=q,esp=ES)

def portale(ap=0,luce=0,pav=True):
    """facciata ravvicinata con portale"""
    pass
def cielo(el,az,f=.4): pass
if nome=='prop':
    casa(luce=2.2);lastre(-2.5,-4.2,9.4,-.2,0,LA());
    mesh('campo',[(-500,-60,-.02),(300,-60,-.02),(300,8,-.02),(-500,8,-.02),(-500,34,-1.4),(300,34,-1.4)],[(0,1,2,3),(3,2,5,4)],mat('campo','#93955a',1,1.5,.5,.3))
    limone((-1.9,-1.2,0));limone((9.0,-3.2,0),1.9,.7);cipresso((9.2,1.5,0),6,.5);cipresso((10.3,3.2,0),5.2,.45);ulivo((-5.0,1.4,-.1),3,1.2,12000);ulivo((-9.5,7,-.05),3.2,1.3,9000);ulivo((-15,12,-.3),3.2,1.3,8000)
    vaso((1.35,-.62,.05),1.3,'limo',.4);vaso((3.45,-.62,.05),1.3,'limo',.4);tavolo((5.9,-2.5,.05),.5,sedie=3,tov=m['stoffa']);bottiglia((5.85,-2.4,.84));calici((5.7,-2.6,.83));calici((6.1,-2.65,.83))
    E=np.stack([NR.uniform(-16,-2.9,30000),NR.uniform(-9,9,30000),np.full(30000,-.06)],1);E2=np.stack([NR.uniform(-3,11,9000),NR.uniform(-9.5,-4.3,9000),np.full(9000,-.03)],1);E=np.concatenate([E,E2]);erba(E,mat('dorata','#a89a4a',.9,vc=True,var=0),.17)
    for i in range(9):
        for j in range(26): foglie(nuvola((-34+j*1.15+i*.2,15+i*2.0,-.35-i*.06),(.55,.3,.5),150),m['verde'],.11,cols=((.5,1.3),))
    mare(-14,0,520,700,'#2c8296',.8,.25);colline((-120,120,-14),260,60,17,'#7f8a45',3,.12,'#c4cfcc',60);colline((90,150,-14),260,80,30,'#808a48',5,.18,'#c4cfcc',40);etna((-190,760,-14),420,160,'#b9ccd2',.40);fumo((-190,700,139),17)
    mondo(26,-62,.62,sole=4.3,colsole='#ffd3a0',grad=G1);camera((-4.6,-17.5,3.5),(-1.9,2,3.35),31);rendi(F,2400,1350,sp,q=q,esp=.32)
def palazzina(x,y,w,d,h,col,piani,per,luce,z=0,tetto=True):
    I=mat('i'+col,col,.92,.6,5,.15);P=mat('pietra','#d9c6a1',.9,.8,9,.18);ph=h/piani;nf=max(1,int(w/1.9));B=[];pw=w/nf
    for p in range(piani):
        for i in range(nf):
            cx=(i+.5)*pw
            if p==0 and i==nf//2:B.append((cx-.6,.02,1.2,2.35,'a'))
            else:B.append((cx-.45,p*ph+.85 if p==0 else p*ph+.5,.9,1.25 if p==0 else 1.75,'r'))
    muro((x,y,z),0,w,h,.3,B,I);box((x+w/2,y+d/2+.16,z),(w-.02,d,h),I,.02);box((x+w/2,y+.05,z+h),(w+.3,.7,.14),P,.03)
    for (a,b,ww,hh,k) in B:
        ac=R.random()<luce
        if k=='a': box((x+a+ww/2,y+.02,z),(ww,.06,hh),mat('porta'+per,per,.5,.3,12,.15),0);continue
        finestra(x+a,y-.0,z+b,ww,hh,per=per,ap=R.choice((165,165,150,0)) if not ac else 165,luce=4 if ac else 0)
        if b>ph*.9 and R.random()<.55: box((x+a+ww/2,y-.5,z+b-.12),(ww+.7,.8,.1),P,.03);ringhiera([(x+a-.3,y-.15),(x+a-.3,y-.86),(x+a+ww+.3,y-.86),(x+a+ww+.3,y-.15)],z+b-.02,.9,Mt()['ferro'],.14)
        else: box((x+a+ww/2,y-.18,z+b-.09),(ww+.25,.2,.08),P,.02)
    if tetto: tegole((x-.2,y-.5,z+h+.12),(1,0,0),(0,3,1.0),w+.4,3.6,coppo())
if nome=='cont':
    cc=[('#e2b27a',4.2,8.6,3,'#3f6b5d'),('#d98d6c',3.7,7.2,2,'#5a6d52'),('#efdcb0',5.4,9.4,3,'#7a4b34'),('#c9d3c4',3.8,7.0,2,'#345f68'),('#e7c08e',4.6,10.0,3,'#3f6b5d'),('#cf7f62',3.8,7.6,2,'#59422f'),('#f0e2c4',5.0,9.0,3,'#3c6a70'),('#e0a86a',4.0,7.0,2,'#5a6d52'),('#d9c3a0',4.4,9.8,3,'#7a4b34'),('#e6b48b',4.0,7.4,2,'#3f6b5d'),('#efe0be',4.6,8.8,3,'#345f68'),('#d99a72',4.2,7.2,2,'#3f6b5d')];x=-26.5
    for c,w,h,p,pe in cc: palazzina(x,R.uniform(-.2,.5),w,5,h,c,p,pe,.62);x+=w+.03
    box((0,-3.4,-1.6),(60,7.2,1.6),mat('banchina','#a79a86',.8,1.2,3,.2),.06);lastre(-27,-6.8,27,-.4,0,mat('basole','#8d8577',.5,.5,9,.15,vc=True),.9)
    for i in range(9): X=-24+i*6;tubo([(X,-6.2,0),(X,-6.2,3.0)],.05,m['ferro']);sfera((X,-6.2,3.15),.16,mat('lampione','#ffe0a6',.4,var=0,em=22,emc='#ffb765'),sub=2);punto((X,-6.3,3.0),130,'#ffb765',.2)
    for i,(X,Y,a,c) in enumerate(((-15,-9.6,.12,'#2f7f92'),(-9,-10.8,-.2,'#b8512f'),(-2.5,-9.4,.05,'#efe4cc'),(3.2,-11.2,.25,'#3f6b5d'),(9.5,-9.7,-.1,'#d9b45b'),(15.5,-11,.2,'#2f7f92'),(20.5,-9.4,0,'#b8512f'),(6.4,-15.2,.6,'#b8512f'),(-13,-15.5,-.5,'#d9b45b'))): gozzo((X,Y,-1.32),a,c,1.15)
    mare(-1.15,0,0,900,'#1d5a6b',.35,1.1);colline((-20,40,-2),130,40,26,'#4e5a55',4,.45,'#7d8ca4');etna((70,480,-2),300,128,'#a08fae',.5);fumo((70,470,121),13)
    mondo(3,-70,.62,sole=.6,colsole='#ff9a66',grad=G2);camera((-3,-33,5.2),(0,0,4.0),29);rendi(F,2400,1350,sp,q=q,esp=.35)
if nome=='case':
    casa(luce=0);lastre(-2.5,-4.4,9.4,-.2,0,LA());vaso((1.35,-.62,.05),1.3,'limo',.4);vaso((3.45,-.62,.05),1.3,'limo',.4);limone((5.4,-2.2,.03),1.9,.62);tavolo((.1,-1.9,.05),.42,sedie=2,rz=.6);box((3,4,-.1),(60,60,.1),mat('suoloA','#b19a62',1,1.2,4,.25),0);cipresso((-1.6,3,0),6);cipresso((8.6,2.5,0),5.4)
    mondo(36,-40,.62,sole=4.0,colsole='#ffdcae',grad=G1);camera((-1.4,-10.6,2.0),(2.9,0,2.95),32);rendi(F,1200,1400,sp,q=q,esp=.35)
if nome=='esp':
    mare(0,0,300,900,'#1899a6',.6,.5);gozzo((.2,0,.0-.14),.5,'#b8512f',1.0);gozzo((-6,9,-.14),-.3,'#2f7f92',1.0);etna((14,190,-.7),150,68,'#bcd0d6',.30);fumo((14,186,65),7);colline((-30,60,-.25),120,40,8,'#7b8a4e',2,.22,'#c4d3d3',90);colline((60,70,-.25),110,40,10,'#7b8a4e',6,.25,'#c4d3d3',70)
    mondo(34,-48,.66,sole=3.8,colsole='#ffdcae',grad=G1);camera((-1.6,-11.5,3.0),(1.0,3,3.0),34);rendi(F,1200,1400,sp,q=q,esp=.35)
def chiave(c,s=1,rz=0,anello=True):
    o=mat('ottone','#c79a3f',.25,met=1,var=0)
    def f():
        tubo([(.0,0,.012),(.16,0,.012)],.0085,o);tubo([(-.035+.036*math.cos(a),.036*math.sin(a),.012) for a in np.linspace(0,6.283,24)],.0075,o)
        for x,h in((.150,.035),(.128,.028),(.110,.022)): box((x,-h/2,.006),(.012,h,.010),o,.001)
        cil((.01,0,.012),.013,.008,o,16,rot=(0,math.pi/2,0))
    gruppo(f,c,rz,s)
if nome in('propr','brand','proprv'):
    tv=mat('tavola','#b98a5e',.55,.35,5,.22)
    for i in range(26): box((0,-1.6+i*.26,-.05),(9,.255,.05),tv,.006)
    if nome in('propr','proprv'):
        # plastico bianco della casa, chiavi, contratto
        a=set(D.objects);casa(luce=0,fiori=False);w=mat('gesso','#f7f3ea',.95,.15,30,.02);cu=mat('coppoS','#c9764a',.9,.2,30,.1);n=[o for o in set(D.objects)-a];g=D.objects.new('g',None);C.scene.collection.objects.link(g)
        for o in n:
            if hasattr(o.data,'materials') and o.data:
                k=[x.name for x in o.data.materials if x];o.data.materials.clear();o.data.materials.append(cu if any('coppo' in z for z in k) else w)
            if o.parent is None:o.parent=g
        g.scale=(.105,)*3;g.location=(-.42,.12,.03);g.rotation_euler=(0,0,-.42);box((-.02,.20,0),(1.15,.85,.03),mat('basec','#e9dcc0',.8,.2,20,.05),.01,rot=(0,0,-.42));chiave((.52,-.42,.0),1.9,.55);chiave((.60,-.36,.02),1.7,1.05);[box((-.52,-.46,i*.004),(.42,.56,.004),m['bianco'],0,rot=(0,0,.22+i*.03)) for i in range(3)];[box((-.52+k*.03-.09,-.30-k*.055,.0125),(.26 if k%3 else .16,.007,.001),m['ferro'],0,rot=(0,0,.28)) for k in range(6)];tubo([(-.30,-.62,.022),(-.12,-.42,.022)],.009,mat('petrolio','#2c6067',.3,var=0));calici((.86,.12,0),'#c9a24a');sfera((.95,-.22,.05),.045,m['lim'],(1.25,1,1),3)
        camera((.35,-2.35,1.35),(.06,.0,.30),42,dof=(2.35,5.6))
        if nome=='proprv': camera((.42,-2.75,1.75),(.02,.0,.26),50,dof=(2.9,6));mondo(30,-58,.55,sole=4.0,colsole='#ffdcae',amb='#dfe6ea');rendi(F,1200,1400,sp,q=q,esp=.15);sys.exit()
    else:
        import itertools
        mj=mat('maiol','#ffffff',.15,var=.03,vc=True,sc=9);bl=mat('mblu','#1f5a86',.15,var=.05);gi=mat('mgiallo','#e0a42c',.15,var=.05);vd=mat('mverde','#4d7f4a',.15,var=.05)
        for i,j in itertools.product(range(3),range(2)):
            x,y=-.62+i*.305,.10+j*.305;box((x,y,.0),(.30,.30,.022),mat('smalto','#f6efdf',.12,.05,20,.03),.004);z=.0228
            cil((x,y,z),.030,.0015,gi,24)
            for k in range(8):
                a=k*math.pi/4;sfera((x+math.cos(a)*.066,y+math.sin(a)*.066,z),.028,bl if k%2 else vd,(1.25,.55,.06),2,rot=(0,0,a))
            for sx,sy in itertools.product((-1,1),(-1,1)): tubo([(x+sx*.148-sx*.055*math.cos(t)*1,y+sy*.148-sy*.055*math.sin(t),z) for t in np.linspace(0,math.pi/2,9)],.004,bl);sfera((x+sx*.125,y+sy*.125,z),.012,gi,(1,1,.12),2)
        chiave((.38,-.36,.0),2.6,.35);tl=mat('lino','#efe3cc',1,.25,90,.05);[box((.62,.30,i*.028),(.62,.46,.028),(tl,mat('linob','#2c6067',1,.25,90,.06),tl)[i],.012,rot=(0,0,-.18+i*.02)) for i in range(3)]
        for a,b,r in((.52,.30,.0),(.66,.36,.7),(.62,.24,1.9)): sfera((a,b,.13),.052,m['lim'],(1.28,1,1),3,rot=(0,0,r))
        foglie(nuvola((.60,.33,.12),(.17,.11,.03),46),m['limo'],.045,cols=((.7,1.5),),up=.1);box((-.45,-.42,0),(.50,.36,.035),mat('quad','#8f3f2a',.7,.3,40,.08),.006,rot=(0,0,.16));box((-.45,-.42,.004),(.505,.345,.027),m['bianco'],.002,rot=(0,0,.16));tubo([(-.33,-.62,.045),(-.12,-.50,.045)],.009,m['legno'])
        camera((.15,-1.55,1.62),(.03,-.03,.0),42,dof=(2.1,7))
    mondo(30,-58,.55,sole=4.0,colsole='#ffdcae',amb='#dfe6ea');rendi(F,1400,1000,sp,q=q,esp=.15)
if nome=='obiet':
    lastre(-5,-4,6,2.6,0,LA());I=mat('intonaco#ecd2a4','#ecd2a4',.92,.6,7,.13)
    for i in range(8): box((-4.6+i*1.4,2.75,0),(.22,.22,.72),I,.02)
    box((.4,2.75,.72),(12,.36,.09),mat('pietra','#d9c6a1',.9,.8,9,.18),.02);box((.4,2.75,0),(12,.26,.12),I,.02)
    tavolo((.2,.6,0),.62,tov=m['stoffa'],sedie=0);sedia((-.85,.5,0),-math.pi/2-.1+math.pi);sedia((1.25,.7,0),math.pi/2-.1+math.pi);bottiglia((.12,.72,.77));calici((-.12,.5,.77));calici((.48,.68,.77));[cil((x,y,.772),.13,.012,mat('piatto','#f8f3e6',.2,var=0),28) for x,y in((-.18,.32),(.42,.38))]
    lathe((.28,.92,.77),[(0,0),(.12,.01),(.17,.07),(.16,.07),(.11,.02)],mat('smalto','#2f6f86',.15,var=.05));[sfera((.28+a,.92+b,.86+c),.045,m['lim'],(1.25,1,1),2) for a,b,c in((0,0,.02),(.07,.03,0),(-.06,.04,0),(.02,-.06,0))]
    cl=mat('cand','#ffcf86',.4,var=0,em=25,emc='#ff9e45');[ (cil((x,y,.77),.035,.075,mat('vetroc','#ffe9c8',.1,trans=.8,var=0),16),sfera((x,y,.81),.016,cl,(1,1,1.6),2),punto((x,y,.9),3)) for x,y in((.05,.92),(.52,.88))]
    limone((-2.7,1.9,0),2.2,.8);vaso((2.9,2.1,0),1.6,'boug',.5);vaso((3.6,1.6,0),1.2,'limo',.4);tubo([(-3.3,.2,0),(-3.3,.2,2.9)],.03,m['ferro']);tubo([(3.6,.6,0),(3.6,.6,2.9)],.03,m['ferro']);lucine((-3.3,.2,2.85),(3.6,.6,2.85),20,.38,70);lucine((-3.3,.2,2.85),(1.2,2.75,2.7),14,.35,70);punto((.2,.4,2.6),60)
    mare(-30,0,500,900,'#3f7f95',.6,.3);colline((-150,120,-30.4),200,50,20,'#6d7450',3,.4,'#d6b9a8',40);etna((120,640,-31.2),320,140,'#dcb2a4',.42);fumo((120,630,114),15)
    mondo(6,-112,.62,sole=2.4,colsole='#ff9f5c',grad=G3);camera((-.5,-4.9,1.9),(.35,2,1.42),30);rendi(F,1400,1000,sp,q=q,esp=.25)
if nome=='trans':
    # strada sul mare
    P=[];n=90
    for i in range(n): t=i/(n-1);y=-14+t*95;x=1.2*math.sin(y*.05+.2)*4-3*t*t*2.2;P.append((x,y))
    V=[];Vb=[];
    for i,(x,y) in enumerate(P):
        a=P[min(i+1,n-1)];b=P[max(i-1,0)];d=np.array([a[0]-b[0],a[1]-b[1]]);d/=np.linalg.norm(d);nn=np.array([-d[1],d[0]]);V+=[(x+nn[0]*2.6,y+nn[1]*2.6,0),(x-nn[0]*2.6,y-nn[1]*2.6,0)];Vb.append((x,y,nn))
    mesh('str',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],mat('asfalto','#6e6a66',.85,.6,30,.12));bi=mat('riga','#f0e8d6',.8,var=.05)
    for i in range(1,n-1,3): x,y,nn=Vb[i];x2,y2,_=Vb[i+1];mesh('r',[(x+.05,y,.012),(x-.05,y,.012),(x2-.05,y2,.012),(x2+.05,y2,.012)],[(0,1,2,3)],bi)
    pm=mat('muretto','#cbb58c',.95,1.2,6,.25)
    for i in range(0,n-1,1):
        x,y,nn=Vb[i];box((x-nn[0]*3.1,y-nn[1]*3.1,-.1),(.42,1.12,.68),pm,.06,rot=(0,0,math.atan2(nn[1],nn[0])))
    mesh('ter',[(-80,-20,-.03),(3,-20,-.03),(-1,85,-.03),(-80,85,-.03)],[(0,1,2,3)],mat('campo','#a39a5c',1,1.5,.5,.3));E=np.stack([NR.uniform(-9,-.5,15000),NR.uniform(-6,26,15000),np.zeros(15000)],1);xs=np.interp(E[:,1],[p[1] for p in P],[p[0] for p in P]);E=E[E[:,0]<xs-2.9];erba(E,m['verde'],.28)
    auto((Vb[14][0]-1.15,1.0,0),-math.pi/2-.10,'#d9b45b',1.15)
    for x,y,k in((-7.5,6,1),(-9,14,1.1),(-6.5,22,1),(-10,2,1.2)): ulivo((x,y,0),2.8*k,1.15*k,8000)
    for y in(9,12,15.2,19): cipresso((np.interp(y,[p[1] for p in P],[p[0] for p in P])-4.0,y,0),4.4,.42,5000)
    mare(-9,200,300,900,'#1f8ea0',.8,.35);colline((-75,80,-6),150,50,17,'#7d8a50',3,.28,'#c6d2cf',90);colline((60,170,-9),150,50,10,'#7d8a50',7,.38,'#c6d2cf',50);etna((-6,560,-9),330,165,'#bcd0d6',.32);fumo((-6,550,154),16)
    mondo(30,-40,.62,sole=4.0,colsole='#ffdcae',grad=G1);camera((2.6,-7.6,2.5),(-.4,6,2.0),30);rendi(F,1400,1000,sp,q=q,esp=.38)
if nome=='faq':
    casa(luce=0);lastre(-2.5,-4.4,9.4,-.2,0,LA())
    # porta socchiusa: nasconde quella chiusa e mostra l'interno caldo
    for o in list(D.objects):
        ma=[x.name for x in o.data.materials if x] if getattr(o,'data',None) and hasattr(o.data,'materials') else []
        if 'porta' in ma or ('ottone' in ma): D.objects.remove(o)
    leg=mat('porta','#2f5d57',.5,.3,12,.15)
    def anta():
        box((.30,0,0),(.60,.06,2.38),leg,.01);[box((.30,s*.035,z),(.42,.03,hh),leg,.015) for s in(-1,1) for z,hh in((.25,.75),(1.15,.85))];sfera((.52,-.08,1.1),.04,mat('ottone','#c79a3f',.25,met=1,var=0));sfera((.52,.08,1.1),.04,mat('ottone','#c79a3f',.25,met=1,var=0))
    gruppo(anta,(1.76,-.02,.02),1.75);gruppo(anta,(2.99,-.02,.02),math.pi-1.55)
    int_=mat('intc','#f0d9ae',.9,.2,8,.06);box((2.375,2.2,.0),(2.8,.05,2.8),int_,0);box((2.375,1.1,2.75),(2.8,2.2,.05),int_,0);[box((2.375+s*1.35,1.1,0),(.05,2.2,2.8),int_,0) for s in(-1,1)];lastre(1.0,.1,3.7,2.2,0,mat('pavx','#b98a5c',.45,.2,10,.12,vc=True),.45);punto((2.375,1.0,2.3),130,'#ffc98a',.2);box((2.375,2.15,1.2),(.7,.04,.9),m['legno'],.01);box((2.375,2.12,1.25),(.6,.02,.8),mat('quadx','#2c6067',.8,.3,5,.3),0);lampada((3.2,1.6,0),1.55,10);box((1.75,1.75,0),(.8,.35,.78),m['legno'],.01);vaso((1.75,1.75,.78),.6,'boug',.35)
    box((2.375,-.62,.05),(1.05,.6,.025),mat('stuoia','#b48a55',1,1.6,50,.25),.008);valigia((3.25,-1.35,.05),'#b8512f',1.05,.3);valigia((3.72,-1.65,.05),'#cf9a34',.82,-.15);vaso((1.25,-.62,.05),1.35,'limo',.42);vaso((4.35,-.55,.05),1.15,'boug',.4)
    mondo(34,-38,.60,sole=3.6,colsole='#ffdcae',grad=G1);camera((3.9,-6.0,1.75),(2.75,0,1.55),33);rendi(F,1400,1000,sp,q=q,esp=.3)

if nome=='pos': pass
if nome=='logo':
    # il marchio vero (logo.json: contorni presi dal logo) in metallo su un muro di calce, con l'ombra di un ramo di limone
    import json
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo.json')));W_=1.62;box((0,.25,-3),(9,.5,7),mat('calce','#ecdfc6',.95,1.2,3.2,.08),0)
    def rilievo(k_,o_,prof,m_,bev):
        cu=D.curves.new('logo','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=prof/2;cu.bevel_depth=bev;cu.bevel_resolution=2
        for P_ in J[k_]:
            s_=cu.splines.new('POLY');s_.points.add(len(P_)-1)
            for i,(x,y) in enumerate(P_): s_.points[i].co=((x-.5)*W_,(J['h']/2-y)*W_,0,1)
            s_.use_cyclic_u=True
        return ogg('logo',cu,m_,loc=(0,-prof/2-o_,0),rot=(math.pi/2,0,0))
    rilievo('scuro',.02,.05,mat('bronzo','#5a3016',.38,.15,40,.10,met=.85),.0028);rilievo('oro',.03,.055,mat('oro_','#e0a43a',.24,.06,40,.05,met=1),.0028);rilievo('grigio',.02,.03,mat('argento','#cfcac2',.35,.1,20,.12,met=.7),.004);rilievo('fuoco',.03,.045,mat('fuoco','#ff5a12',.4,var=0,em=1.5,emc='#ff3c04'),.004);punto((-.36,-.18,.56),.9,'#ff7a30',.05)
    for a0,l_ in((3.75,1.25),(3.35,1.35),(4.15,1.2),(3.0,1.1)):
        Q_=[(1.95+math.cos(a0)*l_*u,-.42-.15*u,1.38+math.sin(a0)*l_*u*.75-.18*u*u) for u in np.linspace(0,1,9)];tubo(Q_,.011,m['tronco']);foglie(np.concatenate([nuvola(q_,(.17,.12,.13),26,.2) for q_ in Q_[2:]]),m['limo'],.062,cols=((.7,1.5),),asp=1.9)
    for x,y,z in((1.22,-.5,.66),(1.52,-.55,.42),(1.05,-.52,1.0),(1.72,-.5,.9)): sfera((x,y,z),.085,m['lim'],(1,1,1.25),3)
    mondo(33,-52,.46,sole=4.4,colsole='#ffdba6',amb='#dfe8ee');area((-3,-4,2),(0,0,0),110,2.5,'#fff0d8');camera((-1.1,-5.2,.05),(.03,0,-.0),48);rendi(F,1800,1280,sp,q=q,esp=.1)
if nome=='scala':
    # la Scala dei Turchi: marna bianca a gradoni sul mare
    nx,ny=420,300;X_,Y_=np.meshgrid(np.linspace(-26,30,nx),np.linspace(-9,40,ny))
    on=lambda x,y:np.sin(x*.21+1.3)*1.6+np.sin(x*.47+y*.13)*.8+np.sin(x*.93-y*.2+2)*.35
    s_=(Y_+on(X_,Y_)+ (X_-2)*.28);h_=np.clip(s_+2,0,26)*.62;st=1.25+.35*np.sin(X_*.09+1);k_=h_/st+.55*np.sin(X_*.17+Y_*.09)+.25*np.sin(X_*.43-Y_*.15+1);f_=np.floor(k_);r_=k_-f_;Z=(f_+np.clip((r_-.50)/.34,0,1)**1.5*.86+r_*.14)*st;Z+=.10*np.sin(X_*1.7+Y_*.6)*np.sin(Y_*1.1);Z=np.where(s_<-2,-1.2,Z-.55);top=np.clip((h_-13.5)/2,0,1);Z+=top*(.8*np.sin(X_*.35)+.5)
    c_=np.ones((nx*ny,4));z_=Z.ravel();w_=np.array(hx('#f4efe2'));g_=np.array(hx('#9aa05c'));o_=np.array(hx('#c9b48a'));tt=top.ravel()[:,None]*.9;c_[:,:3]=w_*(1-.10*(np.sin(z_*5)[:,None]*.5+.5));c_[:,:3]=c_[:,:3]*(1-tt)+g_*tt;ba=np.clip(1-(z_+.3)/.8,0,1)[:,None]*.35;c_[:,:3]=c_[:,:3]*(1-ba)+o_*ba
    i=np.arange(nx*ny).reshape(ny,nx);mesh('marna',np.stack([X_.ravel(),Y_.ravel(),z_],1),np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),mat('marna','#ffffff',.9,.5,2.2,.06,vc=True),col=c_,sm=True)
    mare(-.12,0,0,900,'#1aa3ad',.7,.5);gozzo((-5.5,-6.5,-.3),.5,'#b8512f',1.0);colline((-60,120,-1),160,50,16,'#c9b88f',3,.45,'#d3c6b8',0)
    mondo(13,-78,.62,sole=3.6,colsole='#ffc489',grad=[(.0,'#f9c48d'),(.07,'#f3c9a6'),(.2,'#c5c6cf'),(.5,'#86b0cd'),(.9,'#5f93bd')]);camera((-13,-17,3.6),(3.5,8,4.0),38);rendi(F,900,1200,sp,q=q,esp=.25)

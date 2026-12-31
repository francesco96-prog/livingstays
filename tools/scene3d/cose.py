from casa import *
def scale(x,y,z,m,n=3,w=1.8): [box((x,y-i*.3,z),(w,.32,.16*(n-i)),m,.02) for i in range(n)]
def valigia(c,col='#b8512f',s=1,rz=0,coricata=False):
    m=mat('val'+col,col,.45,.1,30,.05);k=Mt();e=D.objects.new('e',None);C.scene.collection.objects.link(e);O=[box((0,0,.05),(.46,.24,.66),m,.06)]
    for i in(-.15,-.05,.05,.15): O.append(box((i,-.115,.12),(.018,.03,.52),m,.006))
    for i in(-.17,.17):
        for j in(-.07,.07): O.append(cil((i-.015,j,.03),.03,.03,k['ferro'],12,rot=(0,math.pi/2,0)))
    O.append(tubo([(-.1,.06,.7),(-.1,.06,1.02),(.1,.06,1.02),(.1,.06,.7)],.011,k['ferro']));O.append(box((0,0,.71),(.16,.03,.03),k['ferro'],.01))
    for o in O:o.parent=e
    e.location=c;e.scale=(s,)*3;e.rotation_euler=(math.pi/2 if coricata else 0,0,rz);return e
def gruppo(fn,c,rz=0,s=1,rx=0):
    a=set(D.objects);fn();e=D.objects.new('g',None);C.scene.collection.objects.link(e)
    for o in set(D.objects)-a-{e}:
        if o.parent is None:o.parent=e
    e.location=c;e.rotation_euler=(rx,0,rz);e.scale=(s,)*3;return e
def _auto(col='#d9b45b',portapacchi=True):
    b=mat('auto'+col,col,.18,var=.0);b.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8;k=Mt();cr=mat('cromo','#e8e6e0',.12,met=1,var=0);g=mat('vetro_a','#1f3036',.05,var=0);cap=mat('capote','#efe4cc',.7,.2,50,.04)
    def loft(S,m,seg=36,n=3.4):
        V=[];F=[]
        for x,w,z0,z1 in S:
            for t in np.linspace(0,2*np.pi,seg,endpoint=False):
                ct,st=math.cos(t),math.sin(t);V.append((x,math.copysign(abs(ct)**(2/n),ct)*w,(z0+z1)/2+math.copysign(abs(st)**(2/n),st)*(z1-z0)/2))
        for i in range(len(S)-1):
            for j in range(seg):F.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
        F+=[tuple(range(seg)),tuple(range((len(S)-1)*seg,len(S)*seg))[::-1]];o=mesh('loft',V,F,m,sm=True);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=1;return o
    loft([(-1.50,.42,.42,.70),(-1.46,.55,.34,.86),(-1.30,.66,.28,.98),(-.9,.70,.26,1.03),(-.3,.71,.26,1.0),(.4,.71,.26,.98),(.95,.68,.27,.93),(1.30,.62,.29,.84),(1.46,.50,.34,.74),(1.50,.36,.42,.62)],b)
    loft([(-1.20,.44,.90,1.0),(-1.0,.56,.88,1.24),(-.70,.58,.88,1.36),(-.1,.59,.88,1.39),(.28,.57,.88,1.35),(.55,.55,.88,1.14),(.74,.50,.88,.98)],g,n=4)
    loft([(-1.06,.45,1.22,1.27),(-.85,.55,1.24,1.36),(-.55,.57,1.27,1.405),(-.05,.58,1.28,1.42),(.26,.55,1.26,1.385),(.36,.48,1.24,1.31)],b,n=4);box((-.2,0,1.40),(.75,.86,.035),cap,.02)
    for y in(-1,1):
        for a,q in(((-.98,.5,.95),(-.88,.545,1.28)),((-.28,.592,.95),(-.26,.575,1.33)),((.66,.515,.95),(.30,.55,1.32))): tubo([(a[0],a[1]*y,a[2]),(q[0],q[1]*y,q[2])],.028,b)
        box((-.05,.716*y,.74),(.13,.02,.022),cr,.006);tubo([(-1.3,.67*y,.62),(-.3,.725*y,.62),(.9,.695*y,.60),(1.3,.63*y,.57)],.010,cr)
        for x in(-.95,.93):
            cil((x,(.60 if y>0 else -.74),.29),.29,.14,mat('gomma','#1d1c1b',.9,var=0),28,rot=(-math.pi/2,0,0));cil((x,(.735 if y>0 else -.755),.29),.17,.02,cr,24,rot=(-math.pi/2,0,0))
            tubo([(x+.36*math.cos(t),.705*y,.29+.36*math.sin(t)) for t in np.linspace(0,math.pi,16)],.022,b)
        sfera((1.36,.42*y,.72),.105,mat('faro','#fff6de',.1,var=0,em=1.2),(.55,1,1),3);tubo([(1.39,.42*y+.108*math.cos(t),.72+.108*math.sin(t)) for t in np.linspace(0,6.28,20)],.012,cr);sfera((-1.44,.44*y,.62),.05,mat('fanale','#b3261a',.2,var=0,em=.4),(.5,1,1.3),2)
    for x in(1.50,-1.52): tubo([(x-math.copysign(.18,x),-.66,.40),(x,-.45,.40),(x+math.copysign(.03,x),0,.40),(x,.45,.40),(x-math.copysign(.18,x),.66,.40)],.03,cr,res=3)
    if portapacchi:
        for y in np.linspace(-.42,.42,6): tubo([(-.72,y,1.50),(.22,y,1.50)],.012,cr)
        for x in(-.72,.22): tubo([(x,-.46,1.38),(x,-.46,1.52),(x,.46,1.52),(x,.46,1.38)],.014,cr)
        v=valigia((-.47,.02,1.62),'#9c4a2c',.95,0,True);v.rotation_euler=(math.pi/2,0,math.pi/2);v.location=(-.12,.0,1.63);v2=valigia((0,0,0),'#e9dcc0',.7,0,True);v2.rotation_euler=(math.pi/2,0,.1);v2.location=(-.45,.22,1.86);v3=valigia((0,0,0),'#2f6360',.62,0);v3.rotation_euler=(math.pi/2,0,1.45);v3.location=(.0,-.02,1.86)
def auto(c,rz=0,col='#d9b45b',s=1,pp=True): return gruppo(lambda:_auto(col,pp),c,rz,s)
def _gozzo(col='#2f7f92',dentro='#f4efe2'):
    m=mat('sc'+col,col,.4,.15,20,.08);b=mat('sb','#f6f1e4',.4,.1,20,.05);l=mat('lb','#a06a3c',.5,.3,14,.2);V=[];F=[];n=26;k=9
    for i in range(n):
        t=i/(n-1)*2-1;w=.78*max(.0,(1-abs(t)**2.6))**.62+.012;h=.62+.30*abs(t)**2.4;x=t*2.3
        for j in range(k):
            a=(j/(k-1)*2-1);V.append((x+.10*np.sign(t)*abs(t)**6*(1-(1-abs(a))),w*math.copysign(abs(a)**.8,a),h*abs(a)**2.2+.02))
    for i in range(n-1):
        for j in range(k-1): F.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
    o=mesh('sc',V,F,m,sm=True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.05;q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=1
    for s in(0,k-1): tubo([V[i*k+s] for i in range(n)],.035,l);tubo([(V[i*k+s][0],V[i*k+s][1]*1.02,V[i*k+s][2]-.12) for i in range(1,n-1)],.022,b)
    for x in(-1.0,0,1.0): box((x,0,.40),(.26,1.30,.045),l,.01)
    box((0,0,.16),(2.9,.8,.03),l,.01);tubo([(-.2,-1.5,.35),(.3,.9,.72)],.02,l);tubo([(.3,1.5,.35),(.1,-.9,.72)],.02,l)
def gozzo(c,rz=0,col='#2f7f92',s=1): return gruppo(lambda:_gozzo(col),c,rz,s)
def mare(z=0,x=0,y=0,L=900,col='#1c7f92',bump=1,sc=.8):
    m=mat('mare'+col,col,.08,var=0);t=m.node_tree;N=t.nodes;b=N['Principled BSDF'];g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,2.2,1);w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc;w.inputs['Detail'].default_value=5;w.inputs['Roughness'].default_value=.55;p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=.55*bump;cd=N.new('ShaderNodeCameraData');mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=12;mr.inputs[2].default_value=170;mr.inputs[3].default_value=.55*bump;mr.inputs[4].default_value=.0;t.links.new(cd.outputs['View Distance'],mr.inputs[0]);t.links.new(mr.outputs[0],p.inputs['Strength']);p.inputs['Distance'].default_value=.35;t.links.new(g.outputs['Position'],mp.inputs[0]);t.links.new(mp.outputs[0],w.inputs[0]);t.links.new(w.outputs[0],p.inputs['Height']);t.links.new(p.outputs[0],b.inputs['Normal']);b.inputs['Specular IOR Level'].default_value=.6
    return mesh('mare',[(x-L,y-L,z),(x+L,y-L,z),(x+L,y+L,z),(x-L,y+L,z)],[(0,1,2,3)],m)
def etna(c,R=300,H=110,foschia='#a9c3cc',q=.55,neve=True):
    n=260;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g,g);r=np.hypot(X,Y);an=np.arctan2(Y,X);z=np.interp(r,[0,.03,.05,.12,.25,.45,.7,1],[.955,.99,.97,.80,.52,.25,.07,0])
    def ns(k):
        import cv2
        return cv2.resize(NR.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)
    try: nn=sum(a*(1-abs(2*ns(k)-1)) for k,a in((8,.5),(17,.28),(38,.15),(80,.08)))
    except ImportError: nn=np.zeros((n,n))+.5
    ri=np.sin(an*11+nn*9)*.5+np.sin(an*23+nn*14)*.3;z=z+(nn-.5)*np.clip(r*3,0,1)*np.clip(1.05-r,0,1)*.17+ri*.018*np.clip(r*5,0,1)*np.clip(1-r,0,1);z=np.maximum(z,0)
    f=np.array(hx(foschia));def_=lambda h:np.array(hx(h));K=np.ones((n*n,4));zz=(z+(nn-.5)*.10).ravel()[:,None];mx=lambda a,b,t:a+(b-a)*np.clip(t,0,1);k=mx(def_('#7f8f58'),def_('#5d6f45'),(zz-.10)/.15);k=mx(k,def_('#6d5648'),(zz-.33)/.12);k=mx(k,def_('#463a37'),(zz-.55)/.15)
    if neve:k=mx(k,def_('#f7f7f5'),(zz-.80+(ri.ravel()[:,None])*.05+(nn.ravel()[:,None]-.5)*.25)/.06)
    K[:,:3]=mx(k,f,q);V=np.stack([c[0]+X.ravel()*R,c[1]+Y.ravel()*R,c[2]+z.ravel()*H],1);i=np.arange(n*n).reshape(n,n);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);return mesh('etna',V,F,mat('etna','#ffffff',1,var=0,vc=True),col=K,sm=True)
def fumo(c,s,n=26,dx=1):
    m=D.materials.new('fumo');m.use_nodes=True;t=m.node_tree;N=t.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*hx('#fff4e6'),1);e.inputs[1].default_value=.95;tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;mt=N.new('ShaderNodeMath');mt.operation='POWER';mt.inputs[1].default_value=2.2;iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L=t.links.new;L(lw.outputs[1],iv.inputs[1]);L(iv.outputs[0],mt.inputs[0]);ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.16;L(mt.outputs[0],ml.inputs[0]);L(ml.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
    for i in range(n): u=i/n;q=sfera((c[0]+dx*s*(u**1.2)*4.2+R.uniform(-.25,.25)*s*u,c[1],c[2]+s*(1.25*u**.6)+R.uniform(-.2,.2)*s*u),s*(.14+u*.75),m,(1.5,1,.62),3);q.visible_shadow=False
def colline(c,L,P,H,col='#8a9255',seme=1,q=.3,foschia='#b9cbd0',alberi=0):
    nx,ny=160,50;g=np.random.default_rng(seme);X,Y=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny));z=sum(a*np.sin(X*k*6.28+p+Y*e) for a,k,p,e in((.45,1.1,g.uniform(0,6),2),(.28,2.3,g.uniform(0,6),3),(.12,5,g.uniform(0,6),5),(.05,11,g.uniform(0,6),8)))+.7;z=np.maximum(z,0)*np.sin(np.clip(Y*1.0,0,1)*math.pi)**.8*np.sin(np.clip(X,0,1)*math.pi)**.35*H;V=np.stack([c[0]+(X.ravel()-.5)*L,c[1]+Y.ravel()*P,c[2]+z.ravel()],1);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);a=np.array(hx(col));f=np.array(hx(foschia));K=np.ones((nx*ny,4));kk=np.clip(z.ravel()/max(H,1e-3),0,1)[:,None];K[:,:3]=(a*(1-kk*.35)+np.array(hx('#b9a25e'))*kk*.35)*(1-q)+f*q;mesh('col',V,F,mat('coll','#ffffff',1,.8,.6,.22,vc=True),col=K,sm=True)
    if alberi:
        m=Mt()
        for _ in range(alberi):
            j=g.integers(nx*8,nx*30);p=V[j];sfera((p[0],p[1],p[2]+.4),g.uniform(.6,1.5),mat('cesp%d'%g.integers(0,3),('#5c6d3a','#71803f','#4d6238')[g.integers(0,3)],1,1.5,3,.25),(1,1,.8),2)
def tavolo(c,r=.45,h=.74,m=None,tov=None,sedie=0,rz=0):
    k=Mt();m=m or k['ferro'];x,y,z=c;cil((x,y,z+h),r,.03,m if not tov else tov,32);tubo([(x,y,z),(x,y,z+h)],.025,k['ferro']);[tubo([(x,y,z+.18),(x+math.cos(a)*r*.7,y+math.sin(a)*r*.7,z+.01)],.014,k['ferro']) for a in(.5,2.6,4.7)]
    for i in range(sedie):
        a=rz+i*2*math.pi/sedie;sedia((x+math.cos(a)*(r+.42),y+math.sin(a)*(r+.42),z),a+math.pi/2)
def sedia(c,rz=0,col='#2f6360'):
    m=mat('sed'+col,col,.45,.1,20,.05)
    def f():
        box((0,0,.44),(.40,.40,.03),m,.01)
        for i in(-.18,.18):
            tubo([(i,.18,0),(i,.18,.44),(i,.22,.88)],.013,m);tubo([(i,-.18,0),(i,-.18,.44)],.013,m)
        for i in(-.12,0,.12): tubo([(i,.19,.46),(i,.22,.88)],.009,m)
        tubo([(-.18,.22,.88),(.18,.22,.88)],.015,m)
    gruppo(f,c,rz)
def calici(c,col='#8d1f2b'):
    v=mat('vet','#ffffff',.02,trans=1,var=0);w=mat('vino'+col,col,.05,trans=.5,var=0);x,y,z=c
    lathe((x,y,z),[(0,0),(.035,.002),(.005,.01),(.005,.09),(.03,.11),(.042,.15),(.034,.20)],v);lathe((x,y,z),[(0,.112),(.027,.113),(.038,.145),(0,.146)],w)
def bottiglia(c,col='#23341f'):
    lathe(c,[(0,0),(.037,.0),(.038,.19),(.014,.25),(.014,.31),(0,.31)],mat('bott'+col,col,.08,var=0));lathe(c,[(.0385,.05),(.0387,.14)],mat('etich','#f2e8d0',.8,var=0))
def treppiede(c,rz=0,s=1):
    k=Mt();n=mat('fot','#1c1b1a',.4,var=0)
    def f():
        for a in(.3,2.4,4.5): tubo([(0,0,1.25),(math.cos(a)*.42,math.sin(a)*.42,0)],.016,n)
        tubo([(0,0,1.1),(0,0,1.42)],.018,n);box((0,0,1.42),(.20,.11,.15),n,.02);box((0,0,1.56),(.08,.08,.04),n,.01);cil((0,-.05,1.495),.052,.13,n,24,rot=(math.pi/2,0,0));cil((0,-.175,1.495),.045,.008,mat('lente','#24506b',.03,var=0,met=.3),24,rot=(math.pi/2,0,0))
    gruppo(f,c,rz,s)
def softbox(c,rz=0,e=3,s=1):
    n=mat('fot','#1c1b1a',.4,var=0)
    def f():
        for a in(.3,2.4,4.5): tubo([(0,0,.5),(math.cos(a)*.4,math.sin(a)*.4,0)],.014,n)
        tubo([(0,0,.4),(0,0,1.9)],.016,n);box((0,-.1,1.65),(.72,.22,.72),n,.05,rot=(0,0,0));box((0,-.225,1.68),(.66,.012,.66),mat('soft%g'%e,'#fff8ea',.9,var=0,em=e),.01)
    gruppo(f,c,rz,s)
def scala(c,rz=0,h=1.7):
    l=mat('scalal','#c99a5b',.6,.3,14,.15)
    def f():
        for s in(-1,1):
            for x in(-.2,.2): tubo([(x*1.15,s*.38,0),(x*.8,0,h)],.022,l)
        for i in range(1,6): q=i/6;box((0,-.38*(1-q),h*q),(.42*(1.1-.3*q),.10,.025),l,.004)
    gruppo(f,c,rz)
def lampada(c,h=1.55,e=8,col='#f2dcb0'):
    k=Mt();x,y,z=c;cil((x,y,z),.14,.02,k['ferro']);tubo([(x,y,z),(x,y,z+h)],.012,k['ferro']);lathe((x,y,z+h-.08),[(.20,0),(.13,.26)],mat('parl%g'%e,col,.9,var=0,em=e,emc='#ffc070'))
def albero_mare(c): pass

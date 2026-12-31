import bpy,math,random,sys,os,time
import numpy as np
from mathutils import Vector,Matrix,Euler
R=random.Random(4);NR=np.random.default_rng(4);C=bpy.context;D=bpy.data
def pulisci():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global C,D;C=bpy.context;D=bpy.data;MT.clear()
MT={}
def hx(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92 for c in v)
def mat(n,col='#ffffff',ru=.85,bump=0,sc=6,var=.10,em=0,vc=False,trans=0,met=0,emc=None,ior=None,wave=False):
    if n in MT: return MT[n]
    m=D.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;b=N['Principled BSDF'];L=t.links.new
    b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=met;b.inputs['Base Color'].default_value=(*hx(col),1)
    if trans: b.inputs['Transmission Weight'].default_value=trans
    src=None
    if vc:
        a=N.new('ShaderNodeVertexColor');a.layer_name='c';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[6].default_value=(*hx(col),1);L(a.outputs[0],mx.inputs[7]);src=mx.outputs[2]
    if var or bump:
        g=N.new('ShaderNodeNewGeometry');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=8;no.inputs['Roughness'].default_value=.62;L(g.outputs['Position'],no.inputs['Vector'])
        if var:
            r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.3;r.inputs['From Max'].default_value=.7;r.inputs['To Min'].default_value=1-var*1.6;r.inputs['To Max'].default_value=1+var*.6
            n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=sc*.16;n2.inputs['Detail'].default_value=5;L(g.outputs['Position'],n2.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='ADD';L(no.outputs[0],ad.inputs[0]);L(n2.outputs[0],ad.inputs[1]);hv=N.new('ShaderNodeMath');hv.operation='MULTIPLY';hv.inputs[1].default_value=.5;L(ad.outputs[0],hv.inputs[0]);L(hv.outputs[0],r.inputs[0])
            mm=N.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1
            if src: L(src,mm.inputs[6])
            else: mm.inputs[6].default_value=(*hx(col),1)
            cb=N.new('ShaderNodeCombineColor');[L(r.outputs[0],cb.inputs[i]) for i in range(3)];L(cb.outputs[0],mm.inputs[7]);src=mm.outputs[2]
        if bump:
            bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=min(1,bump);bp.inputs['Distance'].default_value=.02*max(1,bump);L(no.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    if src: L(src,b.inputs['Base Color'])
    if em: b.inputs['Emission Color'].default_value=(*hx(emc or col),1);b.inputs['Emission Strength'].default_value=em
    MT[n]=m;return m
def ogg(n,me,m,loc=(0,0,0),rot=(0,0,0),sm=False):
    o=D.objects.new(n,me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if m and hasattr(me,'materials'): me.materials.append(m)
    if sm and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def mesh(n,v,f,m,col=None,sm=False,**k):
    me=D.meshes.new(n);me.from_pydata([tuple(map(float,a)) for a in v],[],[tuple(map(int,a)) for a in f]);me.update()
    if col is not None:
        a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.asarray(col,np.float32).ravel())
    return ogg(n,me,m,sm=sm,**k)
def box(c,s,m,bev=.012,rot=(0,0,0),n='b'):
    x,y,z=c;a,b,h=[q/2 for q in s];v=[(i*a,j*b,k*h) for i in(-1,1) for j in(-1,1) for k in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh(n,v,f,m,loc=(x,y,z+h),rot=rot)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    return o
def cil(c,r,h,m,seg=20,r2=None,rot=(0,0,0),sm=True):
    r2=r if r2 is None else r2;a=np.linspace(0,2*np.pi,seg,endpoint=False);v=[(r*math.cos(t),r*math.sin(t),0) for t in a]+[(r2*math.cos(t),r2*math.sin(t),h) for t in a];f=[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]+[tuple(range(seg))[::-1],tuple(range(seg,2*seg))]
    o=mesh('c',v,f,m,loc=c,rot=rot)
    if sm:
        for p in o.data.polygons[:seg]: p.use_smooth=True
    return o
def tubo(p,r,m,cyc=False,res=2):
    cu=D.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res;s=cu.splines.new('POLY');s.points.add(len(p)-1)
    for i,q in enumerate(p): s.points[i].co=(*q,1)
    s.use_cyclic_u=cyc;return ogg('t',cu,m)
def lathe(c,pr,m,seg=28,sc=1):
    a=np.linspace(0,2*np.pi,seg,endpoint=False);v=[];f=[]
    for r,z in pr: v+=[(r*sc*math.cos(t),r*sc*math.sin(t),z*sc) for t in a]
    for i in range(len(pr)-1):
        for j in range(seg): f.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    return mesh('l',v,f,m,loc=c,sm=True)
def sfera(c,r,m,s=(1,1,1),sub=3,rot=(0,0,0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=c,rotation=rot);o=C.object;o.scale=s;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def muro(orig,ux,L,H,th,buchi,m,rz=0):
    """parete: buchi = (x,z,w,h,'r'|'a')"""
    cu=D.curves.new('m','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=th/2;cu.bevel_depth=.008
    def sp(P):
        s=cu.splines.new('POLY');s.points.add(len(P)-1)
        for i,(x,y) in enumerate(P): s.points[i].co=(x,y,0,1)
        s.use_cyclic_u=True
    sp([(0,0),(L,0),(L,H),(0,H)])
    for x,z,w,h,k in buchi:
        if k=='a':
            r=w/2;P=[(x,z),(x+w,z)]+[(x+r+r*math.cos(t),z+h-r+r*math.sin(t)) for t in np.linspace(0,math.pi,17)]
        else: P=[(x,z),(x+w,z),(x+w,z+h),(x,z+h)]
        sp(P)
    return ogg('muro',cu,m,loc=orig,rot=(math.pi/2,0,rz))
def tegole(o,u,v,lu,lv,m,r=.105,l=.46,step=.34):
    """falda: o angolo in basso, u lungo la gronda, v verso il colmo"""
    o,u,v=map(np.array,(o,u,v));u=u/np.linalg.norm(u);v=v/np.linalg.norm(v);n=np.cross(u,v);V=[];F=[];K=[]
    nc=int(lu/(r*2.05));nr=int(np.ceil(lv/step))
    for i in range(nc+1):
        for j in range(nr):
            for s in(0,1):
                c=NR.uniform(.62,1.12);k=(c*NR.uniform(.96,1.08),c*NR.uniform(.9,1.02),c*NR.uniform(.82,1.02),1);b=len(V);cu=(i+.5*s)*lu/(nc+.5)*1.0
                for q,(w,li) in enumerate(((0,1.06),(l,.86))):
                    p=o+u*(cu+NR.normal(0,.004))+v*(j*step+w)+n*((.045 if q==0 else 0)+(.055 if s==0 else 0)+.02)
                    for t in np.linspace(0,math.pi,7):
                        z=math.sin(t)*r*li*(1 if s==0 else -1)+(r*.9 if s else 0);V.append(p+u*math.cos(t)*r*li+n*z*.8);K.append(k)
                for t in range(6): F.append((b+t,b+t+1,b+8+t,b+7+t) if s==0 else (b+t+1,b+t,b+7+t,b+8+t))
    ob=mesh('teg',V,F,m,col=K,sm=True);q=ob.modifiers.new('s','SOLIDIFY');q.thickness=.014;return ob
def foglie(P,m,sz=.05,jit=.5,cols=((.7,1.2),),asp=1.7,up=.3):
    """nuvola di foglie: P punti (n,3)"""
    P=np.asarray(P);n=len(P);a=NR.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=NR.normal(size=(n,3));b[:,2]+=up;b-=a*(a*b).sum(1)[:,None];b/=np.linalg.norm(b,axis=1)[:,None];s=sz*NR.uniform(1-jit,1+jit,(n,1));c=np.cross(a,b)
    V=np.stack([P-a*s*asp,P-b*s*.55+c*s*.15,P+a*s*asp,P+b*s*.55+c*s*.15],1).reshape(-1,3);F=np.arange(n*4).reshape(-1,4);k=NR.uniform(cols[0][0],cols[0][1],n);K=np.ones((n*4,4));K[:,:3]=np.repeat(np.stack([k*NR.uniform(.85,1.15,n),k,k*NR.uniform(.7,1.1,n)],1),4,0);return mesh('f',V,F,m,col=K)
def nuvola(c,r,n,shell=.45):
    a=NR.normal(size=(n,3));a/=np.linalg.norm(a,axis=1)[:,None];d=NR.uniform(shell**3,1,(n,1))**(1/3);return np.array(c)+a*d*np.array(r)
def Mt():
    return dict(verde=mat('verde','#5d7f35',.6,vc=True,var=0),limo=mat('limo','#3f6a2a',.5,vc=True,var=0),oliv=mat('oliv','#8c9a72',.6,vc=True,var=0),cipr=mat('cipr','#2f4d2b',.7,vc=True,var=0),boug=mat('boug','#c8306f',.6,vc=True,var=0),tronco=mat('tronco','#6d5642',.95,1,14,.25),cotto=mat('cotto','#b9643c',.85,.4,20,.18),terra=mat('terra','#8a6446',1,1.5,9,.25),ferro=mat('ferro','#25231f',.45,met=.6,var=0),legno=mat('legno','#8b5e3a',.6,.5,9,.25),lim=mat('lim','#f0c22c',.45,.2,40,.06),bianco=mat('bianco','#f5efe3',.8,.2,14,.05),stoffa=mat('stoffa','#f3ead9',.95,.4,60,.05))
def limone(c,h=2,r=.75,n=5200,frutti=26):
    m=Mt();x,y,z=c;tubo([(x,y,z),(x+.03,y+.02,z+h*.3),(x-.02,y,z+h*.62)],.05,m['tronco'])
    for a in range(5): t=a*1.3;tubo([(x,y,z+h*.5),(x+math.cos(t)*r*.5,y+math.sin(t)*r*.5,z+h*.8)],.025,m['tronco'])
    P=np.concatenate([nuvola((x+R.uniform(-.35,.35)*r,y+R.uniform(-.35,.35)*r,z+h*.8+R.uniform(-.25,.3)*r),(r*.72,)*3,n//6) for _ in range(6)]);foglie(P,m['limo'],.05,cols=((.55,1.5),))
    for p in nuvola((x,y,z+h*.76),(r*.98,r*.98,r*.8),frutti,.93): sfera(p,.05,m['lim'],(1,1,1.25),2)
def ulivo(c,h=2.6,r=1,n=9000):
    m=Mt();x,y,z=c;P=[(x+math.sin(i*1.1)*.07,y+math.cos(i*1.7)*.06,z+i*h*.09) for i in range(6)];tubo(P,.13,m['tronco']);tubo([P[2],(x+.12,y,z+h*.3),(x+.3,y+.1,z+h*.6)],.08,m['tronco']);tubo([P[3],(x-.25,y-.1,z+h*.6)],.07,m['tronco'])
    foglie(np.concatenate([nuvola((x+R.uniform(-.6,.6)*r,y+R.uniform(-.6,.6)*r,z+h*.78+R.uniform(-.3,.35)*r),(r*.55,r*.55,r*.42),n//9) for _ in range(9)]),m['oliv'],.045,cols=((.55,1.35),),asp=2.3)
def cipresso(c,h=4,r=.42,n=9000):
    m=Mt();x,y,z=c;cil((x,y,z),.07,h*.2,m['tronco']);t=NR.uniform(0,1,n)**1.15;w=np.sin(np.clip(t*.94+.06,0,1)**.62*math.pi)**.8*r;a=NR.uniform(0,2*np.pi,n);q=NR.uniform(.55,1,n);foglie(np.stack([x+np.cos(a)*w*q,y+np.sin(a)*w*q,z+.18+t*h],1),m['cipr'],.055,cols=((.5,1.35),),up=2)
def vaso(c,s=1,pianta='verde',alt=.3):
    m=Mt();lathe(c,[(0,0),(.13,0),(.15,.02),(.19,.26),(.215,.27),(.215,.32),(.18,.32),(.165,.27),(0,.27)],m['cotto'],sc=s)
    if pianta: foglie(nuvola((c[0],c[1],c[2]+(.32+alt*.6)*s),(.26*s,.26*s,alt*s),int(900*s*s)+300,.2),m[pianta],.04,cols=((.6,1.4),))
def buganvillea(P,n=5000,w=.28):
    """P punti lungo il muro"""
    m=Mt();P=np.array(P);seg=NR.integers(0,len(P)-1,n);t=NR.uniform(0,1,(n,1));Q=P[seg]*(1-t)+P[seg+1]*t+NR.normal(size=(n,3))*w*np.array([1,.45,1])*.55;k=NR.uniform(0,1,n)<.68;foglie(Q[k],m['boug'],.042,cols=((.6,1.5),),asp=1.15);foglie(Q[~k],m['limo'],.045,cols=((.6,1.4),));tubo([tuple(p) for p in P],.03,m['tronco'])
def persiana(c,w,h,m,rz=0,ap=0):
    """anta: c cardine in basso; ap apertura gradi; verso +x locale"""
    p=D.objects.new('p',None);C.scene.collection.objects.link(p);p.location=c;p.rotation_euler=(0,0,rz+math.radians(ap));O=[box((w/2,0,0),(w,.035,.05),m,.004),box((w/2,0,h-.05),(w,.035,.05),m,.004),box((w/2,0,h*.5),(w,.035,.05),m,.004),box((.025,0,0),(.05,.038,h),m,.004),box((w-.025,0,0),(.05,.038,h),m,.004)]
    for zz in(.05,h*.5+.05): O.append(box((w/2,.012,zz),(w-.09,.006,h*.5-.1),m,0))
    k=int(h/.062)
    for i in range(k): O.append(box((w/2,0,.05+i*(h-.1)/k),(w-.08,.05,.010),m,0,rot=(math.radians(38),0,0)))
    for o in O:o.parent=p
    return p
def finestra(x,y,z,w,h,rz=0,per='#3f6b5d',ap=165,luce=0,front=-1,arco=False):
    """finestra sul muro frontale (guarda -y); x,z angolo in basso"""
    vm=mat('vetro_l' if luce else 'vetro','#ffd79a' if luce else '#8fa9ad',.12,var=0,em=luce,emc='#ffb765');f=mat('infisso','#efe6d4',.6,.1,20,.05);pm=mat('per'+per,per,.55,.15,20,.12) if per else None;H=h-(w/2 if arco else 0)
    box((x+w/2,y+.10,z),(w,.012,h),vm,0)
    for a in(0,w-.05,w/2-.025): box((x+a+.025,y+.07,z),(.05,.05,h),f,.004)
    for a in(0,h-.05,h*.62): box((x+w/2,y+.07,z+a),(w,.05,.05),f,.004)
    if per and ap is not None: persiana((x,y-(.215 if ap else .12),z),w/2,H,pm,0,-ap if ap else 0);q=persiana((x+w,y-(.215 if ap else .12),z),w/2,H,pm,math.pi,ap if ap else 0)
def ringhiera(P,z,h,m,passo=.10):
    for a,b in zip(P,P[1:]):
        a=np.array(a);b=np.array(b);L=np.linalg.norm(b-a);n=max(1,int(L/passo))
        for i in range(n+1):
            p=a+(b-a)*i/n;tubo([(p[0],p[1],z),(p[0],p[1],z+h)],.008,m,res=1)
        for zz,rr in((z+.03,.012),(z+h,.02),(z+h*.82,.010)): tubo([(*a,zz),(*b,zz)],rr,m,res=1)
def lucine(a,b,n=14,cade=.35,forza=40):
    m=mat('lamp'+str(forza),'#ffdf9e',.4,var=0,em=forza,emc='#ffb55a');a=np.array(a);b=np.array(b);P=[tuple(a+(b-a)*t-np.array([0,0,cade*4*t*(1-t)])) for t in np.linspace(0,1,n)];tubo(P,.006,Mt()['ferro'],res=1)
    for p in P[1:-1]: sfera((p[0],p[1],p[2]-.05),.034,m,sub=2)
def lastre(x0,y0,x1,y1,z,m,s=.6,th=.05,gap=.02):
    y=y0
    while y<y1-.05:
        dy=min(R.uniform(.75,1.2)*s,y1-y);x=x0
        while x<x1-.05:
            dx=min(R.uniform(.7,1.6)*s,x1-x);o=box((x+dx/2,y+dy/2,z+R.uniform(-.006,.006)),(dx-gap,dy-gap,th),m,.012);c=R.uniform(.82,1.08);a=o.data.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',[c,c*R.uniform(.97,1.01),c*R.uniform(.92,1),1]*8);x+=dx
        y+=dy
def erba(P,m,h=.12,n=1):
    P=np.asarray(P);k=len(P);d=NR.normal(size=(k,3))*.4;d[:,2]=1;s=NR.uniform(.5,1.3,(k,1))*h;w=NR.normal(size=(k,3));w[:,2]=0;w/=np.linalg.norm(w,axis=1)[:,None];V=np.stack([P-w*.008,P+w*.008,P+d*s],1).reshape(-1,3);c=NR.uniform(.6,1.4,k);K=np.ones((k*3,4));K[:,:3]=np.repeat(np.stack([c*1.1,c,c*.8],1),3,0);mesh('e',V,np.arange(k*3).reshape(-1,3),m,col=K)
def mondo(el=22,az=-50,forza=.35,cielo=None,sole=3.2,colsole='#ffd9a8',amb=None,ampiezza=2.2,grad=None):
    w=D.worlds.new('w');C.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background']
    if grad:
        N=w.node_tree.nodes;L=w.node_tree.links.new;g=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');rp=N.new('ShaderNodeValToRGB');L(g.outputs['Generated'],sx.inputs[0]);L(sx.outputs[2],rp.inputs[0]);L(rp.outputs[0],b.inputs[0]);b.inputs[1].default_value=forza;e=rp.color_ramp.elements
        while len(e)<len(grad): e.new(.5)
        for i,(p,cc) in enumerate(grad): e[i].position=p;e[i].color=(*hx(cc),1)
    elif amb: b.inputs[0].default_value=(*hx(amb),1);b.inputs[1].default_value=forza
    else:
        s=w.node_tree.nodes.new('ShaderNodeTexSky');s.sky_type='NISHITA';s.sun_disc=False;s.sun_elevation=math.radians(max(el,4));s.sun_rotation=math.radians(az);w.node_tree.links.new(s.outputs[0],b.inputs[0]);b.inputs[1].default_value=forza
    if sole:
        l=D.lights.new('s','SUN');l.energy=sole;l.color=hx(colsole);l.angle=math.radians(ampiezza);o=D.objects.new('s',l);C.scene.collection.objects.link(o);o.rotation_euler=Euler((math.radians(90-el),0,math.radians(az)))
def punto(c,e,col='#ffb765',r=.08):
    l=D.lights.new('p','POINT');l.energy=e;l.color=hx(col);l.shadow_soft_size=r;o=D.objects.new('p',l);o.location=c;C.scene.collection.objects.link(o);return o
def area(c,mira,e,s,col='#fff3e0'):
    l=D.lights.new('a','AREA');l.energy=e;l.size=s;l.color=hx(col);o=D.objects.new('a',l);o.location=c;o.rotation_euler=(Vector(mira)-Vector(c)).to_track_quat('-Z','Y').to_euler();C.scene.collection.objects.link(o)
def camera(c,mira,lens=50,ortho=None,sx=0,sy=0,dof=None):
    k=D.cameras.new('c');o=D.objects.new('c',k);C.scene.collection.objects.link(o);o.location=c;o.rotation_euler=(Vector(mira)-Vector(c)).to_track_quat('-Z','Y').to_euler();k.lens=lens;k.shift_x=sx;k.shift_y=sy;k.clip_end=3000
    if ortho:k.type='ORTHO';k.ortho_scale=ortho
    if dof:k.dof.use_dof=True;k.dof.focus_distance=dof[0];k.dof.aperture_fstop=dof[1]
    C.scene.camera=o;return o
def rendi(f,W,H,sp=48,trasp=False,esp=0,look='AgX - Medium High Contrast',den=True,q=1):
    s=C.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=sp;c.use_denoising=den;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=40;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.film_transparent=trasp;s.view_settings.view_transform='AgX';s.view_settings.look=look;s.view_settings.exposure=esp;s.render.resolution_x=int(W*q);s.render.resolution_y=int(H*q);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if trasp else 'RGB';s.render.filepath=f;t=time.time();bpy.ops.render.render(write_still=True);print('FATTO',f,round(time.time()-t),'s',flush=True)

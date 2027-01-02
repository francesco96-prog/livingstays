"""Modelli per il configuratore 3D della pagina Proprietari: case, luoghi ed extra, ognuno in un file .glb leggero.
Uso: python conf.py [nomi…]  →  o/conf/*.glb (poi gltfpack -cc). Le ombre morbide sono gia' nei colori dei vertici."""
import lib,casa as K,cose as Q,sys,os,math,random
import bmesh
_box,_fo,_er,_teg,_cil,_sf,_lathe,_tubo=lib.box,lib.foglie,lib.erba,lib.tegole,lib.cil,lib.sfera,lib.lathe,lib.tubo
def box(c,s,m,bev=.012,rot=(0,0,0),n='b'): return _box(c,s,m,bev if bev>=.03 else 0,rot,n)
def foglie(P,m,sz=.05,jit=.5,cols=((.7,1.2),),asp=1.7,up=.3):
    k=7;P=lib.np.asarray(P);P=P[::k];return _fo(P,m,sz*2.35,jit,cols,asp*.85,up)
def erba(P,m,h=.12,n=1): return _er(lib.np.asarray(P)[::5],m,h*1.3)
def sfera(c,r,m,s=(1,1,1),sub=3,rot=(0,0,0)): return _sf(c,r,m,s,1 if r<.08 else 2,rot)
def cil(c,r,h,m,seg=20,**k): return _cil(c,r,h,m,min(seg,12),**k)
def lathe(c,pr,m,seg=28,sc=1): return _lathe(c,pr,m,12,sc)
def tubo(p,r,m,cyc=False,res=2): return _tubo(p,r,m,cyc,0 if r<.03 else 1)
def tegole(o,u,v,lu,lv,m,r=.105,l=.46,step=.34):
    t=_teg(o,u,v,lu,lv,m,r*1.7,l*1.7,step*1.7);t.modifiers.clear();return t
for M in(lib,K,Q):
    for n in('box','foglie','erba','sfera','cil','lathe','tubo','tegole'): setattr(M,n,globals()[n])
from cose import *
from lib import D,C
np=lib.np
nomi=sys.argv[1:] or ['villa','appartamento','casale','suite','annesso','mare','citta','campagna','etna','piscina','giardino','terrazza','auto']
OUT='o/conf';os.makedirs(OUT,exist_ok=True)
def _pulisci():
    lib.pulisci()
    for M in(K,Q,sys.modules[__name__]): M.D=lib.D;M.C=lib.C
    global D,C;D=lib.D;C=lib.C
CL=lambda n:'facciata' if n.startswith('intonaco') else 'vetro' if n.startswith('vetro') and n!='vetro_a' else 'luce' if n.startswith(('lamp','parl','bulb','faro')) else 'acqua' if n.startswith('pisc') else 'solido'
def esporta(nome,ao=.9,terra=True):
    C.view_layer.update();dg=C.evaluated_depsgraph_get();G={}
    for o in list(D.objects):
        if o.type not in('MESH','CURVE'): continue
        me=D.meshes.new_from_object(o.evaluated_get(dg));mt=next((x for x in o.data.materials if x),None);k=CL(mt.name if mt else '')
        b=mt.node_tree.nodes['Principled BSDF'] if mt else None
        col=lib.MT_COL.get(mt.name,(.8,.8,.8)) if mt else (.8,.8,.8)
        bm=bmesh.new();bm.from_mesh(me);bm.transform(o.matrix_world);D.meshes.remove(me);len(bm.faces)<4000 and len(bm.faces)>5 and bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
        bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
        if k in('solido','facciata') and len(bm.faces)<600:
            bmesh.ops.triangulate(bm,faces=bm.faces[:])
            for _ in range(5):
                L=[e for e in bm.edges if e.calc_length()>(.55 if nome not in LU else 1.1)]
                if not L: break
                bmesh.ops.subdivide_edges(bm,edges=L,cuts=1);bmesh.ops.triangulate(bm,faces=bm.faces[:])
            if len(bm.faces)>5: bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
        la=bm.verts.layers.float_color.get('c');lc=bm.verts.layers.float_color.new('col');rr=random.Random(len(bm.verts))
        for v in bm.verts:
            a=v[la] if la else (1,1,1,1);p=v.co;n_=1+.07*math.sin(p.x*3.1+p.z*2.3)*math.sin(p.y*2.7+p.z*3.9) if k!='facciata' else 1+.05*math.sin(p.x*1.7+p.z*2.9)*math.sin(p.y*2.1)
            v[lc]=tuple((1 if k=='facciata' else col[i])*a[i]*n_ for i in range(3))+(1,)
        m2=D.meshes.new('t');bm.to_mesh(m2);bm.free();G.setdefault(k,[]).append((m2,any(p.use_smooth for p in m2.polygons)))
    for o in list(D.objects): D.objects.remove(o)
    FI=[]
    for k,Ms in G.items():
        os_=[]
        for m2,_ in Ms: o=D.objects.new('x',m2);C.scene.collection.objects.link(o);os_.append(o)
        bpy.ops.object.select_all(action='DESELECT')
        for o in os_:o.select_set(True)
        C.view_layer.objects.active=os_[0]
        if len(os_)>1: bpy.ops.object.join()
        o=C.view_layer.objects.active;o.name=k;o.data.materials.clear();m=D.materials.new('M_'+k);m.use_nodes=True;o.data.materials.append(m)
        for p in o.data.polygons:p.material_index=0
        for a in [a.name for a in o.data.color_attributes if a.name!='col']: o.data.color_attributes.remove(o.data.color_attributes[a])
        FI.append(o)
    pv=None
    if terra and nome not in LU: bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.03));pv=C.object
    s=C.scene;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.device='CPU';w=D.worlds.new('w');s.world=w;w.light_settings.distance=2.2 if nome not in LU else 3.5
    tot=0
    for o in FI:
        if o.name not in('solido','facciata'): continue
        at=o.data.color_attributes.new('ao','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=at
        if not o.data.uv_layers: o.data.uv_layers.new(name='u')
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o
        s.render.bake.target='VERTEX_COLORS';bpy.ops.object.bake(type='AO',target='VERTEX_COLORS')
        n=len(o.data.vertices);a=np.zeros(n*4,np.float32);c=np.zeros(n*4,np.float32);o.data.color_attributes['ao'].data.foreach_get('color',a);o.data.color_attributes['col'].data.foreach_get('color',c);a=a.reshape(-1,4);c=c.reshape(-1,4);f=(1-ao)+ao*np.clip(a[:,:1],0,1)**.9;f=np.maximum(f,.5 if o.name=='facciata' else .45);c[:,:3]*=f;o.data.color_attributes['col'].data.foreach_set('color',c.ravel());o.data.color_attributes.remove(o.data.color_attributes['ao']);o.data.color_attributes.active_color=o.data.color_attributes['col']
    if pv: D.objects.remove(pv)
    bpy.ops.object.select_all(action='DESELECT')
    for o in FI: o.select_set(True);tot+=sum(len(p.vertices)-2 for p in o.data.polygons);o.data.color_attributes.active_color=o.data.color_attributes['col'];o.data.color_attributes.render_color_index=0
    for o in FI:                               # oltre 1 il formato ricomincia da zero (macchie nere)
        n=len(o.data.vertices);c=np.zeros(n*4,np.float32);o.data.color_attributes['col'].data.foreach_get('color',c);o.data.color_attributes['col'].data.foreach_set('color',np.clip(c,0,1))
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{nome}.glb',use_selection=True,export_vertex_color='ACTIVE',export_normals=True,export_texcoords=False,export_materials='EXPORT',export_yup=True,export_animations=False)
    print('FATTO',nome,tot,os.path.getsize(f'{OUT}/{nome}.glb')//1024,'KB',flush=True)
LU={'mare','citta','campagna','etna'}
# ---------- mattoni
def palazzina(x,y,w,d,h,col,piani,per,bal=1,tetto=True,tint=False):
    I=mat('intonaco' if tint else 'i'+col,col,.92);P=mat('pietra','#d9c6a1');ph=h/piani;nf=max(1,int(w/1.9));B=[];pw=w/nf
    for p in range(piani):
        for i in range(nf):
            cx=(i+.5)*pw;B.append((cx-.6,.02,1.2,2.35,'a') if p==0 and i==nf//2 else (cx-.45,p*ph+(.85 if p==0 else .35),.9,1.35 if p==0 else 2.0,'r'))
    muro((x,y,0),0,w,h,.3,B,I);box((x+w/2,y+d/2+.16,0),(w-.02,d,h),I,0);box((x+w/2,y+.05,h),(w+.3,.7,.16),P,0);box((x+w/2,y-.16,ph-.1),(w+.1,.12,.14),P,0)
    pm=mat('per'+per,per);vm=mat('vetro','#8fa9ad')
    for n,(a,b,ww,hh,k) in enumerate(B):
        if k=='a': box((x+a+ww/2,y+.02,0),(ww,.06,hh),mat('porta'+per,per),0);continue
        box((x+a+ww/2,y+.10,b),(ww,.02,hh),vm,0);[box((x+a+q*ww,y+.06,b),(.05,.05,hh),mat('infisso','#efe6d4'),0) for q in(.02,.5,.98)]
        for s in(-1,1): box((x+a+ww/2+s*(ww/2+ww*.25),y-.19,b),(ww*.47,.05,hh),pm,0);[box((x+a+ww/2+s*(ww/2+ww*.25),y-.22,b+.1+g*.16),(ww*.40,.02,.05),pm,0) for g in range(int(hh/.16)-1)]
        if b>ph*.9 and bal and (n%2==0 or bal>1):
            box((x+a+ww/2,y-.55,b-.12),(ww+1.0,.95,.12),P,0);ringhiera([(x+a-.45,y-.15),(x+a-.45,y-1.0),(x+a+ww+.45,y-1.0),(x+a+ww+.45,y-.15)],b,.9,Mt()['ferro'],.16)
            if n%4==0: vaso((x+a-.2,y-.8,b),.7,'boug',.3)
    if tetto: tegole((x-.2,y-.5,h+.14),(1,0,0),(0,d/2+.5,.9),w+.4,math.hypot(d/2+.5,.9),K.coppo());tegole((x+w+.2,y+d+.3,h+.14),(-1,0,0),(0,-d/2-.3,.9),w+.4,math.hypot(d/2+.3,.9),K.coppo())
def disco(r,col,z=0,h=.9,seg=72,bordo=None,n=.0):
    m=mat('suolo'+col,col);V=[];F=[];A=np.linspace(0,2*np.pi,seg,endpoint=False);R_=[0,.15,.3,.45,.6,.72,.84,.93,.985,1.0]
    for q in R_[1:]: V+=[(r*q*math.cos(a)*(1+.02*math.sin(a*5)),r*q*math.sin(a)*(1+.02*math.sin(a*5)),z-(0 if q<1 else .05)) for a in A]
    V.append((0,0,z));c=len(V)-1;L=len(R_)-1
    for j in range(seg): F.append((c,j,(j+1)%seg))
    for i in range(L-1):
        for j in range(seg): F.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg))
    mesh('suolo',V,F,m);b=len(V);V2=[];m2=mat('bordo'+(bordo or col),bordo or col)
    for k,(zz,rr) in enumerate(((z-.05,1),(z-.35,1.0),(z-h,.96))): V2+=[(r*rr*math.cos(a)*(1+.02*math.sin(a*5)),r*rr*math.sin(a)*(1+.02*math.sin(a*5)),zz) for a in A]
    mesh('bordo',V2,[(i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg) for i in range(2) for j in range(seg)],m2)
def prato(r,n,col,escl=3.4,h=.16):
    a=lib.NR.uniform(0,2*np.pi,n);q=np.sqrt(lib.NR.uniform(0,1,n))*r*.97;E=np.stack([q*np.cos(a),q*np.sin(a),np.zeros(n)],1);erba(E,mat('erba'+col,col,vc=True),h)
def palma(c,h=5):
    x,y,z=c;m=Mt();P=[(x+.25*math.sin(i*.35),y,z+h*i/8) for i in range(9)]
    for a,b,k in zip(P,P[1:],range(8)): cil(a,.17-.008*k,h/8*1.02,mat('tronco','#8a7050'),r2=.13-.006*k)
    T=P[-1];V=[];F=[]
    for k in range(13):
        a=k*2.399;L=2.1+.3*math.sin(k);dz=.9-.13*(k%5)
        for i in range(9):
            u=i/8;p=np.array([T[0]+math.cos(a)*L*u,T[1]+math.sin(a)*L*u,T[2]+dz*u*1.6-2.2*u*u]);w=.34*math.sin(math.pi*min(1,u*.92+.06));s=np.array([-math.sin(a),math.cos(a),0])*w;V+=[p-s+np.array([0,0,-w*.5]),p,p+s+np.array([0,0,-w*.5])]
            if i: b=len(V);F+=[(b-6,b-5,b-2,b-3),(b-5,b-4,b-1,b-2)]
    mesh('pal',V,F,mat('palma','#5f8a3c'))
def pino(c,h=5):
    x,y,z=c;tubo([(x,y,z),(x+.15,y,z+h*.6),(x+.1,y,z+h*.85)],.14,Mt()['tronco']);foglie(np.concatenate([nuvola((x+math.cos(a)*1.0,y+math.sin(a)*1.0,z+h*.9),(1.1,1.1,.5),1500,.5) for a in np.linspace(0,6.28,6)[:-1]]),mat('pino','#4f7038',vc=True),.07,cols=((.6,1.3),))
def scoglio(c,s,col='#cbb894',seme=1):
    g=np.random.default_rng(seme);o=sfera(c,s,mat('roccia'+col,col),(1,1,.7),2)
    for v in o.data.vertices: v.co*=float(1+g.uniform(-.16,.16))
    for p in o.data.polygons:p.use_smooth=False
def sposta(dx,dy):
    for o in D.objects:
        if o.parent is None:o.location.x+=dx;o.location.y+=dy
def finpietra(x,z,w,h,y=0):
    P=mat('pietra','#d9c6a1');box((x+w/2,y+.08,z),(w,.02,h),mat('vetro','#8fa9ad'),0);[box((x+q*w,y+.05,z),(.05,.05,h),mat('infisso','#efe6d4'),0) for q in(.02,.5,.98)];box((x+w/2,y-.18,z-.1),(w+.3,.2,.1),P,0);box((x+w/2,y-.16,z+h),(w+.3,.1,.14),P,0)
    for s in(-1,1): box((x+w/2+s*(w*.76),y-.19,z),(w*.48,.05,h),mat('perA','#3f6b5d'),0);[box((x+w/2+s*(w*.76),y-.22,z+.08+g*.15),(w*.40,.02,.05),mat('perA','#3f6b5d'),0) for g in range(int(h/.15)-1)]
# ---------- modelli
def villa(): K.casa(per='#3f6b5d',luce=0);sposta(-3.6,-2.5)
def appartamento():
    palazzina(-4.6,-2.6,9.2,5.4,10.2,'#ecd2a4',3,'#3f6b5d',2,tint=True);m=Mt();st=mat('tendaA','#c9693f');
    for x in(-3.6,2.8): mesh('te',[(x-.9,-2.78,2.75),(x+.9,-2.78,2.75),(x+.9,-3.75,2.3),(x-.9,-3.75,2.3)],[(0,1,2,3)],st)
    for x in(-3.9,-1.6,1.6,3.9): vaso((x,-3.25,0),1.0,'limo',.4)
def casale():
    S=mat('pietracas','#d6bd92',vc=True);P=mat('pietra','#e3d3b0');W=12;Dp=5;H=3.3;x0,y0=-W/2,-Dp/2
    B=[(.9,1.0,.95,1.3,'r'),(3.0,.02,1.5,2.5,'a'),(5.25,.02,1.5,2.5,'a'),(7.5,.02,1.5,2.5,'a'),(10.1,1.0,.95,1.3,'r')];muro((x0,y0,0),0,W,H,.45,B,mat('intonaco','#ecd2a4'));box((0,y0+1.9+(Dp-1.9)/2,0),(W-.1,Dp-1.9,H),mat('intonaco','#ecd2a4'),0)
    for s in(-1,1): box((s*(W/2-.15),0,0),(.3,Dp,H),mat('intonaco','#ecd2a4'),0)
    g=random.Random(3)   # pietre a vista sugli spigoli e sugli archi
    for s in(-1,1):
        for i in range(11): box((s*(W/2-.05),y0-.02,i*.3),(.55 if i%2 else .34,.52,.27),P,0);box((s*(W/2-.05),-y0,i*.3),(.55 if i%2 else .34,.3,.27),P,0)
    for a in(3.0,5.25,7.5):
        for t in np.linspace(0,math.pi,9): box((x0+a+.75+.86*math.cos(t),y0-.24,1.75+.86*math.sin(t)-.1),(.26,.14,.26),P,0,rot=(0,-t,0))
    for a in(.9,10.1): finpietra(x0+a,1.0,.95,1.3,y0-.08)
    box((x0+6,y0+1.86,.02),(1.3,.06,2.3),mat('portaA','#2f5d57'),0);[box((x0+a+.75,y0+1.86,.9),(.9,.04,1.2),mat('vetro','#8fa9ad'),0) for a in(3.0,7.5)]
    al=1.35;mz=Dp/2+.4;sl=math.hypot(mz,al);[tegole((x0-.35 if s<0 else -x0+.35,s*mz,H),(1 if s<0 else -1,0,0),(0,-s*mz,al),W+.7,sl,K.coppo()) for s in(-1,1)];tegole((x0-.35,-.12,H+al),(0,1,.0001),(1,0,0),.12,W+.7,K.coppo(),r=.13)
    for X in(x0+.12,-x0-.12): mesh('tim',[(X,y0-.2,H),(X,-y0+.2,H),(X,0,H+al*.95)],[(0,1,2)],mat('intonaco','#ecd2a4'));
    box((x0+2.2,.6,H+.3),(.6,.6,1.6),mat('intonaco','#ecd2a4'),0);box((x0+2.2,.6,H+1.9),(.75,.75,.12),P,0);buganvillea([(x0+10.9,y0-.45,0),(x0+10.95,y0-.5,1.4),(x0+10.6,y0-.5,2.7),(x0+9.3,y0-.5,3.0)],7000,.34);[vaso((x0+a,y0-.6,0),1.1,'limo',.4) for a in(2.6,4.87,7.12,9.4)]
def suite():
    I=mat('intonaco','#ecd2a4');P=mat('pietra','#e6dcc8');lg=mat('doghe','#a9764a');fe=Mt()['ferro'];W,Dp,H=7.6,4.8,3.1;x0,y0=-W/2,-Dp/2
    box((0,0,0),(W+1.2,Dp+2.6,.12),P,0);muro((x0,y0,.12),0,W,H,.3,[(.7,.05,3.3,2.5,'r'),(5.2,.05,1.05,2.4,'r')],I);box((0,y0+1.8+(Dp-1.8)/2,.12),(W-.02,Dp-1.8,H),I,0);[box((s*(W/2-.15),y0+1,.12),(.3,2.0,H),I,0) for s in(-1,1)];box((0,0,H+.12),(W+.5,Dp+.7,.22),P,0);box((0,y0+.9,H+.02),(W-.1,1.9,.08),I,0)
    for i in range(14): box((x0+4.35+i*.055*0+i*.058,y0-.17,.12),(.035,.06,H),lg,0)
    for i in range(10): box((x0+6.45+i*.1,y0-.17,.12),(.06,.06,H),lg,0)
    [box((x0+.7+q*3.3,y0+.04,.17),(.05,.06,2.5),fe,0) for q in(.01,.33,.66,.99)];box((x0+5.72,y0+.05,.17),(1.0,.05,2.35),mat('portaS','#6b4a30'),0)
    box((x0+2.35,y0+1.72,.9),(3.1,.04,1.5),mat('vetro','#8fa9ad'),0)
    le=mat('petrolio','#2c6067');bn=Mt()['bianco'];box((x0+2.3,y0+1.2,.12),(1.9,1.1,.35),lg,0);box((x0+2.3,y0+1.1,.47),(1.8,1.0,.2),bn,.04);box((x0+2.3,y0+.8,.55),(1.84,.45,.15),le,.03)
    for i in range(9): box((x0+.2+i*.5,y0-1.35,2.75),(.07,2.5,.12),lg,0)
    [box((x0+a,y0-2.5,.1),(.1,.1,2.65),lg,0) for a in(.25,4.2)];box((x0+2.2,y0-2.5,2.68),(4.2,.1,.12),lg,0)
    for x in(x0+1.2,x0+2.9): sf=box((x,y0-1.5,.35),(.75,.7,.16),bn,.05);box((x,y0-1.18,.5),(.75,.14,.42),bn,.05);[tubo([(x+s*.3,y0-1.5+u*.28,.1),(x+s*.3,y0-1.5+u*.28,.36)],.025,fe) for s in(-1,1) for u in(-1,1)]
    cil((x0+2.05,y0-1.5,.1),.28,.36,mat('tavS','#8a8378'));[vaso((x0+a,y0-.6,.12),1.15,'limo',.45) for a in(4.4,7.3)]
def annesso():
    I=mat('intonaco','#ecd2a4');muro((-1.9,-1.7,0),0,3.8,2.7,.3,[(.45,.02,1.0,2.2,'r'),(2.15,.9,.95,1.2,'r')],I);box((0,.15,0),(3.78,3.4,2.7),I,0);box((-.95,-1.66,.02),(1,.05,2.2),mat('portaA','#2f5d57'),0);finpietra(.25,.9,.95,1.2,-1.72)
    al=.85;mz=2.05;sl=math.hypot(mz,al);[tegole((-2.15 if s<0 else 2.15,.1+s*mz,2.7),(1 if s<0 else -1,0,0),(0,-s*mz,al),4.3,sl,K.coppo()) for s in(-1,1)]
    for X in(-1.88,1.88): mesh('tim',[(X,-1.85,2.7),(X,2.0,2.7),(X,.1,2.7+al*.95)],[(0,1,2)],I)
    vaso((.0,-2.1,0),1.0,'boug',.4)
def campagna():
    disco(15,'#8a9a4c',bordo='#8a6a48');prato(15,30000,'#7f9440');lastre(-5.6,-6.0,5.6,-2.9,-.0,mat('lastre','#dccba8',vc=True),1.2)
    for x,y,k in((-11,4,1.2),(-9,8.5,1.1),(10.5,5,1.2),(8.2,9.5,1.0),(12,-1.5,1.0),(-12.4,-2,.95),(0,11.5,1.1)): ulivo((x,y,0),2.9*k,1.25*k,9000)
    for x,y in((6.3,5.6),(7.2,6.8),(-6.6,5.9)): cipresso((x,y,0),5.4,.5,9000)
    pm=mat('mursec','#c9b894');g=random.Random(2)
    for i in range(46): a=math.pi*.16+i*.0485*1.0;[box((13.6*math.cos(a+g.uniform(-.01,.01)),13.6*math.sin(a),k*.24),(g.uniform(.5,.7),g.uniform(.4,.55),.23),pm,0,rot=(0,0,a+math.pi/2+g.uniform(-.1,.1))) for k in range(3)]
    for i in range(8):
        for j in range(3): cil((-7.5-j*1.6+.3*i*0,-6.5-i*.0-j*.9+ (i*.0),0),.01,.01,pm)
    for k in range(34):
        a=g.uniform(3.3,6.1);q=g.uniform(12.6,14.1)
        if 1.2<q*math.cos(a)<8.6: continue
        foglie(nuvola((q*math.cos(a),q*math.sin(a),.15),(.4,.4,.2),900,.2),mat(('boug','lavanda')[k%2],('#c8306f','#8a78b8')[k%2],vc=True),.05,cols=((.7,1.4),))
def etna():
    disco(15,'#6a5a4e',bordo='#3b322e');lastre(-5.6,-6.0,5.6,-2.9,0,mat('lastrel','#8d867c',vc=True),1.2);v=Mt();pa=mat('palo','#8b6b4a')
    for r in range(5):
        y=5.2+r*1.75;L=math.sqrt(max(0,13.4**2-y*y))
        for x in np.arange(-L,L,1.5):
            if y<6.2 and abs(x)<5: continue
            cil((x,y,0),.035,1.35,pa);foglie(nuvola((x,y,.85),(.72,.28,.42),1100,.3),v['verde'],.085,cols=((.6,1.4),))
    for i,(x,y,s) in enumerate(((12.4,-3.6,.8),(10.6,-1.2,1.2),(11.8,1.4,.9),(-12.8,-5.6,.7),(-12.6,1.6,1.0),(12.3,4,.6),(-6.6,-12.2,.6))): scoglio((x,y,0),s,'#4b423d',i)
    pino((9.3,2.8,0),5.2);prato(15,9000,'#a8984e',h=.24)
def mare():
    disco(14,'#e3cfa2',bordo='#d9c08c',h=1.5);lastre(-5.6,-6.0,5.6,-2.9,0,mat('lastre','#e6dabf',vc=True),1.2)
    for x,y,h in((-12.6,-2.6,5.4),(11.9,-2.6,5.0),(10.8,2.6,6.0),(-12.0,4.4,5.8),(-7.8,8.5,5.2)): palma((x,y,0),h)
    for i,(x,y,s) in enumerate(((-12.8,-6,1.5),(-10.6,-9.2,1.1),(13.2,-5,1.3),(11,-9.4,.9),(14.2,3.2,1.6),(-14,2,1.4),(4.5,13.6,1.4),(-4,13.9,1.7),(0.5,14.8,1.1),(-17,-9,1.0),(17.5,-8,1.2))): scoglio((x,y,-.9),s,'#d8c9a8',i)
    for k,(x,y,c) in enumerate(((-4.4,-11.6,'#c9693f'),(-1.3,-12.3,'#2c7f8f'))):
        tubo([(x,y,0),(x,y,2.1)],.035,Mt()['bianco']);n=8;V=[(x,y,2.45)]+[(x+1.15*math.cos(a),y+1.15*math.sin(a),1.95) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
        for j in range(n): mesh('omb',[V[0],V[1+j],V[1+(j+1)%n]],[(0,1,2)],mat('omb'+(c if j%2 else 'b'),c if j%2 else '#f7f1e2'))
        for s in(-.75,.75): box((x+s,y-.2,.22),(.55,1.6,.07),Mt()['bianco'],0);box((x+s,y+.45,.3),(.55,.6,.07),Mt()['bianco'],0,rot=(.7,0,0))
    gozzo((-15.5,-13,-1.15),.5,'#2f7f92',1.1);gozzo((9.5,-16.5,-1.15),-.35,'#b8512f',1.1);gozzo((18,-3.5,-1.15),1.2,'#e0a42c',1.0)
    for x,y in((7.6,6.4),(-5.6,9.2),(4.2,10.4),(0,9.4)): foglie(nuvola((x,y,.5),(1.3,1.0,.7),4200,.3),mat('macchia','#6f8f4a',vc=True),.06,cols=((.6,1.3),))
def citta():
    disco(15,'#b9ad99',bordo='#8d8272');lastre(-10.5,-10.4,10.5,-2.9,0,mat('basole','#a59a88',vc=True),1.5)
    g=random.Random(5)
    for x,w,h,c,p,pe in((-13.2,4.3,7.0,'#d98d6c',2,'#5a6d52'),(-8.8,3.6,8.8,'#efdcb0',3,'#7a4b34'),(5.3,3.7,8.2,'#e2b27a',3,'#345f68'),(9.1,4.2,6.6,'#c9d3c4',2,'#59422f')): palazzina(x,2.6 if abs(x+w/2)>8 else 5.2,w,4.2,h,c,p,pe,1)
    palazzina(-4.9,7.6,4.6,4,8.0,'#e6b48b',3,'#3f6b5d',1);palazzina(-.2,7.8,5.2,4,9.4,'#f0e2c4',3,'#59422f',1)
    for x,y in((-4.9,-6.5),(4.9,-6.5),(-12.6,-1.6),(12.6,-2.5)): tubo([(x,y,0),(x,y,3.2)],.06,Mt()['ferro']);sfera((x,y,3.35),.2,mat('lampione','#ffe0a6'))
    c=(-1.2,-12.6);cil((c[0],c[1],0),1.5,.35,mat('pietra','#d9c6a1'));cil((c[0],c[1],.3),1.3,.08,mat('pisc','#2fa7b5'));cil((c[0],c[1],.3),.22,1.2,mat('pietra','#d9c6a1'));lathe((c[0],c[1],1.4),[(0,0),(.5,.15),(.7,.32),(.62,.32),(0,.18)],mat('pietra','#d9c6a1'))
def piscina():
    P=mat('pietra','#e3d3b0');lastre(-3.1,-2.1,3.1,2.1,.0,mat('lastre','#e0d2b2',vc=True),.9);box((0,0,.03),(4.7,2.7,.05),mat('pisc','#2fa7b5'),0)
    for a,b,w,d in((0,-1.45,5.1,.25),(0,1.45,5.1,.25),(-2.45,0,.25,2.9),(2.45,0,.25,2.9)): box((a,b,.0),(w,d,.14),P,0)
    lg=Mt()['legno'];bn=Mt()['bianco']
    for x in(-1.2,.3): box((x,2.55,.2),(.6,1.5,.06),lg,0);box((x,2.45,.26),(.56,1.1,.09),bn,0);box((x,3.1,.3),(.56,.55,.09),bn,0,rot=(.65,0,0));[box((x+s*.26,2.55+u*.6,0),(.05,.05,.2),lg,0) for s in(-1,1) for u in(-1,1)]
def giardino():
    for x,y in((-2.2,0),(2.3,.4)): limone((x,y,0),2.3,.85,9000,24)
    for i,(x,y) in enumerate(((-3.4,-1),(-1,-1.2),(.3,-.9),(1.3,-1.3),(3.5,-.9),(0,.6))): foglie(nuvola((x,y,.25),(.62,.45,.36),2300,.3),Mt()['limo'],.05,cols=((.6,1.4),));foglie(nuvola((x,y-.1,.42),(.55,.4,.28),1300,.5),Mt()['boug'] if i%2 else mat('fiorig','#e8b53a',vc=True),.042,cols=((.7,1.4),))
    for i in range(9): box((-4+i,-1.85,0),(.9,.22,.22),mat('pietra','#d9c6a1'),0)
def terrazza():
    lg=mat('doghe','#a9764a');lastre(-2.5,-2,2.5,2,0,mat('lastre','#dccba8',vc=True),.9)
    for x in(-2.2,2.2):
        for y in(-1.7,1.7): box((x,y,0),(.13,.13,2.6),lg,0)
    for y in(-1.7,1.7): box((0,y,2.6),(4.9,.12,.16),lg,0)
    for i in range(11): box((-2.25+i*.45,0,2.76),(.08,3.9,.12),lg,0)
    foglie(nuvola((-.8,.3,2.98),(1.8,1.5,.16),6000,.1),Mt()['limo'],.06,cols=((.6,1.4),));foglie(nuvola((-1.2,.6,3.05),(1.3,1.1,.16),3000,.1),Mt()['boug'],.05,cols=((.7,1.4),));tavolo((0,0,0),.7,tov=Mt()['stoffa'],sedie=4);bottiglia((.1,.1,.77));[calici((.35*math.cos(a),.35*math.sin(a),.77)) for a in(.5,2.1,3.7,5.2)];lucine((-2.2,-1.7,2.55),(2.2,1.7,2.55),12,.2,40);lucine((2.2,-1.7,2.55),(-2.2,1.7,2.55),12,.2,40)
def auto_(): lastre(-2.6,-1.5,2.6,1.5,0,mat('lastreg','#cfc2a6',vc=True),.8);Q.auto((0,0,.03),.0,'#d9b45b',1.05)
# il colore di base di ogni materiale
lib.MT_COL={};_mat=lib.mat
def mat(n,col='#ffffff',*a,**k): lib.MT_COL[n]=lib.hx(col);return _mat(n,col,*a,**k)
for M in(lib,K,Q): M.mat=mat
if __name__=='__main__':
    for n in nomi: _pulisci();lib.R.seed(4);lib.NR=np.random.default_rng(4);K.NR=Q.NR=NR=lib.NR;globals()['auto_' if n=='auto' else n]();esporta(n)

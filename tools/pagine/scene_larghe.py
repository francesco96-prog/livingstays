"""Scene larghe animate: panorama delle esperienze (Home), golfo (Contatti), riquadri Transfer e Domande.
Uso: python3 tools/pagine/scene_larghe.py"""
import os,random
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site','img')
K,TE,G,A,TC,V,L='#2b1f16','#2f6f73','#b8892b','#fbf8f2','#b5583a','#5d7347','#e2c98f'
def cr(seme,punti,k,H,giri=4):
    r=random.Random(seme);p=[(float(x),float(y)) for x,y in punti]
    for _ in range(giri):
        q=[p[0]]
        for (x0,y0),(x1,y1) in zip(p,p[1:]): q+=[((x0+x1)/2+r.uniform(-.12,.12)*(x1-x0),(y0+y1)/2+r.uniform(-k,k)),(x1,y1)]
        p=q;k*=.52
    return f'M{p[0][0]:.0f} {H}V{p[0][1]:.0f}'+''.join(f'L{x:.0f} {y:.0f}' for x,y in p[1:])+f'V{H}z'
CSS='''.fu{animation:fu 9s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes fu{0%{opacity:0;transform:translate(0,30px) scale(.4)}25%{opacity:.8}100%{opacity:0;transform:translate(130px,-150px) scale(2.6)}}
.nu{animation:nu 46s ease-in-out infinite alternate}@keyframes nu{to{transform:translateX(190px)}}.nu2{animation-duration:70s;animation-direction:alternate-reverse}
.bo{animation:bo 6s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}@keyframes bo{0%,100%{transform:rotate(-2.200deg)}50%{transform:translateY(-7px) rotate(2.200deg)}}
.on1{animation:on 9s linear infinite}.on2{animation:on 14s linear infinite reverse}@keyframes on{to{transform:translateX(-240px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''
def svg(n,W,H,st,b): open(os.path.join(O,n),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice"><style>{CSS}{st}</style>{b}</svg>')
nuv=lambda x,y,s,c='',o=.7:f'<g transform="translate({x} {y}) scale({s})"><g class="nu {c}" fill="#fff" opacity="{o}"><path d="M10 60c-26 0-26-34 2-34C16 0 58-8 72 14c24-14 56 0 52 24 26 0 26 22 4 22z"/></g></g>'
fumo=lambda x,y,s,c='#fff',o=1:f'<g transform="translate({x} {y}) scale({s})" fill="{c}" opacity="{o}">'+''.join(f'<circle class="fu" style="animation-delay:-{i*1.5}s" cx="{(i%3-1)*9}" cy="0" r="{26+i%3*5}"/>' for i in range(6))+'</g>'
gabb=lambda x,y,s,d:f'<g transform="translate({x} {y}) scale({s})"><path class="ga" style="animation-delay:-{d}s" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round" d="M-26-6q14-16 26 4q12-20 26-4"/></g>'
def ulivo(x,y,s,c=V): return f'<g transform="translate({x} {y}) scale({s})"><path fill="none" stroke="#6b4a2f" stroke-width="9" stroke-linecap="round" d="M0 2q-6-24 2-42M1-26q12-8 16-20"/><g fill="{c}"><circle cx="-16" cy="-52" r="21"/><circle cx="10" cy="-66" r="25"/><circle cx="32" cy="-48" r="18"/><circle cx="4" cy="-44" r="18"/></g></g>'
def camm(x,y,s,c,z): # escursionista che cammina
    return f'<g transform="translate({x} {y}) scale({s})"><g class="va"><g class="gd"><path fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round" d="M0-46L-4-24L-2 0h8"/></g><g class="gs"><path fill="none" stroke="#4a372a" stroke-width="9" stroke-linecap="round" d="M0-46L6-24L2 0h8"/></g><path fill="{z}" d="M-24-88q0-9 11-9h7v40h-10q-8 0-8-8z"/><path fill="{c}" d="M-9-94q10-8 17 2l3 46H-9z"/><path fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" d="M4-84L15-66L25-70"/><g class="ba"><path stroke="{K}" stroke-width="3" stroke-linecap="round" d="M25-78L31 0"/></g><circle cx="3" cy="-108" r="10" fill="#d9a077"/><path fill="{z}" d="M-9-110q2-13 13-12q9 1 10 9l8 3H-9z"/></g></g>'
barca=lambda x,y,s,a,b,d=0:f'<g transform="translate({x} {y}) scale({s})"><g class="bo" style="animation-delay:-{d}s"><path stroke="{K}" stroke-width="4" d="M0-22V-74"/><path fill="{A}" d="M4-74l40 44H4z"/><path fill="#ead9bb" d="M-4-66l-28 36h28z"/><path fill="{a}" d="M-70-24q70 14 140 0l-20 32q-50 10-100 0z"/><path fill="{b}" d="M-70-24q70 14 140 0l-5 9q-65 12-130 0z"/><path fill="{A}" d="M-62-9q62 11 124 0l-3 5q-59 10-118 0z"/><circle cx="50" cy="-9" r="5" fill="{A}"/><circle cx="51" cy="-9" r="2.500" fill="{K}"/></g></g>'
onda=lambda y,c,k,o=1,a=10:f'<path class="{k}" fill="{c}" opacity="{o}" d="M-260 {y}'+f'q60-{a} 120 0t120 0'*13+'V1500H-260z"/>'
def etna(x,y,s,c1,c2,n='#fff',H=1500): # vetta in x,y
    g=f'<g transform="translate({x} {y}) scale({s})">'
    return g+f'<path fill="{c1}" d="M-760 460Q-420 330-250 190Q-140 90-62 6L-36 14L-10 0L22 12L52-2Q160 110 300 214Q500 350 860 460V900H-760z"/><path fill="{c2}" d="M52-2Q160 110 300 214Q500 350 860 460V900H120Q220 500 120 260Q70 120 22 12z" opacity=".5"/><path fill="{n}" d="M-62 6L-36 14L-10 0L22 12L52-2Q92 40 134 84L96 70L84 118L46 74L22 142L-12 82L-48 150L-66 88L-122 120L-104 48Q-82 26-62 6z"/></g>'
# --- 1. Home, esperienze: il logo prende vita
def esperienze():
    st='''.va{animation:va 46s linear infinite}@keyframes va{0%{transform:translate(-330px,0)}100%{transform:translate(900px,0)}}.gs,.gd{animation:ga 1.1s ease-in-out infinite alternate;transform-origin:0 -46px}.gd{animation-direction:alternate-reverse}@keyframes ga{from{transform:rotate(-20deg)}to{transform:rotate(20deg)}}.ba{animation:ga2 1.1s ease-in-out infinite alternate;transform-origin:25px -74px}@keyframes ga2{from{transform:rotate(-9deg)}to{transform:rotate(13deg)}}
.el{animation:el 38s linear infinite}@keyframes el{0%{transform:translate(-500px,40px)}50%{transform:translate(1300px,-50px)}100%{transform:translate(3000px,10px)}}.ro{animation:ro .16s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes ro{50%{transform:scaleX(.25)}}.ga{animation:gg 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes gg{50%{transform:scaleY(.35)}}.ve{animation:ve 60s linear infinite alternate}@keyframes ve{to{transform:translateX(-340px)}}'''
    viti=''.join(f'<path d="M{1330+i*74} {1010-i*7}q40-14 80 6" transform="translate(0 {j*44})"/>' for j in range(6) for i in range(15))
    b=f'<circle cx="2090" cy="650" r="150" fill="#fff" opacity=".28"/><circle cx="2090" cy="650" r="96" fill="#ffe9b8"/>'+nuv(240,330,1.5)+nuv(1500,250,1.2,'nu2')+nuv(2010,470,1.5,'',.6)+gabb(2120,330,1,.2)+gabb(2200,290,.7,.9)+gabb(2050,285,.6,1.3)
    b+=f'<path fill="#e7b98c" d="{cr(4,[(0,840),(300,790),(700,850),(1200,800),(1600,830),(2000,770),(2400,800)],22,1300)}"/>'
    b+=f'<path fill="#4f9195" d="M0 850H2400V1300H0z"/><path fill="#fff" opacity=".5" d="M1700 866h380v5h-380zM1770 884h240v5h-240zM1640 902h170v4h-170zM1960 906h260v4h-260z"/><g class="ve">{barca(2080,922,.95,TC,G)}</g><g class="ve">{barca(1690,900,.55,TE,L,2)}</g>'
    b+=fumo(415,560,1.5,'#fff',.95)+etna(430,575,1.02,'#4e3a33','#2d201b')
    b+=f'<path fill="#a9793f" d="{cr(9,[(560,1040),(980,915),(1240,868),(1420,890),(1640,930),(1900,968),(2150,975),(2400,960)],14,1300)}"/>'
    b+=f'<g transform="translate(1180 872) scale(1.05)"><path fill="#f6e7c3" d="M4-60h12V0H4zM30-60h12V0H30zM56-60h12V0H56zM82-34h12V0H82zM108-46h12V0h-12z"/><path fill="#d2ac6a" d="M-2-72h76v12H-2zM-10 0h142v9H-10z"/></g>'
    b+=f'<path fill="#6f8150" d="{cr(2,[(0,1010),(260,960),(640,985),(980,1000),(1300,985),(1650,1000),(2000,962),(2400,985)],10,1300)}"/><g fill="none" stroke="#526339" stroke-width="13" stroke-linecap="round" opacity=".75">{viti}</g>'
    b+=''.join(ulivo(x,y,s) for x,y,s in [(110,1010,1.2),(210,1000,.9),(2210,1000,1.2),(2320,1012,.9),(1500,1002,.8)])
    b+=f'<path fill="#caa26b" d="M0 1046L1240 1034L2400 1052V1300H0z"/>'+camm(780,1044,1.15,TC,TE)+camm(650,1046,1.05,G,'#3b4a63')
    b+=f'<path fill="#f3ece0" d="{cr(12,[(0,1130),(400,1104),(900,1128),(1500,1108),(2000,1130),(2400,1112)],8,1300)}"/>'
    b+=f'<g transform="translate(0 170)"><g class="el"><g fill="{K}"><path d="M-58 0q4-34 52-34q44 0 58 22l92-8v-22l14 4v30l-104 16q-12 20-60 20q-46 0-52-28z"/><path d="M-10-50h6v18h-6zM-52 36h96v5h-96zM-26 24h5v14h-5zM18 24h5v14h-5z"/></g><path fill="#f6d9a6" d="M-48-4q6-20 32-22v22z"/><path class="ro" fill="{K}" opacity=".7" d="M-112-54h210v4h-210z"/></g></g>'
    svg('panorama-esperienze.svg',2400,1300,st,b)
# --- 2. Contatti: il golfo, con un messaggio che vola
def golfo():
    st='''.ga{animation:gg 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes gg{50%{transform:scaleY(.35)}}.ae{offset-path:path("M-160 520C300 160 700 520 980 300S1500 60 1800 260S2300 380 2600 60");animation:ae 30s linear infinite}@keyframes ae{to{offset-distance:100%}}.b1{animation:b1 80s ease-in-out infinite alternate}@keyframes b1{to{transform:translateX(330px)}}.b2{animation:b1 100s ease-in-out infinite alternate-reverse}.fa{animation:fa 5s ease-in-out infinite}@keyframes fa{50%{opacity:.15}}'''
    b=f'<circle cx="1210" cy="860" r="210" fill="#fff" opacity=".3"/><circle cx="1210" cy="860" r="130" fill="#ffe3a6"/>'+nuv(150,170,1.3,'',.7)+nuv(1080,130,1.2,'nu2',.7)+nuv(1760,330,1.7,'',.6)
    b+=fumo(640,560,1.2,'#fff',.8)+etna(655,575,.86,'#e5b88c','#d9a679','#fff6e6')
    b+=f'<path fill="#d9a077" d="{cr(3,[(0,900),(240,850),(520,890),(900,930),(1300,950),(1700,936),(2040,860),(2400,830)],16,1200)}"/>'
    b+='<g class="ae"><path fill="#fff" d="M-36-22L44 0L-36 24L-22 2z"/><path fill="#d8c3a0" d="M-22 2L44 0L-36 24z"/></g>'
    b+=gabb(1420,560,1,.3)+gabb(1500,520,.7,1)+gabb(330,470,.8,.6)
    b+=onda(952,'#7fb0ad','on2')+f'<path fill="#ffe9b8" opacity=".55" d="M1080 966h260v6h-260zM1120 986h190v6h-190zM1160 1006h120v5h-120z"/>'
    # faraglioni
    for x,y,s in [(1840,985,1.25),(1985,990,.8),(1735,988,.55)]: b+=f'<g transform="translate({x} {y}) scale({s})"><path fill="#4e3a33" d="M-70 0L-58-52L-40-88L-26-140L-6-176L14-150L22-112L46-74L58-34L74 0z"/><path fill="#2d201b" opacity=".45" d="M-6-176L14-150L22-112L46-74L58-34L74 0H10L20-70z"/><path fill="{V}" d="M-28-138L-6-176L14-150L6-140L-8-152z"/></g>'
    b+=onda(1000,'#4f9195','on1')+f'<g class="b1">{barca(560,1030,1.25,TC,G)}</g><g class="b2">{barca(1010,1024,.9,"#31475c",L,2)}</g>'
    b+=onda(1050,TE,'on2')+f'<g class="b2">{barca(1500,1088,1.6,"#3d6b8a",TC,3.5)}</g>'
    # molo con lampione
    b+=f'<g transform="translate(0 1040)"><path fill="#6b4a38" d="M0 0h360v20H0zM60 20h16v150H60zM190 20h16v150h-16zM316 20h16v150h-16z"/><path fill="{K}" d="M300-150h7v150h-7zM288-164h31v16h-31z"/><circle class="fa" cx="303" cy="-140" r="46" fill="#ffe9b8" opacity=".55"/><circle cx="303" cy="-140" r="10" fill="#fff3cf"/></g>'
    b+=onda(1112,'#245a5e','on1')+f'<path fill="#fbf8f2" d="M0 1172q300-26 640-8t700 0t620 2t440-10V1200H0z"/>'
    svg('golfo.svg',2400,1200,st,b)
# --- 3. riquadro Transfer: arrivo di notte
FI=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path fill="none" stroke="#241a16" stroke-width="9" d="M0 0q-9-70 3-130"/><g fill="none" stroke="#2f4a35" stroke-width="10" stroke-linecap="round"><path d="M3-130q-34-28-62 6M3-130q-20-44-58-34M3-130q8-44 48-42M3-130q36-24 62 10M3-130q26-4 42 32M3-130q-26 0-40 32"/></g></g>'
def transfer():
    st='''.st{animation:sc 5s ease-in-out infinite}@keyframes sc{50%{opacity:.2}}.s1{animation:s1 2.4s linear infinite}@keyframes s1{to{transform:translateX(-160px)}}.s2{animation:s2 11s linear infinite}@keyframes s2{to{transform:translateX(-900px)}}.vn{animation:vn .7s ease-in-out infinite}@keyframes vn{50%{transform:translateY(-2.500px)}}.ru{animation:ru 1s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes ru{to{transform:rotate(360deg)}}.pl{animation:pl 17s linear infinite}@keyframes pl{0%{transform:translate(260px,-60px)}100%{transform:translate(-1150px,-330px)}}.lm{animation:lm 1.3s steps(1) infinite}@keyframes lm{50%{opacity:.1}}'''
    r=random.Random(5);b='<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="#12202c"/><stop offset=".5" stop-color="#2c3f55"/><stop offset=".74" stop-color="#a4604a"/><stop offset=".84" stop-color="#e0a066"/></linearGradient><linearGradient id="f"><stop stop-color="#ffe9b0" stop-opacity=".85"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></linearGradient></defs><path fill="url(#c)" d="M0 0h900v520H0z"/>'
    b+=''.join(f'<circle class="st" style="animation-delay:-{r.uniform(0,5):.1f}s" cx="{r.randint(0,900)}" cy="{r.randint(8,210)}" r="{r.choice([1.2,1.6,2.2])}" fill="#fff"/>' for _ in range(46))
    b+='<g transform="translate(900 270)"><g class="pl"><g transform="rotate(12)"><path fill="#f4efe6" d="M-90 0q10-13 34-13H36l22-28h15l-8 32q4 11-10 13L16 6-16 38h-15l12-32-50-1q-18 0-21-5z"/><path fill="#31475c" d="M-62-7h70v5h-70z"/><circle class="lm" cx="-20" cy="38" r="4" fill="#ff6a4a"/></g></g></g>'
    b+=fumo(640,232,.6,'#e8b08a',.8)+etna(650,238,.42,'#3a2a2b','#1d1416','#d9c6b4')
    b+=f'<path fill="#2a2024" d="{cr(6,[(0,372),(180,350),(420,380),(700,366),(900,352)],8,520)}"/>'
    b+='<g><path fill="#1e2a35" d="M560 330h300v66H560z"/><path fill="#ffd98a" d="M574 344h272v26H574z"/><path stroke="#1e2a35" stroke-width="5" d="M608 344v26M642 344v26M676 344v26M710 344v26M744 344v26M778 344v26M812 344v26"/><path fill="#31475c" d="M548 322h324l-14 10H562z"/><path fill="#1e2a35" d="M776 246h20v80h-20z"/><path fill="#31475c" d="M756 222h60l-10 28h-40z"/><path fill="#ffd98a" d="M763 227h46l-5 14h-36z"/><circle class="lm" cx="786" cy="216" r="4" fill="#ff6a4a"/></g>'
    b+='<g class="s2">'+''.join(FI(x+900*k,404,s) for k in (0,1) for x,s in [(60,.8),(330,.62),(520,.9),(790,.7)])+'</g>'
    b+='<path fill="#1b1614" d="M0 396h900v124H0z"/><path fill="#2f2825" d="M0 404h900v92H0z"/><g class="s1" fill="#e2c98f">'+''.join(f'<path d="M{x} 446h74v6h-74z"/>' for x in range(0,1120,160))+'</g><path fill="#e2c98f" opacity=".5" d="M0 404h900v3H0z"/>'
    b+='<g transform="translate(150 344) scale(1.62)"><path fill="url(#f)" d="M190 60L420 38V100L190 74z"/><path fill="#000" opacity=".35" d="M26 92h172v9H26z"/><g class="vn"><path fill="#fff" d="M34 14Q36 4 48 4H138Q152 4 160 16L176 40Q192 44 194 56V80H26V24Q26 14 34 14z"/><path fill="#b8892b" d="M26 58h168v7H26z"/><path fill="#22384a" d="M40 14h32v24H40zM78 14h32v24H78zM116 14h21q8 0 12 7l12 17h-45z"/><path fill="#ffd98a" opacity=".5" d="M78 14h32v24H78z"/><path fill="#ffe9b0" d="M186 54h9v10h-9z"/><path fill="#c8442c" d="M26 48h5v12h-5z"/><path stroke="#d6cdbd" stroke-width="1.500" d="M75 8v70M113 8v70"/></g>'+''.join(f'<g transform="translate({x} 82)"><circle r="14" fill="#16100c"/><g class="ru"><circle r="7" fill="#e2c98f"/><path stroke="#16100c" stroke-width="2" d="M-7 0H7M0-7V7"/></g></g>' for x in (62,158))+'</g>'
    svg('riquadro-transfer.svg',900,520,st,b)
# --- 4. riquadro Domande: la reception
def domande():
    st='''.kp{animation:kp 5s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}@keyframes kp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}.fb{animation:fb 12s infinite;transform-box:fill-box;transform-origin:30% 100%}@keyframes fb{0%{opacity:0;transform:translateY(24px) scale(.3)}5%,30%{opacity:1;transform:none}36%,100%{opacity:0;transform:translateY(-26px) scale(.9)}}.cp{animation:cp 4s infinite;transform-origin:0 60px}@keyframes cp{0%,8%,100%{transform:none}3%{transform:rotate(-5deg)}6%{transform:rotate(5deg)}}.di{animation:di 4s infinite}@keyframes di{0%,14%,100%{opacity:0}4%{opacity:1}}.lp{animation:kp 8s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}'''
    chi=lambda x,y,d,c:f'<g transform="translate({x} {y})"><g class="kp" style="animation-delay:-{d}s"><path fill="none" stroke="{L}" stroke-width="5" d="M0 14a9 9 0 1 0 .1 0M0 32v26M0 48h9M0 57h7"/><path fill="{c}" d="M-11 62h22v26h-22z"/></g></g>'
    fum=lambda d,i:f'<g class="fb" style="animation-delay:{d}s"><path fill="{A}" d="M-46-84H46q14 0 14 14V-10q0 14-14 14H-10l-24 24V4h-12q-14 0-14-14V-70q0-14 14-14z"/>{i}</g>'
    P='<text x="0" y="-18" text-anchor="middle" font-family="Georgia,serif" font-size="64" fill="#b5583a">?</text>'
    ico=[P,f'<circle cy="-40" r="26" fill="none" stroke="{TE}" stroke-width="6"/><path fill="none" stroke="{TE}" stroke-width="6" stroke-linecap="round" d="M0-55v16l11 7"/>',f'<rect x="-25" y="-66" width="50" height="50" rx="11" fill="#31475c"/><path fill="none" stroke="#fff" stroke-width="7" d="M-8-26v-29H2a9 9 0 0 1 0 18H-8"/>',f'<g fill="{G}"><ellipse cy="-28" rx="17" ry="13"/><circle cx="-20" cy="-46" r="7"/><circle cx="-7" cy="-57" r="7.500"/><circle cx="8" cy="-57" r="7.500"/><circle cx="21" cy="-46" r="7"/></g>']
    b=f'<path fill="#1f464f" d="M0 0h900v520H0z"/><path fill="#285862" opacity=".6" d="M0 0h90v520H0zM180 0h90v520h-90zM360 0h90v520h-90zM540 0h90v520h-90zM720 0h90v520h-90z"/>'
    b+=f'<circle cx="470" cy="330" r="230" fill="#ffd98a" opacity=".10"/><g transform="translate(110 48) scale(.86)"><path fill="#5a3c29" d="M640 96h206v150H640z"/><path fill="#6f4c34" d="M650 106h186v130H650z"/>'+chi(686,112,0,TC)+chi(743,112,1.7,G)+chi(800,112,3.1,'#7fb0ad')+'</g>'
    b+='<path fill="#7a5236" d="M0 392h900v128H0z"/><path fill="#a9774d" d="M0 378h900v20H0z"/><g fill="#6a462d"><path d="M60 418h220v80H60zM340 418h220v80H340zM620 418h220v80H620z"/></g>'
    b+=f'<g transform="translate(420 318)"><g class="di" fill="none" stroke="{L}" stroke-width="5" stroke-linecap="round"><path d="M-66-6l-20-14M66-6l20-14M-42-34l-12-20M42-34l12-20"/></g><g class="cp"><path fill="{G}" d="M-46 46a46 46 0 0 1 92 0z"/><path fill="{L}" d="M-30 36a32 32 0 0 1 20-24l4 7a26 26 0 0 0-16 17z"/><path fill="{K}" d="M-6-14H6V2H-6z"/><circle cy="-16" r="8" fill="{K}"/></g><path fill="{K}" d="M-56 46H56v14H-56z"/></g>'
    b+=f'<g transform="translate(700 378)"><path fill="none" stroke="{K}" stroke-width="7" d="M-26-108v-22h52v22"/><rect x="-62" y="-108" width="124" height="104" rx="12" fill="{TC}"/><path fill="#8f4029" d="M-40-108h12V-4h-12zM28-108h12V-4H28z"/><circle cx="0" cy="-60" r="17" fill="{L}"/><path fill="{K}" d="M-50-6h16V2h-16zM34-6h16V2H34z"/></g>'
    b+=f'<g transform="translate(130 378)"><path fill="{TC}" d="M-24-44h48l-7 44h-34z"/><g fill="#7f9a68"><path d="M0-40q-44-22-46-66q38 10 46 66z"/><path d="M0-40q44-22 46-66q-38 10-46 66z"/><path d="M0-40q-20-46 0-92q20 46 0 92z"/></g></g>'
    b+='<g transform="translate(505 296)">'+''.join(fum(i*3,x) for i,x in enumerate(ico))+'</g>'
    svg('riquadro-domande.svg',900,520,st,b)
# --- 5. Strutture: il borgo sul mare
MUR=['#e9b98a','#f3dcb6','#d98e6a','#f0c9a0','#e6a57e','#f7e8cb','#cfa277']
def casetta(r,x,y,w,h,m,lu=False):
    b=f'<path fill="{m}" d="M{x} {y+400}V{y-h}h{w}V{y+400}z"/><path fill="#000" opacity=".07" d="M{x+w*.72:.0f} {y+400}V{y-h}h{w*.28:.0f}V{y+400}z"/>'
    k=r.choice('tcpt')
    if k=='t': b+=f'<path fill="#b5583a" d="M{x-9} {y-h}l{w/2+9:.0f}-{w*.24:.0f} {w/2+9:.0f} {w*.24:.0f}z"/>'
    elif k=='c': b+=f'<path fill="#a34e34" d="M{x-7} {y-h-11}h{w+14}v13h-{w+14}z"/>'
    else: b+=f'<path fill="{A}" d="M{x-4} {y-h-22}h{w+8}v24h-{w+8}z"/>'+(f'<g transform="translate({x+w/2:.0f} {y-h-22})"><path fill="#b5583a" d="M-13-18h26l-4 18h-18z"/><circle cy="-30" r="17" fill="{V}"/></g>')
    n=max(1,int((w-16)//46));s=w/n
    for q in range(int((h-30)//74)+3):
        for i in range(n):
            fx=x+s*(i+.5);fy=y-h+26+q*74;c=r.choice([TE,'#5d7347','#31475c'])
            b+=f'<path fill="#4a3428" d="M{fx-11:.0f} {fy+38}V{fy+9}a11 11 0 0 1 22 0V{fy+38}z"/>'+(f'<path fill="{c}" d="M{fx-21:.0f} {fy+4}h9v34h-9zM{fx+12:.0f} {fy+4}h9v34h-9z"/>' if r.random()>.4 else f'<path fill="none" stroke="{K}" stroke-width="2.500" d="M{fx-18:.0f} {fy+38}v-13h36v13M{fx-9:.0f} {fy+25}v13M{fx:.0f} {fy+25}v13M{fx+9:.0f} {fy+25}v13"/><path fill="{V}" d="M{fx-17:.0f} {fy+27}q5-9 10 0q6-9 11 0q5-8 11 0z"/>')
    return b
def borgo():
    st='''.pn{animation:pn 3.6s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}@keyframes pn{0%,100%{transform:skewX(-5deg)}50%{transform:skewX(7deg)}}.ga{animation:gg 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes gg{50%{transform:scaleY(.35)}}.rr{animation:rr 7s ease-in-out infinite;transform-origin:0 0}@keyframes rr{50%{transform:rotate(2.600deg)}}.vl{animation:vl 90s ease-in-out infinite alternate}@keyframes vl{to{transform:translateX(420px)}}'''
    r=random.Random(21);b=f'<circle cx="1320" cy="330" r="190" fill="#fff" opacity=".3"/><circle cx="1320" cy="330" r="118" fill="#fff0c4"/>'+nuv(230,190,1.6,'',.85)+nuv(960,120,1.3,'nu2',.8)+nuv(1900,200,1.8,'',.75)
    b+=gabb(620,168,.9,.3)+gabb(700,140,.65,1)
    b+=fumo(1770,488,1,'#fff',.85)+etna(1780,500,.8,'#8f9fa0','#74878a','#fff')
    b+=f'<path fill="#a8b79a" d="{cr(31,[(0,760),(400,700),(800,760),(1200,790),(1700,770),(2400,690)],16,1200)}"/>'+onda(812,'#6fb0b0','on2',1,6)+onda(842,'#4f9195','on1',1,8)+f'<g class="vl">{barca(960,868,.8,TC,G)}</g><g class="vl">{barca(1330,850,.5,"#31475c",L,2)}</g>'
    # case in salita ai due lati, piu' fitte e grandi davanti
    for lato in (0,1):
        for fila,(yb,sc,dim) in enumerate([(850,.0,1),(960,.0,1.15),(1080,.0,1.3)]):
            x=-30
            lim=[640,760,1120][fila]
            while x<lim:
                w=int(r.choice([92,110,128,146])*dim);a=1-x/lim;h=int((70+[95,130,120][fila]*a)*(.85+r.random()*.3))
                X=x if lato==0 else 2400-x-w
                b+=casetta(r,X,yb,w,h,MUR[r.randrange(7)]);x+=w+r.choice([0,0,10])
            if fila==0: # duomo barocco dietro la seconda fila
                X=430 if lato==0 else 1890
                b+=f'<g transform="translate({X} 850) scale(.95)"><path fill="#f3dcb6" d="M-60 200V-60h120V200zM-34-60h68v-40h-68z"/><path fill="{TE}" d="M-40-100a40 46 0 0 1 80 0z"/><path fill="#d2ac6a" d="M-5-164h10v22H-5zM-66-66H66v10H-66z"/><path fill="#4a3428" d="M-9-70v-18a9 9 0 0 1 18 0v18zM-14 40V4a14 14 0 0 1 28 0v36z"/></g>'
    # panni stesi
    for x0,x1,y in [(330,600,900),(1810,2080,905)]:
        b+=f'<path fill="none" stroke="{K}" stroke-width="3" d="M{x0} {y}Q{(x0+x1)/2} {y+34} {x1} {y}"/>'
        for i,c in enumerate(['#fff',TE,'#f3dcb6',TC,'#fff']):
            u=(i+.7)/5.4;xx=x0+(x1-x0)*u;yy=y+2*u*(1-u)*34;b+=f'<g transform="translate({xx:.0f} {yy:.0f})"><path class="pn" style="animation-delay:-{i*.6}s" fill="{c}" d="M-21 0h42v{54 if i%2 else 40}h-42z"/></g>'
    b+=f'<path fill="#fbf8f2" d="M0 1150q340-24 760-6t840-4t800 6V1200H0z"/>'
    # limoni
    lim=lambda x,y,s:f'<g transform="translate({x} {y}) scale({s})"><path fill="#f2c230" d="M0-26q22 2 22 26t-22 30q-22-6-22-30t22-26z"/><path fill="#fff" opacity=".35" d="M-10-12q-6 10-2 22q-8-10 2-22z"/></g>'
    fog=lambda x,y,a:f'<path transform="translate({x} {y}) rotate({a})" fill="{V}" d="M0 0q34-30 78 0q-44 30-78 0z"/>'
    svg('borgo.svg',2400,1200,st,b)
# --- 6. Chi siamo: tre case, ognuna col suo carattere
def marchio():
    st='''.pi{animation:pi 6s infinite}@keyframes pi{0%,60%,100%{transform:none}8%{transform:translateY(-26px)}16%{transform:none}20%{transform:translateY(-9px)}24%{transform:none}}.fi{animation:fi 9s infinite}@keyframes fi{0%,55%{opacity:0}60%,95%{opacity:1}}.st{animation:sc 5s ease-in-out infinite}@keyframes sc{50%{opacity:.2}}'''
    r=random.Random(3);pin=lambda x,y,d:f'<g transform="translate({x} {y})"><g class="pi" style="animation-delay:{d}s"><path fill="{G}" d="M0 0Q-34-38-34-62a34 34 0 0 1 68 0Q34-38 0 0z"/><circle cy="-62" r="22" fill="{A}"/><path fill="none" stroke="{TC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" d="M-10-62l7 8 14-15"/></g></g>'
    fi=lambda x,y,d,w=22,h=34:f'<path fill="#2b1f16" d="M{x} {y+h}V{y+w/2}a{w/2} {w/2} 0 0 1 {w} 0V{y+h}z"/><path class="fi" style="animation-delay:-{d}s" fill="#ffd98a" d="M{x} {y+h}V{y+w/2}a{w/2} {w/2} 0 0 1 {w} 0V{y+h}z"/>'
    b='<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="#17343b"/><stop offset=".62" stop-color="#2f6168"/><stop offset="1" stop-color="#d79a66"/></linearGradient></defs><path fill="url(#c)" d="M0 0h900v520H0z"/>'+''.join(f'<circle class="st" style="animation-delay:-{r.uniform(0,5):.1f}s" cx="{r.randint(0,900)}" cy="{r.randint(8,200)}" r="{r.choice([1.3,1.8,2.3])}" fill="#fff"/>' for _ in range(40))
    b+=fumo(455,190,.7,'#f0c9a0',.7)+etna(455,200,.62,'#24454c','#1b363c','#e8dcc6')
    # palazzo di citta'
    b+=f'<g transform="translate(90 0)"><path fill="#e3b27c" d="M0 440V176h190v264z"/><path fill="#a34e34" d="M-9 162h208v16H-9z"/><path fill="#cf955b" d="M0 262h190v6H0zM0 350h190v6H0z"/>'+''.join(fi(24+i*60,y,(i*3+y/40)%9) for y in (206,292) for i in range(3))+''.join(f'<path stroke="{K}" stroke-width="3" fill="none" d="M{14+i*60} {y}h42M{16+i*60} {y}v-13h38v13M{25+i*60} {y-13}v13M{35+i*60} {y-13}v13M{45+i*60} {y-13}v13"/>' for y in (242,328) for i in range(3))+f'<path fill="{TE}" d="M72 440v-46a23 23 0 0 1 46 0v46z"/><path fill="{TC}" d="M10 372h48l6 18H4zM132 372h48l6 18h-60z"/></g>'
    # villa tra gli ulivi
    b+=f'<g transform="translate(350 0)"><path fill="#f3dcb6" d="M20 440V300h180v140z"/><path fill="{TC}" d="M4 302l106-62 106 62z"/>'+fi(46,326,2,26,38)+fi(150,326,6,26,38)+f'<path fill="{K}" d="M92 440v-62a19 19 0 0 1 38 0v62z"/><path fill="#e3b27c" d="M150 262v-34h24v48z"/></g>'+ulivo(338,442,1.15,'#6d8a5a')+ulivo(588,442,1.3,'#6d8a5a')
    # casa bianca sul mare
    b+=f'<path fill="#4f9195" d="M640 414h260v30H640z"/><path fill="#fff" opacity=".5" d="M836 424h50v3h-50z"/><g transform="translate(652 0)"><path fill="{A}" d="M0 440V290h104v-60h92v210z"/><path fill="{TE}" d="M112 230a38 38 0 0 1 76 0z"/><path fill="#e9dcc4" d="M0 290h104v8H0zM104 230h92v8h-92z"/>'+fi(20,322,4,24,38)+fi(136,262,7,28,42)+f'<path fill="{TE}" d="M62 440v-58a17 17 0 0 1 34 0v58z"/><path fill="none" stroke="{V}" stroke-width="9" stroke-linecap="round" d="M196 440q-14-60 2-104"/><g fill="#c8487a"><circle cx="192" cy="338" r="10"/><circle cx="204" cy="352" r="9"/><circle cx="188" cy="362" r="9"/><circle cx="200" cy="380" r="8"/></g></g>'
    b+=pin(185,148,0)+pin(460,226,1)+pin(752,184,2)
    b+=f'<path fill="#17343b" d="M0 438q220-14 450-4t450-2V520H0z"/>'
    svg('brand-case.svg',900,520,st,b)
def ricordi():
    st='''.fo{animation:fo 5s ease-in-out infinite;transform-origin:0 0}@keyframes fo{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}.so{animation:so 7s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes so{50%{transform:scale(1.08)}}.cu{animation:cu 4.5s ease-in-out infinite;transform-box:fill-box;transform-origin:0 100%}@keyframes cu{50%{transform:rotate(16deg)}}.te{animation:te 6s ease-in-out infinite;transform-origin:0 0}@keyframes te{50%{transform:skewX(5deg)}}'''
    foto=lambda x,y,d,i:f'<g transform="translate({x} {y})"><g class="fo" style="animation-delay:-{d}s"><path fill="#fff" d="M-48 6h96v112h-96z"/>{i}<path fill="{G}" d="M-5-6H5v20H-5z"/></g></g>'
    F=[f'<path fill="#f0b985" d="M-40 14h80v74h-80z"/><path fill="#4e3a33" d="M-40 88L-6 38h14l32 50z"/><path fill="#fff" d="M-6 38h14l9 14-9-3-6 9-8-8-7 4z"/>',f'<path fill="#cfe3e0" d="M-40 14h80v74h-80z"/><path fill="{TE}" d="M-40 62h80v26h-80z"/><path fill="{A}" d="M2 26l20 32H2zM-3 34v24h-15z"/><path fill="{TC}" d="M-24 60h48l-8 13h-32z"/>',f'<path fill="#a9b994" d="M-40 14h80v74h-80z"/><path fill="{A}" d="M-14 26h28q2 26-11 30v18h10v5h-26v-5h10V56q-13-4-11-30z"/><path fill="#8c2f39" d="M-13 38h26q-2 14-13 15t-13-15z"/>']
    b=f'<path fill="#eebf8b" d="M0 0h900v520H0z"/><path fill="#e6b07a" d="M0 380h900v60H0z"/>'
    # portafinestra aperta sul mare
    b+=f'<path fill="{A}" d="M74 440V196a126 126 0 0 1 252 0v244z"/><clipPath id="v"><path d="M94 440V198a106 106 0 0 1 212 0v242z"/></clipPath><g clip-path="url(#v)"><path fill="#cfe3e0" d="M80 60h240v380H80z"/><path fill="#f9dfb4" d="M80 210h240v120H80z"/><circle class="so" cx="222" cy="236" r="40" fill="#ffd27a"/>'+etna(150,214,.2,'#c08a68','#a87556','#fff')+f'<path fill="#4f9195" d="M80 300h240v140H80z"/><path fill="#fff" opacity=".6" d="M190 314h64v4h-64zM204 328h38v4h-38z"/>{barca(136,352,.42,TC,G)}<path fill="#f3dcb6" d="M80 408h240v40H80z"/></g><path fill="{TE}" d="M94 440V198l-46 26v216zM306 440V198l46 26v216z"/><path fill="none" stroke="#245a5e" stroke-width="4" d="M84 220v200M72 226v194M60 232v188M316 220v200M328 226v194M340 232v188"/>'
    # filo di foto
    b+=f'<path fill="none" stroke="{K}" stroke-width="3" d="M392 96Q640 176 900 84"/>'+foto(478,120,0,F[0])+foto(630,134,1.6,F[1])+foto(782,117,3.1,F[2])
    # poltrona, gatto, valigia, tappeto
    b+=f'<path fill="#c98d5b" d="M0 436h900v84H0z"/><ellipse cx="620" cy="470" rx="230" ry="20" fill="#f6e2c0"/><ellipse cx="620" cy="470" rx="196" ry="14" fill="none" stroke="{TC}" stroke-width="4"/>'
    b+=f'<g transform="translate(560 456)"><path fill="{TE}" d="M-84-60v-66q0-34 34-34h100q34 0 34 34v66z"/><path fill="#3b7f83" d="M-104-90q0-20 20-20t20 20v26H64v-26q0-20 20-20t20 20v78H-104z"/><path fill="{K}" d="M-90-12h12V4h-12zM78-12h12V4H78z"/><path fill="{L}" d="M-20-104l44-10 10 42-44 10z"/></g>'
    b+=f'<g transform="translate(548 390)"><path fill="{K}" d="M-44 0q-6-26 22-28q16-2 34 4q4-18 20-18l6-9 5 9q14 4 12 18q-2 14-16 14v10z"/><path class="cu" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round" d="M-40-4q-24-6-20-28"/></g>'
    b+=f'<g transform="translate(770 462)"><path fill="none" stroke="{K}" stroke-width="7" d="M-22-122v-24h44v24"/><rect x="-54" y="-122" width="108" height="116" rx="12" fill="{TC}"/><path fill="#8f4029" d="M-35-122h11V-6h-11zM24-122h11V-6H24z"/><circle cy="-66" r="15" fill="{L}"/><path fill="{K}" d="M-44-6h15V2h-15zM29-6h15V2H29z"/></g>'
    svg('brand-ricordi.svg',900,520,st,b)
# --- 7. Catalogo: spaccato dal mare alla vetta (mare a y=980, 1.000 m = 212)
def spaccato():
    st='''.ga{animation:gg 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes gg{50%{transform:scaleY(.35)}}.lv{animation:lv 4s ease-in-out infinite}@keyframes lv{50%{opacity:.55}}.jp{animation:jp 26s ease-in-out infinite}@keyframes jp{0%,8%{transform:translate(0,0)}46%,54%{transform:translate(-190px,-172px)}92%,100%{transform:translate(0,0)}}.ve{animation:ve 40s ease-in-out infinite alternate}@keyframes ve{to{transform:translateX(90px)}}.fv{animation:fv 60s linear infinite}@keyframes fv{0%{transform:translate(-300px,40px)}100%{transform:translate(2800px,-60px)}}'''
    r=random.Random(12);b=f'<circle cx="1960" cy="420" r="210" fill="#fff" opacity=".28"/><circle cx="1960" cy="420" r="130" fill="#fff1c9"/>'+nuv(160,160,1.7,'',.85)+nuv(820,110,1.2,'nu2',.8)+nuv(1640,150,1.5,'',.8)+nuv(2090,300,1.3,'nu2',.8)+gabb(2080,640,1,.2)+gabb(2160,600,.7,.9)
    b+=f'<path fill="#b9cdbf" d="{cr(41,[(0,800),(300,760),(700,840),(1400,870),(2000,900),(2400,880)],16,1200)}"/>'
    b+=fumo(1235,232,1.35,'#fff',.95)
    # monte
    P=[(-60,985),(200,930),(420,868),(640,770),(820,665),(960,556),(1080,420),(1170,318),(1215,270),(1240,282),(1262,262),(1290,280),(1310,268),(1360,322),(1430,392),(1530,492),(1620,565),(1740,660),(1860,790),(1940,900),(1985,985)]
    b+=f'<clipPath id="mo"><path d="{cr(7,P,7,1200,3)}"/></clipPath><g clip-path="url(#mo)"><path fill="#4e3a33" d="M0 0h2400v1200H0z"/><path fill="#2d201b" opacity=".4" d="M1262 200Q1400 520 1330 760T1500 1200H2400V200z"/>'
    b+=f'<path fill="#6b4f42" d="{cr(9,[(0,640),(700,640),(900,610),(1150,640),(1400,600),(1700,630),(2400,620)],26,1200)}"/><path fill="#56683f" d="{cr(13,[(0,760),(600,742),(900,716),(1200,742),(1500,706),(1800,730),(2400,740)],24,1200)}"/><path fill="#7f9558" d="{cr(15,[(0,880),(500,862),(900,876),(1300,860),(1700,880),(2400,870)],14,1200)}"/><path fill="#c9ab6f" d="{cr(16,[(0,955),(600,945),(1200,962),(1800,950),(2400,960)],8,1200)}"/>'
    b+=f'<path fill="#fff" d="M1100 180H1430V372L1396 350L1376 404L1340 356L1312 432L1280 362L1244 416L1212 352L1176 392L1150 340L1110 384z"/>'
    b+='<g class="lv" fill="none" stroke-linecap="round" stroke-linejoin="round"><path stroke="#c8442c" stroke-width="17" d="M1262 262q-14 50 10 96t-26 92q-26 40 4 82"/><path stroke="#ffb14a" stroke-width="7" d="M1262 262q-14 50 10 96t-26 92q-26 40 4 82"/></g></g>'
    # pini, betulle, ulivi
    pino=lambda x,y,s:f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"><path fill="#3a2a1e" d="M-3-12h6V2h-6z"/><path fill="#38593b" d="M0-74L16-46H9L23-24H13L28-6H-28L-13-24H-23L-9-46H-16z"/></g>'
    b+=''.join(pino(x,y,s) for x,y,s in sorted([(r.uniform(700,1760),r.uniform(752,846),r.uniform(.55,.95)) for _ in range(44)],key=lambda z:z[1]))
    # vigneto a terrazze e cantina
    b+='<g fill="none" stroke="#5f7a3c" stroke-width="12" stroke-linecap="round">'+''.join(f'<path d="M{250+i*46+j*14} {906+j*22-i*3}q20-15 36-2"/>' for j in range(4) for i in range(8))+f'</g><g transform="translate(330 900)"><path fill="#f3dcb6" d="M-60 0V-54H60V0z"/><path fill="{TC}" d="M-72-52L0-88L72-52z"/><path fill="{K}" d="M-15 0v-26a15 15 0 0 1 30 0V0z"/><path fill="{TE}" d="M-48-38h16v18h-16zM32-38h16v18H32z"/></g>'
    b+=''.join(ulivo(x,y,s) for x,y,s in [(120,950,1),(690,908,.85),(900,930,.9),(1200,920,1),(1500,930,.85),(1690,922,.95)])
    # paese sulla costa
    b+=''.join(casetta(r,x,950,w,h,MUR[r.randrange(7)]).replace(f'V{950+400}',f'V955') if 0 else f'<g transform="translate({x} 958)"><path fill="{MUR[n%7]}" d="M0 0V-{h}h{w}V0z"/><path fill="#b5583a" d="M-4-{h}l{w/2+4:.0f}-13 {w/2+4:.0f} 13z"/><path fill="#4a3428" d="M8-{h-10}h9v13H8zM{w-17}-{h-10}h9v13h-9z"/></g>' for n,(x,w,h) in enumerate([(1000,44,46),(1040,40,62),(1078,48,40),(1330,46,54),(1372,42,38)]))
    # jeep che sale
    b+=f'<g transform="translate(1390 746)"><g class="jp"><path fill="{A}" d="M-26-26h40l12 14h12V2h-66V-12z"/><path fill="#31475c" d="M-20-22h15v9h-15zM-1-22h12l8 9H-1z"/><circle cx="-14" cy="3" r="7" fill="{K}"/><circle cx="24" cy="3" r="7" fill="{K}"/></g></g>'
    # mare e Isola Bella
    b+=onda(984,'#7fb0ad','on2',1,7)[:-2].replace('M-260','M-260')+'/>' if 0 else f'<clipPath id="ma"><path d="M1930 940H2400V1200H1700Q1880 1100 1950 960z"/></clipPath><g clip-path="url(#ma)">'+onda(978,'#7fb0ad','on2',1,7)+onda(1022,'#4f9195','on1',1,8)+onda(1078,TE,'on2',1,9)+'</g>'
    b+=f'<g transform="translate(2330 985)"><path fill="#6f8150" d="M-60 0q-2-50 34-58q30-34 62-4q40 12 44 62z"/><path fill="#a9793f" d="M-66 0q30-18 76-10t78 10z"/></g>'
    b+=f'<g class="ve">{barca(2050,1068,.9,TC,G)}</g><g class="ve">{barca(2215,1124,1.1,"#31475c",L,2)}</g>'
    # quote
    b+=''.join(f'<path stroke="{K}" stroke-width="2" stroke-dasharray="3 12" stroke-linecap="round" opacity=".28" d="M{x} {980-m*212}H2400"/><text x="2384" y="{980-m*212-10}" text-anchor="end" font-family="Georgia,serif" font-size="25" fill="{K}" opacity=".6">{q}</text>' for m,q,x in ((1,'1.000 m',1850),(2,'2.000 m',1640),(3,'3.000 m',1400)))
    b+=f'<path fill="#fbf8f2" d="M0 1166q420-24 900-8t800-4t700 4V1200H0z"/>'
    svg('spaccato.svg',2400,1200,st,b)
esperienze();golfo();transfer();domande();borgo();marchio();ricordi();spaccato();print('scene larghe ok')

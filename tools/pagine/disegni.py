"""Disegni grandi: sera siciliana (Proprietari), testata del Blog, francobolli dei luoghi (Strutture), Scala dei Turchi e Valle dei Templi (mappa).
Uso: python3 tools/pagine/disegni.py"""
import os,random,sys
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(B,'..','blog'));O=os.path.join(B,'..','..','site','img')
from illustrazioni import CSS,casa,moneta,chiave,spunta
K,TE,G,A,TC,V,L='#2b1f16','#2f6f73','#b8892b','#fbf8f2','#b5583a','#5d7347','#e2c98f'
w=lambda n,t:open(os.path.join(O,n),'w').write(t)
def scala(): # Scala dei Turchi, larga 100, base a y=0
    s='';
    for i,(x0,x1,y,h,c) in enumerate([(0,104,0,11,'#e9dcc4'),(5,99,-9,11,'#fffdf6'),(12,95,-18,10,'#efe3cd'),(17,89,-26,10,'#fffdf6'),(26,84,-34,9,'#ecdfc7'),(32,77,-41,9,'#fffdf6'),(42,71,-48,8,'#efe3cd'),(48,66,-54,7,'#fffdf6')]): s+=f'<path fill="{c}" d="M{x0} {y}q{(x1-x0)/2:.0f} 5 {x1-x0} 0l-3 {-h}q{-(x1-x0-8)/2:.0f}-4 {-(x1-x0-8)} 1z"/>'
    return s
def tempio(c='#f6e7c3',o='#d2ac6a'): # tempio dorico, largo 80, base a y=0
    return f'<path fill="{o}" d="M-3-5h86v5H-3zM0-10h80v5H0z"/>'+''.join(f'<path fill="{c}" d="M{x}-42h8l1.500 32h-11zM{x-1.5}-46h11v4h-11z"/>' for x in (4,17,30,43,56,69))+f'<path fill="{o}" d="M0-52h80v6H0z"/><path fill="{c}" d="M-3-53L40-72 83-53z"/><path fill="{o}" d="M10-55L40-68 70-55z" opacity=".5"/>'
def tondo(b,bg): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{CSS}<defs><clipPath id="c"><circle cx="100" cy="100" r="100"/></clipPath></defs><g clip-path="url(#c)"><path fill="{bg}" d="M0 0h200v200H0z"/>{b}</g></svg>'
def ulivo(x,y,s): return f'<g transform="translate({x} {y}) scale({s})"><path fill="none" stroke="#6b4a2f" stroke-width="9" stroke-linecap="round" d="M0 0q-6-22 2-40M1-26q12-8 16-20"/><g fill="{V}"><circle cx="-14" cy="-52" r="20"/><circle cx="10" cy="-64" r="23"/><circle cx="28" cy="-48" r="17"/></g><g fill="#7d9462"><circle cx="-8" cy="-60" r="9"/><circle cx="16" cy="-70" r="9"/></g></g>'
def sera():
    random.seed(7);W,H=1600,760;x=-20;c='';n=0;MU=['#c98d5b','#b9744a','#d9a871','#a8623f','#cf9a66','#9c5a3c'];
    dietro='';bx=-40
    while bx<W:
        bw=random.randint(80,150);bh=random.randint(170,265);dietro+=f'<path fill="#3a3a4d" d="M{bx} {H}V{H-bh}h{bw}V{H}z"/>'+''.join(f'<rect x="{bx+14+k*30}" y="{H-bh+20+r*40}" width="10" height="15" rx="2" fill="#e9b766" opacity=".55"/>' for k in range((bw-20)//30) for r in range(3) if random.random()<.45);bx+=bw+random.randint(-6,10)
    while x<W+20:
        bw=random.choice([96,112,128,146]);bh=random.randint(110,205);y=H-bh;m=MU[n%6];c+=f'<path fill="{m}" d="M{x} {H}V{y}h{bw}V{H}z"/>'
        if n%3==1: c+=f'<path fill="#7d3f2b" d="M{x-7} {y}l{bw/2+7:.0f}-26 {bw/2+7:.0f} 26z"/>'
        else: c+=f'<path fill="#7d3f2b" d="M{x-5} {y-9}h{bw+10}v10h-{bw+10}z"/>'+(f'<path fill="#8a8f93" d="M{x+20} {y-30}h24v21h-24z"/><path stroke="#5b6066" stroke-width="3" d="M{x+bw-26} {y-9}v-34M{x+bw-36} {y-36}h20"/>' if n%3==2 else '')
        cols=(bw-24)//34
        for r in range(max(1,(bh-40)//58)):
            for k in range(cols):
                fx=x+17+k*((bw-34)/max(1,cols-1)) if cols>1 else x+bw/2;fy=y+22+r*58;d=random.uniform(0,14)
                c+=f'<rect x="{fx-9:.0f}" y="{fy}" width="19" height="28" rx="{9 if n%2 else 2}" fill="#4a2c22"/><rect class="lu" style="animation-delay:-{d:.1f}s" x="{fx-9:.0f}" y="{fy}" width="19" height="28" rx="{9 if n%2 else 2}" fill="#ffd98a"/>'
                if (k+r+n)%4==0: c+=f'<path stroke="#2b1f16" stroke-width="2.500" d="M{fx-15:.0f} {fy+28}h31M{fx-13:.0f} {fy+16}v12M{fx-5:.0f} {fy+16}v12M{fx+4:.0f} {fy+16}v12M{fx+13:.0f} {fy+16}v12M{fx-15:.0f} {fy+16}h31"/>'
        x+=bw+random.choice([0,0,14]);n+=1
    st=''.join(f'<circle class="ss" style="animation-delay:-{random.uniform(0,6):.1f}s" cx="{random.randint(0,W)}" cy="{random.randint(10,300)}" r="{random.choice([1.4,1.8,2.4])}"/>' for _ in range(60))
    w('proprietari-sera.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice"><style>.lu{{animation:lu 14s infinite}}@keyframes lu{{0%,58%{{opacity:1}}62%,92%{{opacity:.08}}96%{{opacity:1}}}}.ss{{animation:ss 5s ease-in-out infinite alternate}}@keyframes ss{{from{{opacity:.25}}}}.fu{{animation:fu 8s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes fu{{0%{{opacity:0;transform:scale(.4)}}30%{{opacity:.35}}100%{{opacity:0;transform:translate(90px,-60px) scale(2.200)}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="#10242e"/><stop offset=".55" stop-color="#274a57"/><stop offset=".82" stop-color="#8a5a4c"/><stop offset="1" stop-color="#d98a55"/></linearGradient></defs><path fill="url(#c)" d="M0 0h{W}v{H}H0z"/><g fill="#fff">{st}</g>
<g transform="translate(190 30)"><g fill="#cfd6d8"><circle class="fu" cx="800" cy="262" r="20"/><circle class="fu" style="animation-delay:-2.700s" cx="796" cy="264" r="24"/><circle class="fu" style="animation-delay:-5.400s" cx="804" cy="260" r="18"/></g><path fill="#22333f" d="M-300 {H}Q520 520 730 290q70-24 140 0Q1100 520 1560 {H}z"/><path fill="#dfe4e4" opacity=".55" d="M730 290q70-24 140 0l58 66-30-6-24 40-34-30-36 48-32-44-40 32-12-40-40 14z"/><path fill="#e2683a" d="M752 286q48-14 96 0l-10 10q-38 10-76 0z"/></g>{dietro}<path fill="#14181d" opacity=".25" d="M0 520h{W}v240H0z"/>{c}</svg>''')
def blog():
    sx=f'''<path fill="#fff3cf" opacity=".6" d="M52 118L4 390H200L148 118z"/><path fill="{K}" d="M96 110h8v166h-8zM80 268h40v8H80z"/><path fill="{G}" d="M52 120L78 60h44l26 60z"/><path fill="{TC}" d="M70 352h236v38H70z"/><path fill="#fff" d="M84 360h222v22H84z"/><path fill="{TE}" d="M92 310h200v42H92z"/><path fill="#f3e3bd" d="M108 318h36v26h-36z"/><path fill="{V}" d="M74 274h206v36H74z"/><path fill="{L}" d="M222 274h16v36h-16z"/><g class="h"><path fill="#fff" d="M196 262l64-22v-92l-64 22zM196 262l-64-22v-92l64 22z"/><path stroke="{L}" stroke-width="5" stroke-linecap="round" d="M146 176l36 13M146 196l36 13M146 216l24 9M246 176l-36 13M246 196l-36 13"/><path fill="{TC}" d="M190 168h12v66l-6-8-6 8z"/></g><path fill="{K}" d="M0 390H360V398H0z"/><g class="p">{moneta(306,300,26)}</g>'''
    dx=f'''<path fill="{K}" d="M40 390H400V398H40z"/><g transform="translate(210 338)">{casa(0,0,1.3)}</g><g class="a"><g class="h"><path fill="#fff" d="M46 96h108v138H46z"/><path stroke="{K}" stroke-width="7" stroke-linecap="round" d="M62 120h52"/><path stroke="#dccfb9" stroke-width="6" stroke-linecap="round" d="M62 142h76M62 160h64"/>{spunta(68,190,11)}{spunta(68,216,11)}<path stroke="#dccfb9" stroke-width="6" stroke-linecap="round" d="M88 190h48M88 216h34"/></g></g><g class="b"><g class="h"><rect x="268" y="76" width="112" height="84" rx="14" fill="{TE}"/>'''+''.join(f'<rect class="g" style="animation-delay:{i*.15:.2f}s" x="{284+i*22}" y="{146-h}" width="14" height="{h}" rx="3" fill="{L}"/>' for i,h in enumerate([18,30,42,54]))+f'''</g></g><g class="w">{chiave(350,196,1,G)}</g><path fill="{V}" d="M318 390q-8-60 14-84 22 24 14 84z"/><path fill="{TC}" d="M308 362h48l-7 28h-34z"/>'''
    for n,b in (('sx',sx),('dx',dx)): w(f'blog-{n}.svg',f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 40 400 358">{CSS}{b}</svg>')
def luoghi():
    cat=f'<path fill="#e79a6b" d="M0 0h200v120H0z"/><path fill="#5a3f39" d="M-10 150L70 60q14-6 28 0l90 90z"/><path fill="#fff" d="M70 60q14-6 28 0l18 20-12-2-8 12-12-10-12 14-8-14-12 8z"/><path fill="#e3b27c" d="M58 200v-58h84v58zM30 200v-36h28v36zM142 200v-44h34v44z"/><path fill="#f6e4c2" d="M68 142a32 36 0 0 1 64 0z"/><path fill="{TE}" d="M72 140a28 32 0 0 1 56 0z"/><path fill="#f6e4c2" d="M93 108h14v-13H93zM98 95v-15h4v15z"/><path fill="{K}" d="M90 200v-28a10 10 0 0 1 20 0v28zM38 176h8v12h-8zM150 168h8v12h-8z"/>'
    vil=f'<circle cx="150" cy="50" r="24" fill="#ffe7b0"/><path fill="#a9b994" d="M0 118q50-34 110-16t90-10v108H0z"/><path fill="#8da077" d="M0 142q70-22 200-4v62H0z"/>{ulivo(46,156,.95)}{ulivo(160,146,.7)}<g transform="translate(108 140)">{casa(0,0,.36,"#cdb08a")}</g><path fill="#57b0b5" d="M44 172q56-14 116 0 16 14-8 20H56q-28-6-12-20z"/><path stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".7" d="M72 180h26M112 184h30"/>'
    kle=f'<path fill="#f4c58f" d="M0 0h200v130H0z"/><circle cx="54" cy="58" r="20" fill="#fff1c9"/><path fill="#c9a964" d="M96 104q60-26 104-10v50H96z"/><g transform="translate(118 100) scale(.82)">{tempio()}</g><path fill="{TE}" d="M0 138h200v62H0z"/><g transform="translate(34 152) scale(1.35)">{scala()}</g><path fill="#57b0b5" d="M0 160q25-10 50 0t50 0 50 0 50 0v40H0z"/>'
    for n,b,c in (('pantano-house',cat,'#f0b985'),('villa-anna',vil,'#d8e6e0'),('kleos-deluxe-suite',kle,'#f4c58f')): w(f'luogo-{n}.svg',tondo(b,c))
if __name__=='__main__': sera();blog();luoghi();print('disegni ok')

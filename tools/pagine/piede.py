"""Piè di pagina: i due marchi con Instagram ed email, i link, il profilo della Sicilia. Va lanciato dopo gli altri generatori (si può rilanciare).
Le icone Instagram e WhatsApp sono quelle ufficiali (pacchetto simple-icons), usate come maschere in s.css."""
import glob,os,re,sys
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B);S=os.path.join(B,'..','..','site')
from testi import T,U
X={'it':('Hai bisogno di noi?','Rispondiamo di persona.','Le nostre case','Le nostre esperienze'),'en':('Need a hand?','We reply in person.','Our homes','Our experiences'),'es':('¿Nos necesitas?','Respondemos en persona.','Nuestras casas','Nuestras experiencias'),'fr':('Besoin de nous ?','Nous répondons en personne.','Nos maisons','Nos expériences'),'de':('Können wir helfen?','Wir antworten persönlich.','Unsere Häuser','Unsere Erlebnisse')}
def marca(h,img,w,hh,nome,d,ig,mail,c): return f'<div class="ft-m {c}"><a class="ft-i" href="{h}"><img src="/img/{img}" alt="{nome}" width="{w}" height="{hh}" loading="lazy" decoding="async"></a><div><p>{d}</p><a class="sl" href="https://www.instagram.com/{ig}/" target="_blank" rel="noopener" aria-label="Instagram {nome}"><i class="ico ig"></i>@{ig}</a><a class="sl" href="mailto:{mail}"><i class="ico em"></i>{mail}</a></div></div>'
n=0
for f in glob.glob(os.path.join(S,'**','*.html'),recursive=True):
    t=open(f,encoding='utf-8').read()
    if '<footer class="ft">' not in t: continue
    a=t.index('<footer class="ft">');z=t.index('</footer>',a)+9;o=t[a:z];l=re.search(r'<html lang="(\w\w)',t)[1];u=U[l];q=T[l]
    esp=re.search(r'<h4>([^<]*)</h4>((?:<a href="[^"]*">[^<]*</a>){5,})',o);lin=re.search(r'<h4>([^<]*)</h4>((?:<a href="[^"]*" lang="[^"]*">[^<]*</a>)+)',o);sm=re.search(r'<small>.*?</small>',o,re.S)[0]
    w=X[l]
    new=(f'<footer class="ft"><div class="fw"><div class="ft-b">{marca(u["st"],"logo-negativo.webp",495,611,"Living Stays",X[l][2],"living_stays","iflivingstays@gmail.com","s")}{marca(u["xp"],"logo-experiences-negativo.webp",400,316,"Living Experiences",X[l][3],"_livingexperiences_","livingexperiences26@gmail.com","x")}</div>'
     f'<nav class="ft-e"><h4>{esp[1]}</h4>{esp[2]}</nav>'
     f'<div class="ft-t"><h4>{w[0]}</h4><a class="ntel" href="tel:+393928896029">+39 392 889 6029</a><a class="wab" href="https://wa.me/393928896029" target="_blank" rel="noopener"><i class="ico wh"></i>{q["wa"]}</a><p>{w[1]}</p></div></div><div class="ft-s" aria-hidden="true"></div><div class="ft-g"><div class="fw">{sm}<div class="ft-l"><h4>{lin[1]}</h4>{lin[2]}</div></div></div></footer>')
    if new!=o: open(f,'w',encoding='utf-8').write(t[:a]+new+t[z:])
    n+=1
# profilo: Etna, tetti e cupola di Catania, mare con i faraglioni
C='#3a2b1e';D='#2a1e14';Y='#e2c98f'
fin=''.join(f'<rect class="{k}" x="{x}" y="{y}" width="{w}" height="{h}" rx="1"/>' for x,y,w,h,k in [(612,196,7,11,'l1'),(630,196,7,11,''),(668,176,8,12,'l2'),(686,176,8,12,''),(668,202,8,12,''),(748,188,7,11,'l1'),(884,170,8,13,''),(902,170,8,13,'l2'),(884,198,8,13,'l1'),(962,190,7,11,''),(980,190,7,11,'l1'),(1026,204,7,10,''),(2140,186,6,9,'l1'),(2160,186,6,9,''),(2246,174,6,9,'l2'),(318,218,6,9,'l2'),(346,218,6,9,'')])
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-150 0 2500 260"><style>.f{{animation:f 7s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes f{{0%{{opacity:0;transform:translateY(14px) scale(.4)}}30%{{opacity:.5}}100%{{opacity:0;transform:translate(60px,-46px) scale(2)}}}}.l1{{animation:l 9s infinite}}.l2{{animation:l 13s -4s infinite}}@keyframes l{{0%,60%{{opacity:1}}66%,88%{{opacity:.15}}94%{{opacity:1}}}}.b{{animation:b 40s ease-in-out infinite alternate}}@keyframes b{{to{{transform:translateX(-90px)}}}}.g{{animation:g 4s ease-in-out infinite alternate}}@keyframes g{{from{{opacity:.45}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g fill="#54432f"><circle class="f" cx="428" cy="58" r="12"/><circle class="f" style="animation-delay:-2.3s" cx="424" cy="60" r="15"/><circle class="f" style="animation-delay:-4.6s" cx="432" cy="56" r="11"/></g>
<path fill="{D}" d="M-150 260V240Q90 214 262 132Q350 84 402 68L426 74 452 66Q520 92 620 150Q740 214 900 236V260z"/><path fill="#5a4a37" d="M402 68L426 74 452 66 486 82 470 80 462 98 446 84 432 104 416 82 398 94 388 76z"/><path class="g" fill="#b5563a" d="M404 68q22 10 46-1l-6 8q-18 5-34 0z"/>
<path fill="{C}" d="M-150 246H2350V260H-150zM-150 260V240Q-60 226 20 231V260zM1860 250Q1960 206 2070 214T2350 176V260H1860z"/><g fill="{C}"><path d="M2120 214v-34l18-12h30l18 12v26zM2232 204v-40h34v34z"/><path d="M286 260V212l22-14h36l22 14v48zM592 260V188h60v72zM652 260V166h58v94zM728 260V180h44v80zM864 260V160h62v100zM926 260V188h20v72zM946 260V180h58v80zM1010 260V196h40v64z"/><path d="M586 188l36-20 36 20zM646 166l35-18 35 18zM940 180l35-18 35 18z"/>
<path d="M772 260V170h92v90z"/><path d="M784 172a34 40 0 0 1 68 0z"/><path d="M810 134h16v-14h-16zM816 120v-22h4v22zM811 104h14v4h-14z"/><path d="M776 170v-34l8-12 8 12v34zM844 170v-34l8-12 8 12v34z"/>
<path d="M0 232Q300 214 620 232T1080 238Q1130 238 1160 246H1600V260H0z"/><path d="M1230 248q8-54 26-66 22 14 30 66zM1300 248q6-36 18-42 14 10 20 42z"/></g>
<g fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"><path d="M540 234q4-34-2-62M1080 240q-4-36 4-66"/><path stroke-width="4" d="M538 172q-18-10-30 4M538 172q-10-18-26-16M538 172q18-12 32 2M538 172q8-18 24-18M1084 174q-18-10-30 4M1084 174q-10-18-26-16M1084 174q18-12 32 2M1084 174q8-18 24-18"/></g>
<g fill="{Y}" opacity=".85">{fin}</g><g class="b" style="animation-delay:-20s"><path fill="{Y}" opacity=".35" d="M1720 206v30h-20zM1724 212v24h14z"/><path fill="{C}" d="M1694 238h50l-7 9h-36z"/></g><g class="b"><path fill="{Y}" opacity=".55" d="M1448 178v52h-34zM1454 188v42h24z"/><path fill="{C}" d="M1404 234h84l-12 14h-58z"/></g></svg>'''
open(os.path.join(S,'img','profilo.svg'),'w').write(svg);print(n,'piè di pagina')

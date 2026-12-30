"""Versione B: foto vere e icone sottili al posto dei disegni. Si lancia per ultima (dopo piede.py, prima di seo/dati.py).
Cambia solo immagini e classi: i testi restano quelli dei generatori."""
import re,glob
F=lambda n,alt='',cl='',lazy=True,s='100vw':f'<img class="{cl}" src="/img/f/{n}.webp" srcset="/img/f/{n}-m.webp 1100w,/img/f/{n}.webp 2000w" sizes="{s}" alt="{alt}" decoding="async"{" loading=lazy" if lazy else " fetchpriority=high"}>'
I=dict(annunci='<path d="M4 8h3l1.500-2.500h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.500"/>',prezzi='<path d="M4 19h16M5 15l4.500-5 3.500 3 6-7M15.500 6H19v3.500"/>',ospiti='<path d="M4 5h12v8H9l-3 3v-3H4zM18 9h2v8h-2v3l-3-3h-4"/>',pulizie='<path d="M12 3l1.500 4.500L18 9l-4.500 1.500L12 15l-1.500-4.500L6 9l4.500-1.500zM18.500 15l.7 2.300 2.300.7-2.300.7-.7 2.300-.7-2.300-2.300-.7 2.300-.7z"/>',manutenzione='<path d="M14.500 6.500a4 4 0 0 1 5-1l-2.500 2.500 1 2 2 .5 1-1.500a4 4 0 0 1-5.500 4L9 19.500a1.800 1.800 0 0 1-2.500-2.500L13 10.500a4 4 0 0 1 1.500-4z"/>',burocrazia='<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h4"/>',
passo1='<circle cx="11" cy="11" r="6"/><path d="M15.500 15.500L20 20M8.500 12v-2l2.500-2 2.500 2v2"/>',passo2='<path d="M5 4h14v16H5zM8.500 14.500l2.500-3 2 1.500 2.500-4M8.500 17h7"/>',passo3='<path d="M4 12V9a2 2 0 0 1 4 0v3h8V9a2 2 0 0 1 4 0v8H4zM7 9V6h10v3M6 17v2M18 17v2"/>',passo4='<path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4M8.500 15l2.200 2 4.300-4"/>')
ic=lambda k:f'<svg class="lic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.100" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
n=0
for f in glob.glob('site/**/*.html',recursive=True):
    t=o=open(f,encoding='utf-8').read()
    # Strutture: foto di Catania con l'Etna, senza francobolli disegnati
    t=re.sub(r'<img class="arc3-g"[^>]*>',lambda m:'<img class="arc3-g" src="/img/strutture.webp" srcset="/img/strutture-m.webp 900w,/img/strutture.webp 2200w" sizes="100vw" alt="" fetchpriority="high">',t)
    t=t.replace('class="ph cs-ph arc3"','class="ph cs-ph arc3 fo"')
    # Home, esperienze: alba sull'Etna
    t=t.replace('class="sec alt pan-s"','class="sec alt pan-s fo"')
    t=re.sub(r'<img src="/img/panorama-esperienze.svg"[^>]*>',lambda m:F('alba'),t)
    t=t.replace('<img class="plg" src="/img/logo-experiences.png"','<img class="plg" src="/img/logo-experiences-negativo.webp"') if 'pan-s fo' in t else t
    # riquadri
    t=re.sub(r'<img src="/img/riquadro-transfer.svg"[^>]*>',lambda m:F('via',s='(max-width:760px) 100vw,580px'),t)
    t=re.sub(r'<img src="/img/riquadro-domande.svg"[^>]*>',lambda m:F('ingresso',s='(max-width:760px) 100vw,580px'),t)
    # Proprietari: icone
    t=re.sub(r'<object class="di" type="image/svg\+xml" data="/img/blog/(\w+)\.svg"[^>]*></object>',lambda m:ic(m[1]) if m[1] in I else m[0],t)
    t=re.sub(r'(?:<svg class="lic".*?</svg>)+(<svg class="lic")',r'\1',t,flags=re.S)
    t=re.sub(r'<div class="tb"><svg.*?</svg>',lambda m:'<div class="tb">'+F('via',s='220px'),t,flags=re.S)
    # Chi siamo: tre archi con le foto; prenotazione diretta con la casa vera
    for k,x in (('case','salotto'),('esperienze','cresta'),('proprietari','villa')):
        t=re.sub(rf'<object type="image/svg\+xml" data="/img/scena-{k}.svg"[^>]*></object>',lambda m:F(x,s='(max-width:760px) 90vw,360px'),t)
    for k,x in (('case','salotto'),('ricordi','balcone')): t=re.sub(rf'<img src="/img/brand-{k}.svg"[^>]*>',lambda m:F(x,s='(max-width:820px) 100vw,560px'),t)
    t=re.sub(r'<object type="image/svg\+xml" data="/img/arrivo-\w+.svg"[^>]*></object>',lambda m:F('balcone',s='(max-width:900px) 100vw,560px'),t)
    # Transfer: la strada di sera
    t=re.sub(r'<svg class="tsc".*?</svg>',lambda m:F('via',cl='tsc-f',lazy=False),t,flags=re.S).replace('class="ph tph"','class="ph tph fo"')
    if t!=o: open(f,'w',encoding='utf-8').write(t);n+=1
print('adulta',n)

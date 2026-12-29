"""Arricchisce gli articoli e gli elenchi del blog, in tutte le lingue (si può rilanciare).
Articolo: barra di lettura, indice, invito a metà, condivisione su WhatsApp. Elenco: primo articolo in grande e filtri.
Uso: python3 tools/blog/arricchisci.py, dopo build_blog_i18n.py."""
import glob,os,re,sys
from urllib.parse import quote
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site')
X={'it':dict(ind='In questo articolo',h='Vuoi sapere quanto può rendere la tua casa?',b='Valutazione gratuita',pr='/proprietari/#form',sh='Condividi su WhatsApp',f=['Tutti','Regole','Tasse','Guadagni','Gestione']),
'en':dict(ind='In this article',h='Want to know what your home could earn?',b='Free valuation',pr='/en/owners/#form',sh='Share on WhatsApp',f=['All','Rules','Taxes','Earnings','Management']),
'es':dict(ind='En este artículo',h='¿Quieres saber cuánto puede rendir tu casa?',b='Valoración gratuita',pr='/es/propietarios/#form',sh='Compartir por WhatsApp',f=['Todos','Normas','Impuestos','Ingresos','Gestión']),
'fr':dict(ind='Dans cet article',h='Envie de savoir combien votre maison peut rapporter ?',b='Estimation gratuite',pr='/fr/proprietaires/#form',sh='Partager sur WhatsApp',f=['Tous','Règles','Impôts','Revenus','Gestion']),
'de':dict(ind='In diesem Artikel',h='Möchten Sie wissen, was Ihre Immobilie einbringen kann?',b='Kostenlose Bewertung',pr='/de/eigentuemer/#form',sh='Per WhatsApp teilen',f=['Alle','Regeln','Steuern','Einnahmen','Verwaltung'])}
TEMA={'cin':1,'tassa':2,'tasse':2,'guadagno':3,'gestione':4,'host':4,'portali':4} # illustrazione -> filtro
n=0
for f in glob.glob(os.path.join(S,'**/blog/**/index.html'),recursive=True):
    r=os.path.relpath(f,S).split(os.sep);l=r[0] if r[0] in X else 'it';x=X[l];t=open(f,encoding='utf-8').read()
    t=re.sub(r'<!--b:(\w+)-->.*?<!--/b:\1-->','',t,flags=re.S);a=t.index('<main>');z=t.index('</main>');m=t[a:z]
    seg=lambda k,h:f'<!--b:{k}-->{h}<!--/b:{k}-->'
    if '<article class="post">' in m:
        i=m.index('<div class="pbody">');j=m.index('</article>');b=m[i:j];hs=[]
        def h2(g):
            hs.append(re.sub('<[^>]+>','',g[1]));return f'<h2 id="s{len(hs)}">{g[1]}</h2>'
        b=re.sub(r'<h2(?: id="s\d+")?>(.*?)</h2>',h2,b,flags=re.S)
        toc=seg('toc',f'<nav class="toc" aria-label="{x["ind"]}"><b>{x["ind"]}</b><ol>'+''.join(f'<li><a href="#s{k+1}">{h}</a></li>' for k,h in enumerate(hs))+'</ol></nav>')
        k=b.index('</p>',b.index('class="lead"'))+4;b=b[:k]+toc+b[k:]
        mid=len(hs)//2+1
        if len(hs)>=4: k=b.index(f'<h2 id="s{mid}">');b=b[:k]+seg('inv',f'<aside class="inv"><b>{x["h"]}</b><a class="btn" href="{x["pr"]}">{x["b"]} <span aria-hidden="true">→</span></a></aside>')+b[k:]
        u=re.search(r'rel="canonical" href="([^"]+)"',t)[1]
        au=seg('au',f'<div class="au"><a class="btn o" href="https://wa.me/?text={quote(u)}" target="_blank" rel="noopener">{x["sh"]}</a></div>')
        k=b.index('<div class="cta">');b=b[:k]+au+b[k:]
        m=m[:i]+b+m[j:];m=m.replace('<main>','<main>'+seg('bar','<div class="bar" aria-hidden="true"><i></i></div>'),1)
    else:
        i=m.index('<div class="bgrid')
        m=re.sub(r'<div class="bgrid[^>]*>','<div class="bgrid bl" data-blog>',m,count=1)
        m=re.sub(r'<a class="bcard rv"(?: data-k="\d")?( href="[^"]*"><div class="im"><img src="/img/blog/(\w+)\.svg)',lambda g:f'<a class="bcard rv" data-k="{TEMA.get(g[2],4)}"{g[1]}',m)
        i=m.index('<div class="bgrid bl"');m=m[:i]+seg('fil','<div class="xf bf" role="group">'+''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k==0 else "false"}">{q}</button>' for k,q in enumerate(x['f']))+'</div>')+m[i:]
    open(f,'w',encoding='utf-8').write(t[:a]+m+t[z:]);n+=1
print(n,'pagine del blog')

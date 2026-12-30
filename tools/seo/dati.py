"""Dati strutturati per Google su tutte le pagine che ne erano prive, più Proprietari (servizio e domande).
Uso, per ultimo: python3 tools/seo/dati.py (si può rilanciare)."""
import glob,html,json,os,re,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');S=os.path.join(R,'site');sys.path.insert(0,os.path.join(R,'tools','pagine'))
from valutazione import V
from testi import U,LS
B='https://living-stays.com';IG=['https://www.instagram.com/living_stays','https://www.instagram.com/_livingexperiences_/']
GOOGLE='https://www.google.com/maps?cid=3968985898104391835'
xp={U[l]['xp'].strip('/') for l in LS}
pro={U[l]['pr'].strip('/'):l for l in LS};cs={U[l]['cs'].strip('/') for l in LS};n=0
for f in glob.glob(os.path.join(S,'**/index.html'),recursive=True):
    t=open(f,encoding='utf-8').read();o=t;r=os.path.relpath(f,S)[:-10].strip('/')
    t=re.sub(r'<script type="application/ld\+json" id="ld-pag">.*?</script>','',t,flags=re.S)
    m=re.search(r'<script type="application/ld\+json" id="ld-org">(.*?)</script>',t,re.S)
    if m:
        j=json.loads(m[1])
        for g in j['@graph']:
            if g['@type']=='Organization': g['sameAs']=IG
        t=t[:m.start(1)]+json.dumps(j,ensure_ascii=False)+t[m.end(1):]
    if 'application/ld+json' not in t and '/casa' not in '/'+r:
        g=lambda x:html.unescape(re.search(x,t)[1]);u=B+'/'+r+'/';l=re.search(r'<html lang="(\w\w)',t)[1]
        h=re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S);h=html.unescape(re.sub('<[^>]+>','',h[1])) if h else g('<title>(.*?)</title>')
        org={'@type':'Organization','@id':B+'/#org','name':'Living Stays','url':B+'/','sameAs':IG}
        G=[{'@type':'AboutPage' if r in cs else 'WebPage','@id':u,'url':u,'name':g('<title>(.*?)</title>'),'description':g('name="description" content="(.*?)"'),'inLanguage':l,'publisher':org},
           {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Living Stays','item':B+('/' if l=='it' else f'/{l}/')},{'@type':'ListItem','position':2,'name':h,'item':u}]}]
        if r in xp: # Living Experiences, collegata alla sua scheda Google
            G+=[{'@type':'TravelAgency','@id':B+'/esperienze/#living-experiences','name':'Living Experiences','url':u,'image':B+'/img/logo-experiences.png','telephone':'+39 392 889 6029','email':'livingexperiences26@gmail.com','openingHoursSpecification':{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],'opens':'09:00','closes':'20:00'},'hasMap':GOOGLE,'sameAs':[GOOGLE,IG[1]],'areaServed':{'@type':'AdministrativeArea','name':'Sicilia'},'parentOrganization':{'@id':B+'/#org'}}]
        if r in pro:
            G+=[{'@type':'Service','name':g('<title>(.*?)</title>').split(' | ')[0],'description':g('name="description" content="(.*?)"'),'url':u,'provider':{'@id':B+'/#org'},'areaServed':[{'@type':'City','name':'Catania'},{'@type':'AdministrativeArea','name':'Sicilia'}]},
                {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in V[pro[r]]['fa']]}]
        t=t.replace('</head>','<script type="application/ld+json" id="ld-pag">'+json.dumps({'@context':'https://schema.org','@graph':G},ensure_ascii=False)+'</script></head>',1)
    if t!=o: open(f,'w',encoding='utf-8').write(t)
    n+='ld-pag' in t
print(n,'pagine con dati aggiunti')

import re, sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import en_posts, de_posts, es_posts, fr_posts

SITE = sys.argv[1]
B = "https://living-stays.com"

# Images: animated illustrations from tools/blog/illustrazioni.py (svg on the page, webp for social/LD). Never photos of the houses.
# Italian originals: slug, image, minutes (order = blog order, newest first)
IT = [("tassa-di-soggiorno-catania-affitti-brevi", "/img/blog/tassa.svg", 6),
      ("gestione-affitti-brevi-catania-property-manager-costi", "/img/blog/gestione.svg", 7),
      ("cin-cir-affitti-brevi-sicilia", "/img/blog/cin.svg", 6),
      ("tasse-affitti-brevi-2026-cedolare-secca", "/img/blog/tasse.svg", 5),
      ("quanto-si-guadagna-affitto-breve-catania", "/img/blog/guadagno.svg", 6),
      ("cosa-fa-un-co-host-quanto-costa", "/img/blog/host.svg", 5),
      ("airbnb-o-booking-dove-pubblicare", "/img/blog/portali.svg", 5)]

# Publication date of the articles that came after the first five (5 November 2026)
DATES = {"tassa-di-soggiorno-catania-affitti-brevi": "2026-12-28",
         "gestione-affitti-brevi-catania-property-manager-costi": "2026-12-21"}
MONTHS = {
 "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split(),
 "en": "January February March April May June July August September October November December".split(),
 "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split(),
 "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
 "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()}
def iso(it_slug): return DATES.get(it_slug, "2026-11-05")
def date(lang, it_slug):
    y, m, d = iso(it_slug).split("-"); d = int(d); m = MONTHS[lang][int(m) - 1]
    return {"es": f"{d} de {m} de {y}", "de": f"{d}. {m} {y}"}.get(lang, f"{d} {m} {y}")

EN = {p["it"]: dict(slug=p["en"], title=p["title"], desc=p["desc"], body=p["body"]) for p in en_posts.POSTS}

L = {
 "en": dict(posts=EN, contact=("/en/contact/", "Contact"), owners="/en/owners/", explore="Explore", seo="Short-term rentals in Sicily: owner guides | Living Stays",
   readnext="Read next", allart="All articles", gtitle="Owner guides",
   glede="Rules, taxes, earnings and management: everything you need to know to rent short-term in Sicily, explained clearly.",
   gdesc="Practical guides for owners renting short-term in Sicily: CIN and CIR, taxes, earnings, hosting, Airbnb and Booking.com.",
   cta=("Own a property in Sicily?", "We’ll give you a free estimate of its rental potential and explain how we would manage it, with no obligation.", "Request a free valuation",
        "Hi, I read your blog and would like a valuation for my property")),
 "de": dict(posts=de_posts.POSTS, contact=("/de/kontakt/", "Kontakt"), owners="/de/eigentuemer/", explore="Entdecken", seo="Ferienvermietung auf Sizilien: Ratgeber für Eigentümer | Living Stays",
   readnext="Weiterlesen", allart="Alle Artikel", gtitle="Ratgeber für Eigentümer",
   glede="Vorschriften, Steuern, Einnahmen und Verwaltung: alles, was Sie für die Kurzzeitvermietung in Sizilien wissen müssen, klar erklärt.",
   gdesc="Praxisratgeber für Eigentümer mit Kurzzeitvermietung in Sizilien: CIN und CIR, Steuern, Einnahmen, Gastgeber, Airbnb und Booking.com.",
   cta=("Sie besitzen eine Immobilie in Sizilien?", "Wir schätzen kostenlos das Vermietungspotenzial und erklären Ihnen, wie wir sie verwalten würden – unverbindlich.", "Kostenlose Bewertung anfragen",
        "Hallo, ich habe Ihren Blog gelesen und möchte eine Bewertung meiner Immobilie")),
 "es": dict(posts=es_posts.POSTS, contact=("/es/contacto/", "Contacto"), owners="/es/propietarios/", explore="Explorar", seo="Alquiler vacacional en Sicilia: guías para propietarios | Living Stays",
   readnext="Sigue leyendo", allart="Todos los artículos", gtitle="Guías para propietarios",
   glede="Normativa, impuestos, ingresos y gestión: todo lo que necesitas saber para alquilar a corto plazo en Sicilia, explicado con claridad.",
   gdesc="Guías prácticas para propietarios con alquiler vacacional en Sicilia: CIN y CIR, impuestos, ingresos, anfitriones, Airbnb y Booking.com.",
   cta=("¿Tienes un inmueble en Sicilia?", "Te damos una estimación gratuita de su potencial de alquiler y te explicamos cómo lo gestionaríamos, sin compromiso.", "Solicita una valoración gratuita",
        "Hola, he leído vuestro blog y quiero una valoración de mi inmueble")),
 "fr": dict(posts=fr_posts.POSTS, contact=("/fr/contact/", "Contact"), owners="/fr/proprietaires/", explore="Explorer", seo="Location courte durée en Sicile : guides propriétaires | Living Stays",
   readnext="À lire aussi", allart="Tous les articles", gtitle="Guides pour propriétaires",
   glede="Règles, impôts, revenus et gestion : tout ce qu’il faut savoir pour louer en courte durée en Sicile, expliqué clairement.",
   gdesc="Guides pratiques pour les propriétaires en location courte durée en Sicile : CIN et CIR, impôts, revenus, hosting, Airbnb et Booking.com.",
   cta=("Vous possédez un bien en Sicile ?", "Nous estimons gratuitement son potentiel locatif et vous expliquons comment nous le gérerions, sans engagement.", "Demander une estimation gratuite",
        "Bonjour, j’ai lu votre blog et je souhaite une estimation de mon bien")),
}
ORDER = ["it", "en", "es", "fr", "de"]
NAMES = {"it": "Italiano", "en": "English", "es": "Español", "fr": "Français", "de": "Deutsch"}

def rd(p): return open(os.path.join(SITE, p), encoding="utf-8").read()
def wr(p, s):
    p = os.path.join(SITE, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def urls_for(it_slug):
    """lang -> URL path of this article (it_slug None = blog index)."""
    if it_slug is None:
        return {"it": "/blog/", **{l: f"/{l}/blog/" for l in L}}
    return {"it": f"/blog/{it_slug}/", **{l: f'/{l}/blog/{L[l]["posts"][it_slug]["slug"]}/' for l in L}}

def alternates(u):
    s = f'<link rel="canonical" href="{B}{{cur}}">'
    s += ''.join(f'<link rel="alternate" hreflang="{l}" href="{B}{u[l]}">' for l in ORDER)
    return s + f'<link rel="alternate" hreflang="x-default" href="{B}{u["it"]}">'

def switcher(u, cur):
    return ''.join(f'<a href="{u[l]}" hreflang="{l}" lang="{l}"' + (' class="on"' if l == cur else '') + f'>{NAMES[l]}</a>' for l in ORDER)

def footer_langs(u):
    return ''.join(f'<a href="{u[l]}" lang="{l}">{NAMES[l]}</a>' for l in ORDER)

def set_langs(html, u, cur):
    html = re.sub(r'(<details class="lang"><summary>[^<]*</summary><div>).*?(</div></details>)', lambda m: m.group(1) + switcher(u, cur) + m.group(2), html, count=1, flags=re.S)
    html = re.sub(r'(<h4>[^<]*</h4>)(?:<a href="[^"]*" lang="[^"]*">[^<]*</a>)+(</div></div><small>)', lambda m: m.group(1) + footer_langs(u) + m.group(2), html, count=1, flags=re.S)
    return html

def set_alternates(html, u, cur_url):
    headpart, rest = html.split('</head>', 1)
    headpart = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>', '', headpart)
    headpart = headpart.replace('<meta property="og:title"', alternates(u).replace('{cur}', cur_url) + '<meta property="og:title"', 1)
    return headpart + '</head>' + rest

def add_blog_link(html, lang, on=False):
    path, label = L[lang]["contact"]; blog = f"/{lang}/blog/"
    cls = ' class="on"' if on else ''
    for c in ('', ' class="on"'):
        a = f'<a href="{path}"{c}>{label}</a>'
        html = html.replace(a + '<details', a + f'<a href="{blog}"{cls}>Blog</a><details', 1)
    ex = re.escape(L[lang]["explore"]); pa = re.escape(f'<a href="{path}">{label}</a>')
    col = re.search(rf'<h4>{ex}</h4>.*?</div>', html, re.S)
    if not (col and f'<a href="{blog}">' in col.group(0)):  # Transfer and FAQ links may sit between Contacts and Blog
        html = re.sub(rf'(<h4>{ex}</h4>.*?{pa})(?!<a href="{blog}">)', rf'\1<a href="{blog}">Blog</a>', html, count=1, flags=re.S)
    return html

def card(lang, it_slug, img, mins):
    p = L[lang]["posts"][it_slug]
    return (f'<a class="bcard rv" href="/{lang}/blog/{p["slug"]}/"><div class="im"><img src="{img}" alt="{p["title"]}" loading="lazy" decoding="async"></div>'
            f'<div class="bd"><span class="k">{date(lang, it_slug)} · {mins} min</span><h3>{p["title"]}</h3><p>{p["desc"]}</p></div></a>')

def set_cards(html, cards):
    """Replace the article cards of the (only) grid of a page."""
    return re.sub(r'(<div class="bgrid">)(?:<a class="bcard rv".*?</a>)*(</div>)', lambda m: m.group(1) + cards + m.group(2), html, count=1, flags=re.S)

def card_it(it_slug, img, mins):
    s = rd(f"blog/{it_slug}/index.html")
    t = re.search(r"<h1>(.*?)</h1>", s).group(1); d = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    return (f'<a class="bcard rv" href="/blog/{it_slug}/"><div class="im"><img src="{img}" alt="{t}" loading="lazy" decoding="async"></div>'
            f'<div class="bd"><span class="k">{date("it", it_slug)} · {mins} min</span><h3>{t}</h3><p>{d}</p></div></a>')

HOME = {"it": "/", "en": "/en/", "es": "/es/", "fr": "/fr/", "de": "/de/"}

def article_ld(lang, it_slug, title, desc, img, cur, blog_name):
    """Structured data of an article: BlogPosting + breadcrumb (Home > Blog > article)."""
    post = {"@type": "BlogPosting", "headline": title, "description": desc,
            "datePublished": iso(it_slug), "dateModified": DATES.get(it_slug, "2026-11-06"), "image": B + img.replace(".svg", ".webp"), "inLanguage": lang,
            "author": {"@type": "Organization", "name": "Living Stays", "url": B + HOME[lang]},
            "publisher": {"@type": "Organization", "name": "Living Stays", "logo": {"@type": "ImageObject", "url": B + "/img/lion.png"}},
            "mainEntityOfPage": B + cur}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Living Stays", "item": B + HOME[lang]},
        {"@type": "ListItem", "position": 2, "name": blog_name, "item": B + (f"/{lang}/blog/" if lang != "it" else "/blog/")},
        {"@type": "ListItem", "position": 3, "name": title, "item": B + cur}]}
    return {"@context": "https://schema.org", "@graph": [post, crumbs]}

def set_ld_it(html, it_slug, img):
    """Italian article pages are written by hand: rebuild their structured data from title and description."""
    t = re.search(r"<h1>(.*?)</h1>", html).group(1); d = re.search(r'<meta name="description" content="(.*?)">', html).group(1)
    ld = article_ld("it", it_slug, t, d, img, f"/blog/{it_slug}/", "Guide per proprietari")
    return re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', html, count=1, flags=re.S)

def chrome(lang, u):
    owners = rd(L[lang]["owners"].strip("/") + "/index.html")
    hdr = re.search(r'<header class="hd">.*?</header>', owners, re.S).group(0)
    ftr = re.search(r'<footer class="ft">.*?</footer>', owners, re.S).group(0)
    hdr = add_blog_link(re.sub(r' class="on"', '', hdr), lang, on=True)
    hdr = hdr.replace(f'<a href="/{lang}/blog/">Blog</a><details', f'<a href="/{lang}/blog/" class="on">Blog</a><details')
    ftr = add_blog_link(ftr, lang)
    return set_langs(hdr, u, lang), set_langs(ftr, u, lang)

def page(tpl, lang, title, desc, u, cur_url, img, og_type, main, ld=None):
    title = title if "| Living Stays" in title else title + " — Living Stays"
    s = tpl.replace('<html lang="it">', f'<html lang="{lang}">')
    s = re.sub(r'<title>.*?</title>.*?(<link rel="icon")', lambda m:
        f'<title>{title}</title><meta name="description" content="{desc}">'
        f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
        f'<meta property="og:image" content="{B}{img.replace('.svg', '.webp')}"><meta property="og:type" content="{og_type}">'
        + (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else '') + m.group(1), s, count=1, flags=re.S)
    s = set_alternates(s, u, cur_url)
    hdr, ftr = chrome(lang, u)
    return re.sub(r'<header class="hd">.*</footer>', lambda m: hdr + main + ftr, s, count=1, flags=re.S)

new_urls = []
for lang, c in L.items():
    for i, (it_slug, img, mins) in enumerate(IT):
        p = c["posts"][it_slug]; u = urls_for(it_slug); cur = u[lang]
        ld = article_ld(lang, it_slug, p["title"], p["desc"], img, cur, c["gtitle"])
        h3, ptxt, btn, wa = c["cta"]
        cta = (f'<div class="cta"><h3>{h3}</h3><p>{ptxt}</p><div class="row"><a class="btn" href="{c["owners"]}#form">{btn} <span aria-hidden="true">→</span></a>'
               f'<a class="btn o" href="https://wa.me/393928896029?text={__import__("urllib.parse").parse.quote(wa)}">WhatsApp</a></div></div>')
        others = [x for x in IT if x[0] != it_slug][:3]
        main = (f'<main><article class="post"><header class="ph"><div class="w"><a class="eb" href="/{lang}/blog/" style="justify-content:center">Blog · {date(lang, it_slug)} · {mins} min</a>'
                f'<h1>{p["title"]}</h1></div></header><div class="w pw"><div class="pimg"><object type="image/svg+xml" data="{img}" role="img" aria-label="{p["title"]}"><img src="{img.replace(".svg", ".webp")}" alt=""></object></div>'
                f'<div class="pbody">{p["body"]}{cta}</div></div></article>'
                f'<section class="sec alt"><div class="w"><h2 class="st c">{c["readnext"]}</h2><div class="bgrid">{"".join(card(lang, *x) for x in others)}</div></div></section></main>')
        wr(cur.strip("/") + "/index.html", page(rd(f"blog/{it_slug}/index.html"), lang, p["title"], p["desc"], u, cur, img, "article", main, ld))
        new_urls.append(cur)
    # blog index
    u = urls_for(None)
    main = (f'<main><section class="ph"><div class="w"><span class="eb">Blog</span><h1>{c["gtitle"]}</h1><p class="lede">{c["glede"]}</p></div></section>'
            f'<section class="sec" style="padding-top:20px"><div class="w"><div class="bgrid">{"".join(card(lang, *x) for x in IT)}</div></div></section></main>')
    wr(f"{lang}/blog/index.html", page(rd("blog/index.html"), lang, c["seo"], c["gdesc"], u, u[lang], "/img/blog/gestione.svg", "website", main))
    new_urls.append(u[lang])
    # existing pages of this language: Blog link; owners page: guides section
    for root, _, files in os.walk(os.path.join(SITE, lang)):
        if os.path.join(SITE, lang, "blog") in root: continue
        for fn in files:
            if fn != "index.html": continue
            rel = os.path.relpath(os.path.join(root, fn), SITE)
            s = add_blog_link(rd(rel), lang)
            if "/" + rel.replace(os.sep, "/").rsplit("index.html", 1)[0] == c["owners"] and f'href="/{lang}/blog/" style' not in s and 'class="btn o" href="/' + lang + '/blog/"' not in s:
                sec = (f'<section class="sec alt"><div class="w"><div class="c rv"><span class="eb">Blog</span><h2 class="st">{c["gtitle"]}</h2></div>'
                       f'<div class="bgrid">{"".join(card(lang, *x) for x in IT[:3])}</div><div class="c" style="margin-top:36px">'
                       f'<a class="btn o" href="/{lang}/blog/">{c["allart"]} <span aria-hidden="true">→</span></a></div></div></section>')
                s = s.replace('</main>', sec + '</main>', 1)
            if "/" + rel.replace(os.sep, "/").rsplit("index.html", 1)[0] == c["owners"]:
                s = set_cards(s, "".join(card(lang, *x) for x in IT[:3]))
            wr(rel, s)

# Italian blog pages: full alternates + switchers + cards (blog index, "Leggi anche", Proprietari)
for it_slug in [None] + [x[0] for x in IT]:
    u = urls_for(it_slug); rel = u["it"].strip("/") + "/index.html"
    cards = IT if it_slug is None else [x for x in IT if x[0] != it_slug][:3]
    html = set_cards(set_langs(set_alternates(rd(rel), u, u["it"]), u, "it"), "".join(card_it(*x) for x in cards))
    if it_slug:
        html = set_ld_it(html, it_slug, next(x[1] for x in IT if x[0] == it_slug))
    wr(rel, html)
    new_urls.append(u["it"])
wr("proprietari/index.html", set_cards(rd("proprietari/index.html"), "".join(card_it(*x) for x in IT[:3])))

sm = rd("sitemap.xml")
add = ''.join(f'<url><loc>{B}{x}</loc></url>' for x in new_urls if f'{B}{x}<' not in sm)
wr("sitemap.xml", sm.replace('</urlset>', add + '</urlset>'))
print("pagine:", len(new_urls))

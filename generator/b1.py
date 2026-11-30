"""Static generator: Dom's Barbershop demo v2 (RGWebD). usage: python3 build.py [out_dir] [base_url]"""
import json,shutil,sys,html,re
from pathlib import Path
from data import *
G=Path(__file__).parent
OUT=Path(sys.argv[1] if len(sys.argv)>1 else '/workspace/domsbarbershop-v2-site')
BASE=sys.argv[2] if len(sys.argv)>2 else 'https://rgwebd.github.io/domsbarbershop-v2/'
REPO='/domsbarbershop-v2/'
e=html.escape
from PIL import Image
def dims(k):
    im=Image.open(G/f'assets/img/{k}-1600.webp'); return im.size
def img(k,alt,cls='',sizes='(max-width:800px) 100vw, 50vw',lazy=True,extra=''):
    w,h=dims(k); l=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img class="{cls}" src="assets/img/{k}-1600.webp" srcset="assets/img/{k}-800.webp 800w, assets/img/{k}-1600.webp 1600w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{l}{extra}>'
I={
 'phone':'<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor" stroke="none"/>',
 'pin':'<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'shears':'<circle cx="6" cy="17.5" r="2.8"/><circle cx="6" cy="6.5" r="2.8"/><path d="M8.3 8.2 20 18M8.3 15.8 20 6"/>',
 'clippers':'<rect x="7" y="7" width="10" height="14" rx="3"/><path d="M7.5 7V4h9v3M9 4V2.5M12 4V2.5M15 4V2.5M10 12h4M10 15h4"/>',
 'comb':'<path d="M3 9h18v3H3z"/><path d="M5 12v6M7.5 12v6M10 12v6M12.5 12v6M15 12v6M17.5 12v4M20 12v4"/>',
 'comb2':'<path d="M4 6h16v3H4z"/><path d="M6 9v7M8.5 9v9M11 9v7M13.5 9v9M16 9v7M18.5 9v9"/>',
 'razor':'<path d="M3 15.5 14 4.5l5.5 5.5L8.5 21H3z"/><path d="M14 4.5l2-2M11 11l2 2"/>',
 'chair':'<path d="M7 4h10v7H7zM5 11h14v3H5zM12 14v4M8 21h8M9 18h6"/>',
 'mirror':'<ellipse cx="12" cy="8.5" rx="6" ry="6.5"/><path d="M12 15v7"/>',
 'bench':'<path d="M3 11h18M4 11V8h16v3M5 11v8M19 11v8M5 15h14"/>',
 'door':'<path d="M6 21V3h12v18M4 21h16M14.5 12h.5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'star':'<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.8z"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'copy':'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>',
 'kid':'<circle cx="12" cy="6" r="3"/><path d="M7 21v-6a5 5 0 0 1 10 0v6"/>',
 'wheel':'<circle cx="10" cy="15" r="5.5"/><circle cx="10" cy="4" r="1.6"/><path d="M10 6.5v5h5l2.5 6"/>',
}
def ic(n,cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
CALL=f'<a class="btn call" href="tel:{TEL}">{ic("phone")}<span>Call {PHONE}</span></a>'
CALL_SM=f'<a class="btn call sm" href="tel:{TEL}" aria-label="Call {PHONE}">{ic("phone")}<span class="lg-only">{PHONE}</span><span class="sm-only">Call</span></a>'
DIRBTN=f'<a class="btn ghost" href="{DIRS}" target="_blank" rel="noopener">{ic("pin")}<span>Get directions</span></a>'
def stars(r,cls=''):
    return f'<span class="stars {cls}" role="img" aria-label="{r} out of 5 stars"><span class="s-bg">★★★★★</span><span class="s-fg" style="width:{float(r)/5*100:.0f}%">★★★★★</span></span>'
def chip(t): return f'<span class="src">{e(t)}</span>'
NAV=[('index.html','Home'),('services.html','Services'),('barbers.html','The Shop'),('reviews.html','Reviews'),('visit.html','Visit')]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Barlow+Condensed:wght@500;600;700&family=Courier+Prime:wght@400;700&family=Inter:wght@400;500;600;700&family=Yesteryear&display=swap" rel="stylesheet">'
def biz(full=False):
    b={"@context":"https://schema.org","@type":"HairSalon","additionalType":"https://en.wikipedia.org/wiki/Barber","@id":BASE+"#business","name":GNAME,"alternateName":NAME,"url":BASE,
       "description":"Classic walk-in barber shop in Palm Coast, FL providing quality barber haircuts and shaves at affordable prices. Men's and boys' haircuts, senior cuts and beard trims.",
       "image":[BASE+"assets/img/shop-1600.webp",BASE+"assets/img/front-1600.webp"],"logo":BASE+"assets/brand/logo.png","telephone":TEL,
       "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
       "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,"sameAs":[GMAPS],
       "founder":{"@type":"Person","name":OWNER,"jobTitle":"Owner"},
       "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":"Monday","opens":"08:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
       "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ("Accepts walk-ins","Good for kids","Restroom","Wheelchair-accessible entrance","Wheelchair-accessible parking lot","Wheelchair-accessible restroom")],
       "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in ("Men's haircut","Boys' haircut","Senior haircut","Shave","Beard trim")]}
    if full:
        b["aggregateRating"]={"@type":"AggregateRating","ratingValue":RATING,"reviewCount":str(RCOUNT),"bestRating":"5","worstRating":"1"}
        b["review"]=[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,a,t,r in REVIEWS]
    return b
def crumbs_ld(name,file): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+file}]}
def ld(*o): return ''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in o)
def head(file,title,desc,og='assets/og.jpg',extra=''):
    url=BASE+('' if file=='index.html' else file)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}{og}">
<meta name="theme-color" content="#1B2A4A"><link rel="icon" href="assets/brand/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="assets/brand/favicon.svg"><link rel="apple-touch-icon" href="assets/brand/favicon-180.png">
{FONTS}<link rel="stylesheet" href="assets/styles.css">{extra}</head>'''
BRAND=f'<a class="brand" href="index.html" aria-label="{e(NAME)} home"><span class="brand-clip" aria-hidden="true"></span><img src="assets/brand/wordmark.svg" width="150" height="54" alt="{e(NAME)}"></a>'
def header(cur):
    items=''.join(f'<a href="{f}"{" aria-current=page" if f==cur else ""}>{l}</a>' for f,l in NAV)
    return f'''<body class="pg-{cur.replace('.html','')}"><a class="skip" href="#main">Skip to content</a>
<div class="pole-meter" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="hdr-in">{BRAND}
<nav class="nav" aria-label="Main">{items}</nav>
<div class="hdr-cta"><span class="hstat" data-status="mini" aria-hidden="true"><i></i><b>Hours</b></span>{CALL_SM}<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i><i></i></button></div></div></header>
<div class="mnav" id="mnav" hidden><nav aria-label="Mobile">{items}</nav><div class="mnav-cta">{CALL}{DIRBTN}</div><p class="lbl mnav-h">{e(STREET)} · {CITY}, {REGION}</p></div>
<main id="main">'''
def hours_table(cls='hrs'):
    rows=''.join(f'<tr data-d="{(i+1)%7}"><th scope="row">{d}</th><td>{h}</td></tr>' for i,(d,h) in enumerate(HOURS_ROWS))
    return f'<table class="{cls}"><caption class="sr">Opening hours</caption>{rows}</table>'
def footer():
    pages=''.join(f'<a href="{f}">{l}</a>' for f,l in NAV)
    return f'''</main>
<footer class="ftr"><div class="ftr-pole" aria-hidden="true"></div><div class="ftr-in wrap">
<div class="f-brand"><img src="assets/brand/wordmark-light.svg" width="220" height="80" alt="{e(NAME)}" loading="lazy"><p>Classic walk-in barbershop in Palm Coast, Florida. Quality barber haircuts and shaves at affordable prices.</p><p class="f-hint" aria-hidden="true">psst… type <kbd>N</kbd><kbd>E</kbd><kbd>X</kbd><kbd>T</kbd></p></div>
<div><h2 class="f-h">Pages</h2><nav class="f-nav" aria-label="Footer">{pages}<a href="llms.txt">llms.txt</a></nav></div>
<div><h2 class="f-h">Find the pole</h2><address><a href="{DIRS}" target="_blank" rel="noopener">{e(STREET)}<br>{CITY}, {REGION} {ZIP}</a><br><a class="f-tel" href="tel:{TEL}">{PHONE}</a></address><p class="f-small">Walk-ins welcome. Wheelchair-accessible entrance and parking lot.</p></div>
<div><h2 class="f-h">Shop hours</h2>{hours_table('hrs f-hrs')}</div>
</div><div class="f-base wrap"><span>© 2026 {e(NAME)} · Palm Coast, FL</span><span>Demo website by <b>RGWebD</b> · design preview</span></div></footer>
<div class="mbar" aria-label="Quick actions"><a class="mb-call" href="tel:{TEL}">{ic("phone")}Call the shop</a><a class="mb-dir" href="{DIRS}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div>
<div class="demo" role="note"><span>Design preview by RGWebD</span><button aria-label="Dismiss preview note">×</button></div>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><div class="tlb-mirror"><img alt=""><p class="tlb-cap"></p></div><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">‹</button><button class="tlb-n" aria-label="Next photo">›</button></div>
<script src="assets/script.js" defer></script></body></html>'''
def sec_h(kicker,title,sub='',cls=''):
    return f'<div class="sec-h {cls}" data-r><p class="kick">{kicker}</p><h2>{title}</h2>{f"<p class=lead>{sub}</p>" if sub else ""}</div>'
def odo(val,label,src,small=''):
    cols=''
    for ch in val:
        if ch.isdigit(): cols+=f'<span class="dg" data-v="{ch}"><span class="dg-s">0123456789</span></span>'
        else: cols+=f'<span class="dg-x">{e(ch)}</span>'
    return f'<div class="ns-card tk"><p class="ns-top">NOW SERVING</p><div class="ns-num" aria-hidden="true">{cols}</div><p class="sr">{e(val)} {e(label)}</p><p class="ns-l">{label}</p>{f"<p class=ns-s>{small}</p>" if small else ""}{chip(src)}</div>'
def ticket(i,n,a,t,r=None,src='Google review'):
    rep=f'<p class="tk-rep"><b>Reply from the shop:</b> {e(r)}</p>' if r else ''
    return f'''<figure class="ticket" data-r><div class="tk-stub" aria-hidden="true"><span>TAKE A<br>NUMBER</span><b>{i:03d}</b></div><div class="tk-body"><blockquote class="rq">{e(t)}</blockquote><figcaption><b>{e(n)}</b><span>{src}{" · "+a if a else ""}</span></figcaption>{rep}</div></figure>'''
def phero(label,title,sub,photo,alt,crumb,extra=''):
    return f'''<section class="phero"><div class="wrap phero-in"><div class="ph-copy" data-r><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
<p class="kick">{label.title()}</p><h1>{title}</h1><p class="lead">{sub}</p><div class="ctas">{CALL}{extra}</div></div>
<div class="glass ph-glass" data-r><div class="glass-photo">{img(photo,alt,'',"(max-width:900px) 100vw, 48vw",False)}</div><div class="glass-sheen" aria-hidden="true"></div><p class="gold-leaf gl-label" aria-hidden="true">{label}</p><p class="gl-sub" aria-hidden="true">DOM'S · PALM COAST</p></div></div>
<div class="floor" aria-hidden="true"></div></section>'''
def cta_band(title,sub,cls=''):
    return f'''<section class="next {cls}" aria-labelledby="next-h"><div class="next-bg" aria-hidden="true"></div><p class="next-giant" aria-hidden="true">NEXT!</p><div class="wrap next-in" data-r>
<div class="ns-sign" aria-hidden="true"><span class="ns-t">NOW SERVING</span><span class="ns-n" data-next>46</span></div>
<div><p class="kick">Who's next?</p><h2 id="next-h">{title}</h2><p class="lead">{sub}</p><div class="ctas">{CALL}{DIRBTN}</div></div></div></section>'''

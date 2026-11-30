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
# ---------- HOME ----------
SLIDES=[('shop','THE STATIONS','The row of classic barber chairs and stations inside Dom\u2019s Barbershop, with black-and-white checkered floor'),
 ('dom','CHAIR ONE','A barber at Dom\u2019s cutting a customer\u2019s hair with scissors and comb'),
 ('young','SCISSOR WORK','A barber at Dom\u2019s doing a scissor cut on a customer under a black cape'),
 ('bench','THE WAITING BENCH','The waiting area at Dom\u2019s: chairs, a bookshelf, magazines and the barber pole decal in the front window')]
def window_prop():
    sl=''.join(f'<figure class="w-slide{" on" if i==0 else ""}" data-cap="{c}"{"" if i==0 else " aria-hidden=true"}>{img(k,a,"","(max-width:900px) 92vw, 640px",i>0)}</figure>' for i,(k,c,a) in enumerate(SLIDES))
    slats=''.join('<i></i>' for _ in range(9))
    return f'''<div class="shopfront" data-r><div class="pole" aria-hidden="true"><span class="pole-cap t"></span><span class="pole-glass"><span class="pole-stripes"></span></span><span class="pole-cap b"></span></div>
<div class="window" role="region" aria-roledescription="carousel" aria-label="Look through the window: photos of the shop">
<div class="glass w-glass"><div class="w-track">{sl}</div><div class="blinds" aria-hidden="true">{slats}</div><div class="glass-sheen" aria-hidden="true"></div>
<svg class="w-arch" viewBox="0 0 600 150" aria-hidden="true"><defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7E3A1"/><stop offset=".45" stop-color="#D4A84B"/><stop offset=".55" stop-color="#A97A22"/><stop offset="1" stop-color="#F1D27E"/></linearGradient><path id="arc" d="M60 140 Q300 -20 540 140"/></defs><text class="w-arch-t"><textPath href="#arc" startOffset="50%" text-anchor="middle">DOM\u2019S BARBERSHOP</textPath></text></svg>
<p class="w-walk" aria-hidden="true">WALK-INS WELCOME</p>
<p class="w-cap"><span class="sr">Now showing: </span><span aria-live="polite" data-wcap>{SLIDES[0][1]}</span></p></div>
<div class="w-ctrl"><button class="w-btn" data-w="-1" aria-label="Previous photo">◂</button><span class="w-dots" aria-hidden="true">{''.join(f'<i{" class=on" if i==0 else ""}></i>' for i in range(len(SLIDES)))}</span><button class="w-btn" data-w="1" aria-label="Next photo">▸</button></div>
<div class="flip" role="status" aria-live="polite" data-status="sign"><span class="flip-chain" aria-hidden="true"></span><div class="flip-card"><span class="flip-big">WALK IN</span><span class="flip-sm">Mon 8–7 · Tue–Fri 8–5</span></div></div>
</div></div>'''
def door_intro():
    return f'''<div class="door-intro" hidden aria-hidden="true"><div class="di-frame"><div class="di-door"><div class="di-glass"><span class="di-suite">SUITE<br><b>P</b></span><span class="di-pole"></span><span class="di-name">DOM\u2019S<br>BARBER<br>SHOP</span><span class="di-hours">WALK-INS WELCOME</span></div><span class="di-handle"></span></div><span class="di-bell"></span></div><p class="di-skip">click or press any key to skip</p></div>'''
def home():
    h=head('index.html',f"{NAME} | Classic Walk-In Barber Shop in Palm Coast, FL","Dom's Barbershop (Dom's Barber Shop) at 17 Old Kings Rd N, Suite P, Palm Coast FL. Walk-in men's and boys' haircuts, senior cuts, shaves and beard trims. 4.7 stars from 184 Google reviews. Call (386) 446-1566.",
      extra=ld(biz(True),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}))
    pegs=''.join(f'<li><span class="peg" style="--i:{i}">{e(p)}</span></li>' for i,p in enumerate([s[2] for s in SERVICES]+["WALK-INS WELCOME"]))
    tools=[('shears','30+ years at the chair','Their website: \u201cOver 30 Years Experience.\u201d','Their website'),
           ('clippers','Walk right in','Google lists the shop as accepting walk-ins. Their site: \u201cWalk in Barbershop.\u201d','Google listing'),
           ('comb','Men\u2019s &amp; boys\u2019 cuts','What they say they specialize in. Google also lists the shop as good for kids.','Their website'),
           ('razor','Haircuts and shaves','\u201cQuality barber haircuts and shaves at affordable prices,\u201d as the shop describes itself on Google.','Google description')]
    tcards=''.join(f'<div class="tool tk" data-r style="--d:{i*90}ms">{ic(n,"ic tool-ic")}<h3>{t}</h3><p>{p}</p>{chip(s)}</div>' for i,(n,t,p,s) in enumerate(tools))
    steps=[('door','Walk in','No appointment needed. Find Suite P, look for the pole in the window, and come on in.'),
           ('bench','Take a seat','Grab a chair on the waiting bench. There are magazines on the table and books on the shelf.'),
           ('chair','\u201cNext!\u201d','Tell your barber how you like it. Guard number, a little off the top, the neckline. Use <a href="services.html#usual">the usual</a> if you like.'),
           ('mirror','The hand mirror','Check the back before the cape comes off. Kyle\u2019s review calls Dominic \u201cvery particular and very precise.\u201d'),
           ('clock','See you next time','Mondays run till 7 PM for after-work cuts. Tuesday to Friday, 8 to 5.')]
    st=''.join(f'<li class="step" style="--i:{i}"><span class="st-n">{i+1}</span>{ic(n,"ic st-ic")}<h3>{t}</h3><p>{p}</p></li>' for i,(n,t,p) in enumerate(steps))
    tix=ticket(1,*REVIEWS[0])+ticket(2,*REVIEWS[1])+ticket(3,'Google reviewer','',SNIPPETS[0],None,'Google review')
    body=f'''{door_intro()}
<section class="hero"><div class="hero-wall" aria-hidden="true"></div><div class="wrap hero-in">
<div class="hero-copy"><p class="kick hk" data-h>Walk right in · Palm Coast, FL</p>
<h1><span class="sr">Dom\u2019s Barbershop: a classic walk-in barber shop in Palm Coast, Florida, for men\u2019s and boys\u2019 haircuts, senior cuts and shaves.</span><span class="h1-v" aria-hidden="true"><span class="gold-leaf shine" data-h>Sharp styles.</span><span class="gold-leaf shine d2" data-h>Impressive haircuts.</span></span></h1>
<p class="lead" data-h>The old-school barbershop on Old Kings Road. Pull up a chair with Dom and the crew for quality cuts and shaves at affordable prices. No appointment, just walk in.</p>
<div class="ctas" data-h>{CALL}{DIRBTN}</div>
<div class="trust" data-h>{stars(RATING)}<span><b>{RATING}</b> from <b>{RCOUNT}</b> Google reviews</span></div></div>
{window_prop()}</div><div class="floor" aria-hidden="true"></div></section>
<div class="ribbon" aria-hidden="true"><div class="rb-track"><span>Walk-ins welcome ✂ Men\u2019s cuts ✂ Boys\u2019 cuts ✂ Senior cuts ✂ Shaves ✂ Beard trims ✂ Good for kids ✂ Mondays till 7 PM ✂&nbsp;</span><span>Walk-ins welcome ✂ Men\u2019s cuts ✂ Boys\u2019 cuts ✂ Senior cuts ✂ Shaves ✂ Beard trims ✂ Good for kids ✂ Mondays till 7 PM ✂&nbsp;</span></div></div>
<section class="sec board-sec"><div class="wrap board-grid">
<div class="board-wrap" data-r><div class="letterboard"><p class="lb-h">TODAY AT DOM\u2019S</p><ul class="pegs" aria-label="Services">{pegs}</ul><p class="lb-f">ASK AT THE CHAIR</p></div></div>
<div>{sec_h("The letter board","Classic cuts, no fuss","Men\u2019s and boys\u2019 haircuts are the house specialty, plus senior cuts, shaves and beard trims. Prices aren\u2019t posted online, so ask at the chair or give the shop a call.")}
<div class="ctas" data-r><a class="btn red" href="services.html">See the services {ic("arrow")}</a><a class="btn ghost" href="services.html#usual">Build \u201cthe usual\u201d</a></div></div></div></section>
<section class="sec tools-sec">{sec_h("Tools of the trade","Why Palm Coast walks in","","center")}<div class="wrap tools">{tcards}</div></section>
<section class="sec ns-sec"><div class="wrap">{sec_h("Now serving","The numbers on the wall","The rating and count are from Google. The years and awards are the shop\u2019s own claims from their website.","center light")}
<div class="ns-grid" data-r>{odo(RATING,"Google rating","Google","★ out of 5")}{odo(str(RCOUNT),"Google reviews","Google")}{odo("30+","Years of experience","Their website","\u201cOver 30 Years Experience\u201d")}{odo("6×","Voted best in Palm Coast","Their website","\u201cVoted Best Barber Shop in Palm Coast Six Times!\u201d")}</div></div></section>
<section class="sec tix-sec">{sec_h("Take a number","What the regulars say","Word for word from Google reviews.","center")}<div class="wrap tix">{tix}</div><p class="center" data-r><a class="btn ghost" href="reviews.html">Read the waiting bench {ic("arrow")}</a></p></section>
<section class="sec turn-sec"><div class="wrap turn-grid"><div class="mirror-frame" data-r>{img("elder","A senior barber at Dom\u2019s working with clippers on a customer under a striped cape","","(max-width:900px) 90vw, 440px")}</div>
<div>{sec_h("Your turn","How a visit goes")}<div class="turn" data-turn><div class="turn-bar" aria-hidden="true"><i></i></div><ol class="steps">{st}</ol></div></div></div></section>
<section class="sec teasers-sec">{sec_h("Around the shop","Pick a page, pull up a chair","","center")}<div class="wrap teasers">
<a class="teaser tk" href="barbers.html" data-r>{img("chair","A barber at Dom\u2019s working by the front door","","(max-width:900px) 90vw, 30vw")}<span class="t-kick">The shop</span><h3>The chairs &amp; the crew</h3><p>Dom, Joey, Steve and Dominic, plus a style showcase.</p></a>
<a class="teaser tk" href="services.html" data-r style="--d:90ms">{img("cut1","A finished short haircut seen from the side, with a clean neckline around the ear","","(max-width:900px) 90vw, 30vw")}<span class="t-kick">Services</span><h3>Build \u201cthe usual\u201d</h3><p>Guard number, neckline, barber. Show it at the chair.</p></a>
<a class="teaser tk" href="visit.html" data-r style="--d:180ms">{img("front","The storefront of Dom\u2019s Barber Shop with its sign and barber-pole window","","(max-width:900px) 90vw, 30vw")}<span class="t-kick">Visit</span><h3>Find the pole</h3><p>Suite P on Old Kings Rd N, with the live shop clock.</p></a></div></section>
{cta_band("Your chair\u2019s open.","Walk in during shop hours, or call ahead to ask about the wait. Mondays 8 AM to 7 PM, Tuesday to Friday 8 AM to 5 PM.")}'''
    return h+header('index.html')+body+footer()
# ---------- SERVICES ----------
def usual_tool():
    def grp(name,label,opts,default=0):
        o=''.join(f'<label class="opt"><input type="radio" name="{name}" value="{e(v)}"{" checked" if i==default else ""}><span>{e(v)}</span></label>' for i,v in enumerate(opts))
        return f'<fieldset class="u-grp"><legend>{label}</legend><div class="u-opts">{o}</div></fieldset>'
    return f'''<section class="sec usual-sec" id="usual"><div class="wrap usual-grid">
<div>{sec_h("The usual","Build your order before you sit down","Pick how you like it and show this slip to your barber, or read it off when they call \u201cNext!\u201d Nothing is sent anywhere. It just lives on your phone.")}
<form class="usual" data-usual onsubmit="return false">
{grp("cut","The cut",["Men\u2019s haircut","Boy\u2019s haircut","Senior cut","Beard trim","Shave"])}
{grp("guard","Sides: clipper guard",["#1","#2","#3","#4","#5","#6","#8","Scissors only"],3)}
{grp("top","On top",["Just a trim","A little off","Short","Same as the sides"],1)}
{grp("neck","Neckline",["Tapered","Blocked","Rounded","Barber\u2019s choice"],0)}
{grp("barber","Barber",["First available"]+BARBERS,0)}
</form></div>
<div class="slip-wrap" data-r><div class="slip" aria-live="polite"><p class="slip-h">DOM\u2019S BARBERSHOP<span>ORDER SLIP · WALK-IN</span></p><dl class="slip-l" data-slip></dl><p class="slip-say" data-say></p><p class="slip-f">17 Old Kings Rd N · Suite P · {PHONE}</p></div>
<div class="ctas"><a class="btn call" href="tel:{TEL}">{ic("phone")}<span>Call ahead about the wait</span></a><button class="btn ghost" type="button" data-copy>{ic("copy")}<span>Copy my order</span></button></div>
<p class="note">Barber names are as listed on the shop\u2019s website. Walk-ins are welcome per their Google listing. Call to ask about the wait, prices or payment.</p></div></div></section>'''
def services():
    h=head('services.html',f"Services: Men's & Boys' Haircuts, Senior Cuts, Shaves | {NAME}","Services at Dom's Barbershop in Palm Coast FL: men's haircuts, boys' haircuts, senior cuts, shaves and beard trims. Walk-ins welcome. Call (386) 446-1566 for prices.",
      extra=ld(biz(),crumbs_ld("Services","services.html")))
    rows=''
    for i,(sid,nm,peg,icn,bl,srcs,ph) in enumerate(SERVICES):
        media=f'<div class="sv-media mirror-frame">{img(ph,"Photo for "+nm,"","(max-width:900px) 90vw, 380px")}</div>' if ph else f'<div class="sv-media sv-peg" aria-hidden="true"><span>{e(peg)}</span>{ic(icn,"ic sv-ic")}</div>'
        rows+=f'<article class="sv tk" id="{sid}" data-r>{media}<div class="sv-tx"><p class="kick">No. {i+1:02d}</p><h3>{nm}</h3><p>{bl}</p><p class="srcs">{"".join(chip(s) for s in srcs)}</p></div></article>'
    body=phero("THE CUTS","Men\u2019s and boys\u2019 haircuts, the classic way","Their website says they specialize in men\u2019s and boys\u2019 haircuts. Google adds shaves, and customers mention senior cuts and beard trims.","stations","Barber chairs lined up at the stations inside Dom\u2019s","Services",f'<a class="btn ghost" href="#usual">Build \u201cthe usual\u201d</a>')+f'''
<section class="sec">{sec_h("On the letter board","What you can walk in for","Prices aren\u2019t posted online. Call the shop or ask at the chair.","center")}<div class="wrap svs">{rows}</div></section>
{usual_tool()}
<section class="sec showcase-mini">{sec_h("The finished cut","Clean lines, both sides","Customer photos of a finished cut, posted to the shop\u2019s Google listing.","center")}<div class="wrap pair" data-gal>
<a class="pair-i mirror-frame" href="assets/img/cut1-1600.webp" data-cap="Finished cut, left side (customer photo from Google)">{img("cut1","A finished short haircut, left side, with a clean taper around the ear","","(max-width:900px) 45vw, 300px")}<span class="pair-l">LEFT</span></a>
<a class="pair-i mirror-frame" href="assets/img/cut2-1600.webp" data-cap="Finished cut, right side (customer photo from Google)">{img("cut2","A finished short haircut, right side, with a clean neckline","","(max-width:900px) 45vw, 300px")}<span class="pair-l">RIGHT</span></a></div></section>
{cta_band("Ready for the usual?","Bring your order slip, or just tell the barber. Walk in Monday 8 to 7, Tuesday to Friday 8 to 5.")}'''
    return h+header('services.html')+body+footer()
# ---------- THE SHOP (barbers + gallery) ----------
GAL=[('shop','The stations','Interior of Dom\u2019s: barber chairs, stations and checkered floor'),('chair','By the front door','A barber at work by the shop\u2019s front door'),('young','Scissor work','A barber doing a scissor cut'),
 ('elder','Clipper work','A senior barber using clippers on a customer'),('bench','The waiting bench','The waiting area with chairs, magazines and a bookshelf'),
('cut1','Finished cut, left','A finished cut, left side (customer photo)'),('cut2','Finished cut, right','A finished cut, right side (customer photo)'),
 ('front','The storefront','The Dom\u2019s Barber Shop storefront on Old Kings Rd N'),('door','Suite P','The shop door with its hours decal'),('window','The pole window','The street-side window with the barber pole and shop name')]
def barbers():
    h=head('barbers.html',f"The Shop & Barbers: Dom, Joey, Steve, Dominic | {NAME}","Meet Dom's Barbershop in Palm Coast FL: barbers Dom, Joey, Steve and Dominic, owner Dominic DiGirolamo, and a photo showcase of the shop and its cuts.",
      extra=ld(biz(),crumbs_ld("The Shop","barbers.html")))
    roster=''.join(f'<li class="rost tk" data-r style="--d:{i*80}ms"><span class="rost-chair" aria-hidden="true">CHAIR {i+1}</span><b>{b}</b></li>' for i,b in enumerate(BARBERS))
    gal=''.join(f'<a class="g-i{" wide" if k in ("shop","front") else ""}" href="assets/img/{k}-1600.webp" data-cap="{e(c)}">{img(k,a,"","(max-width:700px) 50vw, 33vw")}<span class="g-c">{c}</span></a>' for k,c,a in GAL if k!='dom')
    body=phero("THE CHAIRS","The shop, the chairs and the crew","An old-school barbershop with a checkered floor, classic chairs and a waiting bench. Their website calls it a \u201crelaxing atmosphere.\u201d","dom","A barber at Dom\u2019s cutting a customer\u2019s hair","The Shop")+f'''
<section class="sec crew-sec"><div class="wrap crew-grid">
<div>{sec_h("The crew","Four names on the chairs","These are the barbers listed on the shop\u2019s website. Reviewers mention Steve and Dominic by name.")}<ul class="roster">{roster}</ul><p class="note">Names as listed on their website. Ask who\u2019s in today when you call.</p></div>
<figure class="owner-card" data-r><div class="oc-card">{img("card","Dom\u2019s Barbershop business card listing Dominic DiGirolamo, Owner, with the address, hours and phone","","(max-width:900px) 90vw, 520px")}</div><figcaption><p class="kick">The owner</p><h3>{OWNER}</h3><p>Listed as owner on the shop\u2019s business card. The card still shows the same hours: \u201cMon 8-7 / Tue-Fri 8-5.\u201d</p>{chip("Business card photo on Google")}</figcaption></figure></div></section>
<section class="sec claims-sec"><div class="wrap claims">
<div class="claim tk" data-r><span class="claim-n">30+</span><p>\u201cOver 30 Years Experience\u201d</p>{chip("As stated on their website")}</div>
<div class="claim tk" data-r style="--d:90ms"><span class="claim-n">6×</span><p>\u201cVoted Best Barber Shop in Palm Coast Six Times!\u201d</p>{chip("As stated on their website")}</div>
<div class="claim tk" data-r style="--d:180ms"><span class="claim-n">{RATING}</span><p>{stars(RATING)} from {RCOUNT} Google reviews</p>{chip("Google")}</div></div></section>
<section class="sec gal-sec">{sec_h("Style showcase","Our best haircuts in pictures","Their old site\u2019s own heading, finally with room to breathe. Tap a photo to hold up the hand mirror.","center")}<div class="wrap gal" data-gal>{gal}</div></section>
{cta_band("Pick a chair.","Dom, Joey, Steve or Dominic. Walk in during shop hours, or call to ask who\u2019s in today.")}'''
    return h+header('barbers.html')+body+footer()
# ---------- REVIEWS ----------
def reviews():
    h=head('reviews.html',f"Reviews: 4.7 Stars from 184 Google Reviews | {NAME}","Read what customers say about Dom's Barbershop in Palm Coast FL. 4.7 stars from 184 Google reviews, quoted word for word.",
      extra=ld(biz(True),crumbs_ld("Reviews","reviews.html")))
    tix=''.join(ticket(i+1,*r) for i,r in enumerate(REVIEWS))+''.join(ticket(len(REVIEWS)+j+1,'Google reviewer','',s,None,'Google review') for j,s in enumerate(SNIPPETS))
    topics=[("Friendly staff",24),("Affordability",5),("Talented barbers",4),("Quality haircut",3),("Veteran-friendly",3),("Men\u2019s haircuts",2),("Clean look",2),("Beard trim",2)]
    tp=''.join(f'<li><span>{t}</span><b>{n}</b></li>' for t,n in topics)
    body=phero("THE BENCH","Pull up a seat on the waiting bench","Here\u2019s what the regulars say, word for word from Google. The shop answers its reviews, so their replies are here too.","bench","The waiting area at Dom\u2019s with chairs, magazines and the window pole decal","Reviews",f'<a class="btn ghost" href="{GMAPS}" target="_blank" rel="noopener">{ic("star")}<span>See all on Google</span></a>')+f'''
<section class="sec ns-sec"><div class="wrap score-grid">
<div class="ns-big tk" data-r><p class="ns-top">NOW SERVING</p><div class="ns-num big" aria-hidden="true">{''.join(f'<span class="dg" data-v="{c}"><span class="dg-s">0123456789</span></span>' if c.isdigit() else f'<span class="dg-x">{c}</span>' for c in RATING)}</div><p class="sr">{RATING} out of 5 rating</p>{stars(RATING,'lg')}<p class="ns-l">{RCOUNT} Google reviews</p></div>
<div data-r>{sec_h("What comes up most","Review topics on Google","Topic counts as shown on the shop\u2019s Google listing.","light")}<ul class="topics">{tp}</ul></div></div></section>
<section class="sec tix-sec">{sec_h("Take a number","Word for word","Reviews are quoted exactly as written. Two short quotes are from Google\u2019s review highlights, where the reviewer name wasn\u2019t shown.","center")}<div class="wrap tix all">{tix}</div></section>
{cta_band("Your turn to be next.","Come see what the regulars are talking about. Walk in, or call the shop first.")}'''
    return h+header('reviews.html')+body+footer()
# ---------- VISIT ----------
FAQ=[("Do I need an appointment?","No. Dom\u2019s is a walk-in barbershop, and Google lists it as accepting walk-ins. Call ahead if you want to ask about the wait."),
 ("What are the hours?","Monday 8 AM to 7 PM, and Tuesday to Friday 8 AM to 5 PM. Closed Saturday and Sunday. Holiday hours may vary, so call to check."),
 ("Where exactly is it?",f"{ADDR}. Look for the Dom\u2019s Barber Shop sign and the barber pole in the window. The door is marked Suite P."),
 ("Do you cut kids\u2019 hair?","Yes. Boys\u2019 haircuts are part of what the shop says it specializes in, and Google lists it as good for kids."),
 ("Is it wheelchair accessible?","Google lists a wheelchair-accessible entrance, parking lot and restroom."),
 ("How much is a haircut, and how do I pay?","Prices aren\u2019t posted online. Please call the shop at (386) 446-1566 to ask about current prices and payment.")]
def visit():
    h=head('visit.html',f"Visit: Hours, Map & Directions | {NAME} Palm Coast","Dom's Barbershop, 17 Old Kings Rd N, Suite P, Palm Coast FL 32137. Open Monday 8am-7pm, Tuesday-Friday 8am-5pm. Walk-ins welcome. Call (386) 446-1566.",
      extra=ld(biz(),crumbs_ld("Visit","visit.html"),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}))
    ticks=''.join(f'<line x1="100" y1="14" x2="100" y2="{24 if i%5==0 else 19}" transform="rotate({i*6} 100 100)" stroke-width="{2.4 if i%5==0 else 1}"/>' for i in range(60))
    nums=''.join(f'<text x="{100+68*__import__("math").sin(__import__("math").radians(n*30)):.1f}" y="{100-68*__import__("math").cos(__import__("math").radians(n*30))+6:.1f}" text-anchor="middle">{n}</text>' for n in range(1,13))
    faq=''.join(f'<details class="faq tk"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)
    body=phero("SUITE P","Look for the pole on Old Kings Road",f"{e(ADDR)}. Walk-ins welcome during shop hours.","front","The Dom\u2019s Barber Shop storefront with its sign and barber-pole window","Visit",DIRBTN)+f'''
<section class="sec clock-sec"><div class="wrap clock-grid">
<div class="clock-wrap" data-r><svg class="shopclock" viewBox="0 0 200 200" role="img" aria-labelledby="ck-t"><title id="ck-t">Shop clock showing the current time in Palm Coast and today\u2019s open hours</title>
<circle cx="100" cy="100" r="97" class="ck-rim"/><circle cx="100" cy="100" r="88" class="ck-face"/><path class="ck-arc" data-arc d=""/><g class="ck-ticks">{ticks}</g><g class="ck-nums">{nums}</g>
<text x="100" y="64" text-anchor="middle" class="ck-brand">DOM\u2019S</text><text x="100" y="150" text-anchor="middle" class="ck-sub" data-cksub>PALM COAST</text>
<line class="ck-h" data-ck="h" x1="100" y1="100" x2="100" y2="58"/><line class="ck-m" data-ck="m" x1="100" y1="100" x2="100" y2="34"/><line class="ck-s" data-ck="s" x1="100" y1="112" x2="100" y2="28"/><circle cx="100" cy="100" r="4.5" class="ck-pin"/></svg></div>
<div>{sec_h("The shop clock","Is Dom\u2019s open right now?","The clock keeps Palm Coast time. The red arc marks today\u2019s open hours.")}
<p class="status-line" data-status="line" role="status">Shop hours: Mon 8 AM–7 PM, Tue–Fri 8 AM–5 PM.</p>{hours_table()}<p class="note">Hours as listed on Google, their website and the door. Holiday hours may vary.</p></div></div></section>
<section class="sec find-sec">{sec_h("Find the pole","How to spot it","","center")}<div class="wrap find">
<figure class="find-i mirror-frame" data-r>{img("window","The street-side window of Dom\u2019s with a barber pole and the shop name","","(max-width:900px) 90vw, 30vw")}<figcaption>Spot the barber pole in the window</figcaption></figure>
<figure class="find-i mirror-frame" data-r>{img("door","The Dom\u2019s Barber Shop door marked Suite P, with the hours decal","","(max-width:900px) 90vw, 30vw")}<figcaption>The door is marked Suite P, with the hours right on the glass</figcaption></figure>
<div class="map tk" data-r><iframe title="Map: Dom\u2019s Barbershop, 17 Old Kings Rd N, Suite P, Palm Coast FL" src="{MAPEMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe><a class="btn red" href="{DIRS}" target="_blank" rel="noopener">{ic("pin")}<span>Directions</span></a></div></div></section>
<section class="sec faq-sec">{sec_h("Questions at the chair","Good to know before you go","","center")}<div class="wrap faqs">{faq}</div></section>
{cta_band("See you at Suite P.","17 Old Kings Rd N, Palm Coast. Walk in, or call ahead.")}'''
    return h+header('visit.html')+body+footer()
# ---------- 404 ----------
def notfound():
    h=head('404.html',f"Page not found | {NAME}","This page isn't here. Head back to Dom's Barbershop in Palm Coast FL.")
    body=f'''<section class="nf"><div class="wrap nf-in"><p class="kick">Missed a spot</p><h1><span class="gold-leaf">Little too much<br>off the top.</span></h1>
<div class="nf-cut" aria-hidden="true"><span class="nf-sc">✂</span></div><p class="lead">That link got trimmed a little short and the page isn\u2019t here. Let\u2019s get you back in the chair.</p>
<div class="ctas"><a class="btn red" href="index.html">Back to the chair {ic("arrow")}</a>{CALL}</div></div><div class="floor" aria-hidden="true"></div></section>'''
    html_=h.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"')+header('404.html')+body+footer()
    html_=re.sub(r'(href|src|srcset)="(?!https?:|tel:|#|/|mailto:|data:)([^"]+)"',lambda m:f'{m.group(1)}="{REPO}{m.group(2)}"',html_)
    return html_
# ---------- WRITE ----------
def llms():
    hrs='; '.join(f'{d} {h}' for d,h in HOURS_ROWS)
    return f'''# {NAME}
> Classic walk-in barber shop in Palm Coast, Florida (listed on Google as "{GNAME}"). Quality barber haircuts and shaves at affordable prices.

- Address: {ADDR} (coordinates {LAT},{LNG})
- Phone: {PHONE}
- Hours: {hrs}. Holiday hours may vary.
- Walk-ins: accepted (Google listing). Good for kids. Wheelchair-accessible entrance, parking lot and restroom.
- Services: men's haircuts, boys' haircuts (their website: "Specializing in Men's and Boy's haircuts"), shaves (Google description), senior cuts and beard trims (mentioned in customer reviews). Prices are not published; call the shop.
- Owner: {OWNER} (per the shop's business card). Barbers listed on their website: {", ".join(BARBERS)}.
- Rating: {RATING} out of 5 from {RCOUNT} Google reviews.
- The shop's own claims (their website): "Over 30 Years Experience"; "Voted Best Barber Shop in Palm Coast Six Times!"
- Current website: {OLDSITE}
- Google Maps: {GMAPS}

## Pages
- [Home]({BASE}): overview, hours, reviews, how a visit goes
- [Services]({BASE}services.html): men's, boys' and senior cuts, shaves, beard trims, and an order-slip builder
- [The Shop]({BASE}barbers.html): barbers, owner, and photo showcase
- [Reviews]({BASE}reviews.html): Google reviews quoted word for word
- [Visit]({BASE}visit.html): hours, live open/closed clock, map, directions, FAQ

Note: this is a design preview built by RGWebD from public information.
'''
PAGES={'index.html':home,'services.html':services,'barbers.html':barbers,'reviews.html':reviews,'visit.html':visit,'404.html':notfound}
def main():
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT/'assets').mkdir(parents=True)
    shutil.copytree(G/'assets/img',OUT/'assets/img'); shutil.copytree(G/'assets/brand',OUT/'assets/brand')
    shutil.copy(G/'src/styles.css',OUT/'assets/styles.css'); shutil.copy(G/'src/script.js',OUT/'assets/script.js')
    if (G/'assets/og.jpg').exists(): shutil.copy(G/'assets/og.jpg',OUT/'assets/og.jpg')
    for f,fn in PAGES.items():
        s=fn(); (OUT/f).write_text(s)
        left=re.findall(r'\{[A-Z_]+\}',re.sub(r'<script type="application/ld\+json">.*?</script>','',s))
        if left: print('PLACEHOLDER LEAK',f,left)
    (OUT/'llms.txt').write_text(llms())
    (OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    (OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if f=="index.html" else f}</loc><lastmod>2026-11-30</lastmod></url>' for f in PAGES if f!='404.html')+'</urlset>\n')
    (OUT/'.nojekyll').write_text('')
    print('built',OUT)
if __name__=='__main__': main()

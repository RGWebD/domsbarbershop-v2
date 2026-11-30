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

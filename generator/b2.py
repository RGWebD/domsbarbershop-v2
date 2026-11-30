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

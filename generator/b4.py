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

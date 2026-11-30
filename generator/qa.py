import asyncio,sys,json,re
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8931/'
TAG=sys.argv[2] if len(sys.argv)>2 else 'r1'
PAGES=['index.html','services.html','barbers.html','reviews.html','visit.html']
SH='/workspace/domsbarbershop-v2-work/'
BAN=r'\bGavin\b|[Cc]ash only|Yelp|\b3\.4\b|\$17(?!\.00)|\{[A-Z_]+\}'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        fails=[]
        for w,h in [(1440,900),(390,844)]:
            for rm in (False,True):
                ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce' if rm else 'no-preference',device_scale_factor=1)
                await ctx.add_init_script("try{sessionStorage.setItem('doms_door','1')}catch(e){}")
                for pg_ in PAGES:
                    pg=await ctx.new_page(); errs=[]
                    pg.on('console',lambda m,errs=errs:errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e,errs=errs:errs.append(str(e)))
                    await pg.goto(BASE+pg_,wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(700)
                    y=0
                    while y < await pg.evaluate('document.body.scrollHeight'):
                        y+=500; await pg.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})'); await pg.wait_for_timeout(110 if not rm else 30)
                    await pg.wait_for_timeout(1900)
                    r=await pg.evaluate('''()=>{const o={};o.sw=document.documentElement.scrollWidth;o.iw=innerWidth;
                      o.broken=[...document.images].filter(i=>!i.closest('[hidden]')&&i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>i.src);
                      const names=[...document.querySelectorAll('main img')].map(i=>(i.getAttribute('src')||'').replace(/-\\d+\\.webp$/,'')).filter(Boolean);o.dup=names.filter((n,i)=>names.indexOf(n)!==i);
                      o.odo=[...document.querySelectorAll('.ns-num')].map(n=>[...n.children].map(c=>c.classList.contains('dg')?String(Math.round(-new DOMMatrix(getComputedStyle(c.firstChild).transform).m42/c.getBoundingClientRect().height)):c.textContent).join('')+'|'+n.parentElement.querySelector('.sr').textContent.split(' ')[0]);
                      o.hidden=[...document.querySelectorAll('[data-r],[data-h],.peg,.ticket')].filter(e=>!e.closest('[hidden]')&&parseFloat(getComputedStyle(e).opacity)<.99).length;
                      o.text=document.body.innerText;o.ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{JSON.parse(s.textContent);return 'ok'}catch(e){return 'bad'}});
                      o.ring=[...document.querySelectorAll('body *')].some(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.pointerEvents==='none'&&s.borderRadius==='50%'&&parseFloat(s.width)<80});
                      o.next=[...document.querySelectorAll('[data-next]')].map(n=>n.textContent);o.steps=document.querySelectorAll('.step:not(.on)').length;
                      return o}''')
                    tag=f'{pg_}@{w}{" RM" if rm else ""}'
                    if r['sw']>r['iw']: fails.append(f'{tag} overflow {r["sw"]}>{r["iw"]}')
                    if r['broken']: fails.append(f'{tag} broken {r["broken"]}')
                    if r['dup']: fails.append(f'{tag} dup {r["dup"]}')
                    for o in r['odo']:
                        a,bb=o.split('|')
                        if a!=bb: fails.append(f'{tag} odo {a}!={bb}')
                    if r['hidden']: fails.append(f'{tag} hidden {r["hidden"]}')
                    if 'bad' in r['ld']: fails.append(f'{tag} bad ld')
                    if r['ring']: fails.append(f'{tag} ring')
                    if any(n!='YOU' for n in r['next']): fails.append(f'{tag} next {r["next"]}')
                    if r['steps']: fails.append(f'{tag} steps unlit {r["steps"]}')
                    m=re.findall(BAN,r['text'])
                    if m: fails.append(f'{tag} banned {set(m)}')
                    errs=[e for e in errs if 'maps' not in e.lower() and 'google' not in e.lower()]
                    if errs: fails.append(f'{tag} console {errs[:3]}')
                    if not rm:
                        await pg.evaluate('scrollTo({top:0,behavior:"instant"})'); await pg.wait_for_timeout(600)
                        await pg.screenshot(path=f'{SH}{TAG}_{pg_[:-5]}_{w}_top.png')
                        if pg_=='index.html' and w==1440: await pg.screenshot(path=f'{SH}{TAG}_index_{w}_full.png',full_page=True)
                        if pg_!='index.html' and w==390 and pg_=='services.html': await pg.screenshot(path=f'{SH}{TAG}_{pg_[:-5]}_{w}_full.png',full_page=True)
                    if w==390 and not rm and pg_=='index.html':
                        await pg.click('.burger'); await pg.wait_for_timeout(300)
                        vis=await pg.evaluate("!document.getElementById('mnav').hidden"); 
                        if not vis: fails.append('menu fails')
                        await pg.screenshot(path=f'{SH}{TAG}_menu_390.png'); await pg.evaluate("document.querySelector('.burger').click()")
                    await pg.close()
                await ctx.close()
        # intro check
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); await pg.goto(BASE+'index.html'); await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{SH}{TAG}_intro.png'); await pg.wait_for_timeout(2000)
        if await pg.evaluate("!!document.querySelector('.door-intro')"): fails.append('intro not removed')
        await pg.keyboard.type('next'); await pg.wait_for_timeout(500); await pg.screenshot(path=f'{SH}{TAG}_egg.png')
        await b.close()
        print('\n'.join(fails) if fails else 'ALL PASS')
asyncio.run(run())

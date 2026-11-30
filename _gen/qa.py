import asyncio, sys, json, re
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8765/'
PAGES=['index.html','roofing.html','about.html','reviews.html','gallery.html','contact.html']
TAG=sys.argv[2] if len(sys.argv)>2 else 'r1'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
      await ctx.add_init_script("sessionStorage.setItem('ks_boot','1')")
      for pg_ in PAGES:
        pg=await ctx.new_page(); errs=[]
        pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto(BASE+pg_,wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1200)
        y=0
        while y < await pg.evaluate('document.body.scrollHeight'):
          y+=600; await pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1800)
        r=await pg.evaluate('''()=>{const sw=document.documentElement.scrollWidth;
          const broken=[...document.images].filter(i=>!i.closest('[hidden]')&&i.complete&&i.naturalWidth===0&&i.getAttribute('src')).map(i=>i.src);
          const ph=/\\{[A-Z_]+\\}/.test(document.body.innerText);
          const odo=[...document.querySelectorAll('.odo')].map(o=>[o.dataset.v,[...o.querySelectorAll('.col')].map(c=>{const m=new DOMMatrix(getComputedStyle(c).transform);return Math.round(-m.m42/c.firstChild.getBoundingClientRect().height)}).join('')]);
          const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].every(s=>{try{JSON.parse(s.textContent);return true}catch(e){return false}});
          const names=[...document.querySelectorAll('main img')].filter(i=>!i.closest('.pylon')).map(i=>(i.getAttribute('src')||'').replace(/-sm(?=\\.webp)/,'')); const dup=names.filter((n,i)=>names.indexOf(n)!==i);
          const hiddenR=[...document.querySelectorAll('[data-r]')].filter(e=>!e.classList.contains('in')).length;
          return {sw,broken,ph,odo,ld,dup,hiddenR}}''')
        bad=r['sw']>w or r['broken'] or r['ph'] or not r['ld'] or r['dup'] or any(a.replace('.','')!=b_ for a,b_ in r['odo']) or errs
        print(('FAIL ' if bad else 'ok   ')+f"{w} {pg_} sw={r['sw']} broken={len(r['broken'])} dup={r['dup']} odo={r['odo']} unrevealed={r['hiddenR']} errs={errs[:3]}",flush=True)
        if pg_ in ('index.html','contact.html','roofing.html'):
          await pg.evaluate('window.scrollTo({top:0,behavior:"instant"})'); await pg.wait_for_timeout(600)
          await pg.screenshot(path=f'/workspace/keithstern-work/{TAG}_{pg_[:-5]}_{w}_top.png')
          if pg_=='index.html': await pg.screenshot(path=f'/workspace/keithstern-work/{TAG}_{pg_[:-5]}_{w}_full.png',full_page=True)
        await pg.close()
      await ctx.close()
    await b.close()
asyncio.run(main())

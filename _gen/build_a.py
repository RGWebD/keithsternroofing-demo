import json, os, shutil, html, re
from data import *
OUT='site'
E=html.escape
GABLE='<svg viewBox="0 0 100 34" aria-hidden="true"><path d="M4 31 L50 5 L96 31" fill="none" stroke="#fff" stroke-width="5"/><path d="M15 31 L50 12 L85 31" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M26 31 L50 18.5 L74 31" fill="none" stroke="#fff" stroke-width="1" opacity=".7"/></svg>'
ICON={
 'phone':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1L6.6 10.8z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5h18v14H3zM12 13 4.5 7v1.8L12 15l7.5-6.2V7z"/></svg>',
 'crew':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3a7 7 0 0 0-7 7h14a7 7 0 0 0-7-7zm-8 8h16v2H4zm4 3a4 4 0 0 0 8 0z"/></svg>',
 'truck':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 6h11v9H2zm12 3h4l3 3v3h-7zM6 19a2 2 0 1 1 0-4 2 2 0 0 1 0 4zm11 0a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/></svg>',
 'eye':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 5C6 5 2 12 2 12s4 7 10 7 10-7 10-7-4-7-10-7zm0 11a4 4 0 1 1 0-8 4 4 0 0 1 0 8z"/></svg>',
 'shield':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2 4 5v6c0 5 3.4 9.7 8 11 4.6-1.3 8-6 8-11V5zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.6-4.6 1.4 1.4z"/></svg>',
 'speech':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4 4h16v11H8l-4 4z"/></svg>',
 'house':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3 2 11h3v9h5v-6h4v6h5v-9h3z"/></svg>',
}
PAGES=[("index.html","Home"),("roofing.html","Roofing"),("about.html","About"),("reviews.html","Reviews"),("gallery.html","Gallery"),("contact.html","Contact")]
def stars(n=4.7):
  return f'<span class="stars" aria-hidden="true"><span class="bg">★★★★★</span><span class="fg" style="width:{n/5*100:.0f}%">★★★★★</span></span>'
def head(file,title,desc,schema=None,abs_=False):
  pre=('/keithsternroofing-demo/' if abs_ else '')
  url=BASE+('' if file=='index.html' else file)
  ld=''
  for s in (schema or []): ld+=f'<script type="application/ld+json">{json.dumps(s,ensure_ascii=False)}</script>'
  return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/og.jpg">
<meta name="theme-color" content="#1d4ea6"><link rel="icon" href="{pre}assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="{pre}assets/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Cinzel:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/styles.css">{ld}</head><body>'''
def header(file,pre=''):
  nav=''.join(f'<a href="{pre}{f}"{" aria-current=page" if f==file else ""}>{n}</a>' for f,n in PAGES)
  mnav=''.join(f'<a href="{pre}{f}">{n}</a>' for f,n in PAGES)
  return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="wrap"><a class="brand" href="{pre}index.html" aria-label="Keith Stern Roofing home"><span class="bk">{GABLE}</span><span class="bt"><i>Keith</i><b>STERN ROOFING</b></span></a>
<nav class="nav" aria-label="Main">{nav}</nav><a class="btn red call" href="tel:{TEL}">{ICON['phone']} {PHONE}</a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" hidden aria-label="Mobile">{mnav}<a class="btn red" href="tel:{TEL}">{ICON['phone']} Call {PHONE}</a><a class="btn light" href="{pre}contact.html#estimate">Get a free estimate</a></nav>'''
def footer(pre=''):
  hrs=''.join(f'<li>{d[:3]}: {"Closed" if not o else o+" – "+c}</li>' for d,o,c in HOURS)
  links=''.join(f'<li><a href="{pre}{f}">{n}</a></li>' for f,n in PAGES)+f'<li><a href="{pre}contact.html#faq">FAQ</a></li>'
  return f'''<footer class="foot"><div class="wrap">
<div><a class="brand" href="{pre}index.html"><span class="bk">{GABLE}</span><span class="bt"><i>Keith</i><b>STERN ROOFING</b></span></a>
<p>Residential roofing in Orange Park and across Clay County, FL. Licensed, bonded &amp; insured · FL License {LIC}.</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{STREET}<br>{CITY}, {REGION} {ZIP}</p></div>
<div><h4>Pages</h4><ul>{links}</ul></div>
<div><h4>Hours</h4><ul>{hrs}</ul></div>
<div><h4>Find us</h4><ul><li><a href="{DIRS}" rel="noopener">Directions</a></li><li><a href="{GMAPS}" rel="noopener">Google reviews</a></li><li><a href="{FB}" rel="noopener">Facebook</a></li><li><a href="{IG}" rel="noopener">Instagram</a></li></ul></div>
<div class="fine"><span>© {NAME}. Design preview by RGWebD.</span><span>Spot the sign: type <kbd>2</kbd><kbd>7</kbd><kbd>2</kbd> anywhere.</span></div></div></footer>
<div class="mbar"><a class="btn red" href="tel:{TEL}">{ICON['phone']} Call</a><a class="btn" href="{pre}contact.html#estimate">Free estimate</a><a class="btn light" href="{DIRS}" rel="noopener" aria-label="Directions">{ICON['pin']}</a></div>
<div class="demo">Design preview by <a href="https://rgwebd.github.io/" rel="noopener">RGWebD</a><button aria-label="Dismiss">×</button></div>
<script src="{pre}assets/script.js" defer></script></body></html>'''
def img(name,alt,cls='',eager=False,sm=False,extra=''):
  src=f'assets/img/{name}{"-sm" if sm else ""}.webp'
  return f'<img src="{src}" alt="{E(alt)}"{" class="+chr(34)+cls+chr(34) if cls else ""} {"fetchpriority=high" if eager else "loading=lazy"} decoding="async" width="{720 if sm else 1800}" height="{540 if sm else 1350}"{extra}>'
def pylon(slides,small=False,rtop='FREE ESTIMATES',carousel=True,eager=True):
  ims=''
  for k,(n,cap) in enumerate(slides):
    ims+=f'<img src="assets/img/{n}{"-sm" if small else ""}.webp" alt="{E(cap.title())}" data-cap="{E(cap)}" class="{"on" if k==0 else ""}" {"fetchpriority=high" if (k==0 and eager) else "loading=lazy"} decoding="async" width="1200" height="900">'
  ctrl=f'<div class="ctrl"><button class="pv" aria-label="Previous photo">◂</button><span class="cap" aria-hidden="true">1 / {len(slides)}</span><button class="nx" aria-label="Next photo">▸</button></div>' if (carousel and len(slides)>1) else ''
  return f'''<div class="pylon{" sm" if small else ""}" {"data-car" if carousel else ""} role="region" aria-roledescription="carousel" aria-label="Keith Stern Roofing sign showing real job photos">
<div class="ped" aria-hidden="true"></div><div class="col l" aria-hidden="true"></div>
<div class="panel"><div class="lock" aria-hidden="true">{GABLE}<i>Keith</i><b>STERN<br>ROOFING</b><span class="ph">272-0244</span></div>
<div class="win">{ims}<span class="glare"></span></div><span class="lic">LICENSED {LIC}</span></div>
<div class="col r" aria-hidden="true"><span class="addr">656</span></div>
<div class="wires"><div class="rider"><div class="rt">{rtop}</div><div class="rb" aria-live="polite">{E(slides[0][1])}</div></div></div>
{ctrl}<div class="hedge" aria-hidden="true"></div></div>'''
def sec_h(kick,title,lead='',c=False):
  return f'<div class="sec-h{" c" if c else ""}" data-r><span class="kick">{kick}</span><h2>{title}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'
def cta_band(title,sub,rider='YOUR YARD · NEXT',pre=''):
  return f'''<section class="cta" aria-label="Call to action"><div class="big" aria-hidden="true">272-0244</div><div class="wrap" data-r>
<div class="mini" aria-hidden="true"><span class="p">{rider}</span></div><h2>{title}</h2><p>{sub}</p>
<div class="ctas"><a class="btn red" href="tel:{TEL}">{ICON['phone']} Call {PHONE}</a><a class="btn ghost" href="{pre}contact.html#estimate">Request a free estimate</a></div></div></section>'''
def phero(title,crumb,lead,slides,rider):
  return f'''<section class="phero"><div class="clouds" aria-hidden="true"><i class="cloud"></i><i class="cloud c2"></i></div><div class="wrap">
<div class="pc"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>{crumb}</span></nav><span class="kick">The sign at 656 Blanding</span><h1>{title}</h1><p class="lead">{lead}</p>
<div class="ctas"><a class="btn red" href="tel:{TEL}">{ICON['phone']} {PHONE}</a><a class="btn light" href="contact.html#estimate">Free estimate</a></div></div>
<div>{pylon(slides,small=True,rtop=rider)}</div></div><div class="ground" aria-hidden="true"></div></section>'''
def biz(extra=None):
  d={"@context":"https://schema.org","@type":"RoofingContractor","@id":BASE+"#business","name":NAME,"url":BASE,"telephone":"+1-904-272-0244","faxNumber":"+1-904-272-4093","email":EMAIL,
   "image":BASE+"assets/img/sign656.webp","logo":BASE+"assets/apple-touch-icon.png",
   "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
   "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,
   "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
   "areaServed":[{"@type":"City","name":t.replace(' (Jacksonville)','')} for t in TOWNS],
   "sameAs":[OLDSITE,FB,IG,BBB],"knowsLanguage":["en","es"],
   "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":"5"},
   "hasOfferCatalog":{"@type":"OfferCatalog","name":"Roofing services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1]}} for s in SERVICES]}}
  if extra: d.update(extra)
  return d
def crumbs_ld(name,file):
  return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+file}]}
def gquote(r,clamp=True,cls=''):
  n,s,age,t=r
  return f'''<figure class="rq{" clamp" if clamp else ""} {cls}" data-r><div class="ys"><div class="st" aria-label="{s} out of 5 stars">{"★"*s}</div><blockquote>{E(t)}</blockquote>{'<button class="more" aria-expanded="false">Read more</button>' if clamp else ''}
<figcaption><b>{E(n)}</b><span>Google review · {age}</span></figcaption></div></figure>'''
def squote(r,clamp=True):
  n,town,t=r
  return f'''<figure class="rq{" clamp" if clamp else ""}" data-r><div class="ys"><blockquote>{E(t)}</blockquote>{'<button class="more" aria-expanded="false">Read more</button>' if clamp else ''}
<figcaption><b>{E(n)} · {E(town)}</b><span class="src">From their website</span></figcaption></div></figure>'''
def reader(words):
  out=''
  for w in words:
    out+='<span>'+''.join('<b class="sp"></b>' if ch==' ' else f'<b>{E(ch)}</b>' for ch in w.upper())+'<b class="dot">◆</b></span>'
  return f'<div class="reader" aria-hidden="true"><div class="track">{out}{out}</div></div>'
E2=E

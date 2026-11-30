from build_a import *
def write(f,s):
  open(os.path.join(OUT,f),'w').write(s)
STATUS='<span class="status"><i></i><span>Mon–Fri 8 AM–5 PM</span></span>'
def townmap():
  pts={"Orange Park":(30.166,-81.706),"Fleming Island":(30.093,-81.719),"Lake Asbury":(30.048,-81.828),"Green Cove Springs":(29.992,-81.678),"Middleburg":(30.068,-81.860),"Argyle":(30.200,-81.795)}
  P=lambda la,lo:((lo+81.92)/0.30*1000,(30.25-la)/0.29*720)
  ox,oy=P(LAT,LNG)
  river="M 900 0 C 880 120 860 200 875 300 C 890 400 900 500 930 720 L 1000 720 L 1000 0 Z"
  pins=''
  for k,(n,(la,lo)) in enumerate(pts.items()):
    x,y=P(la,lo)
    anchor='end' if x>780 else 'start'; dx=-18 if anchor=='end' else 18
    pins+=f'<g class="pin" style="transition-delay:{k*140}ms"><rect x="{x-17:.0f}" y="{y-46:.0f}" width="34" height="26" rx="2" fill="#1d4ea6" stroke="#fff" stroke-width="2"/><line x1="{x:.0f}" y1="{y-20:.0f}" x2="{x:.0f}" y2="{y:.0f}" stroke="#7c8597" stroke-width="3"/><text x="{x+dx:.0f}" y="{y-26:.0f}" text-anchor="{anchor}" font-family="Inter,sans-serif" font-weight="700" font-size="24" fill="#0c2350">{n}</text></g>'
  return f'''<figure class="townmap" data-r><svg viewBox="0 0 1000 720" role="img" aria-label="Stylized map of the towns Keith Stern Roofing serves: Orange Park, Fleming Island, Lake Asbury, Green Cove Springs, Middleburg and Argyle, with the office at 656 Blanding Blvd in Orange Park">
<rect width="1000" height="720" fill="#e6f0e2"/><path d="{river}" fill="#9cc9ea"/><text x="955" y="380" transform="rotate(84 955 380)" font-family="Inter" font-size="20" fill="#2f6b99" font-style="italic">St. Johns River</text>
<path d="M {P(30.25,-81.735)[0]:.0f} 0 L {ox:.0f} {oy:.0f} L {P(30.09,-81.78)[0]:.0f} {P(30.09,-81.78)[1]:.0f} L {P(29.99,-81.69)[0]:.0f} 720" fill="none" stroke="#fff" stroke-width="9"/><path d="M {P(30.25,-81.735)[0]:.0f} 0 L {ox:.0f} {oy:.0f} L {P(30.09,-81.78)[0]:.0f} {P(30.09,-81.78)[1]:.0f} L {P(29.99,-81.69)[0]:.0f} 720" fill="none" stroke="#c9b37a" stroke-width="3" stroke-dasharray="14 10"/>
<text x="{ox-14:.0f}" y="{oy+70:.0f}" font-family="Inter" font-size="17" fill="#6a5a2a" transform="rotate(-62 {ox-14:.0f} {oy+70:.0f})">Blanding Blvd</text>
{pins}
<g><circle cx="{ox:.0f}" cy="{oy:.0f}" r="14" fill="#cf2a2a" stroke="#fff" stroke-width="4"/><text x="{ox+22:.0f}" y="{oy+30:.0f}" font-family="Anton,sans-serif" font-size="26" fill="#cf2a2a">656 BLANDING · THE OFFICE</text></g></svg>
<figcaption class="note" style="padding:8px 12px">Stylized map, approximate positions, not to scale. Towns as listed on their website.</figcaption></figure>'''

# ---------- HOME ----------
def home():
  sch=[biz({"review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":s,"bestRating":5},"reviewBody":t} for n,s,a,t in GREV]}),
       {"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
  s=head("index.html","Keith Stern Roofing | Roofing Contractor in Orange Park, FL","Keith Stern Roofing: residential roof repairs, re-roofs, gutters, flashing, ventilation and skylights in Orange Park and Clay County, FL. Licensed, bonded & insured. Free estimates: (904) 272-0244.",sch)
  s+=f'''<div class="boot" hidden aria-hidden="true"><div class="bs"><div class="bp">{GABLE}<i>Keith</i><b>STERN<br>ROOFING</b><span class="ph">272-0244</span></div><div class="br"><div class="rt">FREE ESTIMATES</div><div class="rb">CLAY COUNTY, FL</div></div><small>Tap or press any key to skip</small></div></div>'''
  s+=header("index.html")
  s+=f'''<main id="main"><section class="hero"><div class="clouds" aria-hidden="true"><i class="cloud"></i><i class="cloud c2"></i><i class="cloud c3"></i></div><div class="wrap">
<div class="hero-copy"><span class="kick">Orange Park · Clay County roofing</span>
<h1 class="h1"><span class="sr">Keith Stern Roofing: roof repairs, re-roofs, gutters and skylights in Orange Park and Clay County, FL.</span><span aria-hidden="true"><span class="w">Look for the</span> <span class="w bw">blue &amp; white</span> <span class="w">sign.</span></span></h1>
<p class="lead">Their blue-and-white signs are seen throughout Clay County. Behind each one: a crew of Keith Stern's own employees, his own trucks, and a job Keith supervises himself, from Orange Park to Middleburg.</p>
<div class="ctas"><a class="btn red" href="tel:{TEL}">{ICON['phone']} Call {PHONE}</a><a class="btn light" href="contact.html#estimate">Get a free estimate</a></div>
<div class="plate"><span class="num">{RATING}</span><span class="pt">{stars()}<b>{RCOUNT} Google reviews</b>{STATUS}</span></div></div>
<div>{pylon(SLIDES)}</div></div><div class="ground" aria-hidden="true"></div></section>
{reader(["Roof repairs","Re-roofs","Gutters & downspouts","Flashing","Ventilation","Skylights","Flat roofs","Orange Park","Fleming Island","Middleburg","Green Cove Springs","Lake Asbury"])}
<section class="sec"><div class="wrap">{sec_h("What's on the rider","Roofing work, start to finish","Every service below is straight from their own roofing page. Tap a rider for the details.")}
<div class="riders">'''
  for k,(sid,t,r,ph,txt,b) in enumerate(SERVICES):
    s+=f'<a class="rcard" href="roofing.html#{sid}" data-r style="transition-delay:{k%3*90}ms"><div class="rbody"><div class="rt">{r}<em>RIDER {k+1:02d}</em></div>{img(ph,t,sm=True)}<div class="rx"><h3>{t}</h3><p>{E(txt.split(". ")[0])}.</p><span class="go">See the details ▸</span></div></div></a>'
  s+=f'''</div></div></section>
<section class="sec alt"><div class="wrap">{sec_h("Posted on the sign","Why Clay County calls Keith","What's behind the sign, in their own words from their website.")}
<div class="yards">'''
  Y=[("crew","Employees, not subcontractors","Their crew is made up of dedicated employees, not subcontractors."),
     ("truck","Their own trucks","Work trucks and dump trucks of their own. A full-size dump truck sits at your home, no container."),
     ("eye","Keith supervises every job","Every job, big or small, is personally supervised by Keith Stern."),
     ("shield","Licensed, bonded & insured",f"Florida license {LIC}, printed right on the sign. Workmanship guaranteed."),
     ("house","Office & warehouse in Orange Park","A permanent local office and warehouse at 656 Blanding Blvd."),
     ("speech","Se habla español","Team members who speak Spanish, for your convenience.")]
  for k,(ic,h,p) in enumerate(Y):
    s+=f'<div class="yard" data-r style="transition-delay:{k%3*90}ms"><div class="ys"><div class="ic">{ICON[ic]}</div><h3>{h}</h3><p>{p}</p></div></div>'
  s+=f'''</div><div class="lawn" aria-hidden="true"></div></div></section>
<section class="sec dark metal-edge"><div class="wrap">{sec_h("Address plates","The numbers on the post","Every number here comes from Google, the Better Business Bureau or their own website.")}
<div class="plates">
<div class="aplate" data-r><div class="v"><span class="odo" data-v="{RATING}" aria-hidden="true">{RATING}</span><span class="sr">{RATING}</span></div><div class="l">Google rating</div><div class="s">out of 5 stars</div></div>
<div class="aplate" data-r><div class="v"><span class="odo" data-v="{RCOUNT}" aria-hidden="true">{RCOUNT}</span><span class="sr">{RCOUNT}</span></div><div class="l">Google reviews</div><div class="s">as of Nov 2026</div></div>
<div class="aplate" data-r><div class="v">A+</div><div class="l">BBB rating</div><div class="s">No complaints in 3 yrs, per BBB</div></div>
<div class="aplate" data-r><div class="v"><span class="odo" data-v="1984" aria-hidden="true">1984</span><span class="sr">1984</span></div><div class="l">Founded</div><div class="s"><span class="chip">Per their website</span></div></div>
</div></div></section>
<section class="sec"><div class="wrap">{sec_h("From estimate to sign-off","How a Keith Stern roof goes","Their five-stage process, straight from their About page. The sign goes in, the dump truck pulls up, and nobody leaves until the warranty paperwork is done.")}
<div class="proc">'''
  for k,(tag,h,items) in enumerate(PROCESS):
    s+=f'<div class="step"><div class="ss" aria-hidden="true"><div class="p">{k+1:02d}</div><div class="k"></div></div><h3>{h}</h3><ul>{"".join(f"<li>{E(i)}</li>" for i in items[:3])}</ul></div>'
  s+=f'''</div><p style="margin-top:28px"><a class="btn ghost" href="about.html#process">See every step</a></p></div></section>
<section class="sec alt"><div class="wrap">{sec_h("Signs of happy neighbors","What customers say","Real Google reviews, quoted word for word.",c=True)}
<div class="revs">{gquote(GREV[1])}{gquote(GREV[0])}{gquote(GREV[3])}</div>
<p style="text-align:center;margin-top:30px"><a class="btn ghost" href="reviews.html">Read all reviews</a></p></div></section>
<section class="sec" id="rider"><div class="wrap">{sec_h("Order your rider","Tell Keith what your roof needs","Pick what you need and your town. We'll write the email for you, or just call.")}
<div class="tool"><form class="panelbox" id="rider-form" onsubmit="return false">
<span class="fl">What do you need?</span><div class="chips">{"".join(f'<label><input type="checkbox" name="need" value="{v}"><span>{v}</span></label>' for v in ["Roof repair","New roof","Leak","Storm damage","Gutters","Flashing","Ventilation","Skylight","Flat roof","Chimney"])}</div>
<label class="fl" for="town">Your town</label><select class="inp" id="town"><option value="">Choose a town</option>{"".join(f"<option>{t}</option>" for t in TOWNS)}<option>Somewhere else nearby</option></select>
<label class="fl" for="nm">Name</label><input class="inp" id="nm" autocomplete="name">
<label class="fl" for="ph">Phone</label><input class="inp" id="ph" type="tel" autocomplete="tel">
<label class="fl" for="ad">Street address</label><input class="inp" id="ad" autocomplete="street-address">
<div class="ctas"><a class="btn" id="mail" href="mailto:{EMAIL}">{ICON['mail']} Email my request</a><a class="btn red" href="tel:{TEL}">{ICON['phone']} Call instead</a></div>
<p class="note">Opens your email app with everything filled in, addressed to {EMAIL}. Their site says they respond within 48 hours.</p></form>
<div class="preview" aria-live="polite"><div class="yardbig"><div class="yb1"><i>Keith</i><b>STERN ROOFING</b><span class="ph">272-0244</span></div><div class="yb2" id="yb2">FREE ESTIMATE</div><div class="yb3" id="yb3">Clay County, FL</div></div><div class="stakes" aria-hidden="true"><i></i><i></i></div><p class="note">Your rider, preview only.</p></div></div></div></section>
<section class="sec alt"><div class="wrap"><div class="split"><div data-r>{sec_h("Find the sign at 656","Office & warehouse on Blanding Blvd","")}
<p>The tall gabled sign at 656 Blanding Blvd has marked their spot for years. The office and warehouse sit right behind it, home base for the trucks and the crew.</p>
<ul class="list"><li>{ADDR}</li><li>Monday–Friday, 8 AM–5 PM</li><li>Serving {", ".join(TOWNS[:-1])} and {TOWNS[-1]}</li></ul>
<div class="ctas"><a class="btn" href="{DIRS}" rel="noopener">{ICON['pin']} Directions</a><a class="btn ghost" href="contact.html">Contact &amp; hours</a></div></div>
<figure class="frame" data-r>{img("sign656","Keith Stern Roofing pylon sign at 656 Blanding Blvd, Orange Park")}<figcaption>The sign at 656 · photo from their Google profile</figcaption></figure></div></div></section>
{cta_band("Want the sign in <span style='color:#7fb3ff'>your</span> yard?","Free estimates, a thorough inspection and a written proposal. Call Keith Stern Roofing or send your request.")}
</main>'''+footer()
  write("index.html",s)

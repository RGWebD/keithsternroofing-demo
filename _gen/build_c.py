from build_b import *
def roofing():
  sch=[biz(),crumbs_ld("Roofing","roofing.html")]
  s=head("roofing.html","Roofing Services in Orange Park, FL | Keith Stern Roofing","Roof repairs, re-roof installation, gutters and downspouts, flashing and waterproofing, roof ventilation, skylights, shingle and flat roofs from Keith Stern Roofing in Orange Park, FL.",sch)+header("roofing.html")
  s+='<main id="main">'+phero("Roofing services","Roofing","Shingle and flat roofs, repairs, gutters, flashing, ventilation and skylights. Keith meets with you and talks through the best fix for your roof.",[("bundles","RE-ROOF"),("porch-c","REPAIRS"),("job-gutters","GUTTERS")],"ROOFING")
  s+='<section class="sec"><div class="wrap">'
  for k,(sid,t,r,ph,txt,b) in enumerate(SERVICES):
    s+=f'''<article class="svc split{" rev" if k%2 else ""}" id="{sid}"><div data-r><span class="rtag">{r}</span><h2>{t}</h2><p class="lead">{E(txt)}</p><ul class="list">{"".join(f"<li>{E(x)}</li>" for x in b)}</ul><a class="btn" href="tel:{TEL}">{ICON['phone']} Ask about {t.lower()}</a></div>
<figure class="frame" data-r>{img(ph,t+" by Keith Stern Roofing")}<figcaption>Job photo · their Google profile</figcaption></figure></article>'''
  s+=f'''</div></section><section class="sec alt"><div class="wrap">{sec_h("Pick your roof","Roof systems they install","Two basic residential installations, shingle and flat, plus skylights. Tap a system.")}
<div class="tool"><div class="panelbox"><div class="tabs" role="tablist" aria-label="Roof systems">'''
  for k,(tid,t,d,o) in enumerate(ROOFTYPES):
    s+=f'<button role="tab" id="tab-{tid}" aria-controls="pan-{tid}" aria-selected="{"true" if k==0 else "false"}" tabindex="{0 if k==0 else -1}">{t.upper()}</button>'
  s+='</div>'
  for k,(tid,t,d,o) in enumerate(ROOFTYPES):
    s+=f'<div role="tabpanel" id="pan-{tid}" aria-labelledby="tab-{tid}"{"" if k==0 else " hidden"}><h3>{t}</h3><p>{d}</p><div class="opts">{"".join(f"<div class=opt><b>{a}</b><span>{b}</span></div>" for a,b in o)}</div></div>'
  s+=f'''<p class="note">Brands they use: {", ".join(BRANDS)}. Warranty terms as described on their website; confirm details with your estimate.</p></div>
<div class="panelbox age"><span class="kick">Check the date on your roof</span><h3>How old is your roof?</h3>
<label class="fl" for="age">Year it was installed: <span id="agey">2010</span></label><input type="range" id="age" min="1990" max="2026" value="2010">
<div class="agebar" aria-hidden="true"><i></i><span class="mk"></span></div><div class="agescale" aria-hidden="true"><span>New</span><span>~20 yrs</span><span>25</span></div>
<p class="ageout" id="ageout" aria-live="polite"></p><a class="btn red" href="tel:{TEL}">{ICON['phone']} Book a free estimate</a></div></div></div></section>
{cta_band("Leak, storm damage or just old?","Keith will inspect the roof, draw it up, note the problem areas and walk you through the options.","ROOF CHECK · FREE")}</main>'''+footer()
  write("roofing.html",s)
def about():
  sch=[biz(),crumbs_ld("About","about.html")]
  s=head("about.html","About Keith Stern Roofing | Orange Park, FL Roofer","Keith Stern Roofing is a licensed, bonded and insured residential roofer in Orange Park, FL with its own crew, trucks and warehouse. See how an estimate, proposal and installation work.",sch)+header("about.html")
  s+='<main id="main">'+phero("About Keith Stern Roofing","About","A local office and warehouse on Blanding Blvd, a crew of their own employees, and an owner who walks every roof.",[("warehouse","THE WAREHOUSE"),("dumptruck","OUR DUMP TRUCK"),("crew","THE CREW")],"ABOUT US")
  s+=f'''<section class="sec"><div class="wrap"><div class="split"><div data-r><span class="kick">The name on the sign</span><h2>Keith Stern</h2>
<p class="lead">From their website: Keith Stern has been in the roofing business for nearly 40 years in the Clay County, Florida area. His professional reputation for quality service and satisfied customers is outstanding.</p>
<p>His company's site says Keith personally supervises every job, walks each roof and points out problem areas, and will sit down with you to talk through ventilation, gutters and materials for tricky spots. Customers also mention Kathy, the office manager, by name.</p>
<p><span class="chip">Founded 1984 per their website</span> <span class="chip">BBB: Stern Contracting Inc. · Keith Stern, President</span></p></div>
<figure class="frame" data-r style="max-width:380px;justify-self:center"><img src="assets/img/keith.webp" alt="Keith Stern, owner of Keith Stern Roofing" loading="lazy" width="423" height="543" style="aspect-ratio:423/543"><figcaption>Keith Stern · photo from their website</figcaption></figure></div></div></section>
<section class="sec alt"><div class="wrap"><div class="split rev"><div data-r><span class="kick">Home base</span><h2>Own crew. Own trucks. Own warehouse.</h2>
<ul class="list"><li>Crew of dedicated employees, not subcontractors</li><li>Their own equipment, including work trucks and dump trucks</li><li>Local office and warehouse in Orange Park</li><li>Licensed, bonded &amp; insured, FL license {LIC}</li><li>Member of the FRSA and an Owens Corning preferred contractor, per their website</li><li>Team members who speak Spanish</li></ul></div>
<figure class="frame" data-r>{img("warehouse","Keith Stern Roofing truck outside their blue warehouse in Orange Park")}<figcaption>The warehouse · Google profile</figcaption></figure></div></div></section>
<section class="sec" id="process"><div class="wrap">{sec_h("From estimate to sign-off","What to expect, step by step","Word for word from their What to Expect list.")}<div class="proc">'''
  for k,(tag,h,items) in enumerate(PROCESS):
    s+=f'<div class="step"><div class="ss" aria-hidden="true"><div class="p">{k+1:02d}</div><div class="k"></div></div><h3>{h}</h3><ul>{"".join(f"<li>{E(i)}</li>" for i in items)}</ul></div>'
  s+=f'''</div></div></section>
<section class="sec alt"><div class="wrap"><div class="split"><figure class="frame" data-r>{img("dumptruck","Keith Stern Roofing dump truck with orange STERN ROOFING lettering")}<figcaption>No container in your driveway</figcaption></figure>
<div data-r><span class="kick">Clean-up rider</span><h2>A dump truck, not a dumpster</h2><p class="lead">Their process puts a full-size dump truck on the property instead of a container, with full tarps protecting the grounds and the house.</p>
<p>One customer, Philip Mauffray, put it this way on Google: “Everything next to the house is tarped… When the roof is finished, the crew cleans everything up and the entire yard is swept for nails.”</p></div></div></div></section>
{cta_band("Ready to meet Keith?","Call the office, Monday to Friday, 8 AM to 5 PM, and set up your free estimate.","MEET KEITH")}</main>'''+footer()
  write("about.html",s)
def reviews():
  sch=[biz({"review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":st,"bestRating":5},"reviewBody":t} for n,st,a,t in GREV]}),crumbs_ld("Reviews","reviews.html")]
  s=head("reviews.html","Reviews | Keith Stern Roofing, Orange Park FL","Keith Stern Roofing is rated 4.7 out of 5 from 44 Google reviews. Read customer reviews from Orange Park, Fleming Island, Middleburg and more.",sch)+header("reviews.html")
  s+='<main id="main">'+phero("Neighbors' reviews","Reviews",f"Rated {RATING} out of 5 from {RCOUNT} Google reviews, plus testimonials posted on their own website.",[("job-wreath","HAPPY CUSTOMER"),("job-gray","ANOTHER NEW ROOF")],"REVIEWS")
  s+=f'''<section class="sec"><div class="wrap"><div class="split" style="margin-bottom:50px"><div data-r><span class="kick">The scoreboard</span><h2>{RATING} out of 5 on Google</h2><p class="lead">From {RCOUNT} reviews. Below are the reviews we could read in full, quoted exactly.</p><a class="btn" href="{GMAPS}" rel="noopener">See them on Google</a></div>
<div class="plates" style="grid-template-columns:1fr 1fr"><div class="aplate"><div class="v">{RATING}</div><div class="l">Google rating</div></div><div class="aplate"><div class="v">A+</div><div class="l">BBB rating</div></div></div></div>
<h2 style="font-size:28px">Google reviews</h2><div class="revs" style="margin-bottom:60px">{"".join(gquote(r) for r in GREV)}</div>
<h2 style="font-size:28px">From their website’s testimonials page</h2><div class="revs">{"".join(squote(r) for r in SREV)}</div></div></section>
{cta_band("Be the next sign on the street","Join the neighbors above. Free estimates from the office on Blanding Blvd.","YOU'RE NEXT")}</main>'''+footer()
  write("reviews.html",s)
def gallery():
  sch=[biz(),crumbs_ld("Gallery","gallery.html")]
  s=head("gallery.html","Roofing Photos | Keith Stern Roofing, Orange Park FL","Photos of Keith Stern Roofing jobs, crew, trucks and their office in Orange Park, FL.",sch)+header("gallery.html")
  s+='<main id="main">'+phero("Around the yard","Gallery","Real photos from their Google profile and website: jobs in progress, finished roofs, the crew and the trucks.",[("porch-a","ON THE JOB")],"GALLERY")
  s+='<section class="sec"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">'+''.join(f'<button data-f="{f}" aria-pressed="{"true" if f=="All" else "false"}">{f}</button>' for f in ["All","Jobs","Crew","Shop"])+'</div><div class="gal">'
  for n,cap,g in GALLERY:
    if n=='porch-a': continue
    s+=f'<button data-g="{g}" data-full="assets/img/{n}.webp" aria-label="Open photo: {E(cap)}"><img src="assets/img/{n}-sm.webp" alt="{E(cap)}" loading="lazy" width="720" height="540"><span>{E(cap)}</span></button>'
  s+='</div><p class="note">Photos from their Google Business Profile and website. Exact job locations not listed.</p></div></section><div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><img alt=""><p></p><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous">◂</button><button class="nx" aria-label="Next">▸</button></div>'
  s+=cta_band("Like what you see?","Get the same crew on your roof. Call for a free estimate.","YOUR ROOF HERE")+'</main>'+footer()
  write("gallery.html",s)
FAQ=[("Do you offer free estimates?","Yes. Every project starts with a free estimate: a thorough inspection of the roof, an evaluation of any repairs, a measured drawing noting problem areas, and photos as needed."),
 ("Are you licensed and insured?",f"Yes. Keith Stern Roofing is licensed, bonded and insured. Their Florida license number, {LIC}, is printed on their sign and trucks."),
 ("What areas do you serve?","Orange Park, Fleming Island, Lake Asbury, Green Cove Springs, Middleburg and Argyle (Jacksonville), per their website."),
 ("Do you use subcontractors?","No. Their crew is made up of dedicated employees, not subcontractors, using the company's own trucks and equipment."),
 ("How long does a roof usually last here?","Their website says most residential roofs in this area typically last about 20 years."),
 ("What warranty comes with the work?","Their website describes a workmanship warranty from Keith Stern Roofing plus the manufacturer's warranty on the shingles. 3-tab shingles generally carry a 25-year warranty and architectural shingles a limited lifetime warranty. Confirm terms on your proposal."),
 ("Do you handle permits?","Yes. Before installation they obtain the building permit and notice of commencement, and a final inspection is ordered when the job is done."),
 ("Does anyone speak Spanish?","Yes, they have team members who speak Spanish."),
 ("What are your hours?","Monday to Friday, 8 AM to 5 PM. Closed Saturday and Sunday.")]
def contact():
  sch=[biz(),crumbs_ld("Contact","contact.html"),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
  s=head("contact.html","Contact Keith Stern Roofing | 656 Blanding Blvd, Orange Park FL","Call Keith Stern Roofing at (904) 272-0244, email keithsternroofing@yahoo.com, or visit 656 Blanding Blvd, Orange Park, FL 32073. Open Monday–Friday 8 AM–5 PM.",sch)+header("contact.html")
  s+='<main id="main">'+phero("Contact &amp; visit","Contact","Call, email, or find the tall blue sign at 656 Blanding Blvd.",[("sign656","656 BLANDING BLVD")],"CONTACT")
  rows=''.join(f'<tr data-d="{(k+1)%7}"><td>{d}</td><td>{"Closed" if not o else o+" – "+c}</td></tr>' for k,(d,o,c) in enumerate(HOURS))
  s+=f'''<section class="sec"><div class="wrap"><div class="cards2">
<div class="ccard" data-r><span class="kick">Call the office</span><a class="big" href="tel:{TEL}">{PHONE}</a><p>Fax {FAX}</p>{STATUS}</div>
<div class="ccard" data-r><span class="kick">Email</span><a class="big" href="mailto:{EMAIL}" style="font-size:clamp(17px,1.8vw,21px)">{EMAIL}</a><p>Their site says they respond within 48 hours.</p></div>
<div class="ccard" data-r><span class="kick">Visit</span><p class="big" style="font-size:22px">{STREET}<br>{CITY}, {REGION} {ZIP}</p><a class="btn" href="{DIRS}" rel="noopener">{ICON['pin']} Directions</a></div></div></div></section>
<section class="sec alt" id="estimate"><div class="wrap">{sec_h("Order your rider","Request a free estimate","Choose what you need. We'll write the email; you just press send.")}
<div class="tool"><form class="panelbox" id="rider-form" onsubmit="return false">
<span class="fl">What do you need?</span><div class="chips">{"".join(f'<label><input type="checkbox" name="need" value="{v}"><span>{v}</span></label>' for v in ["Roof repair","New roof","Leak","Storm damage","Gutters","Flashing","Ventilation","Skylight","Flat roof","Chimney"])}</div>
<label class="fl" for="town">Your town</label><select class="inp" id="town"><option value="">Choose a town</option>{"".join(f"<option>{t}</option>" for t in TOWNS)}<option>Somewhere else nearby</option></select>
<label class="fl" for="nm">Name</label><input class="inp" id="nm" autocomplete="name"><label class="fl" for="ph">Phone</label><input class="inp" id="ph" type="tel" autocomplete="tel"><label class="fl" for="ad">Street address</label><input class="inp" id="ad" autocomplete="street-address">
<div class="ctas"><a class="btn" id="mail" href="mailto:{EMAIL}">{ICON['mail']} Email my request</a><a class="btn red" href="tel:{TEL}">{ICON['phone']} Call instead</a></div><p class="note">Opens your email app, addressed to {EMAIL}. Nothing is sent from this page.</p></form>
<div><table class="hours" aria-label="Opening hours"><tbody>{rows}</tbody></table><p class="note">Hours as listed on Google and their website (Eastern Time).</p>{townmap()}</div></div></div></section>
<section class="sec"><div class="wrap"><iframe class="map" title="Map to Keith Stern Roofing, 656 Blanding Blvd" loading="lazy" src="https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed"></iframe></div></section>
<section class="sec alt faq" id="faq"><div class="wrap" style="max-width:860px">{sec_h("Questions at the counter","Frequently asked questions","Answers drawn from their website.")}{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)}</div></section>
{cta_band("Call before the next storm","Free estimates, Monday to Friday, 8 AM to 5 PM.","FREE ESTIMATES")}</main>'''+footer()
  write("contact.html",s)
def notfound():
  P='/keithsternroofing-demo/'
  s=head("404.html","Page not found | Keith Stern Roofing","This page isn't here. Head back to Keith Stern Roofing in Orange Park, FL.",abs_=True)+header("",pre=P)
  s+=f'''<main id="main" class="phero err"><div class="clouds" aria-hidden="true"><i class="cloud"></i></div><div class="wrap" style="display:block;text-align:center;padding:60px 0">
<div class="pylon sm" style="margin:0 auto 20px"><div class="ped" aria-hidden="true"></div><div class="col l"></div><div class="panel"><div class="lock" aria-hidden="true">{GABLE}<b>404</b><span class="ph">NO SIGN HERE</span></div></div><div class="col r"><span class="addr">404</span></div>
<div class="wires"><div class="rider"><div class="rt">THIS PAGE</div><div class="rb">COMING SOON? NOPE.</div></div></div><div class="hedge"></div></div>
<h1>No sign on this lot.</h1><p class="lead" style="margin:0 auto 24px">That page isn't here. Head back home, or call the office.</p>
<div class="ctas" style="justify-content:center"><a class="btn" href="{P}index.html">Back to the homepage</a><a class="btn red" href="tel:{TEL}">{ICON['phone']} {PHONE}</a></div></div></main>'''+footer(pre=P)
  write("404.html",s)
def extras():
  shutil.copy('src/styles.css',OUT+'/assets/styles.css'); shutil.copy('src/script.js',OUT+'/assets/script.js')
  urls=''.join(f'<url><loc>{BASE}{"" if f=="index.html" else f}</loc></url>' for f,n in PAGES)
  open(OUT+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
  open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
  open(OUT+'/llms.txt','w').write(f'''# {NAME}
> Residential roofing contractor in Orange Park, Florida (Clay County). Roof repairs, re-roof installation, gutters and downspouts, flashing and waterproofing, roof ventilation, skylights, shingle and flat (modified bitumen) roofs. Licensed, bonded and insured, Florida license {LIC}. Free estimates.

- Phone: {PHONE} · Fax: {FAX} · Email: {EMAIL}
- Address: {ADDR}
- Hours: Monday–Friday 8 AM–5 PM; closed Saturday and Sunday
- Areas served: {", ".join(TOWNS)}
- Google rating: {RATING}/5 from {RCOUNT} reviews. BBB rating A+ (not accredited).
- Owner: Keith Stern (per their website and BBB). Founded 1984 per their website; BBB lists the business as incorporated 1989.
- Crew of employees (not subcontractors), own trucks and dump trucks, office and warehouse in Orange Park. Spanish-speaking team members.
- Brands: {", ".join(BRANDS)}.
- Original website: {OLDSITE}

## Pages
- [Home]({BASE})
- [Roofing services]({BASE}roofing.html)
- [About and process]({BASE}about.html)
- [Reviews]({BASE}reviews.html)
- [Gallery]({BASE}gallery.html)
- [Contact, hours and FAQ]({BASE}contact.html)
''')
if __name__=='__main__':
  os.makedirs(OUT+'/assets/img',exist_ok=True)
  home();roofing();about();reviews();gallery();contact();notfound();extras()
  print('built',sorted(os.listdir(OUT)))

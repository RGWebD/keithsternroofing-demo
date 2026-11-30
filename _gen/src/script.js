(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
// intro
const boot=$('.boot');
if(boot){ if(RM||sessionStorage.getItem('ks_boot')){boot.remove()} else {sessionStorage.setItem('ks_boot','1');boot.hidden=false;
  let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('out');setTimeout(()=>boot.remove(),460)};
  boot.addEventListener('click',end);addEventListener('keydown',end,{once:true});setTimeout(end,2300);} }
// header menu
const bg=$('.burger'),mn=$('.mnav');
if(bg){bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o});
 $$('a',mn).forEach(a=>a.addEventListener('click',()=>{mn.hidden=true;bg.setAttribute('aria-expanded','false')}))}
// scroll meter + mobile bar
const mbar=$('.mbar');
const onS=()=>{const h=document.documentElement;const sp=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);h.style.setProperty('--sp',sp.toFixed(4));
 if(mbar) mbar.classList.toggle('show',h.scrollTop>380);
 $$('.proc').forEach(p=>{const r=p.getBoundingClientRect();const q=Math.min(1,Math.max(0,(innerHeight*.75-r.top)/r.height));p.style.setProperty('--q',q.toFixed(3));
   const st=$$('.step',p);st.forEach((s,i)=>{if(q>=i/st.length-0.001&&q>0)s.classList.add('on')})})};
addEventListener('scroll',onS,{passive:true});onS();
// demo pill
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
if(RM)$$('.step').forEach(s=>s.classList.add('on'));
// live status (America/New_York) Mon-Fri 8-17
function nowNY(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:(+g('hour')%24)*60+ +g('minute')}}
const n=nowNY();const open=n.d>=1&&n.d<=5&&n.m>=480&&n.m<1020;
let msg;if(open)msg='Open now · until 5 PM';else{let nd=n.d,first=true;if(n.d>=1&&n.d<=5&&n.m<480){msg='Closed · opens 8 AM today'}else{const days=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];let k=(n.d+1)%7;while(k===0||k===6)k=(k+1)%7;msg='Closed · opens 8 AM '+(k===(n.d+1)%7?'tomorrow':days[k])}}
$$('.status').forEach(s=>{s.classList.add(open?'open':'closed');$('span',s).textContent=msg});
$$('.hours tr').forEach(tr=>{if(+tr.dataset.d===n.d)tr.classList.add('today')});
// pylon carousel
$$('.pylon[data-car]').forEach(py=>{const imgs=$$('.win img',py),win=$('.win',py),rb=$('.rider .rb',py),cap=$('.ctrl .cap',py);if(imgs.length<2)return;let i=0,t,hover=false;
 const go=k=>{imgs[i].classList.remove('on');i=(k+imgs.length)%imgs.length;const im=imgs[i];if(im.loading==='lazy')im.loading='eager';im.classList.add('on');rb.textContent=im.dataset.cap;if(cap)cap.textContent=(i+1)+' / '+imgs.length;if(!RM){win.classList.remove('flip');void win.offsetWidth;win.classList.add('flip')}};
 $('.pv',py).addEventListener('click',()=>{go(i-1);rs()});$('.nx',py).addEventListener('click',()=>{go(i+1);rs()});
 const tick=()=>{if(!hover&&!document.hidden&&vis)go(i+1)};let vis=true;
 new IntersectionObserver(e=>{vis=e[0].isIntersecting}).observe(py);
 const rs=()=>{clearInterval(t);if(!RM)t=setInterval(tick,5200)};rs();
 py.addEventListener('mouseenter',()=>hover=true);py.addEventListener('mouseleave',()=>hover=false);py.addEventListener('focusin',()=>hover=true);py.addEventListener('focusout',()=>hover=false);
 setTimeout(()=>imgs.forEach(im=>im.loading='eager'),1200)});
// odometer plates
$$('.odo').forEach(o=>{const v=o.dataset.v;o.innerHTML='';[...v].forEach((ch,k)=>{if(/\d/.test(ch)){const c=document.createElement('span');c.className='col';c.innerHTML=[...'0123456789'].map(d=>'<span>'+d+'</span>').join('');c.dataset.d=ch;c.style.transitionDelay=(k*120)+'ms';o.appendChild(c)}else{const s=document.createElement('span');s.textContent=ch;o.appendChild(s)}});
 const set=()=>$$('.col',o).forEach(c=>c.style.transform='translateY(-'+c.dataset.d+'em)');
 if(RM)set();else new IntersectionObserver((e,ob)=>{if(e[0].isIntersecting){set();ob.disconnect()}},{threshold:.4}).observe(o)});
// review clamp toggles
$$('.rq.clamp').forEach(r=>{const b=$('.more',r);if(!b)return;const q=$('blockquote',r);requestAnimationFrame(()=>{if(q.scrollHeight<=q.clientHeight+4){b.remove();r.classList.remove('clamp')}});b.addEventListener('click',()=>{const o=r.classList.toggle('clamp');b.textContent=o?'Read more':'Show less';b.setAttribute('aria-expanded',!o)})});
// rider builder
const rbF=$('#rider-form');if(rbF){const out=$('#yb2'),town=$('#yb3');const upd=()=>{const s=$$('input[name=need]:checked',rbF).map(x=>x.value);const t=$('#town',rbF).value;if(out)out.textContent=s.length?s.join(' · ').toUpperCase():'FREE ESTIMATE';if(town)town.textContent=t?t:'Clay County, FL';
  const nm=$('#nm',rbF).value.trim(),ph=$('#ph',rbF).value.trim(),ad=$('#ad',rbF).value.trim();
  const body=`Hi Keith Stern Roofing,\n\nI'd like a free estimate.\nWhat I need: ${s.length?s.join(', '):'Not sure yet'}\nTown: ${t||'—'}\nAddress: ${ad||'—'}\nName: ${nm||'—'}\nPhone: ${ph||'—'}\n\nThanks!`;
  $('#mail').href='mailto:keithsternroofing@yahoo.com?subject='+encodeURIComponent('Free estimate request'+(t?' – '+t:''))+'&body='+encodeURIComponent(body)};
 rbF.addEventListener('input',upd);rbF.addEventListener('change',upd);upd();rbF._upd=upd}
// roof age
const ag=$('#age');if(ag){const yr=new Date().getFullYear();const o=$('#ageout'),bar=$('.agebar i');const upd=()=>{const y=+ag.value;const a=yr-y;$('#agey').textContent=y;bar.style.setProperty('--a',Math.min(1,a/25));bar.classList.toggle('late',a>=18);
  let h,s;if(a>=20){h=`About ${a} years old: past the typical life span here.`;s='Their site says most roofs in our area typically last about 20 years. Time to have Keith take a look; estimates are free.'}else if(a>=15){h=`About ${a} years old: getting close.`;s='Most roofs here last about 20 years, per their site. A free estimate now lets you plan instead of react.'}else{h=a<=0?'Brand new roof.':`About ${a} years old.`;s='Still inside the typical 20-year life span. If you have a leak or storm damage, repairs are a call away.'}
  o.innerHTML=h+'<small>'+s+'</small>'};ag.addEventListener('input',upd);upd()}
// tabs
$$('[role=tablist]').forEach(tl=>{const tabs=$$('[role=tab]',tl);const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on})};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight')j=(k+1)%tabs.length;if(e.key==='ArrowLeft')j=(k-1+tabs.length)%tabs.length;if(j!==null){e.preventDefault();sel(tabs[j]);tabs[j].focus()}})})});
// gallery filter + lightbox
const gal=$('.gal');if(gal){const fb=$$('.filters button');fb.forEach(b=>b.addEventListener('click',()=>{fb.forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;$$('button',gal).forEach(it=>it.hidden=!(f==='All'||it.dataset.g===f))}));
 const lb=$('.tlb'),li=$('img',lb),lp=$('p',lb);let cur=0,last;const items=()=>$$('button:not([hidden])',gal);
 const show=k=>{const it=items();cur=(k+it.length)%it.length;const b=it[cur];li.src=b.dataset.full;li.alt=$('img',b).alt;lp.textContent=$('span',b).textContent};
 $$('button',gal).forEach(b=>b.addEventListener('click',()=>{last=b;lb.hidden=false;show(items().indexOf(b));$('.x',lb).focus()}));
 const close=()=>{lb.hidden=true;li.removeAttribute('src');last&&last.focus()};
 $('.x',lb).onclick=close;$('.pv',lb).onclick=()=>show(cur-1);$('.nx',lb).onclick=()=>show(cur+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1);if(e.key==='Tab'){const f=$$('button',lb);const i=f.indexOf(document.activeElement);e.preventDefault();f[(i+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=0;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(cur+(dx<0?1:-1))})}
// town map pins
$$('.townmap').forEach(m=>RM?m.classList.add('on'):new IntersectionObserver((e,ob)=>{if(e[0].isIntersecting){m.classList.add('on');ob.disconnect()}},{threshold:.3}).observe(m));
// easter egg: type 2-7-2
let buf='';addEventListener('keydown',e=>{if(/^\d$/.test(e.key)&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){buf=(buf+e.key).slice(-3);if(buf==='272'){buf='';egg()}}});
function egg(){if($('.egg'))return;const w=document.createElement('div');w.className='egg';w.setAttribute('aria-live','polite');
 const m=document.createElement('div');m.className='msg';m.textContent='Seen throughout Clay County · (904) 272-0244';w.appendChild(m);
 if(!RM){for(let k=0;k<12;k++){const i=document.createElement('i');i.style.left=(k*8.3+Math.random()*3)+'%';i.style.animationDelay=(k*90)+'ms';w.appendChild(i)}}
 document.body.appendChild(w);setTimeout(()=>w.remove(),4000)}
window.__ksEgg=egg;
})();

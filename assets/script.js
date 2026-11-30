(()=>{const d=document,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];d.documentElement.classList.add('js');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* ---- live hours (America/New_York) ---- */
const H={1:[480,1140],2:[480,1020],3:[480,1020],4:[480,1020],5:[480,1020]},DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function now(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',second:'numeric',hourCycle:'h23'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;
 return{day:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),h:+g('hour')%24,m:+g('minute'),s:+g('second')}}
const fmt=m=>{let h=Math.floor(m/60),mm=m%60,ap=h>=12?'PM':'AM';h=h%12||12;return h+(mm?':'+String(mm).padStart(2,'0'):'')+' '+ap};
function status(){const n=now(),t=n.h*60+n.m,today=H[n.day];
 if(today&&t>=today[0]&&t<today[1])return{open:1,big:'OPEN',sm:'Come on in · till '+fmt(today[1]),line:'Open now. Walk in until '+fmt(today[1])+' today.',day:n.day};
 let k=1,dd=(n.day)%7;if(today&&t<today[0]){k=0}
 for(;k<8;k++){dd=(n.day+k)%7;if(H[dd])break}
 const when=k===0?'today':k===1?'tomorrow':DN[dd];
 return{open:0,big:'CLOSED',sm:'Opens '+when+' '+fmt(H[dd][0]),line:'Closed right now. Opens '+when+' at '+fmt(H[dd][0])+'.',day:n.day}}
function paint(){const s=status();
 $$('[data-status=sign]').forEach(el=>{const b=$('.flip-big',el),m=$('.flip-sm',el);if(b.textContent!==s.big){el.classList.add('flipping');setTimeout(()=>el.classList.remove('flipping'),650)}b.textContent=s.big;m.textContent=s.sm;el.classList.toggle('open',!!s.open);el.setAttribute('aria-label','Shop status: '+s.line)});
 $$('[data-status=mini]').forEach(el=>{el.classList.toggle('open',!!s.open);el.classList.toggle('closed',!s.open);$('b',el).textContent=s.open?'Open now':'Closed now'});
 $$('[data-status=line]').forEach(el=>{el.textContent=s.line;el.classList.toggle('open',!!s.open);el.classList.toggle('closed',!s.open)});
 $$('.hrs tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===s.day))}
paint();setInterval(paint,30000);
/* ---- clock ---- */
const arc=$('[data-arc]');if(arc){const pt=(min)=>{const a=(min/720)*2*Math.PI;return[100+80*Math.sin(a),100-80*Math.cos(a)]};
 const tick=()=>{const n=now();const hh=(n.h%12)*30+n.m*.5,mm=n.m*6+n.s*.1,ss=n.s*6;
  $('[data-ck=h]').style.transform=`rotate(${hh}deg)`;$('[data-ck=m]').style.transform=`rotate(${mm}deg)`;$('[data-ck=s]').style.transform=`rotate(${ss}deg)`;
  const t=H[n.day];if(t){const[a,b]=[t[0]%720,t[1]%720];const span=(t[1]-t[0]);const p1=pt(a),p2=pt(b);arc.setAttribute('d',`M${p1[0].toFixed(2)} ${p1[1].toFixed(2)} A80 80 0 ${span>360?1:0} 1 ${p2[0].toFixed(2)} ${p2[1].toFixed(2)}`);$('[data-cksub]').textContent='TODAY '+fmt(t[0]).replace(' ','')+'–'+fmt(t[1]).replace(' ','')}else{arc.setAttribute('d','');$('[data-cksub]').textContent='CLOSED TODAY'}};
 tick();setInterval(tick,1000)}
/* ---- intro ---- */
const di=$('.door-intro');if(di){let seen=false;try{seen=sessionStorage.getItem('doms_door')}catch(e){}
 if(RM||seen){di.remove()}else{try{sessionStorage.setItem('doms_door','1')}catch(e){}di.hidden=false;d.body.style.overflow='hidden';let done=false;
  const end=()=>{if(done)return;done=true;di.classList.add('open');setTimeout(()=>di.classList.add('bye'),350);setTimeout(()=>{di.remove();d.body.style.overflow=''},800)};
  setTimeout(()=>di.classList.add('open'),1100);setTimeout(end,2000);di.addEventListener('click',end);addEventListener('keydown',end,{once:true})}}
/* ---- header / menu / meter ---- */
const bg=$('.burger'),mn=$('#mnav');if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;d.body.style.overflow=o?'':'hidden';bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
addEventListener('keydown',e=>{if(e.key==='Escape'&&bg&&bg.getAttribute('aria-expanded')==='true')bg.click()});
const mbar=$('.mbar');const onS=()=>{const h=d.documentElement.scrollHeight-innerHeight;d.documentElement.style.setProperty('--sp',h>0?scrollY/h:0);if(mbar)mbar.classList.toggle('show',scrollY>420)};addEventListener('scroll',onS,{passive:true});onS();
const dm=$('.demo button');if(dm)dm.addEventListener('click',()=>dm.parentElement.remove());
/* ---- reveals ---- */
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* ---- odometers ---- */
const roll=el=>$$('.dg',el).forEach((g,i)=>{const v=+g.dataset.v;const s=$('.dg-s',g);if(RM){s.style.transition='none'}else{s.style.transitionDelay=i*120+'ms'}s.style.transform=`translateY(-${v}em)`});
const io2=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){roll(en.target);io2.unobserve(en.target)}}),{threshold:.3});
$$('.ns-num').forEach(n=>RM?roll(n):io2.observe(n));
/* ---- window carousel ---- */
const win=$('.window');if(win){const sl=$$('.w-slide',win),dots=$$('.w-dots i',win),cap=$('[data-wcap]',win),bl=$('.blinds',win);let i=0,busy=false,hover=false,timer;
 const show=n=>{if(busy)return;n=(n+sl.length)%sl.length;if(n===i)return;const im=$('img',sl[n]);im.loading='eager';const swap=()=>{sl[i].classList.remove('on');sl[i].setAttribute('aria-hidden','true');dots[i].classList.remove('on');i=n;sl[i].classList.add('on');sl[i].removeAttribute('aria-hidden');dots[i].classList.add('on');cap.textContent=sl[i].dataset.cap};
  if(RM){swap();return}busy=true;bl.classList.add('shut');setTimeout(()=>{swap();bl.classList.remove('shut');setTimeout(()=>busy=false,260)},260)};
 $$('[data-w]',win).forEach(b=>b.addEventListener('click',()=>{show(i+ +b.dataset.w);restart()}));
 setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1200);
 const restart=()=>{clearInterval(timer);if(!RM)timer=setInterval(()=>{if(!hover&&!d.hidden)show(i+1)},5200)};
 win.addEventListener('mouseenter',()=>hover=true);win.addEventListener('mouseleave',()=>hover=false);win.addEventListener('focusin',()=>hover=true);win.addEventListener('focusout',()=>hover=false);restart()}
/* ---- turn steps ---- */
const turn=$('[data-turn]');if(turn){const steps=$$('.step',turn);const up=()=>{const r=turn.getBoundingClientRect();const q=Math.min(1,Math.max(0,(innerHeight*.7-r.top)/r.height));turn.style.setProperty('--q',RM?1:q);steps.forEach((s,k)=>{if(RM||q>=(k+.3)/steps.length)s.classList.add('on')})};addEventListener('scroll',up,{passive:true});up()}
/* ---- NEXT counter ---- */
$$('[data-next]').forEach(n=>{if(RM){n.textContent='YOU';n.classList.add('you');return}let c=46,t;const io3=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting&&!t){t=setInterval(()=>{c++;if(c>49){clearInterval(t);n.textContent='YOU';n.classList.add('you');io3.disconnect();return}n.textContent=c},420)}}),{threshold:.5});io3.observe(n)});
/* ---- the usual ---- */
const f=$('[data-usual]');if(f){const L={cut:'Cut',guard:'Sides',top:'Top',neck:'Neckline',barber:'Barber'};const out=$('[data-slip]'),say=$('[data-say]');
 const upd=()=>{const v={};Object.keys(L).forEach(k=>v[k]=(f.querySelector(`input[name=${k}]:checked`)||{}).value);const noHair=v.cut==='Shave'||v.cut==='Beard trim';
  $$('fieldset',f).forEach(fs=>{const nm=$('input',fs).name;if(['guard','top','neck'].includes(nm))fs.style.opacity=noHair?.45:1});
  out.innerHTML=Object.keys(L).filter(k=>!(noHair&&['guard','top','neck'].includes(k))).map(k=>`<dt>${L[k]}</dt><dd>${v[k]}</dd>`).join('');
  const text=noHair?`${v.cut}, please.`:`${v.cut}: ${v.guard==='Scissors only'?'scissors on the sides':v.guard+' on the sides'}, ${v.top.toLowerCase()} on top, ${v.neck.toLowerCase()} neckline.`;
  say.textContent='\u201c'+text+(v.barber!=='First available'?' With '+v.barber+' if he\u2019s in.':'')+'\u201d';f._text='My usual at Dom\u2019s: '+text+(v.barber!=='First available'?' Barber: '+v.barber+'.':'')};
 f.addEventListener('change',upd);upd();
 const cp=$('[data-copy]');if(cp)cp.addEventListener('click',async()=>{const sp=$('span',cp);try{await navigator.clipboard.writeText(f._text);sp.textContent='Copied!'}catch(e){sp.textContent='Select & copy the slip'}setTimeout(()=>sp.textContent='Copy my order',2200)})}
/* ---- lightbox (hand mirror) ---- */
const lb=$('.tlb');if(lb){let list=[],k=0,last;const im=$('img',lb),cp=$('.tlb-cap',lb);
 const open=(items,n)=>{list=items;k=n;last=d.activeElement;lb.hidden=false;d.body.style.overflow='hidden';set();$('.tlb-x',lb).focus()};
 const set=()=>{const a=list[k];im.src=a.getAttribute('href');im.alt=($('img',a)||{}).alt||'';cp.textContent=a.dataset.cap||''};
 const close=()=>{lb.hidden=true;d.body.style.overflow='';im.removeAttribute('src');last&&last.focus()};
 $$('[data-gal]').forEach(g=>{const items=$$('a',g);items.forEach((a,n)=>a.addEventListener('click',e=>{e.preventDefault();open(items,n)}))});
 $('.tlb-x',lb).onclick=close;$('.tlb-p',lb).onclick=()=>{k=(k-1+list.length)%list.length;set()};$('.tlb-n',lb).onclick=()=>{k=(k+1)%list.length;set()};
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')$('.tlb-p',lb).click();if(e.key==='ArrowRight')$('.tlb-n',lb).click();
  if(e.key==='Tab'){const fs=$$('button',lb);const a=fs.indexOf(d.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();fs[fs.length-1].focus()}else if(!e.shiftKey&&a===fs.length-1){e.preventDefault();fs[0].focus()}}});
 let sx=0;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)(dx<0?$('.tlb-n',lb):$('.tlb-p',lb)).click()})}
/* ---- easter egg: type NEXT ---- */
let buf='';addEventListener('keydown',e=>{if(/input|textarea/i.test(e.target.tagName))return;buf=(buf+(e.key||'').toLowerCase()).slice(-4);if(buf==='next'){buf='';
 const b=d.createElement('div');b.className='egg';b.setAttribute('role','status');b.innerHTML='NEXT!<small>✂ You\u2019re up. Pull up a chair.</small>';d.body.appendChild(b);
 let c;if(!RM){c=d.createElement('div');c.className='egg-cut';c.setAttribute('aria-hidden','true');c.innerHTML='<span>✂</span>';d.body.appendChild(c)}
 setTimeout(()=>{b.remove();c&&c.remove()},4000)}});
})();

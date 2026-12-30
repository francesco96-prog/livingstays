(function(){
var d=document,h=d.documentElement,intro=d.querySelector('.intro');
if(intro&&!h.classList.contains('seen')){try{sessionStorage.setItem('ls-intro','1')}catch(e){}
setTimeout(function(){intro.classList.add('out')},1500);}
var hd=d.querySelector('.hd');
d.querySelector('.bur').onclick=function(){hd.classList.toggle('open')};
var sc=function(){hd.classList.toggle('sc',scrollY>10)};addEventListener('scroll',sc,{passive:true});sc();
d.addEventListener('click',function(e){var l=d.querySelector('.lang[open]');if(l&&!l.contains(e.target))l.removeAttribute('open')});
var rv=d.querySelectorAll('.rv');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});rv.forEach(function(x){io.observe(x)})}else rv.forEach(function(x){x.classList.add('in')});
/* lightbox */
var lb=d.querySelector('.lb');
if(lb){var im=lb.querySelector('img'),set=[],i=0;
var show=function(){im.src=set[i]};
d.querySelectorAll('.gal').forEach(function(g){var bs=[].slice.call(g.querySelectorAll('button'));
bs.forEach(function(b,k){b.onclick=function(){set=bs.map(function(x){return x.querySelector('img').src});i=k;show();lb.classList.add('on')}})});
lb.querySelector('.x').onclick=function(){lb.classList.remove('on')};
lb.querySelector('.p').onclick=function(){i=(i-1+set.length)%set.length;show()};
lb.querySelector('.n').onclick=function(){i=(i+1)%set.length;show()};
lb.onclick=function(e){if(e.target===lb)lb.classList.remove('on')};
d.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key=='Escape')lb.classList.remove('on');if(e.key=='ArrowLeft')lb.querySelector('.p').click();if(e.key=='ArrowRight')lb.querySelector('.n').click()});}
/* mail forms */
d.querySelectorAll('form[data-to]').forEach(function(f){f.onsubmit=function(e){e.preventDefault();
var b=[];[].forEach.call(f.elements,function(x){if(x.name&&x.value)b.push(x.getAttribute('data-l')+': '+x.value)});
var w=f.getAttribute('data-wa');if(w){window.open('https://wa.me/'+w+'?text='+encodeURIComponent(f.getAttribute('data-s')+'\n\n'+b.join('\n')),'_blank','noopener');return}
location.href='mailto:'+f.getAttribute('data-to')+'?subject='+encodeURIComponent(f.getAttribute('data-s'))+'&body='+encodeURIComponent(b.join('\n'))}});
/* ricerca: porta al Booking Engine Kross con date, ospiti e destinazione */
d.querySelectorAll('form[data-be]').forEach(function(f){var fr=f.elements.from,to=f.elements.to,p=function(n){return n<10?'0'+n:''+n},iso=function(t){return t.getFullYear()+'-'+p(t.getMonth()+1)+'-'+p(t.getDate())},nx=function(v){var n=new Date(v+'T12:00:00');n.setDate(n.getDate()+1);return iso(n)};
fr.min=iso(new Date());to.min=nx(fr.min);
fr.addEventListener('change',function(){if(fr.value){to.min=nx(fr.value);if(!to.value||to.value<=fr.value)to.value=nx(fr.value)}});
f.onsubmit=function(e){e.preventDefault();var q=[],c=f.elements.city.value;
if(fr.value&&to.value&&to.value>fr.value)q.push('from='+fr.value,'to='+to.value);
q.push('guests_rooms='+(f.elements.guests.value||'2')+',0;');if(c)q.push('city='+encodeURIComponent(c));
location.href=f.action+'?'+q.join('&')}});
/* recensioni: originale / traduzione */
d.querySelectorAll('[data-tr]').forEach(function(x){var p=x.querySelectorAll('.gt'),b=x.querySelector('button'),s=x.querySelector('.gl span');b.onclick=function(){var o=p[1].hidden;p[1].hidden=!o;p[0].hidden=o;s.hidden=o;b.textContent=o?b.dataset.t:b.dataset.o}});
/* mappa: case e segnaposto si accendono insieme */
d.querySelectorAll('[data-map]').forEach(function(m){var x=[].slice.call(m.querySelectorAll('[data-n]')),on=function(n){x.forEach(function(e){e.classList.toggle('on',e.getAttribute('data-n')===n)})};
x.forEach(function(e){['mouseenter','focus','click'].forEach(function(v){e.addEventListener(v,function(){on(e.getAttribute('data-n'))})})})});
/* video della piattaforma: parte quando si vede, si può fermare */
d.querySelectorAll('video[data-auto]').forEach(function(v){var b=v.nextElementSibling,stop=matchMedia('(prefers-reduced-motion:reduce)').matches,set=function(){b.classList.toggle('on',!v.paused);b.setAttribute('aria-label',v.paused?b.dataset.a:b.dataset.p)};
b.onclick=function(){if(v.paused){stop=false;v.play()}else{stop=true;v.pause()}};v.onplay=v.onpause=set;
if('IntersectionObserver' in window)new IntersectionObserver(function(e){if(e[0].isIntersecting){if(!stop){var p=v.play();if(p)p.catch(function(){})}}else v.pause()},{threshold:.35}).observe(v)});
/* blog: barra di lettura e filtri */
var br=d.querySelector('.bar i');if(br){var ar=d.querySelector('.pbody'),up=function(){var r=ar.getBoundingClientRect();br.style.transform='scaleX('+Math.max(0,Math.min(1,(innerHeight*.6-r.top)/r.height))+')'};addEventListener('scroll',up,{passive:true});up()}
var bg=d.querySelector('[data-blog]');if(bg)d.querySelectorAll('.bf button').forEach(function(b){b.onclick=function(){d.querySelectorAll('.bf button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});bg.classList.toggle('fl',b.dataset.f!=='0');bg.querySelectorAll('.bcard').forEach(function(c){c.hidden=b.dataset.f!=='0'&&c.dataset.k!==b.dataset.f})}});
/* valutazione a domande: una alla volta, poi WhatsApp */
d.querySelectorAll('form[data-qz]').forEach(function(f){var s=[].slice.call(f.querySelectorAll('.qs')),i=0,bk=f.querySelector('.qk'),dn=f.querySelector('.qd'),pr=f.querySelector('.qp i'),
go=function(n,fo){i=n;s.forEach(function(x,k){x.hidden=k!==n});bk.hidden=n===0||n>=s.length;dn.hidden=n<s.length;pr.style.width=Math.round(Math.min(n+1,s.length)/s.length*100)+'%';if(fo){var q=n<s.length?s[n].querySelector('input:checked')||s[n].querySelector('input'):dn;q.focus({preventScroll:true});var y=f.getBoundingClientRect().top;if(y<70||y>innerHeight*.6)scrollTo({top:scrollY+y-110,behavior:'smooth'})}};
f.classList.add('js');go(0);
/* clic o tocco: avanti da soli; con le frecce della tastiera si sceglie e si conferma con Invio */
s.forEach(function(x,k){x.querySelectorAll('.qo label').forEach(function(l){l.addEventListener('click',function(e){if(e.target.tagName==='INPUT'&&e.detail===0)return;if(e.target.tagName!=='INPUT')setTimeout(function(){if(i===k)go(k+1,1)},260)})})});
f.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.type==='radio'){e.preventDefault();e.target.checked=true;go(i+1,1)}});
bk.onclick=function(){go(i-1,1)};
f.onsubmit=function(e){e.preventDefault();var b=[];[].forEach.call(f.elements,function(x){if(x.name&&x.value&&(x.type!=='radio'||x.checked))b.push(x.getAttribute('data-l')+': '+x.value)});
var u='https://wa.me/'+f.getAttribute('data-wa')+'?text='+encodeURIComponent(f.getAttribute('data-s')+'\n\n'+b.join('\n'));f.querySelector('.qd a').href=u;window.open(u,'_blank','noopener');go(s.length,1)}});
/* chi siamo: le due strade si disegnano quando si vedono */
var ic=d.querySelector('[data-inc]');if(ic){if('IntersectionObserver' in window)new IntersectionObserver(function(e,o){if(e[0].isIntersecting){ic.classList.add('on');o.disconnect()}},{threshold:.2}).observe(ic);else ic.classList.add('on')}
/* contatti: conversazione guidata. R = risposte date; a ogni passo si ridisegna solo la domanda nuova */
var cj=d.querySelector('[data-chat]');if(cj)(function(){var D=JSON.parse(cj.textContent),bx=cj.closest('.box'),log=bx.querySelector('.log'),ris=bx.querySelector('.ris'),re=bx.querySelector('[data-re]'),ind=bx.querySelector('.ind'),pg=bx.querySelector('.pgr i'),fermo=matchMedia('(prefers-reduced-motion:reduce)').matches,R=[],giro=0;
function el(t,c,x){var n=d.createElement(t);if(c)n.className=c;if(x!=null)n.textContent=x;return n}
function giu(){log.scrollTop=log.scrollHeight}
function b(x,c){var n=el('div','bb '+(c||''),x);log.appendChild(n);giu();return n}
function passi(){return R.length?D.f[R[0].i].concat(R[0].i===4?['nome','mail']:['nome','mail','note']):[]}
function dom(n){return n?D.q[passi()[n-1]][0]:D.c}
function dai(v,i){R.push({v:v,i:i});b(v||D.salta,'mio');avanti(true)}
function bot(x,f,k,c){var n=el('button','op '+(c||''),x);n.type='button';n.style.animationDelay=k*55+'ms';n.onclick=f;ris.appendChild(n);return n}
function gg(v){var a=v.split('-');return new Date(+a[0],a[1]-1,+a[2]).toLocaleDateString(D.l,{day:'numeric',month:'long',year:'numeric'})}
function campo(tipo,ob){var f=el('form'),i=el('input');i.type=tipo;i.placeholder=D.ph;i.required=ob;i.setAttribute('aria-label',dom(R.length));if(tipo==='email')i.autocomplete='email';f.append(i,el('button','btn','Ok'));f.onsubmit=function(e){e.preventDefault();dai(i.value.trim())};ris.appendChild(f);return i}
function giorni(due){var f=el('form'),mk=function(t){var l=el('label','',t),i=el('input');i.type='date';i.required=true;l.appendChild(i);f.appendChild(l);return i},o=new Date(),z=function(n){return(n<10?'0':'')+n},iso=function(x){return x.getFullYear()+'-'+z(x.getMonth()+1)+'-'+z(x.getDate())},a=mk(due?D.arr:D.q.data[1]),p=due&&mk(D.par);a.min=iso(o);
if(p)a.onchange=function(){if(!a.value)return;var x=new Date(a.value+'T12:00:00');x.setDate(x.getDate()+1);p.min=iso(x);if(!p.value||p.value<=a.value)p.value=iso(x)};
f.appendChild(el('button','btn','Ok'));f.onsubmit=function(e){e.preventDefault();dai(gg(a.value)+(p?' '+D.al+' '+gg(p.value):''))};ris.appendChild(f);bot(D.non,function(){dai(D.non)},0)}
function chiedi(fo){ris.innerHTML='';var n=R.length,P=passi(),q=n?D.q[P[n-1]]:null,k=P[n-1];ris.classList.toggle('pri',!n);if(!n)D.t.forEach(function(x,i){bot(x,function(){dai(x,i)},i).prepend(bx.querySelector('.ti').content.children[i].cloneNode(true))});else if(q[2])q[2].forEach(function(x,i){bot(x,function(){dai(x)},i)});else if(q[2]===0)giorni(k==='date');else{var i=campo(k==='mail'?'email':'text',k!=='note');if(k==='note')bot(D.salta,function(){dai('')},0)}
if(fo){var x=ris.querySelector('input:not([type=date]),button');if(x)x.focus({preventScroll:true})}giu()}
function fine(){ris.innerHTML='';ris.classList.remove('pri');var P=passi(),r=[[D.vo,R[0].v]];P.forEach(function(k,i){if(R[i+1].v)r.push([D.q[k][1],R[i+1].v])});
b(D.fine.replace('{n}',R[P.indexOf('nome')+1].v));var c=el('div','ctn');c.appendChild(el('b','',D.per));c.appendChild(bx.querySelector('.tf').content.cloneNode(true));var dl=el('dl');r.forEach(function(x){var v=el('div');v.append(el('dt','',x[0]),el('dd','',x[1]));dl.appendChild(v)});c.appendChild(dl);log.appendChild(c);
var m=D.og+' — Living Stays\n\n'+r.map(function(x){return x[0]+': '+x[1]}).join('\n'),a=el('a','btn',D.wa+' →');a.href='https://wa.me/393928896029?text='+encodeURIComponent(m);a.target='_blank';a.rel='noopener';
var e=el('a','btn o',D.em);e.href='mailto:'+(R[0].i===1?'livingexperiences26@gmail.com':'iflivingstays@gmail.com')+'?subject='+encodeURIComponent('Living Stays — '+R[0].v)+'&body='+encodeURIComponent(m);ris.append(e,a);a.focus({preventScroll:true});giu()}
function avanti(fo){var g=++giro,P=passi(),n=R.length,tot=P.length+1;re.hidden=ind.hidden=!n;pg.style.width=(n?n/tot*100:0)+'%';ris.innerHTML='';if(n&&n===tot){fine();return}
if(!n||fermo||!fo){b(dom(n));chiedi(fo);return}var x=el('div','bb dots');x.innerHTML='<i></i><i></i><i></i>';log.appendChild(x);giu();setTimeout(function(){if(g!==giro)return;x.remove();b(dom(n));chiedi(fo)},520)}
function rifai(){log.innerHTML='';var V=R;R=[];V.forEach(function(x,i){b(dom(i));R.push(x);b(x.v||D.salta,'mio')});avanti(false)}
ind.onclick=function(){R.pop();rifai()};re.onclick=function(){R=[];rifai()};rifai()})();
/* storie: le foto scorrono da sole quando si vedono; frecce, tocco e tastiera */
d.querySelectorAll('[data-storie]').forEach(function(x,q){var fr=x.querySelector('.sto3-f'),A=fr.querySelectorAll('a'),B=fr.querySelectorAll('.sto3-b i'),i=0,tm,vis=false,fermo=matchMedia('(prefers-reduced-motion:reduce)').matches,DUR=5200;
var va=function(n){i=(n+A.length)%A.length;A.forEach(function(a,k){var o=k===i;a.classList.toggle('on',o);a.tabIndex=o?0:-1;a.setAttribute('aria-hidden',!o)});B.forEach(function(b,k){b.className=k<i?'ok':k===i?'on':''});av()},
av=function(){clearTimeout(tm);fr.classList.toggle('go',vis&&!fermo);if(vis&&!fermo)tm=setTimeout(function(){va(i+1)},DUR)};
fr.querySelector('.p').onclick=function(){va(i-1)};fr.querySelector('.n').onclick=function(){va(i+1)};
var x0=null,mv=false;fr.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;mv=false},{passive:true});fr.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>40){mv=true;va(i+(dx<0?1:-1));setTimeout(function(){mv=false},400)}});fr.addEventListener('click',function(e){if(mv)e.preventDefault()},true);
fr.addEventListener('mouseenter',function(){vis=false;av()});fr.addEventListener('mouseleave',function(){vis=true;av()});fr.addEventListener('focusin',function(){vis=false;av()});
va(0);if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting;setTimeout(av,vis?q*900:0)},{threshold:.4}).observe(fr)});
/* clic su «Living Stays» (computer): si apre la scheda dei due marchi; alla Home porta la casetta */
var bd=d.querySelector('.hd .brand'),fb=d.querySelector('.ft-b');if(bd&&fb){var pn=d.createElement('div');pn.className='bmn';pn.id='bmn';pn.hidden=true;pn.appendChild(fb.cloneNode(true));bd.parentNode.appendChild(pn);var gr=matchMedia('(min-width:961px)'),ap=function(v){pn.hidden=!v;bd.setAttribute('aria-expanded',v);bd.classList.toggle('ap',v)};
var st=function(){if(gr.matches){bd.setAttribute('role','button');bd.setAttribute('aria-controls','bmn');bd.setAttribute('aria-expanded',!pn.hidden)}else{ap(false);bd.removeAttribute('role');bd.removeAttribute('aria-controls');bd.removeAttribute('aria-expanded')}};st();gr.addEventListener('change',st);
bd.addEventListener('click',function(e){if(!gr.matches||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();ap(pn.hidden)});
d.addEventListener('click',function(e){if(!pn.hidden&&!pn.contains(e.target)&&!bd.contains(e.target))ap(false)});d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!pn.hidden){ap(false);bd.focus()}})}
/* cartoline di Esperienze: si girano al clic */
d.querySelectorAll('[data-cart]').forEach(function(c){var a=c.querySelector('.pc-a'),r=c.querySelector('.pc-r'),ap=c.querySelector('.pc-b'),ch=c.querySelector('.pc-c'),g=function(v,f){c.classList.toggle('gir',v);a.inert=v;r.inert=!v;if(f)(v?ch:ap).focus({preventScroll:true})};g(false);
ap.onclick=function(){g(true,true)};ch.onclick=function(){g(false,true)};c.addEventListener('keydown',function(e){if(e.key==='Escape')g(false,true)})});
/* tour aperto da una cartolina: il tasto in alto riporta alle cartoline, non al catalogo */
var cb=d.querySelector('.cs-back[data-h]');if(cb&&d.referrer){var rf=new URL(d.referrer);if(rf.origin===location.origin&&rf.pathname===cb.dataset.h){var tu=cb.cloneNode(true);tu.className='cs-back cs-all';tu.textContent=cb.textContent.replace('←','').trim()+' →';tu.removeAttribute('data-h');cb.after(tu);cb.href=cb.dataset.h+'#cartoline';cb.textContent=cb.dataset.t;cb.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();history.back()})}}
/* cartoline che fanno capolino: si muovono finche' non si scorre */
var pk=d.querySelector('.nott .pcs');if(pk){var fk=function(){if(scrollY>40){pk.classList.remove('pk');removeEventListener('scroll',fk)}};if(scrollY<40)setTimeout(function(){if(scrollY<40)pk.classList.add('pk')},1900);addEventListener('scroll',fk,{passive:true})}
})();

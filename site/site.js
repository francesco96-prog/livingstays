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
})();

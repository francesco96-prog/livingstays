(function(){var d=document;
var s=d.querySelector('[data-strada]');if(s){var up=function(){var r=s.querySelector('svg').getBoundingClientRect(),p=Math.max(0,Math.min(1,(innerHeight*.62-r.top)/r.height));s.style.setProperty('--p',p);s.querySelectorAll('.tp').forEach(function(x){x.classList.toggle('on',x.getBoundingClientRect().top<innerHeight*.66)})};addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up()}
var ic=d.querySelector('[data-inc]');if(ic)new IntersectionObserver(function(e,o){if(e[0].isIntersecting){ic.classList.add('on');o.disconnect()}},{threshold:.2}).observe(ic);
var log=d.querySelector('[data-chat]');if(!log)return;var ris=d.querySelector('.ris'),re=d.querySelector('[data-re]'),fermo=matchMedia('(prefers-reduced-motion:reduce)').matches,giro=0;
var N='Come ti chiami?',F={
'Un soggiorno':['vorrei informazioni su un soggiorno.',{q:'Che bello! Per quando, e in quanti siete?',ph:'Es. 10–14 maggio, in 4',l:'Date e ospiti'}],
'Un’esperienza':['vorrei informazioni su un’esperienza.',{q:'Cosa ti piacerebbe fare?',o:['Etna','Gita in barca','Degustazione','Non lo so ancora'],l:'Mi interessa'}],
'Affidarvi la mia casa':['ho una casa in Sicilia e vorrei una valutazione gratuita.',{q:'Dove si trova la casa?',o:['Catania','Agrigento','Enna','Altra zona'],l:'Zona'}],
'Un transfer':['vorrei prenotare un transfer.',{q:'Da dove partite?',o:['Aeroporto di Catania','Stazione di Catania','Altro'],l:'Partenza'}],
'Altro':['vorrei un’informazione.',{q:'Raccontaci tutto.',ph:'Scrivi qui',l:'Messaggio'}]};
function b(t,c){var x=d.createElement('div');x.className='bb '+(c||'');x.textContent=t;log.appendChild(x);return x}
function dice(t,poi){var g=giro;ris.innerHTML='';var x=d.createElement('div');x.className='bb dots';x.innerHTML='<i></i><i></i><i></i>';log.appendChild(x);setTimeout(function(){if(g!==giro)return;x.remove();b(t);poi()},fermo?0:750)}
function scelte(o,cb,fo){o.forEach(function(t,i){var x=d.createElement('button');x.type='button';x.className='op';x.style.animationDelay=i*70+'ms';x.textContent=t;x.onclick=function(){b(t,'mio');cb(t)};ris.appendChild(x);if(fo&&!i)x.focus({preventScroll:true})})}
function campo(ph,cb){var f=d.createElement('form'),i=d.createElement('input'),k=d.createElement('button');i.placeholder=ph;i.required=true;i.setAttribute('aria-label',ph);k.className='btn';k.textContent='Ok';f.append(i,k);f.onsubmit=function(e){e.preventDefault();b(i.value,'mio');cb(i.value)};ris.appendChild(f);i.focus({preventScroll:true})}
function via(){giro++;log.innerHTML='';ris.innerHTML='';re.hidden=true;b('Ciao! Come possiamo aiutarti?');scelte(Object.keys(F),function(k){re.hidden=false;var c=F[k],p=c[1];dice(p.q,function(){var poi=function(r){dice(N,function(){campo('Il tuo nome',function(n){var m='Ciao! Sono '+n+', '+c[0]+'\n'+p.l+': '+r;dice('Perfetto '+n+', ecco il tuo messaggio:',function(){b(m,'mio pv');var a=d.createElement('a');a.className='btn';a.target='_blank';a.rel='noopener';a.href='https://wa.me/393928896029?text='+encodeURIComponent(m);a.textContent='Invia su WhatsApp →';ris.appendChild(a);a.focus({preventScroll:true})})})})};p.o?scelte(p.o,poi,1):campo(p.ph,poi)})})}
re.onclick=via;via()})();

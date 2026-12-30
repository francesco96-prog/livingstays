(function(){
var d=document,all=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
all('[data-car]').forEach(function(c){var t=c.querySelector('.car-t'),k=t.children.length,o=c.querySelector('.car-c'),i=0;
var go=function(x){i=(x+k)%k;t.scrollTo({left:i*t.clientWidth,behavior:'smooth'})};
c.querySelector('.p').onclick=function(){go(i-1)};c.querySelector('.n').onclick=function(){go(i+1)};
t.addEventListener('scroll',function(){clearTimeout(t._s);t._s=setTimeout(function(){i=Math.round(t.scrollLeft/t.clientWidth);o.textContent=(i+1)+' / '+k},90)},{passive:true})});
all('[data-stp]').forEach(function(c){var t=c.querySelector('.stp-t');
c.querySelector('.p').onclick=function(){t.scrollBy({left:-t.clientWidth*.7,behavior:'smooth'})};
c.querySelector('.n').onclick=function(){var e=t.scrollLeft+t.clientWidth>=t.scrollWidth-5;e?t.scrollTo({left:0,behavior:'smooth'}):t.scrollBy({left:t.clientWidth*.7,behavior:'smooth'})}});
/* catalogo: mappa dal mare alla vetta */
var mp=d.querySelector('[data-mpa]');
if(mp){var ps=all('.pin',mp),cs=all('.mpc',mp),qi=0,ma=null,tocco=matchMedia('(hover:none)').matches,fer=matchMedia('(prefers-reduced-motion:reduce)').matches;
var sel=function(k){ps.forEach(function(x){x.classList.toggle('on',x.dataset.p===k)});cs.forEach(function(x){x.hidden=x.dataset.c!==k})},stop=function(){clearInterval(ma);ma=null};
sel(ps[0].dataset.p);if(!fer)ma=setInterval(function(){var v=ps.filter(function(x){return !x.classList.contains('no')});if(!v.length||d.hidden)return;qi=(qi+1)%v.length;sel(v[qi].dataset.p)},3800);
ps.forEach(function(x){var f=function(){stop();sel(x.dataset.p)};x.addEventListener('mouseenter',f);x.addEventListener('focus',f);x.addEventListener('click',function(e){if(tocco&&!x._t){e.preventDefault();f();ps.forEach(function(y){y._t=0});x._t=1}})});
mp.querySelector('.mpa-c').addEventListener('mouseenter',stop)}
/* filtri del catalogo */
var fl=d.querySelector('.flt');
if(fl){var cat='tutte',bs=all('button',fl),se=fl.querySelector('select'),xs=all('.cat .xp'),n=d.querySelector('.flt-n');
var ap=function(){var q=0;xs.forEach(function(x){var ok=(cat==='tutte'||x.dataset.cat===cat)&&(!se.value||x.dataset.liv===se.value);x.hidden=!ok;if(ok)q++});all('.pin').forEach(function(x){x.classList.toggle('no',!((cat==='tutte'||x.dataset.cat===cat)&&(!se.value||x.dataset.liv===se.value)))});
bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===cat)});var gx=d.querySelector('.cat .xps');gx.classList.toggle('fil',q<xs.length);n.textContent=q?q+' '+(q===1?fl.dataset.one:fl.dataset.many):fl.dataset.none};
bs.forEach(function(b){b.onclick=function(){cat=b.dataset.f;ap()}});se.onchange=ap;
var hs=function(){var k=location.hash.slice(1);if(bs.some(function(b){return b.dataset.f===k})){cat=k;ap();fl.scrollIntoView()}};hs();addEventListener('hashchange',hs)}
/* richiesta: messaggio WhatsApp */
all('.xbox').forEach(function(b){var f=function(n){return b.querySelector('[name='+n+']')},a=b.querySelector('.btn'),l=b.dataset.l.split('|');
f('data').min=new Date().toLocaleDateString('sv');
var up=function(){var n=Math.max(1,Math.min(+f('n').max,parseInt(f('n').value,10)||1)),g=f('data').value?f('data').value.split('-').reverse().join('/'):l[3];
a.href='https://wa.me/393928896029?text='+encodeURIComponent(b.dataset.c+'\n'+l[0]+': '+g+'\n'+l[1]+': '+f('ora').value+'\n'+l[2]+': '+n)};
b.addEventListener('input',up);up()});
/* percorso illustrato */
all('[data-rt]').forEach(function(c){var s=c.querySelector('svg'),w=c.querySelector('.rt-w'),l=s.querySelector('.rt-l'),m=s.querySelector('.rt-m'),bs=all('ol button',c),st=all('.rt-s',s),sg=s.dataset.t.split('|'),L=l.getTotalLength(),at=[0],cur=0,pos=0,raf,play=false,tm,
calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
for(var i=2;i<=sg.length;i++){var p=d.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',sg.slice(0,i).join(''));at.push(p.getTotalLength())}
l.style.strokeDasharray=L;
var put=function(x){pos=x;l.style.strokeDashoffset=L-x;var p=l.getPointAtLength(x);m.setAttribute('transform','translate('+p.x+' '+p.y+')');
var sw=s.getBoundingClientRect().width,ov=sw-w.clientWidth;s.style.transform=ov>1?'translateX('+-Math.max(0,Math.min(ov,p.x/1000*sw-w.clientWidth/2))+'px)':'';};
var mark=function(k){cur=k;bs.forEach(function(b,i){i===k?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current')});st.forEach(function(g,i){g.classList.toggle('on',i===k);g.classList.toggle('ok',i<k)})};
var go=function(k,cb){cancelAnimationFrame(raf);clearTimeout(tm);mark(k);var a=pos,b=at[k],t0,D=calm?1:Math.max(500,Math.abs(b-a)*5);
var f=function(t){t0=t0||t;var z=Math.min(1,(t-t0)/D),e=z<.5?2*z*z:1-Math.pow(-2*z+2,2)/2;put(a+(b-a)*e);if(z<1)raf=requestAnimationFrame(f);else if(cb)cb()};raf=requestAnimationFrame(f)};
var run=function(){put(0);mark(0);var n=function(k){if(k<at.length)tm=setTimeout(function(){go(k,function(){n(k+1)})},calm?0:900)};n(1)};
bs.forEach(function(b,k){b.onclick=function(){go(k)}});c.querySelector('.rt-p').onclick=run;put(0);mark(0);addEventListener('resize',function(){put(pos)});
if('IntersectionObserver' in window){var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();run()}},{threshold:.5});o.observe(w)}});
})();

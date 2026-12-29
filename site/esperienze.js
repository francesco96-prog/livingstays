(function(){
var d=document,all=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
all('[data-car]').forEach(function(c){var t=c.querySelector('.car-t'),k=t.children.length,o=c.querySelector('.car-c'),i=0;
var go=function(x){i=(x+k)%k;t.scrollTo({left:i*t.clientWidth,behavior:'smooth'})};
c.querySelector('.p').onclick=function(){go(i-1)};c.querySelector('.n').onclick=function(){go(i+1)};
t.addEventListener('scroll',function(){clearTimeout(t._s);t._s=setTimeout(function(){i=Math.round(t.scrollLeft/t.clientWidth);o.textContent=(i+1)+' / '+k},90)},{passive:true})});
all('[data-stp]').forEach(function(c){var t=c.querySelector('.stp-t');
c.querySelector('.p').onclick=function(){t.scrollBy({left:-t.clientWidth*.7,behavior:'smooth'})};
c.querySelector('.n').onclick=function(){var e=t.scrollLeft+t.clientWidth>=t.scrollWidth-5;e?t.scrollTo({left:0,behavior:'smooth'}):t.scrollBy({left:t.clientWidth*.7,behavior:'smooth'})}});
/* filtri del catalogo */
var fl=d.querySelector('.flt');
if(fl){var cat='tutte',bs=all('button',fl),se=fl.querySelector('select'),xs=all('.cat .xp'),n=d.querySelector('.flt-n');
var ap=function(){var q=0;xs.forEach(function(x){var ok=(cat==='tutte'||x.dataset.cat===cat)&&(!se.value||x.dataset.liv===se.value);x.hidden=!ok;if(ok)q++});
bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===cat)});n.textContent=q?q+' '+(q===1?fl.dataset.one:fl.dataset.many):fl.dataset.none};
bs.forEach(function(b){b.onclick=function(){cat=b.dataset.f;ap()}});se.onchange=ap;
var hs=function(){var k=location.hash.slice(1);if(bs.some(function(b){return b.dataset.f===k})){cat=k;ap();fl.scrollIntoView()}};hs();addEventListener('hashchange',hs)}
/* richiesta: messaggio WhatsApp */
all('.xbox').forEach(function(b){var f=function(n){return b.querySelector('[name='+n+']')},a=b.querySelector('.btn'),l=b.dataset.l.split('|');
f('data').min=new Date().toLocaleDateString('sv');
var up=function(){var n=Math.max(1,Math.min(+f('n').max,parseInt(f('n').value,10)||1)),g=f('data').value?f('data').value.split('-').reverse().join('/'):l[3];
a.href='https://wa.me/393928896029?text='+encodeURIComponent(b.dataset.c+'\n'+l[0]+': '+g+'\n'+l[1]+': '+f('ora').value+'\n'+l[2]+': '+n)};
b.addEventListener('input',up);up()});
/* recensioni: originale / traduzione */
all('[data-tr]').forEach(function(x){var p=all('.gt',x),b=x.querySelector('button'),s=x.querySelector('.gl span');b.onclick=function(){var o=p[1].hidden;p[1].hidden=!o;p[0].hidden=o;s.hidden=o;b.textContent=o?b.dataset.t:b.dataset.o}});
})();

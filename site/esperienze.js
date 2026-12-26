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
bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===cat)});n.textContent=q?q+(q===1?' esperienza':' esperienze'):'Nessuna esperienza con questi filtri: prova un’altra difficoltà.'};
bs.forEach(function(b){b.onclick=function(){cat=b.dataset.f;ap()}});se.onchange=ap}
/* richiesta: totale e messaggio WhatsApp */
all('.xbox').forEach(function(b){var f=function(n){return b.querySelector('[name='+n+']')},a=b.querySelector('.btn'),o=b.querySelector('.xtot strong'),px=+b.dataset.px,un=b.dataset.un;
f('data').min=new Date().toLocaleDateString('sv');
var up=function(){var n=Math.max(1,Math.min(+f('n').max,parseInt(f('n').value,10)||1)),tot=un==='barca'?px:px*n;
o.textContent=tot.toLocaleString('it-IT',{minimumFractionDigits:tot%1?2:0,maximumFractionDigits:2})+' €';
var g=f('data').value?f('data').value.split('-').reverse().join('/'):'da definire';
a.href='https://wa.me/393928896029?text='+encodeURIComponent('Ciao! Vorrei prenotare: '+b.dataset.t+'\nData: '+g+'\nOrario: '+f('ora').value+'\n'+(un==='quad'?'Quad: ':'Persone: ')+n)};
b.addEventListener('input',up);up()});
})();

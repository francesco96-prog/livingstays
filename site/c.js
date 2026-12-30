(function(){var d=document,fermo=matchMedia('(prefers-reduced-motion:reduce)').matches,q=function(s,r){return (r||d).querySelector(s)},qa=function(s,r){return [].slice.call((r||d).querySelectorAll(s))},cl=function(v,a,b){return Math.min(b,Math.max(a,v))};
/* 1. il sole di Sicilia: quattro luci, la foto segue l'ora di Catania o la mano di chi guarda */
var S=q('[data-sol]');if(S)(function(){
var im=qa('.sol-f img',S),bt=q('.sol-s',S),ar=q('.sol-a',S),lab=q('[data-lab]',S),or=q('[data-ora]',S),ph=S.dataset.ph.split('|'),v=0,to=0,mano=false;
var hm=new Date().toLocaleTimeString('it-IT',{timeZone:'Europe/Rome',hour:'2-digit',minute:'2-digit'}),h=+hm.slice(0,2)+ +hm.slice(3,5)/60;or.textContent=hm;
setInterval(function(){or.textContent=new Date().toLocaleTimeString('it-IT',{timeZone:'Europe/Rome',hour:'2-digit',minute:'2-digit'})},20000);
var P=[[5,0],[7,.05],[12,1],[15,1.15],[18,2],[19.5,2.3],[21,3],[24,3]],ini=h<5?3:0;if(h>=5)for(var i=1;i<P.length;i++)if(h<=P[i][0]){ini=P[i-1][1]+(P[i][1]-P[i-1][1])*(h-P[i-1][0])/(P[i][0]-P[i-1][0]);break}
/* disegno: WebGL, altrimenti dissolvenza tra immagini */
var cv=d.createElement('canvas'),gl=fermo?null:cv.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'}),tx=[],ok=[],fy=[.62,.3,.55,.42],U={};cv.setAttribute('aria-hidden','true');
if(gl){var sh=function(t,s){var o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},p=gl.createProgram();
gl.attachShader(p,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));
gl.attachShader(p,sh(gl.FRAGMENT_SHADER,'precision highp float;uniform sampler2D A,B;uniform vec2 R,M;uniform vec3 a,b;uniform float k,t;float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float f(vec2 p){return n(p)*.5+n(p*2.1+3.)*.3+n(p*4.3+9.)*.2;}'+
'vec2 cv(vec2 u,vec3 s,float z){float ra=R.x/R.y;vec2 c=ra>s.x?vec2(1.,s.x/ra):vec2(ra/s.x,1.);c*=z;return vec2(.5,s.y)*(1.-c)+u*c;}'+
'void main(){vec2 u=vec2(gl_FragCoord.x/R.x,1.-gl_FragCoord.y/R.y);vec2 w=u*vec2(R.x/R.y,1.);float q=f(w*2.2+vec2(t*.03,-t*.02));'+
'float m=smoothstep(0.,1.,clamp(k*1.7-.7*clamp(q*.8+(1.-u.y)*.25,0.,1.),0.,1.));vec2 e=(vec2(q,f(w*2.2+7.))-.5)*.10;'+
'vec3 x=texture2D(A,cv(u,a,.955-.03*k)+M*.012+e*k*(1.-k)*2.).rgb,y=texture2D(B,cv(u,b,.925+.03*k)+M*.012-e*k*(1.-k)*2.).rgb;'+
'vec3 c=mix(x,y,m);c+=vec3(1.,.55,.2)*.22*m*(1.-m)*4.*(1.-u.y)*k*(1.-k)*2.;c+=(h(gl_FragCoord.xy+fract(t)*71.)-.5)*.022;gl_FragColor=vec4(c,1.);}'))}
if(gl){gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))gl=null}
if(gl){gl.useProgram(p);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);var lp=gl.getAttribLocation(p,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
['A','B','R','M','a','b','k','t'].forEach(function(x){U[x]=gl.getUniformLocation(p,x)});gl.uniform1i(U.A,0);gl.uniform1i(U.B,1)}
var carica=function(i){if(ok[i])return;ok[i]=1;var g=im[i];g.loading='eager';(g.decode?g.decode():Promise.resolve()).then(function(){if(!gl)return;var t=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,g);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(function(z){gl.texParameteri(gl.TEXTURE_2D,z[0],z[1])});tx[i]={t:t,r:g.naturalWidth/g.naturalHeight};if(!cv.isConnected){q('.sol-f',S).appendChild(cv);mis()}}).catch(function(){ok[i]=0})};
var mis=function(){if(!gl)return;var w=S.clientWidth,hh=S.clientHeight,k=Math.min(devicePixelRatio||1,2,Math.sqrt(2.6e6/(w*hh)));cv.width=w*k;cv.height=hh*k;gl.viewport(0,0,cv.width,cv.height)};addEventListener('resize',mis);
carica(0);
var pos=function(){var u=v/3,an=u*.94+.03;bt.style.left=(6+88*u)+'%';bt.style.bottom=(14+Math.sin(Math.PI*an)*66)+'%';var r=Math.round(v);S.dataset.f=r;lab.textContent=ph[r];bt.setAttribute('aria-valuenow',r);bt.setAttribute('aria-valuetext',ph[r]);S.style.setProperty('--u',u)};
var mx=0,my=0,cx=0,cy=0;if(matchMedia('(hover:hover)').matches)S.addEventListener('mousemove',function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5},{passive:true});
var vis=true,t0=0,la=0,run=false,giro=function(x){if(!vis||d.hidden){run=false;return}requestAnimationFrame(giro);if(x-la<15)return;var dt=Math.min(x-la,60)/1000;la=x;t0+=dt;v+=(to-v)*(1-Math.pow(mano?.0002:.12,dt));if(Math.abs(to-v)<.0008)v=to;pos();
var i=Math.min(2,Math.floor(v)),k=v-i;if(k>.02||i>0)carica(i+1);carica(i);
if(gl){cx+=(mx-cx)*.05;cy+=(my-cy)*.05;var a=tx[i]||tx[0],b=tx[i+1]||a;if(!a)return;if(!tx[i+1])k=0;gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,a.t);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,b.t);gl.uniform2f(U.R,cv.width,cv.height);gl.uniform2f(U.M,cx,cy);gl.uniform3f(U.a,a.r,fy[i],0);gl.uniform3f(U.b,b.r,fy[i+1],0);gl.uniform1f(U.k,k);gl.uniform1f(U.t,t0%900);gl.drawArrays(gl.TRIANGLES,0,3)}
else im.forEach(function(g,n){g.style.opacity=n===i?1:n===i+1?k:0})},vai=function(){if(!run){run=true;la=0;requestAnimationFrame(giro)}};
new IntersectionObserver(function(e){vis=e[0].isIntersecting;if(vis)vai()}).observe(S);d.addEventListener('visibilitychange',function(){if(!d.hidden&&vis)vai()});vai();
if(fermo){v=to=ini;pos()}else setTimeout(function(){if(!mano)to=ini},900);
addEventListener('load',function(){setTimeout(function(){[1,2,3].forEach(carica)},1500)});
var muovi=function(e){var r=ar.getBoundingClientRect();to=cl(((e.clientX-r.left)/r.width-.06)/.88,0,1)*3;mano=true;S.classList.add('mano')};
bt.addEventListener('pointerdown',function(e){bt.setPointerCapture(e.pointerId);bt.classList.add('giu');muovi(e);e.preventDefault()});bt.addEventListener('pointermove',function(e){if(bt.classList.contains('giu'))muovi(e)});['pointerup','pointercancel'].forEach(function(x){bt.addEventListener(x,function(){bt.classList.remove('giu')})});
bt.addEventListener('keydown',function(e){var k={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[e.key];if(k){to=cl(Math.round(to)+k,0,3);mano=true;S.classList.add('mano');e.preventDefault()}});
ar.addEventListener('click',function(e){if(!bt.contains(e.target))muovi(e)})})();
/* 2. movimenti legati allo scorrimento */
var ma=q('[data-man]'),ms=ma?qa('h2 span',ma):[],ca=q('[data-cas]'),ct=ca&&q('.cas-t',ca),cb=ca&&q('.cas-b i',ca),ci=ca?qa('.cas-i img',ca):[],lv=q('[data-lvb]'),li=lv&&q('.lvb-i',lv),lg=li&&q('img',li),px=qa('[data-px]'),larga=matchMedia('(min-width:961px)'),coda=false;
var ag=function(){coda=false;var H=innerHeight;
if(ma){var r=ma.getBoundingClientRect(),u=cl((H*.82-r.top)/(r.height*.95),0,1)*ms.length;ms.forEach(function(s,i){s.style.opacity=fermo?1:.16+.84*cl(u-i+1,0,1)})}
if(ca&&larga.matches&&!fermo){var r2=ca.getBoundingClientRect(),z=cl(-r2.top/(r2.height-H),0,1),n=ci.length;ct.style.transform='translate3d('+(-z*(n-1)*100/n)+'%,0,0)';cb.style.transform='scaleX('+(.02+.98*z)+')';ci.forEach(function(g,i){g.style.transform='translate3d('+((z*(n-1)-i)*9)+'%,0,0) scale(1.2)'})}else if(ct){ct.style.transform='';ci.forEach(function(g){g.style.transform=''})}
if(lv&&!fermo){var r3=lv.getBoundingClientRect(),y=cl((H*.9-r3.top)/(H*.9),0,1),w=cl(-r3.top/(r3.height-H),0,1),e=1-Math.pow(1-y,3);li.style.clipPath='inset('+(18*(1-e))+'% '+(24*(1-e))+'% round '+(28*(1-e))+'px)';lg.style.transform='scale('+(1.22-.14*e+.06*w)+')'}
if(!fermo)px.forEach(function(g){var r4=g.getBoundingClientRect();if(r4.bottom<-200||r4.top>H+200)return;g.firstElementChild.style.transform='translate3d(0,'+(((r4.top+r4.height/2)/H-.5)*-(g.dataset.px==='-1'?-7:7))+'%,0) scale(1.15)'})};
var ric=function(){if(!coda){coda=true;requestAnimationFrame(ag)}};addEventListener('scroll',ric,{passive:true});addEventListener('resize',ric);ag();
/* 3. indice delle esperienze: la foto segue il cursore */
var ix=q('[data-ind]');if(ix&&matchMedia('(hover:hover)').matches){var fo=q('.ind-f',ix),A=qa('li a',ix),gx=0,gy=0,hx=0,hy=0,at=false;A.forEach(function(a,i){var g=q('img',a).cloneNode();g.loading='lazy';fo.appendChild(g);var f=function(){at=true;fo.classList.add('on');[].forEach.call(fo.children,function(c,j){c.classList.toggle('on',j===i)});passo()};a.addEventListener('mouseenter',f);a.addEventListener('focus',f)});
ix.addEventListener('mousemove',function(e){hx=e.clientX;hy=e.clientY},{passive:true});q('ol',ix).addEventListener('mouseleave',function(){at=false;fo.classList.remove('on')});
var pr=false,passo=function(){if(pr)return;pr=true;(function f(){var o=gx;gx+=(hx-gx)*.12;gy+=(hy-gy)*.12;fo.style.transform='translate3d('+gx+'px,'+gy+'px,0) translate(-50%,-50%) rotate('+cl((gx-o)*.35,-9,9)+'deg)';if(at||Math.abs(hx-gx)>.5)requestAnimationFrame(f);else pr=false})()}}
/* 4. comparse */
var vi=qa('.hcx h2,.hcx h3,.hcx .cas-x,.hcx .vot li,.hcx .dir figure,.hcx .ul2 a,.hcx .ind-x li');if('IntersectionObserver' in window&&!fermo){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vv');o.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});vi.forEach(function(x){if(x.closest('[data-man]'))return;x.classList.add('vn');o.observe(x)})}
})();

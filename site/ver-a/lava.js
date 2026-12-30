/* Etna di notte: muove fumo e lava partendo dalla foto vera (nessun video da scaricare).
   Senza WebGL, o con "riduci movimento" attivo, resta la foto ferma. */
(function(){var d=document,s=d.querySelector('[data-lava]');if(!s||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var im=s.querySelector('img'),cv=d.createElement('canvas'),gl=cv.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'});if(!gl)return;
cv.setAttribute('aria-hidden','true');
var V='attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}',
F='precision highp float;uniform sampler2D A,M;uniform vec2 R,Z,O;uniform float t;'+
'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}'+
'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}'+
'float b(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n(p);p=p*2.03+7.1;a*=.5;}return v;}'+
'float bu(float s){float k=floor(s/7.),f=fract(s/7.);return smoothstep(0.,.05,f)*exp(-f*4.2)*(.55+.45*h(vec2(k,5.)));}'+ /* scoppi del cratere, ogni 7 secondi circa */
'vec3 fl(vec2 u,vec2 d,float x){float a=fract(x),b1=fract(x+.5);return mix(texture2D(A,u-d*(a-.5)).rgb,texture2D(A,u-d*(b1-.5)).rgb,abs(a*2.-1.));}'+
'void main(){vec2 q=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);vec2 u=O+q/Z;'+ /* u: posizione nella foto, 0-1 */
'vec3 m=texture2D(M,u).rgb;vec2 f=m.rg*2.-1.004;f*=smoothstep(.01,.05,length(f));float L=smoothstep(.05,.7,m.b),S=clamp(length(f),0.,1.)*(1.-m.b);'+
'vec2 w=vec2(u.x,u.y*.665);const vec2 K=vec2(.2185,.3135);float B=bu(t),dk=distance(w,K);'+
/* fumo: sale e si arrotola */
'vec2 tw=S*.016*(vec2(b(w*8.+vec2(0.,t*.11)),b(w*8.+vec2(5.,t*.13)))-.5);'+
'vec3 c=fl(u+tw,f*vec2(.055,.083),t/8.5);'+
'float v=b(w*vec2(7.,5.)+vec2(-t*.05,t*.19)+b(w*6.+vec2(0.,t*.1))*1.4);c*=1.+S*(v-.46)*1.45;'+
/* il fumo si accende da sotto a ogni scoppio */
'float g=n(vec2(t*1.3,3.))*.6+n(vec2(t*3.1,8.))*.4-.5;c*=1.+S*(.2*g+B*1.1*exp(-dk*7.));'+
/* lava: scorre in discesa, con zone piu' calde che scendono */
'if(m.b>.02){vec3 e1=fl(u,f*vec2(.011,.0165),t/3.);vec2 e=normalize(vec2(1.,.5));float al=dot(w,e),tr=dot(w,vec2(-e.y,e.x));'+
'float z=b(vec2(al*34.-t*.85,tr*46.));z=smoothstep(.28,.72,z);float lu=max(e1.r,.0);'+
'vec3 hot=mix(vec3(.75,.10,.01),vec3(1.,.62,.16),z);hot=mix(hot,vec3(1.,.95,.66),smoothstep(.72,1.,z));'+
'c=mix(c,mix(e1*mix(vec3(1.02,.62,.26),vec3(1.12,1.08,.95),z),hot*lu*1.12,.4),L);c+=L*lu*vec3(.16,.05,.0)*(.5+g);}'+
/* getto del cratere */
'vec2 j=w-K;if(abs(j.x)<.09&&j.y<.03&&j.y>-.24){float hh=.045+.085*B+.012*g,y=-j.y/hh,wb=(n(vec2(w.y*70.+t*9.,2.))-.5)*.006*max(y,0.);'+
'float co=exp(-pow((j.x+wb)/(.0045+.0075*max(y,0.)),2.))*smoothstep(1.15,.0,y)*smoothstep(-.12,.03,y)*(.65+.7*n(vec2(j.x*260.,w.y*120.+t*7.)));'+
'c+=co*mix(vec3(1.,.78,.38),vec3(1.,.27,.05),clamp(y,0.,1.))*(.5+.9*B);'+
/* lapilli: partono, frenano, ricadono, con la scia */
'for(int i=0;i<34;i++){float o=float(i),pr=1.7+h(vec2(o,1.))*1.3,x=t/pr+h(vec2(o,2.)),k=floor(x),y=fract(x)*pr,s=.35+.95*bu((k-h(vec2(o,2.)))*pr);'+
'float r=h(vec2(o,k+3.)),r2=h(vec2(o,k+11.));vec2 v0=vec2((r-.5)*.085,-(.085+.075*r2))*s,G=vec2(0.,.056);float y0=max(y-.075,0.);'+
'vec2 p1=v0*y+G*y*y,p0=v0*y0+G*y0*y0,ba=p1-p0,pa=j-p0;float hq=clamp(dot(pa,ba)/(dot(ba,ba)+1e-9),0.,1.),d=length(pa-ba*hq),et=y/pr;'+
'c+=mix(vec3(1.,.82,.42),vec3(1.,.22,.04),et)*smoothstep(.0011+.0007*r,.0,d)*(.25+.75*hq)*(1.-et*et)*1.5*step(p1.y,.012);}}'+
/* il fianco del monte prende luce */
'c+=vec3(.34,.075,.012)*B*exp(-dk*13.)*smoothstep(-.004,.03,j.y)*smoothstep(.13,.04,c.b)*(1.-L);'+
/* stelle che tremano, solo nel cielo libero */
'float ci=smoothstep(.02,.07,c.b-c.r*.9)*smoothstep(.56,.40,u.y);if(ci>0.){vec2 gs=w*62.,ic=floor(gs);float rs=h(ic+3.);if(rs>.72){vec2 ce=ic+.2+.6*vec2(h(ic+7.),h(ic+13.));float ds=length(gs-ce);c+=ci*vec3(.85,.9,1.)*smoothstep(.035+.03*h(ic+1.),0.,ds)*(.25+.75*pow(.5+.5*sin(t*(1.+3.*h(ic+5.))+rs*90.),2.))*.85;}}'+
/* braci portate dal vento, davanti a tutto */
'for(int i=0;i<3;i++){float o=float(i),sc=9.-o*2.6;vec2 e=w*sc+vec2(-t*(.10+.05*o)-sin(t*.5+o)*.12,t*(.22+.09*o))+o*17.;vec2 ic=floor(e),fc=fract(e);float r=h(ic+o*9.);if(r>.62){vec2 ce=.25+.5*vec2(h(ic+2.),h(ic+4.))+.1*vec2(sin(t*1.7+r*40.),cos(t*1.3+r*60.));float d=length(fc-ce),z=.010+.012*h(ic+6.);'+
'c+=vec3(1.,.42,.12)*(smoothstep(z,z*.2,d)+.16*exp(-d*d*900.))*(.35+.65*n(vec2(t*4.,r*80.)))*smoothstep(.95,.25,u.x)*(.5+.18*o);}}'+
'c=c/(1.+max(max(c.r,max(c.g,c.b))-1.,0.)*.55);c+=(h(q+fract(t)*61.)-.5)/160.;gl_FragColor=vec4(c,1.);}';
function sh(y,x){var o=gl.createShader(y);gl.shaderSource(o,x);gl.compileShader(o);return o}
var P=gl.createProgram();gl.attachShader(P,sh(gl.VERTEX_SHADER,V));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,F));gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))return;gl.useProgram(P);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(P,0,'p');var lp=gl.getAttribLocation(P,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
var U=function(n){return gl.getUniformLocation(P,n)},uR=U('R'),uZ=U('Z'),uO=U('O'),ut=U('t');gl.uniform1i(U('A'),0);gl.uniform1i(U('M'),1);
function tex(i,x){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,x);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(function(z){gl.texParameteri(gl.TEXTURE_2D,z[0],z[1])})}
var rid=1,nf=0,sf=0;function mis(){var w=im.clientWidth,h=im.clientHeight,k=Math.min(devicePixelRatio||1,2,Math.sqrt(2.6e6/(w*h)))*rid;cv.width=Math.round(w*k);cv.height=Math.round(h*k);
var W=cv.width,H=cv.height,iw=im.naturalWidth,ih=im.naturalHeight,z=Math.max(W/iw,H/ih)*1.02,op=getComputedStyle(im).objectPosition.split(' ').map(function(x){return parseFloat(x)/100}),dw=iw*z,dh=ih*z;
gl.viewport(0,0,W,H);gl.uniform2f(uR,W,H);gl.uniform2f(uZ,dw,dh);ox=(dw-W)*op[0]/dw;oy=(dh-H)*op[1]/dh;mx=.009*W/dw}
var cr=s.querySelector('.lava-c'),ox=0,oy=0,mx=0,tx=0,ty=0,cx=0,cy=0;if(matchMedia('(hover:hover)').matches)s.addEventListener('mousemove',function(e){tx=e.clientX/innerWidth-.5;ty=e.clientY/innerHeight-.5},{passive:true});
var vis=true,last=0,t0=0,on=false;
function giro(x){if(!vis||d.hidden){on=false;return}requestAnimationFrame(giro);if(x-last<30)return;if(last&&x-last<400){sf+=x-last;if(++nf===45){if(sf/nf>52&&rid>.4){rid*=.7;mis()}nf=sf=0}}t0+=Math.min(x-last,60)/1000;last=x;cx+=(tx-cx)*.05;cy+=(ty-cy)*.05;gl.uniform2f(uO,ox+cx*mx*2,Math.max(oy+cy*mx,0));gl.uniform1f(ut,(t0+7)%3600);if(cr)cr.style.transform='translate3d('+(-cx*14).toFixed(1)+'px,0,0) scaleX(1.03)';gl.drawArrays(gl.TRIANGLES,0,3)}
function vai(){if(!on&&vis&&!d.hidden){on=true;requestAnimationFrame(giro)}}
var mo=new Image();mo.onload=function(){(im.decode?im.decode():Promise.resolve()).then(function(){tex(0,im);tex(1,mo);im.after(cv);mis();addEventListener('resize',mis);
cv.addEventListener('webglcontextlost',function(){vis=false;cv.remove()});
if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting&&cv.isConnected;vai()}).observe(s);d.addEventListener('visibilitychange',vai);vai();setTimeout(function(){cv.classList.add('ok')},80)}).catch(function(){})};mo.src='/img/x/etna-notte-moto.png'})();

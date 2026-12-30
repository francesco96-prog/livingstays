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
'void main(){vec2 q=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);vec2 u=O+q/Z;'+ /* u: posizione nella foto, 0-1 */
'vec3 m=texture2D(M,u).rgb;vec2 f=m.rg*2.-1.004;f*=step(.012,length(f));float L=m.b,S=clamp(length(f),0.,1.)*(1.-L);'+
'vec2 w=vec2(u.x,u.y*.665);'+
'float T=mix(9.,2.6,L),am=mix(.05,.012,L);'+
'float a1=fract(t/T),a2=fract(t/T+.5),k=abs(a1*2.-1.);'+
'vec2 dir=f*am*vec2(1.,1.504);'+
'vec2 tw=S*.012*(vec2(b(w*9.+vec2(0.,t*.10)),b(w*9.+vec2(5.,t*.12)))-.5);'+
'vec3 c=mix(texture2D(A,u-dir*(a1-.5)+tw).rgb,texture2D(A,u-dir*(a2-.5)+tw).rgb,k);'+
/* volute di fumo che salgono */
'float v=b(w*vec2(7.,5.)+vec2(-t*.05,t*.17)+b(w*6.+vec2(0.,t*.09))*1.3);'+
'c*=1.+S*(v-.47)*1.25;'+
/* la lava scende: chiaro-scuro che scorre lungo la colata */
'vec2 e=normalize(vec2(1.,.5));float al=dot(w,e),tr=dot(w,vec2(-e.y,e.x));'+
'float z=n(vec2(al*46.-t*1.1,tr*60.))*.6+n(vec2(al*95.-t*1.9,tr*110.+9.))*.4;'+
'c*=1.+L*(z-.42)*.95;c+=L*vec3(.22,.08,.01)*smoothstep(.6,.9,z);'+
/* bagliore che respira */
'float g=n(vec2(t*1.1,3.))*.6+n(vec2(t*2.7,8.))*.4-.5;c*=1.+S*.16*g;'+
/* lapilli dal cratere */
'for(int i=0;i<16;i++){float j=float(i),pr=1.5+h(vec2(j,1.))*1.4,x=t/pr+h(vec2(j,2.)),y=fract(x),r=h(vec2(j,floor(x)+3.)),r2=h(vec2(j,floor(x)+11.));'+
'vec2 c0=vec2(.2185,.3135),ps=c0+vec2((r-.5)*.075*y,-(.052+.062*r2)*4.*y*(1.-y*.93)*.72);'+
'float ds=length((w-ps)*vec2(1.,.8));c+=vec3(1.,.5,.16)*exp(-ds*ds*(620000.+300000.*r))*(1.-y)*1.5;}'+
'c+=(h(q+fract(t)*61.)-.5)/160.;gl_FragColor=vec4(c,1.);}';
function sh(y,x){var o=gl.createShader(y);gl.shaderSource(o,x);gl.compileShader(o);return o}
var P=gl.createProgram();gl.attachShader(P,sh(gl.VERTEX_SHADER,V));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,F));gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))return;gl.useProgram(P);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(P,0,'p');var lp=gl.getAttribLocation(P,'p');gl.enableVertexAttribArray(lp);gl.vertexAttribPointer(lp,2,gl.FLOAT,false,0,0);
var U=function(n){return gl.getUniformLocation(P,n)},uR=U('R'),uZ=U('Z'),uO=U('O'),ut=U('t');gl.uniform1i(U('A'),0);gl.uniform1i(U('M'),1);
function tex(i,x){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,x);[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]].forEach(function(z){gl.texParameteri(gl.TEXTURE_2D,z[0],z[1])})}
function mis(){var w=im.clientWidth,h=im.clientHeight,k=Math.min(devicePixelRatio||1,2,Math.sqrt(2.6e6/(w*h)));cv.width=Math.round(w*k);cv.height=Math.round(h*k);
var W=cv.width,H=cv.height,iw=im.naturalWidth,ih=im.naturalHeight,z=Math.max(W/iw,H/ih),op=getComputedStyle(im).objectPosition.split(' ').map(function(x){return parseFloat(x)/100}),dw=iw*z,dh=ih*z;
gl.viewport(0,0,W,H);gl.uniform2f(uR,W,H);gl.uniform2f(uZ,dw,dh);gl.uniform2f(uO,(dw-W)*op[0]/dw,(dh-H)*op[1]/dh)}
var vis=true,last=0,t0=0,on=false;
function giro(x){if(!vis||d.hidden){on=false;return}requestAnimationFrame(giro);if(x-last<30)return;t0+=Math.min(x-last,60)/1000;last=x;gl.uniform1f(ut,t0+20);gl.drawArrays(gl.TRIANGLES,0,3)}
function vai(){if(!on&&vis&&!d.hidden){on=true;requestAnimationFrame(giro)}}
var mo=new Image();mo.onload=function(){(im.decode?im.decode():Promise.resolve()).then(function(){tex(0,im);tex(1,mo);im.after(cv);mis();addEventListener('resize',mis);
cv.addEventListener('webglcontextlost',function(){vis=false;cv.remove()});
if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting&&cv.isConnected;vai()}).observe(s);d.addEventListener('visibilitychange',vai);vai();setTimeout(function(){cv.classList.add('ok')},80)}).catch(function(){})};mo.src='/img/x/etna-notte-moto.png'})();

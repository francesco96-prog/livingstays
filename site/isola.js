/* La Sicilia in rilievo: una sola immagine di dati, luce e ombre calcolate dal vivo. La luce segue il sole della pagina. */
(function(){var F='precision highp float;varying vec2 p;uniform sampler2D T;uniform vec3 L,SC,AC,RC;uniform float t,N,M,R,A;uniform vec2 px;'+
'float g(vec2 u,float i,float j){u=clamp(u,.001,.999);return texture2D(T,vec2((u.x+i)/3.,(u.y+j)/2.)).r;}'+
'float H(vec2 u){float h=g(u,0.,0.);return h*h;}'+
'void main(){vec2 u=p;float c=g(u,0.,1.)*255.-128.;float f=max(abs(dFdx(c)),abs(dFdy(c)));float land=smoothstep(-1.6,1.6,c/max(f/3.,1.));'+
'vec3 col=vec3(0.);float al=0.;'+
/* mare: onde che lasciano la costa, ombra dell isola */
'float dk=max(-c,0.)/1.1;vec2 q=abs(u-.5);float vi=1.-smoothstep(.40,.49,max(q.x,q.y));float w=sin(dk*.36-t*.8+sin(u.x*21.+t*.2)*.5+sin(u.y*17.)*.5);float ri=smoothstep(.80,1.,w)*exp(-dk/38.)*vi;float sch=exp(-dk/5.);'+
'float om=smoothstep(-10.,10.,g(u-L.xy*vec2(1.,A)*.013,0.,1.)*255.-128.)*.34*(1.-N*.4)*vi;'+
'vec3 sc=mix(vec3(.02,.09,.12),RC,clamp((ri*.55+sch*.5)/(ri*.55+sch*.5+om+.001),0.,1.));float sa=clamp(ri*.55+sch*.5+om,0.,1.);'+
/* terra */
'float hq=g(u,0.,0.),h=hq*hq*3300.;vec2 nn=vec2(g(u,1.,0.),g(u,2.,0.))*2.-1.;nn*=M;vec3 n=vec3(nn,sqrt(max(.05,1.-dot(nn,nn))));'+
'float e=smoothstep(.105,.0,distance(u*vec2(A,1.),vec2(.7323*A,.4437)));'+
'vec3 c0=vec3(.80,.755,.60),c1=vec3(.655,.675,.475),c2=vec3(.70,.60,.425),c3=vec3(.565,.43,.315),c4=vec3(.27,.215,.20);'+
'vec3 b=mix(c0,c1,smoothstep(10.,380.,h));b=mix(b,c2,smoothstep(330.,850.,h));b=mix(b,c3,smoothstep(850.,1650.,h));b=mix(b,c4,smoothstep(.15,.75,e)*smoothstep(1100.,1900.,h));b=mix(b,vec3(.97,.97,.96),smoothstep(1950.,2350.,h-n.y*420.+140.*sin(u.x*900.)*sin(u.y*700.))*smoothstep(.45,.8,e));'+
'float s=1.;float hh=H(u)*M;for(int i=1;i<22;i++){float k=float(i)*.0042;float d=H(u+L.xy*vec2(1.,A)*k)*M-hh-k*L.z*2.6;s=min(s,1.-smoothstep(.0,.05,d));}'+
'float di=max(dot(n,normalize(L)),0.);float z=normalize(L).z;float li=pow(di/z,1.35);'+
'b*=AC+SC*li*(.55+.45*s);'+
/* curve di livello ogni 250 metri */
'float cu=h/250.;float fc=max(fwidth(cu),.0001);float ln=1.-smoothstep(.4,1.3,abs(fract(cu+.5)-.5)/fc);b*=1.-ln*.15*(1.-N)*smoothstep(180.,300.,h);b+=ln*.05*N;'+
'b=mix(b,b*1.12+.03,smoothstep(9.,0.,c)*(1.-N));'+
/* luci delle citta, lava */
'b=mix(b,dot(b,vec3(.33))*vec3(.74,.95,1.2),.55*N);float lu=g(u,1.,1.);vec2 gu=u*vec2(540.,403.)+vec2(sin(u.y*300.)*.7,sin(u.x*340.)*.7);vec2 ce=floor(gu),cf=fract(gu)-.5;float tr=fract(sin(dot(ce,vec2(12.9,78.2)))*43758.5);float pu=smoothstep(.55,.1,length(cf))*step(.38,tr);b+=(vec3(1.,.70,.34)*pow(lu,1.6)*.30+vec3(1.,.84,.55)*pu*smoothstep(.12,.7,lu)*(.8+.2*sin(t*1.6+tr*40.)))*N;'+
'float la=smoothstep(.011,.0,distance(u*vec2(A,1.),vec2(.7323*A,.4437)));b+=vec3(1.,.32,.08)*la*(.85+.25*sin(t*1.7))*(.55+.8*N);b+=vec3(1.,.3,.08)*e*e*N*.35;'+
'float rv=smoothstep(0.,.12,R*1.25-(1.-u.x)*1.1);land*=rv;'+
'col=mix(sc*sa,b,land);al=mix(sa*rv,1.,land);gl_FragColor=vec4(land>0.?mix(sc*sa*rv,b,land):sc*sa*rv,al);}';
var P=[{L:[.62,-.42,.62],S:[.74,.54,.43],A:[.42,.42,.50],R:[1,1,1],N:0},{L:[-.42,-.50,.95],S:[.66,.62,.54],A:[.40,.43,.46],R:[1,1,1],N:0},{L:[-.78,-.28,.50],S:[.86,.52,.28],A:[.38,.32,.36],R:[1,.95,.85],N:0},{L:[-.40,-.55,.85],S:[.40,.49,.62],A:[.20,.26,.35],R:[.45,.72,.8],N:1}];
window.lsIsola=function(bx,fermo){var c=document.createElement('canvas'),g=c.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false});c.className='isl-g';c.setAttribute('aria-hidden','true');
var ko=function(){var i=new Image;i.src='/img/isola-ferma.webp';i.alt='';i.className='isl-g';c.remove();bx.insertBefore(i,bx.firstChild);return null};
if(!g||!g.getExtension('OES_standard_derivatives')||g.getParameter(g.MAX_TEXTURE_SIZE)<3840)return ko();
var sh=function(t,s){var o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.log(g.getShaderInfoLog(o));return o},pr=g.createProgram();
g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 a;varying vec2 p;uniform vec4 B;void main(){p=vec2(a.x,1.-a.y)*B.xy+B.zw;gl_Position=vec4(a*2.-1.,0.,1.);}'));g.attachShader(pr,sh(g.FRAGMENT_SHADER,'#extension GL_OES_standard_derivatives : enable\n'+F));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return ko();g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);var a=g.getAttribLocation(pr,'a');g.enableVertexAttribArray(a);g.vertexAttribPointer(a,2,g.FLOAT,false,0,0);
var U=function(n){return g.getUniformLocation(pr,n)},u={L:U('L'),SC:U('SC'),AC:U('AC'),RC:U('RC'),t:U('t'),N:U('N'),M:U('M'),R:U('R')},ok=false,im=new Image,S=null,mx=0,my=0,cx=0,cy=0,r0=fermo?1:0,m0=fermo?1:0,ul=0;
g.uniform1f(U('A'),1.3417);g.uniform4f(U('B'),1,1,0,0);bx.insertBefore(c,bx.firstChild);
im.onload=function(){g.bindTexture(g.TEXTURE_2D,g.createTexture());g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.LUMINANCE,g.LUMINANCE,g.UNSIGNED_BYTE,im);[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(function(z){g.texParameteri(g.TEXTURE_2D,z[0],z[1])});ok=true;dis(performance.now())};im.src='/img/isola.webp';
var qual=function(){var s=document.documentElement.dataset.sole;return P[s===undefined?1:+s]||P[1]};
var mis=function(){var k=Math.min(devicePixelRatio||1,innerWidth<900?2:1.5);c.width=Math.round(bx.clientWidth*1.24*k);c.height=Math.round(bx.clientHeight*1.24*k);g.viewport(0,0,c.width,c.height);dis(performance.now())};
var dis=function(t){if(!ok)return;var z=qual(),dt=Math.min(.1,(t-ul)/1000);ul=t;if(!S)S=JSON.parse(JSON.stringify(z));var k=fermo?1:1-Math.pow(.18,dt);['L','S','A','R'].forEach(function(n){for(var i=0;i<3;i++)S[n][i]+=(z[n][i]-S[n][i])*k});S.N+=(z.N-S.N)*k;cx+=(mx-cx)*.07;cy+=(my-cy)*.07;if(!fermo){r0=Math.min(1,r0+dt/1.5);m0=Math.min(1,Math.max(0,m0+(r0>.35?dt/1.7:0)))}
var e=1-Math.pow(1-m0,3);g.uniform3f(u.L,S.L[0]+cx*.55,S.L[1]+cy*.4,S.L[2]);g.uniform3fv(u.SC,S.S);g.uniform3fv(u.AC,S.A);g.uniform3fv(u.RC,S.R);g.uniform1f(u.t,fermo?2:t/1000%3600);g.uniform1f(u.N,S.N);g.uniform1f(u.M,e);g.uniform1f(u.R,r0);g.drawArrays(g.TRIANGLE_STRIP,0,4)};
c.addEventListener('webglcontextlost',function(e){e.preventDefault();ok=false;ko()});mis();addEventListener('resize',mis);if(fermo)new MutationObserver(function(){dis(performance.now())}).observe(document.documentElement,{attributes:true,attributeFilter:['data-sole']});
return{dis:dis,luce:function(x,y){mx=x;my=y}}}})();

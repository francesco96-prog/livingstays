"""Video della piattaforma in Proprietari (14 s, senza audio, dati di esempio), uno per lingua.
Uso: python3 tools/pagine/video.py [prova|lingua ...]  -> site/video/piattaforma-<lingua>.mp4 + .webp. Serve Playwright e ffmpeg."""
import os,re,sys,subprocess,json
sys.dont_write_bytecode=True
Q=os.path.dirname(os.path.abspath(__file__));S=os.path.join(Q,'..','..','site')
from testi import T,VID,LS
g=open(os.path.join(Q,'genera.py'),encoding='utf-8').read()
ns={};exec(g[g.index('# Sicilia: costa'):g.index('PIN=')],ns);COSTA=ns['costa']()
W,H,FPS,DUR=900,1000,30,14
def html(l):
    t=T[l];m=t['mk'];n,dr,me,_,_=VID[l];mi=[x[0] for x in t['mi']]
    gg=''.join(f'<i>{x}</i>' for x in m[5])+''.join(f'<b data-g="{i}">{i+1}</b>' for i in range(28))
    ospiti=[('A','Anna',3,'Airbnb','#d6345a'),('M','Marc',5,'Booking','#12479a'),('J','Julia',2,dr,'#b8892b'),('L','Luca',4,'Airbnb','#d6345a')]
    ar=''.join(f'<div class="ar"><em style="background:{c}">{i}</em><span><b>{o}</b>{k} {n} · {p}</span><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></div>' for i,o,k,p,c in ospiti)
    ba=''.join(f'<div><i data-h="{h}"></i><small>{x}</small></div>' for h,x in zip([30,34,46,60,70,84,96,100,82,62,36,44],me))
    ri=''.join(f'<div class="ri"><span style="width:{w}%"></span><u style="width:{v}%"></u><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></div>' for w,v in [(46,16),(34,12),(52,14),(40,18),(30,13)])
    ic=['<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>','<circle cx="12" cy="8" r="4"/><path d="M4 21c1-6 15-6 16 0"/>','<path d="M4 20V4M4 20h16M8 16v-4M12 16V8M16 16v-6"/>','<path d="M6 3h9l4 4v14H6zM9 12h7M9 16h5"/>']
    tab=''.join(f'<svg class="tb" viewBox="0 0 24 24">{x}</svg>' for x in ic)
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:C;src:url(/fonts/cormorant-garamond.woff2);font-weight:300 700}}@font-face{{font-family:J;src:url(/fonts/jost.woff2);font-weight:300 700}}
*{{box-sizing:border-box;margin:0;font-style:normal}}body{{width:{W}px;height:{H}px;overflow:hidden;background:linear-gradient(160deg,#235461,#122b32);font-family:J;color:#2b1f16;position:relative}}
.si{{position:absolute;width:1080px;left:-100px;top:150px}}.si path{{fill:#d9bd86;opacity:.2}}
.f{{position:absolute;left:195px;top:62px;width:510px;height:1010px;border-radius:66px;background:#1c140e;padding:15px;box-shadow:0 50px 90px rgba(0,0,0,.45)}}.d{{position:relative;width:100%;height:100%;border-radius:52px;background:#fbf8f2;overflow:hidden}}
.k{{position:absolute;left:50%;top:14px;width:118px;height:27px;margin-left:-59px;border-radius:20px;background:#1c140e;z-index:5}}
.hd{{position:absolute;left:32px;right:32px;top:62px;display:flex;justify-content:space-between;align-items:center;font:500 25px J;color:#6d5a48}}.hd small{{font-size:19px;padding:3px 15px;border-radius:30px;background:#f0e6d5}}
.s{{position:absolute;left:0;top:112px;width:480px;height:690px;padding:0 32px}}h1{{font:600 50px C;margin-bottom:24px}}
.g{{display:grid;grid-template-columns:repeat(7,1fr);gap:9px;text-align:center}}.g i{{font-size:18px;color:#8b7a68}}.g b{{font-weight:400;font-size:22px;line-height:58px;border-radius:14px;background:#fff}}
.lg{{margin-top:30px}}.lg p{{font-size:21px;color:#6d5a48;margin-bottom:12px}}.lg div{{height:20px;border-radius:20px;background:#eadfcb;overflow:hidden}}.lg div i{{display:block;height:100%;background:#b8892b;border-radius:20px}}
.ar{{display:flex;align-items:center;gap:19px;background:#fff;border-radius:24px;padding:20px;margin-bottom:17px;box-shadow:0 8px 24px rgba(43,31,22,.07)}}.ar em{{width:64px;height:64px;border-radius:50%;color:#fff;display:grid;place-items:center;font:500 28px J}}.ar span{{flex:1;font-size:22px;color:#6d5a48}}.ar b{{display:block;font:600 30px C;color:#2b1f16}}
.ar svg,.ri svg{{width:40px;height:40px;padding:8px;border-radius:50%;background:#2f7d4b;fill:none;stroke:#fff;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}}
.ba{{display:flex;gap:10px;height:400px;align-items:flex-end;background:#fff;border-radius:28px;padding:26px 20px 14px;box-shadow:0 8px 24px rgba(43,31,22,.07)}}.ba div{{flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;text-align:center}}.ba i{{border-radius:8px 8px 3px 3px;background:linear-gradient(#cda24a,#b8892b)}}.ba small{{font-size:17px;color:#8b7a68;margin-top:8px}}
.nx{{display:flex;gap:16px;margin-top:22px}}.nx div{{flex:1;height:112px;border-radius:24px;background:#16323a;padding:24px}}.nx div:last-child{{background:#eadfcb}}.nx span{{display:block;height:13px;border-radius:9px;background:rgba(255,255,255,.35);width:46%}}.nx u{{display:block;height:26px;border-radius:9px;background:#e2c98f;width:80%;margin-top:14px}}.nx div:last-child span{{background:#cdbb9a}}.nx div:last-child u{{background:#b8892b}}
.fo{{background:#fff;border-radius:28px;padding:34px 28px;box-shadow:0 8px 24px rgba(43,31,22,.07);height:560px;position:relative}}.fo>b{{font:600 34px C;display:block;margin-bottom:26px}}.ri{{display:flex;align-items:center;gap:14px;padding:15px 0;border-top:1.5px solid #efe6d8}}.ri span{{height:14px;border-radius:9px;background:#ddd0ba}}.ri u{{height:14px;border-radius:9px;background:#b8892b;margin-left:auto}}.ri svg{{width:34px;height:34px;padding:7px}}
.n{{position:absolute;left:18px;right:18px;top:46px;z-index:4;background:#fff;border-radius:26px;padding:12px 18px;display:flex;gap:18px;align-items:center;font:500 25px J;box-shadow:0 18px 44px rgba(43,31,22,.24)}}.n svg{{width:54px;height:54px;padding:12px;border-radius:16px;background:#f0e6d5;fill:none;stroke:#8c6517;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
.t{{position:absolute;left:0;right:0;bottom:62px;height:104px;background:#fff;display:flex;justify-content:space-around;align-items:center;padding:0 20px;box-shadow:0 -6px 24px rgba(43,31,22,.07);z-index:3}}.tb{{width:62px;height:62px;padding:14px;border-radius:20px;fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}}
.di{{position:absolute;width:74px;height:74px;margin:-37px;border-radius:50%;background:rgba(28,20,14,.3);border:3px solid rgba(255,255,255,.8);z-index:9}}</style>
<svg class="si" viewBox="-14 -10 750 500"><path d="{COSTA}"/></svg>
<div class="f"><div class="d"><div class="k"></div><div class="hd"><span>{m[0]}</span><small>{m[1]}</small></div>
<div class="s"><h1>{mi[0]}</h1><div class="g">{gg}</div><div class="lg"><p>{m[6]}</p><div><i></i></div></div></div>
<div class="s"><h1>{mi[1]}</h1>{ar}</div><div class="s"><h1>{mi[2]}</h1><div class="ba">{ba}</div><div class="nx"><div><span></span><u></u></div><div><span></span><u></u></div></div></div>
<div class="s"><div class="fo"><b>{m[4]}</b>{ri}</div></div>
<div class="n"><svg viewBox="0 0 24 24">{ic[0]}</svg>{m[2]}</div><div class="t">{tab}</div><div class="di"></div></div></div>
<script>
const $=q=>[...document.querySelectorAll(q)],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),E=x=>1-Math.pow(1-cl(x),3),IO=x=>(x=cl(x),x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2),bk=x=>{{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const Z=[0,3.9,7.1,10.5,13.4],V=.55,s=$('.s'),tb=$('.tb'),P=[[2,3,4],[8,9,10,11],[19,20,21,22,23],[12,13,14]];
window.R=t=>{{let c=0;for(let i=1;i<4;i++)if(t>=Z[i])c=i;const back=t>=Z[4];
s.forEach((e,i)=>{{let x=(i-c)*480;if(c>0&&!back)x+=(1-IO((t-Z[c])/V))*480;if(back){{const k=IO((t-Z[4])/V);x=i==3?-480*k:i==0?480*(1-k):960}}e.style.transform=`translateX(${{x}}px)`;e.style.visibility=Math.abs(x)<480?'visible':'hidden'}});
const a=back?(t-Z[4]>.25?0:3):c;tb.forEach((e,i)=>{{e.style.background=i==a?'#1c140e':'transparent';e.style.stroke=i==a?'#e2c98f':'#a08f7c'}});
const u=back?0:t;$('.g b').forEach((e,i)=>{{let k=0;P.forEach((p,j)=>{{const q=p.indexOf(i);if(q>=0)k=E((u-(.35+(j==3?2.05:j*.42)+q*.08))/.3)}});e.style.background=k?`color-mix(in srgb,#b8892b ${{k*100}}%,#fff)`:'#fff';e.style.color=k>.5?'#fff':'#2b1f16';e.style.transform=`scale(${{k>0&&k<1?1+.1*Math.sin(k*3.14):1}})`}});
$('.lg i')[0].style.width=(E((u-.4)/1.5)*44+E((u-2.1)/.6)*11)+'%';
const nv=E((u-1.75)/.4)-E((u-3.45)/.35);$('.n')[0].style.transform=`translateY(${{-170+170*nv}}px)`;$('.n')[0].style.opacity=nv;
$('.ar').forEach((e,i)=>{{const k=E((t-Z[1]-.3-i*.2)/.5);e.style.opacity=k;e.style.transform=`translateY(${{60*(1-k)}}px)`;e.querySelector('svg').style.transform=`scale(${{bk((t-Z[1]-1-i*.28)/.35)}})`}});
$('.ba i').forEach((e,i)=>{{e.style.height=E((t-Z[2]-.35-i*.07)/.75)*e.dataset.h*.88+'%'}});$('.nx u').forEach((e,i)=>e.style.width=E((t-Z[2]-1.2-i*.2)/.6)*(i?58:82)+'%');
$('.ri').forEach((e,i)=>{{const k=E((t-Z[3]-.3-i*.17)/.4);e.style.opacity=k;e.querySelector('svg').style.transform=`scale(${{bk((t-Z[3]-.75-i*.2)/.3)}})`}});
let o=0,x=0;for(let i=1;i<=4;i++){{const d=t-(Z[i]-.12);if(d>-.45&&d<.3){{o=Math.min(cl((d+.45)/.25),cl((.3-d)/.25));x=i%4;var pr=1-.22*Math.max(0,1-Math.abs(d)/.13)}}}}
const f=$('.di')[0];f.style.opacity=o;const q=tb[x].getBoundingClientRect(),o0=$('.d')[0].getBoundingClientRect();f.style.left=q.left-o0.left+38+'px';f.style.top=q.top-o0.top+44+'px';f.style.transform=`scale(${{o?pr:1}})`}};R(0)</script>'''
if __name__=='__main__':
    from playwright.sync_api import sync_playwright as PW
    a=sys.argv[1:];prova='prova' in a;LL=[x for x in a if x in LS] or (['it'] if prova else LS);D=os.path.join(S,'video')
    with PW() as pw:
        b=pw.chromium.launch()
        for l in LL:
            tmp=os.path.join(S,f'_v_{l}.html');open(tmp,'w',encoding='utf-8').write(html(l))
            import http.server,threading,functools
            class Q0(http.server.SimpleHTTPRequestHandler):
                def log_message(self,*a):pass
            sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q0,directory=S));threading.Thread(target=sv.serve_forever,daemon=True).start()
            pg=b.new_page(viewport={'width':W,'height':H});pg.on('pageerror',lambda e:print('ERR',e));pg.goto(f'http://127.0.0.1:{sv.server_port}/_v_{l}.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
            if prova:
                for t in (.9,2.8,3.85,5.6,9.4,12.6): pg.evaluate(f'R({t})');pg.screenshot(path=f'/tmp/w/vf_{l}_{t}.png')
            else:
                out=os.path.join(D,f'piattaforma-{l}.mp4');part=out[:-4]+'.part.mp4'
                ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-c:v','libx264','-crf','24','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',part],stdin=subprocess.PIPE)
                for i in range(FPS*DUR): pg.evaluate(f'R({i/FPS})');ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
                ff.stdin.close();assert ff.wait()==0;os.replace(part,out)
                pg.evaluate('R(3.2)');from PIL import Image;import io;Image.open(io.BytesIO(pg.screenshot())).save(out[:-3]+'webp',quality=82);print(l,os.path.getsize(out)//1024,'KB')
            pg.close();sv.shutdown();os.remove(tmp)

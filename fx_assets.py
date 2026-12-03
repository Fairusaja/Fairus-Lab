"""Aset tampilan (dibuat otomatis dari dev/fx.css dan dev/fx.js oleh dev/build.py)."""

FX_CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Gabarito:wght@500..900&family=Instrument+Sans:wght@400..700&family=Plus+Jakarta+Sans:wght@400..800&family=Sora:wght@500..800&display=swap');

/* ---------- variabel: peran warna, bukan nama warna ---------- */
:root{
  --font-h:'Gabarito','Instrument Sans',sans-serif;--font-b:'Instrument Sans',system-ui,sans-serif;--r:18px;
  --soft:none;--soft-hv:none;--glass:var(--surface);--glass-bd:var(--bd);
  --paper:#F3F6FB;--fg:#0F1B3D;--muted:#55627F;--surface:#fff;--surface2:#E4EBFA;
  --bd:#0F1B3D;--sh:#0F1B3D;--line:#C9D4EE;--ink:#0F1B3D;--mark:#FFE14D;
  --acc:#2447F5;--acc-ui:var(--acc);--acc-soft:color-mix(in srgb,var(--acc) 15%,var(--surface));
  --prim:var(--acc);--prim-fg:#fff;--sym:rgba(36,71,245,.22);
  --good:#0A9B6B;--bad:#E03131;--warn:#E8890C;
  --bgimg:linear-gradient(rgba(36,71,245,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(36,71,245,.07) 1px,transparent 1px);
  --bgsize:32px 32px;
}
html[data-fxbg="ruled"]{
  --paper:#FDFCF6;
  --bgimg:linear-gradient(90deg,transparent 78px,rgba(224,49,49,.42) 78px,rgba(224,49,49,.42) 80px,transparent 80px),
          repeating-linear-gradient(to bottom,transparent 0,transparent 31px,rgba(36,71,245,.2) 31px,rgba(36,71,245,.2) 32px);
  --bgsize:auto;
}
html[data-fxbg="dots"]{--paper:#F7F8FC;--bgimg:radial-gradient(rgba(15,27,61,.24) 1.5px,transparent 1.8px);--bgsize:24px 24px}
html[data-fxbg="blueprint"]{
  --paper:#1640A8;--fg:#F2F6FF;--muted:#BCCBF5;--surface:#0F2D7E;--surface2:#0B2468;
  --bd:#D6E4FF;--sh:#081A55;--line:#3A5FC8;--acc-ui:color-mix(in srgb,var(--acc) 45%,#fff);
  --prim:var(--mark);--prim-fg:#0F1B3D;--sym:rgba(255,255,255,.2);color-scheme:dark;
  --bgimg:linear-gradient(rgba(255,255,255,.26) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.26) 1px,transparent 1px),
          linear-gradient(rgba(255,255,255,.1) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.1) 1px,transparent 1px);
  --bgsize:96px 96px,96px 96px,24px 24px,24px 24px;
}
html[data-fxbg="dark"]{
  --paper:#0D1220;--fg:#E9EEFC;--muted:#9AA9CF;--surface:#161E36;--surface2:#1F2A4A;
  --bd:#8FA8FF;--sh:var(--acc);--line:#2A3760;--acc-ui:color-mix(in srgb,var(--acc) 55%,#fff);
  --prim:var(--mark);--prim-fg:#0F1B3D;--sym:rgba(143,168,255,.2);color-scheme:dark;
  --bgimg:linear-gradient(rgba(143,168,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(143,168,255,.06) 1px,transparent 1px);
  --bgsize:32px 32px;
}

/* ---------- dasar ---------- */
.stApp{
  font-family:var(--font-b);color:var(--fg);
  background-color:var(--paper);background-image:var(--bgimg);background-size:var(--bgsize);background-attachment:fixed;
}
.stApp [data-testid="stAppViewContainer"],.stApp [data-testid="stHeader"]{background:transparent}
.stApp [data-testid="stMain"]{background:transparent;position:relative;z-index:1}
.stApp .block-container{max-width:1120px;padding-top:2.2rem;padding-bottom:6rem;overflow-x:clip}
.stApp h1,.stApp h2,.stApp h3,.fx-title,.fx-card-t{font-family:var(--font-h);letter-spacing:-.02em}
.stApp :is(p,li,label,button,input,textarea,summary,td,th),.stApp [data-testid="stMarkdownContainer"]{font-family:var(--font-b)!important}
.stApp [data-testid="stMarkdownContainer"] :is(p,li,strong,h1,h2,h3,h4),
.stApp [data-testid="stWidgetLabel"] p,.stApp [data-testid="stMetricLabel"] *,.stApp [data-testid="stMetricValue"] *{color:var(--fg)}
.stApp [data-testid="stCaptionContainer"],.stApp [data-testid="stCaptionContainer"] *{color:var(--muted)}
.stApp [data-testid="stAlert"] [data-testid="stMarkdownContainer"] :is(p,li,strong,a,code){color:#0F1B3D}
.stApp [data-testid="stHeader"] :is(button,svg,a){color:var(--fg)}

/* toolbar atas dibersihkan (menu titik tiga tetap ada) */
.stApp [data-testid="stToolbarActions"],.stApp [data-testid="stAppDeployButton"],.stApp .stDeployButton{display:none!important}
/* tombol dan kolom bantu: dipicu skrip, tidak untuk dilihat */
.stApp [class*="st-key-go_"],.stApp [class*="st-key-jump_"],.stApp .st-key-fav_toggle,.stApp .st-key-quiz_timeout,.stApp .st-key-fx_sync{
  position:absolute!important;width:1px;height:1px;overflow:hidden;opacity:0;visibility:hidden;pointer-events:none;margin:0;padding:0}
/* iframe pemuat skrip dan penanda peristiwa */
.stApp [data-testid="stElementContainer"]:has(iframe[height="0"]),.stApp .element-container:has(iframe[height="0"]),
.stApp [data-testid="stElementContainer"]:has(.fx-evts),.stApp .element-container:has(.fx-evts),
.stApp [data-testid="stElementContainer"]:has(.fx-accent),.stApp .element-container:has(.fx-accent){
  position:absolute;width:0;height:0;overflow:hidden;margin:0;padding:0;opacity:0;pointer-events:none}

.lenis.lenis-smooth,.stApp [data-testid="stMain"]{scroll-behavior:auto!important}

/* ---------- lapisan efek (dibuat JS) ---------- */
.fx-doodles{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.fx-nosym .fx-doodles{display:none}
.sym{position:absolute;display:block;font-family:var(--font-h);font-weight:800;line-height:1;color:var(--sym);
  user-select:none;-webkit-user-select:none;animation:fxFloat var(--d,7s) ease-in-out var(--dl,0s) infinite alternate;will-change:transform}
.sym.ol{color:transparent;-webkit-text-stroke:2px var(--sym)}
.sym.hl{color:var(--mark);opacity:.5}
@keyframes fxFloat{from{transform:translate(0,0) rotate(var(--r0,-8deg))}to{transform:translate(var(--dx,14px),var(--dy,26px)) rotate(var(--r1,12deg))}}
.sym.pop{animation:fxPop .3s ease-out forwards}
@keyframes fxPop{to{transform:scale(2.3);opacity:0}}
.sym.back{animation:fxFloat var(--d,7s) ease-in-out var(--dl,0s) infinite alternate,fxIn .6s ease-out}
@keyframes fxIn{from{opacity:0;scale:.3}}
#fx-layer{position:fixed;inset:0;pointer-events:none;z-index:2147482000;overflow:hidden}
.fx-bit{position:absolute;display:block;pointer-events:none;font-family:var(--font-h);font-weight:800;line-height:1}
#fx-wipe{position:fixed;inset:0;z-index:2147483000;pointer-events:none;background:var(--ink);box-shadow:0 -14px 0 var(--mark)}
#fx-prog{position:fixed;top:0;left:0;width:100%;height:4px;background:var(--acc);transform-origin:0 50%;transform:scaleX(0);z-index:2147481000;pointer-events:none}
#fx-cur{position:fixed;left:0;top:0;width:34px;height:34px;margin:-17px 0 0 -17px;border:2px solid var(--bd);border-radius:50%;pointer-events:none;z-index:2147479000;opacity:0;
  transition:width .2s,height .2s,margin .2s,background .2s,opacity .2s}
#fx-cur.hot{width:56px;height:56px;margin:-28px 0 0 -28px;background:rgba(255,225,77,.4)}

/* ---------- dock, pengaturan, pencarian cepat ---------- */
#fx-dock{position:fixed;left:14px;bottom:14px;z-index:2147480000;display:flex;gap:10px}
.fx-dk{width:46px;height:46px;border-radius:50%;border:2px solid var(--bd);background:var(--surface);color:var(--fg);box-shadow:3px 3px 0 var(--sh);
  font-size:1.2rem;line-height:1;cursor:pointer;display:grid;place-items:center;padding:0;transition:transform .15s,box-shadow .15s}
.fx-dk:hover{transform:translate(-1px,-1px);box-shadow:5px 5px 0 var(--sh)}
.fx-dk:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--sh)}
.fx-dk:focus-visible,.fx-opt:focus-visible,.fx-fav:focus-visible,.fx-r:focus-visible,.fx-tr-btn:focus-visible{outline:3px solid var(--acc-ui);outline-offset:3px}
#fx-set{position:fixed;left:14px;bottom:74px;width:min(350px,calc(100vw - 28px));max-height:min(72vh,580px);overflow:auto;z-index:2147480500;
  background:var(--surface);color:var(--fg);border:2px solid var(--bd);border-radius:18px;box-shadow:6px 6px 0 var(--sh);padding:12px 16px 16px;
  font-family:var(--font-b)}
#fx-set[hidden],#fx-search[hidden],#fx-tour[hidden]{display:none}
#fx-set h4{font-family:var(--font-h);font-size:.95rem;margin:.9rem 0 .45rem;color:var(--fg)}
#fx-set h4:first-child{margin-top:.2rem}
.fx-opts{display:flex;flex-wrap:wrap;gap:6px}
.fx-opt{border:2px solid var(--bd);border-radius:999px;padding:.25rem .75rem;font:700 .85rem var(--font-b);background:var(--surface);color:var(--fg);cursor:pointer}
.fx-opt[aria-pressed="true"]{background:var(--prim);color:var(--prim-fg)}
.fx-sw{display:inline-block;width:13px;height:13px;border-radius:4px;border:2px solid currentColor;margin-right:6px;vertical-align:-2px}
.fx-row{display:flex;align-items:center;gap:10px;margin-top:.5rem}
.fx-row input[type=range]{flex:1;accent-color:var(--acc-ui)}
.fx-ov{position:fixed;inset:0;z-index:2147481500;background:rgba(8,14,34,.55);backdrop-filter:blur(3px);display:flex;justify-content:center;align-items:flex-start;padding:10vh 12px 12px}
.fx-ov-box{width:min(580px,100%);background:var(--surface);color:var(--fg);border:2px solid var(--bd);border-radius:20px;box-shadow:8px 8px 0 var(--sh);overflow:hidden;
  font-family:var(--font-b)}
#fx-q{width:100%;border:0;border-bottom:2px solid var(--bd);background:var(--surface2);color:var(--fg);font:600 1.1rem var(--font-b);padding:1rem 1.1rem;outline:none}
#fx-q::placeholder{color:var(--muted)}
#fx-res{list-style:none;margin:0;padding:6px;max-height:min(52vh,420px);overflow:auto}
.fx-r{display:flex;align-items:center;gap:.75rem;padding:.55rem .7rem;border-radius:12px;cursor:pointer;border:2px solid transparent}
.fx-r[aria-selected="true"]{background:var(--acc-soft);border-color:var(--bd)}
.fx-r-t{font-weight:700}.fx-r-d{font-size:.84rem;color:var(--muted)}
.fx-r-tag{margin-left:auto;font-size:.75rem;font-weight:700;padding:.05rem .55rem;border-radius:999px;border:2px solid var(--bd);white-space:nowrap}
.fx-r-none{padding:1rem;color:var(--muted);text-align:center}
.fx-ov-hint{padding:.55rem 1rem;border-top:2px solid var(--line);font-size:.8rem;color:var(--muted)}

/* ---------- maskot ---------- */
#fx-mascot{position:fixed;right:14px;bottom:12px;z-index:2147479500;width:64px;height:68px;cursor:pointer;animation:mcBob 3.2s ease-in-out infinite}
.fx-nomascot #fx-mascot{display:none}
#fx-mascot svg{display:block;width:100%;height:100%;overflow:visible}
.mc-body{fill:var(--acc);stroke:var(--bd);stroke-width:3}
.mc-st{stroke:var(--bd)}.mc-tip{fill:var(--mark);stroke:var(--bd);stroke-width:2.5}
.mc-face{fill:#fff;stroke:var(--bd);stroke-width:2}
.mc-eyes ellipse{fill:#0F1B3D}
.e-idle{transform-origin:32px 32px;animation:mcBlink 4.6s infinite}
.e-ok path,.m-idle,.m-bad{fill:none;stroke:#0F1B3D;stroke-width:2.6;stroke-linecap:round}
.m-ok,.m-wow{fill:#0F1B3D}.tear{fill:#6FB5FF}.ck{fill:#FF9DB5;opacity:.0}
.e-ok,.m-ok,.m-bad,.m-wow,.tear{display:none}
.is-ok .e-idle,.is-ok .m-idle,.is-bad .m-idle,.is-wow .m-idle{display:none}
.is-ok .e-ok,.is-ok .m-ok,.is-bad .m-bad,.is-bad .tear,.is-wow .m-wow{display:inline}
.is-ok .ck{opacity:.9}
.is-ok{animation:mcHop .6s ease-out}
.is-bad{animation:mcSag 1.4s ease-out}
.is-wow{animation:mcHop .45s ease-out}
.mc-bubble{position:absolute;right:6px;bottom:76px;max-width:210px;width:max-content;background:var(--surface);color:var(--fg);border:2px solid var(--bd);border-radius:14px 14px 4px 14px;
  box-shadow:3px 3px 0 var(--sh);padding:.35rem .7rem;font:700 .85rem var(--font-b);opacity:0;transform:translateY(6px) scale(.96);pointer-events:none;transition:opacity .2s,transform .2s}
.talk .mc-bubble{opacity:1;transform:none}
@keyframes mcBob{50%{transform:translateY(-4px)}}
@keyframes mcBlink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes mcHop{30%{transform:translateY(-18px) rotate(-5deg)}60%{transform:translateY(0) rotate(4deg)}}
@keyframes mcSag{15%{transform:rotate(-6deg) translateY(4px)}30%{transform:rotate(5deg) translateY(4px)}50%,100%{transform:translateY(3px)}}

/* ---------- tur ---------- */
#fx-tour{position:fixed;inset:0;z-index:2147482500}
.tr-hole{position:fixed;border-radius:18px;box-shadow:0 0 0 9999px rgba(8,14,34,.66);border:3px solid var(--mark);pointer-events:none;transition:all .3s ease}
.tr-card{position:fixed;width:min(330px,calc(100vw - 24px));background:var(--surface);color:var(--fg);border:2px solid var(--bd);border-radius:18px;box-shadow:6px 6px 0 var(--sh);
  padding:14px 16px;font-family:var(--font-b)}
.tr-card h4{margin:0 0 .3rem;font:800 1.15rem var(--font-h);color:var(--fg)}
.tr-card p{margin:0 0 .8rem;line-height:1.45;color:var(--fg)}
.tr-foot{display:flex;align-items:center;gap:8px}.tr-n{margin-right:auto;color:var(--muted);font-weight:700;font-size:.85rem}
.fx-tr-btn{border:2px solid var(--bd);border-radius:999px;padding:.3rem .9rem;font:700 .9rem var(--font-b);background:var(--surface);color:var(--fg);cursor:pointer}
.fx-tr-btn.go{background:var(--prim);color:var(--prim-fg)}

/* ---------- judul per kata ---------- */
@keyframes fxShow{to{opacity:1}}
.fx-title{font-weight:800;line-height:1.04;margin:.3rem 0 1rem;color:var(--fg)}
.fx-h1{font-size:clamp(2rem,4.8vw,3.2rem)}
.fx-h2{font-size:clamp(1.55rem,3.2vw,2.2rem);margin-top:2rem}
.fx-title .w{display:inline-block;overflow:hidden;vertical-align:top;padding:.08em .03em .16em;margin:-.08em .24em -.16em 0}
.fx-title .wi{display:inline-block;opacity:0;animation:fxShow 0s linear 3s forwards}

/* ---------- hero ---------- */
.stApp .hero{
  position:relative;overflow:hidden;border-radius:32px;margin:0 10px 1.8rem 0;
  padding:clamp(1.6rem,4.5vw,3.4rem);min-height:min(66vh,520px);display:flex;align-items:center;
  background-color:var(--ink);color:#fff;border:2px solid var(--bd);box-shadow:10px 10px 0 var(--acc);
  background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);
  background-size:32px 32px;
}
.stApp .hero .hero-inner{position:relative;z-index:2;max-width:760px}
.stApp .hero .fx-title{color:#fff;font-weight:900;line-height:.98;font-size:clamp(2.7rem,8.5vw,5.6rem);margin:0 0 1.1rem}
.stApp .hero p{color:#C9D4EE;font-size:1.12rem;line-height:1.55;max-width:32rem;margin:0 0 .8rem}
.stApp .hero .hero-line{font-family:var(--font-h)!important;font-weight:700;font-size:1.35rem;color:#fff;margin:0 0 1.3rem}
.hero-logo{display:inline-grid;place-items:center;width:58px;height:58px;font-size:1.8rem;border-radius:16px;background:var(--mark);border:2px solid #fff;
  box-shadow:4px 4px 0 var(--acc);margin:0 0 1.1rem;cursor:pointer;user-select:none;-webkit-user-select:none;transform:rotate(-5deg)}
.rot{display:inline-grid;overflow:hidden;vertical-align:bottom;padding-bottom:.18em}
.rot b{grid-area:1/1;color:var(--mark);font-weight:800;white-space:nowrap}
.rot b:not(:first-child){opacity:0}
.stApp .hero .hero-hint{display:inline-block;font-weight:600;font-size:.92rem;color:var(--mark)}
.hero-shape{position:absolute;z-index:1}
.hero-shape.s1{width:clamp(90px,16vw,170px);aspect-ratio:1;border-radius:50%;background:var(--mark);right:7%;top:12%}
.hero-shape.s2{width:clamp(80px,14vw,150px);aspect-ratio:1;background:var(--acc);clip-path:polygon(50% 0,100% 100%,0 100%);right:22%;bottom:9%}
.hero-shape.s3{width:clamp(60px,10vw,110px);aspect-ratio:1;border:4px solid #fff;border-radius:6px;transform:rotate(14deg);right:3%;bottom:14%}

/* ---------- marquee ---------- */
.fx-marquee{overflow:hidden;margin:.4rem 10px 2rem 0;border:2px solid var(--bd);border-radius:14px;background:var(--mark);transform:rotate(-1deg);box-shadow:4px 4px 0 var(--sh)}
.fx-track{display:flex;width:max-content;gap:2.2rem;padding:.7rem 1.1rem;animation:fxMarq 38s linear infinite}
.fx-marquee:hover .fx-track{animation-play-state:paused}
.fx-track span{font-family:var(--font-h);font-weight:800;font-size:1.1rem;color:#0F1B3D;white-space:nowrap}
@keyframes fxMarq{to{transform:translateX(-50%)}}

/* ---------- kartu tool ---------- */
.fx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:1.2rem;margin:.6rem 8px 1.2rem 0}
.fx-card{
  --ca:var(--acc);
  position:relative;border-radius:18px;background:var(--surface);color:var(--fg);cursor:pointer;
  border:2px solid var(--bd);box-shadow:5px 5px 0 var(--sh);
  transition:box-shadow .25s ease;outline:none;
}
.fx-card::before{content:'';position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .25s;
  background:radial-gradient(240px circle at var(--mx,50%) var(--my,50%),color-mix(in srgb,var(--ca) 20%,transparent),transparent 65%)}
.fx-card:hover,.fx-card:focus-visible{box-shadow:9px 9px 0 var(--ca)}
.fx-card:hover::before{opacity:1}
.fx-card-in{position:relative;z-index:1;padding:1.1rem 1.1rem 1.25rem;transform:perspective(700px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .25s ease-out}
.fx-ic{width:44px;height:44px;display:grid;place-items:center;font-family:var(--font-h);font-size:1.3rem;font-weight:800;
  border-radius:12px;background:color-mix(in srgb,var(--ca) 20%,var(--surface));border:2px solid var(--bd);margin-bottom:.85rem;transition:transform .3s}
.fx-card:hover .fx-ic{transform:rotate(-10deg) scale(1.12)}
.fx-card-t{font-weight:800;font-size:1.15rem;margin-bottom:.3rem;color:var(--fg)}
.fx-card-d{color:var(--muted);font-size:.93rem;line-height:1.45;min-height:2.8em}
.fx-tag{display:inline-flex;align-items:center;gap:.35rem;font-size:.78rem;font-weight:700;color:var(--fg);margin-top:.7rem}
.fx-tag::before{content:'';width:.7rem;height:.7rem;border-radius:50%;background:var(--ca);border:2px solid var(--bd)}
.fx-open{display:inline-block;margin:.8rem 0 0 .6rem;font-weight:700;font-size:.85rem;padding:.2rem .7rem;border:2px solid var(--bd);border-radius:999px;
  background:var(--paper);color:var(--fg);transition:background .2s,transform .2s}
.fx-card:hover .fx-open{background:var(--mark);color:#0F1B3D;transform:translateX(4px)}
.fx-star{position:absolute;top:.7rem;right:.8rem;z-index:2;font-size:1.15rem;line-height:1;color:var(--mark);-webkit-text-stroke:1.5px var(--bd)}

.stApp [data-testid="stMetric"]{
  background:var(--surface);border:2px solid var(--bd);border-radius:14px;padding:12px 16px;box-shadow:4px 4px 0 var(--sh);
}
.stApp [data-testid="stMetricValue"]{font-family:var(--font-h);font-weight:800}
.fx-ready .fx-title .wi{animation:none}
.fxr{opacity:0}
.fx-foot{margin:2.5rem 0 0;text-align:center;color:var(--muted);font-size:.9rem}

/* ---------- header halaman tool ---------- */
.tool-head{display:flex;gap:1rem;align-items:center;margin:.4rem 0 1.4rem}
.tool-ic{flex:none;width:64px;height:64px;display:grid;place-items:center;font-size:2rem;border-radius:18px;background:color-mix(in srgb,var(--acc) 24%,var(--surface));
  border:2px solid var(--bd);box-shadow:4px 4px 0 var(--acc);transform:rotate(-4deg);animation:fxWob .8s cubic-bezier(.2,1.5,.4,1) both;user-select:none;-webkit-user-select:none;cursor:pointer}
@keyframes fxWob{from{transform:rotate(-30deg) scale(.3);opacity:0}}
.tool-tx{flex:1;min-width:0}
.tool-tx .fx-title{margin:0 0 .25rem}
.stApp .tool-head .tool-d{margin:0;color:var(--muted);font-size:1rem}
.fx-fav{flex:none;align-self:flex-start;display:inline-flex;align-items:center;gap:.35rem;border:2px solid var(--bd);border-radius:999px;padding:.2rem .8rem;font-weight:700;font-size:.88rem;
  background:var(--surface);color:var(--fg);cursor:pointer;box-shadow:2px 2px 0 var(--sh);user-select:none;-webkit-user-select:none}
.fx-fav[aria-pressed="true"]{background:var(--mark);color:#0F1B3D}
.stApp .st-key-back_home button{border-radius:999px;padding:.2rem .9rem}

/* ---------- tombol, input, tab, hasil ---------- */
.stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"])>button,.stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button{
  border-radius:999px;font-weight:700;border:2px solid var(--bd);box-shadow:3px 3px 0 var(--sh);background:var(--surface);color:var(--fg);
  transition:transform .15s,box-shadow .15s,background .2s}
.stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button:hover{transform:translate(-1px,-1px);box-shadow:5px 5px 0 var(--sh);border-color:var(--bd)}
.stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--sh)}
.stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button:disabled{opacity:.5;box-shadow:none}
.stApp button[data-testid="stBaseButton-primary"],.stApp button[data-testid="stBaseButton-primaryFormSubmit"]{background:var(--prim)!important;color:var(--prim-fg)}
.stApp button[data-testid="stBaseButton-primary"] :is(p,span),.stApp button[data-testid="stBaseButton-primaryFormSubmit"] :is(p,span){color:var(--prim-fg)!important}
.stApp [data-testid="stButtonGroup"] button{border-radius:999px;border:2px solid var(--bd);font-weight:700;background:var(--surface);color:var(--fg);transition:background .2s,transform .15s}
.stApp [data-testid="stButtonGroup"] button:hover{background:var(--mark);color:#0F1B3D;transform:translateY(-2px)}
.stApp [data-testid="stBaseButton-pillsActive"],.stApp [data-testid="stBaseButton-pillsActive"] :is(p,span){background:var(--fg);color:var(--paper)}
.stApp :is(input,textarea){color:var(--fg)!important;-webkit-text-fill-color:var(--fg)}
.stApp ::placeholder{color:var(--muted)!important;opacity:1;-webkit-text-fill-color:var(--muted)}
.stApp div[data-baseweb="input"],.stApp div[data-baseweb="base-input"],.stApp div[data-baseweb="textarea"],.stApp div[data-baseweb="select"]>div{
  background-color:var(--surface2)!important;border-radius:12px;transition:box-shadow .2s,border-color .2s}
.stApp div[data-baseweb="select"] :is(div,span,input){color:var(--fg)}
.stApp div[data-baseweb="select"] svg{fill:var(--fg)}
.stApp [data-testid="stNumberInputContainer"] button{background:var(--surface2);color:var(--fg)}
.stApp div[data-baseweb="input"]:focus-within,.stApp div[data-baseweb="textarea"]:focus-within,.stApp div[data-baseweb="select"]>div:focus-within{
  border-color:var(--acc-ui)!important;box-shadow:0 0 0 3px color-mix(in srgb,var(--acc-ui) 30%,transparent)}
.stApp button[data-baseweb="tab"]{font-weight:700;transition:transform .15s}
.stApp button[data-baseweb="tab"]:hover{transform:translateY(-2px)}
.stApp div[data-baseweb="tab-highlight"]{background:var(--acc-ui);height:3px;border-radius:3px}
.stApp div[data-baseweb="tab-border"]{background:var(--line)}
.stApp [data-testid="stAlert"]{border-radius:14px;border:2px solid var(--bd)}
.stApp [data-testid="stExpander"]{border:2px solid var(--bd);border-radius:14px;background:var(--surface)}
.stApp [data-testid="stFileUploaderDropzone"]{background:var(--surface2);border-radius:14px}
.stApp [data-testid="stFileUploaderDropzone"] :is(span,small,p,div){color:var(--fg)}
.stApp [data-testid="stForm"]{border:2px solid var(--bd);border-radius:16px;background:var(--surface)}
html[data-fxbg="dark"] .stApp :is([data-testid="stDataFrame"],[data-testid="stArrowVegaLiteChart"],[data-testid="stVegaLiteChart"]),
html[data-fxbg="blueprint"] .stApp :is([data-testid="stDataFrame"],[data-testid="stArrowVegaLiteChart"],[data-testid="stVegaLiteChart"]),
html[data-fxbg="malam"] .stApp :is([data-testid="stDataFrame"],[data-testid="stArrowVegaLiteChart"],[data-testid="stVegaLiteChart"]){filter:invert(1) hue-rotate(180deg)}

/* ---------- kartu hasil besar + cap ---------- */
.bigres{position:relative;border:2px solid var(--bd);border-radius:20px;background:var(--surface);color:var(--fg);box-shadow:6px 6px 0 var(--acc);
  padding:1rem 1.3rem 1.15rem;margin:.6rem 8px 1rem 0;overflow:hidden;animation:fxThud .35s ease-out .55s}
.bigres.bad{box-shadow:6px 6px 0 var(--bad);--stc:var(--bad)}
.bigres.warn{box-shadow:6px 6px 0 var(--warn);--stc:var(--warn)}
.bigres.good{box-shadow:6px 6px 0 var(--good);--stc:var(--good)}
.br-l{color:var(--muted);font-weight:600;font-size:.95rem;padding-right:8.5rem}
.br-v{font-family:var(--font-h);font-weight:900;font-size:clamp(2.1rem,7.5vw,3.6rem);line-height:1.05;letter-spacing:-.02em;word-break:break-word;margin-top:.1rem}
.br-n{margin-top:.35rem;color:var(--muted);font-size:.92rem}
.stamp{position:absolute;right:1rem;top:.75rem;transform:rotate(-9deg);border:3px solid var(--stc,var(--acc-ui));color:var(--stc,var(--acc-ui));
  font-family:var(--font-h);font-weight:900;letter-spacing:.1em;font-size:.9rem;padding:.08rem .6rem;border-radius:8px;opacity:.92;
  animation:fxStamp .5s cubic-bezier(.2,1.7,.4,1) .3s both;pointer-events:none}
@keyframes fxStamp{0%{transform:rotate(-9deg) scale(3.2);opacity:0}55%{opacity:1}100%{transform:rotate(-9deg) scale(1);opacity:.92}}
@keyframes fxThud{0%,100%{transform:none}35%{transform:translateY(4px) scale(.995)}}
@keyframes fxShake{10%,90%{transform:translateX(-2px)}20%,80%{transform:translateX(4px)}30%,50%,70%{transform:translateX(-7px)}40%,60%{transform:translateX(7px)}}
.fx-shake{animation:fxShake .5s cubic-bezier(.36,.07,.19,.97) both!important}
@keyframes fxHue{to{filter:hue-rotate(360deg)}}
.fx-rainbow .hero,.fx-rainbow .fx-ic,.fx-rainbow .tool-ic,.fx-rainbow .hero-logo,.fx-rainbow #fx-mascot{animation:fxHue 1.2s linear infinite}

/* ---------- kuis, level, lencana ---------- */
.qhead{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;margin:.3rem 0 .8rem}
.chip{display:inline-flex;align-items:center;gap:.35rem;border:2px solid var(--bd);border-radius:999px;padding:.15rem .75rem;background:var(--surface);color:var(--fg);
  font-weight:700;font-size:.9rem;box-shadow:2px 2px 0 var(--sh)}
.chip.hot{background:var(--mark);color:#0F1B3D}
.chip.good{background:var(--good);color:#fff}.chip.bad{background:var(--bad);color:#fff}
.qtimer{display:flex;align-items:center;gap:.7rem;margin:.2rem 0 1rem}
.qt-bar{flex:1;height:16px;border:2px solid var(--bd);border-radius:999px;background:var(--surface);overflow:hidden}
.qt-bar i{display:block;height:100%;width:100%;background:var(--acc);transform-origin:0 50%}
.qtimer.low .qt-bar i{background:var(--bad)}
.qt-num{font-family:var(--font-h);font-weight:900;font-size:1.5rem;min-width:2.4ch;text-align:right;color:var(--fg)}
.qtimer.low .qt-num{color:var(--bad)}
.lvl{border:2px solid var(--bd);border-radius:16px;background:var(--surface);color:var(--fg);box-shadow:4px 4px 0 var(--sh);padding:.8rem 1rem;margin:.9rem 8px 1rem 0}
.lvl-top{display:flex;justify-content:space-between;gap:.6rem;flex-wrap:wrap;font-weight:700}
.lvl-bar{height:14px;border:2px solid var(--bd);border-radius:999px;background:var(--surface2);overflow:hidden;margin-top:.5rem}
.lvl-bar i{display:block;height:100%;background:var(--acc)}
.lvl small{color:var(--muted)}
.bdg-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:.8rem;margin:.5rem 6px 1rem 0}
.bdg{border:2px solid var(--bd);border-radius:14px;background:var(--surface);color:var(--fg);padding:.7rem;text-align:center;box-shadow:3px 3px 0 var(--sh)}
.bdg .e{font-size:1.9rem;line-height:1.2}.bdg b{display:block;margin-top:.15rem}.bdg small{color:var(--muted);display:block;line-height:1.3}
.bdg.off{opacity:.5;filter:grayscale(1)}
.daily{border:2px dashed var(--bd);border-radius:16px;background:var(--surface);padding:.2rem 1rem .6rem;margin:.4rem 8px 1rem 0}


/* =====================================================================
   GAYA MODERN (aurora, senja, samudra, malam). Gaya klasik tetap di atas.
   Mengganti peran warna, bukan komponen, sehingga semua komponen ikut.
   ===================================================================== */
html:not([data-skin="classic"]){
  --font-h:'Sora','Gabarito',system-ui,sans-serif;--font-b:'Plus Jakarta Sans','Instrument Sans',system-ui,sans-serif;--r:22px;
  --fg:#171A3C;--muted:#5C6288;--surface:rgba(255,255,255,.66);--surface2:rgba(255,255,255,.82);
  --bd:rgba(80,70,170,.17);--sh:transparent;--line:rgba(80,70,170,.14);
  --glass:rgba(255,255,255,.58);--glass-bd:rgba(255,255,255,.88);
  --soft:0 12px 36px -12px rgba(60,40,140,.26);--soft-hv:0 26px 56px -16px rgba(60,40,140,.42);
  --bgimg:none;--bgsize:auto;--prim:var(--acc);--prim-fg:#fff;--mark:#FFD84D;
  --au1:#C4B5FD;--au2:#93C5FD;--au3:#F9A8D4;--au4:#A7F3D0;--sym:rgba(99,76,200,.17);color-scheme:light;
}
html[data-fxbg="aurora"]{--paper:#F4F2FF}
html[data-fxbg="senja"]{--paper:#FFF2E8;--fg:#3A1D22;--muted:#7C5A5C;--au1:#FDBA74;--au2:#FDA4AF;--au3:#D8B4FE;--au4:#FDE68A;--sym:rgba(200,90,60,.17);
  --bd:rgba(170,90,70,.2);--line:rgba(170,90,70,.15)}
html[data-fxbg="samudra"]{--paper:#ECFAFF;--fg:#0B2A3D;--muted:#4C6F80;--au1:#67E8F9;--au2:#5EEAD4;--au3:#93C5FD;--au4:#A5F3FC;--sym:rgba(20,120,160,.17);
  --bd:rgba(30,110,150,.2);--line:rgba(30,110,150,.15)}
html:not([data-fxbg]),html[data-fxbg="malam"]{
  --paper:#05061F;--fg:#EAF0FF;--muted:#9BA7D8;--surface:rgba(20,24,72,.5);--surface2:rgba(255,255,255,.075);
  --bd:rgba(125,140,255,.2);--line:rgba(125,140,255,.14);--glass:rgba(16,20,64,.52);--glass-bd:rgba(125,140,255,.22);
  --soft:0 16px 48px -16px rgba(0,0,0,.75);--soft-hv:0 30px 70px -20px rgba(0,0,0,.9);
  --au1:#4C1D95;--au2:#1D4ED8;--au3:#0E7490;--au4:#86198F;--sym:rgba(180,170,255,.16);
  --acc-ui:color-mix(in srgb,var(--acc) 55%,#fff);color-scheme:dark;
}

/* lapisan aurora yang bergerak (dibuat JS) */
#fx-aurora{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
html[data-skin="classic"] #fx-aurora{display:none}
#fx-aurora i{position:absolute;border-radius:50%;filter:blur(72px);opacity:.78;will-change:transform;translate:0 calc(var(--sy,0) * var(--pf,.06) * -1px)}
#fx-aurora .b1{--pf:.05;width:62vmax;height:62vmax;left:-16vmax;top:-20vmax;background:radial-gradient(circle,var(--au1),transparent 64%);animation:au1 27s ease-in-out infinite alternate}
#fx-aurora .b2{--pf:.11;width:56vmax;height:56vmax;right:-18vmax;top:4vmax;background:radial-gradient(circle,var(--au2),transparent 62%);animation:au2 33s ease-in-out infinite alternate}
#fx-aurora .b3{--pf:.17;width:58vmax;height:58vmax;left:6vmax;bottom:-28vmax;background:radial-gradient(circle,var(--au3),transparent 64%);animation:au3 30s ease-in-out infinite alternate}
#fx-aurora .b4{--pf:.23;width:44vmax;height:44vmax;right:2vmax;bottom:-16vmax;background:radial-gradient(circle,var(--au4),transparent 64%);animation:au4 36s ease-in-out infinite alternate}
#fx-aurora::after{content:'';position:absolute;inset:0;opacity:.07;mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.6'/%3E%3C/svg%3E")}
html[data-fxbg="malam"] #fx-aurora::after{mix-blend-mode:screen;opacity:.05}
html[data-fxbg="malam"] #fx-aurora i{opacity:.5}
@keyframes au1{to{transform:translate3d(12vmax,9vmax,0) scale(1.15)}}
@keyframes au2{to{transform:translate3d(-10vmax,12vmax,0) scale(1.1)}}
@keyframes au3{to{transform:translate3d(14vmax,-8vmax,0) scale(1.18)}}
@keyframes au4{to{transform:translate3d(-12vmax,-10vmax,0) scale(1.12)}}
html.fx-lite #fx-aurora i{animation:none;filter:blur(48px)}
html.fx-lite .fx-card,html.fx-lite .fx-dk,html.fx-lite [class*="st-key-panel"]{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}

/* komponen: kaca, sudut besar, bayangan lembut */
html:not([data-skin="classic"]) :is(.fx-card,.lvl,.chip,.bdg,.daily,.bigres,.fx-marquee,.fx-fav,[class*="st-key-panel"]),
html:not([data-skin="classic"]) .stApp :is([data-testid="stMetric"],[data-testid="stExpander"],[data-testid="stForm"],[data-testid="stAlert"]){
  border:1px solid var(--glass-bd);box-shadow:var(--soft);
  -webkit-backdrop-filter:blur(18px) saturate(1.45);backdrop-filter:blur(18px) saturate(1.45)}
html:not([data-skin="classic"]) :is(.fx-card,.lvl,.daily,.bigres,[class*="st-key-panel"]){background:var(--glass);border-radius:var(--r)}
html:not([data-skin="classic"]) .stApp [data-testid="stMetric"]{background:var(--glass);border-radius:18px}
html:not([data-skin="classic"]) .stApp :is([data-testid="stExpander"],[data-testid="stForm"]){background:var(--glass);border-radius:18px}
html:not([data-skin="classic"]) .stApp [data-testid="stAlert"]{border-radius:16px;box-shadow:none}
html:not([data-skin="classic"]) .fx-card{transition:transform .38s cubic-bezier(.22,1,.36,1),box-shadow .38s,border-color .38s}
html:not([data-skin="classic"]) .fx-card:hover,html:not([data-skin="classic"]) .fx-card:focus-visible{
  transform:translateY(-7px);border-color:color-mix(in srgb,var(--ca) 55%,var(--glass-bd));
  box-shadow:0 30px 56px -20px color-mix(in srgb,var(--ca) 62%,transparent),var(--soft)}
html:not([data-skin="classic"]) .fx-ic{width:48px;height:48px;border-radius:16px;border:1px solid color-mix(in srgb,var(--ca) 38%,transparent);
  background:linear-gradient(140deg,color-mix(in srgb,var(--ca) 30%,#fff),color-mix(in srgb,var(--ca) 16%,transparent));
  box-shadow:inset 0 1px 0 rgba(255,255,255,.7)}
html[data-fxbg="malam"] .fx-ic{background:linear-gradient(140deg,color-mix(in srgb,var(--ca) 45%,transparent),color-mix(in srgb,var(--ca) 14%,transparent));box-shadow:none}
html:not([data-skin="classic"]) .fx-open{border:0;background:color-mix(in srgb,var(--ca) 16%,transparent);color:var(--fg)}
html:not([data-skin="classic"]) .fx-card:hover .fx-open{background:color-mix(in srgb,var(--ca) 30%,transparent);color:var(--fg)}
html:not([data-skin="classic"]) .fx-tag::before{border:0;box-shadow:0 0 0 4px color-mix(in srgb,var(--ca) 22%,transparent)}
html:not([data-skin="classic"]) .fx-star{-webkit-text-stroke:0;filter:drop-shadow(0 2px 4px rgba(0,0,0,.25))}

/* hero */
html:not([data-skin="classic"]) .stApp .hero{
  border:1px solid rgba(255,255,255,.22);border-radius:36px;box-shadow:0 44px 90px -34px rgba(70,40,170,.75);
  background:radial-gradient(120% 140% at 0% 0%,rgba(124,92,255,.85) 0%,rgba(124,92,255,0) 56%),
             radial-gradient(100% 120% at 100% 100%,rgba(14,165,233,.8) 0%,rgba(14,165,233,0) 56%),
             linear-gradient(135deg,#1B1448,#2B1A68 55%,#13316B);background-size:auto}
html:not([data-skin="classic"]) .hero-shape.s1{background:radial-gradient(circle at 32% 30%,#FFF1A8,#FF9F6B 72%);box-shadow:0 24px 70px rgba(255,160,90,.5)}
html:not([data-skin="classic"]) .hero-shape.s2{background:linear-gradient(135deg,#7C9CFF,#B28DFF);clip-path:none;border-radius:34% 66% 62% 38%/40% 40% 60% 60%;box-shadow:0 20px 60px rgba(120,120,255,.5)}
html:not([data-skin="classic"]) .hero-shape.s3{border:1.5px solid rgba(255,255,255,.5);background:rgba(255,255,255,.08);border-radius:30px;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
html:not([data-skin="classic"]) .stApp .hero .fx-title .wi{background:linear-gradient(95deg,#fff 10%,#C7D2FE 55%,#F5D0FE);-webkit-background-clip:text;background-clip:text;color:transparent}
html:not([data-skin="classic"]) .stApp .hero p{color:#D5DBFF}
html:not([data-skin="classic"]) .hero-inner{translate:0 calc(var(--sy,0) * -.1px)}
html:not([data-skin="classic"]) .hero-logo{background:linear-gradient(135deg,#FFF1A8,#FF9F6B);border:1px solid rgba(255,255,255,.7);box-shadow:0 14px 34px rgba(255,150,80,.5);border-radius:20px}
html:not([data-skin="classic"]) .stApp .hero .hero-hint{color:#FFE9A8}
.hero-cta{display:flex;flex-wrap:wrap;gap:.7rem;margin:1.2rem 0 .2rem}
.cta{display:inline-flex;align-items:center;gap:.55rem;padding:.7rem 1.25rem;border-radius:999px;font-weight:700;cursor:pointer;user-select:none;-webkit-user-select:none;
  border:1px solid rgba(255,255,255,.38);color:#fff;background:rgba(255,255,255,.1);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);
  transition:transform .22s,background .22s,box-shadow .22s;font-size:.95rem}
.cta:hover{transform:translateY(-2px);background:rgba(255,255,255,.2)}
.cta.solid{background:linear-gradient(135deg,#FFF1A8,#FFB36B);color:#2B1A00;border-color:transparent;box-shadow:0 12px 30px -8px rgba(255,170,90,.7)}
.cta kbd{font:600 .72rem var(--font-b);padding:.05rem .45rem;border-radius:6px;border:1px solid rgba(255,255,255,.45);background:rgba(255,255,255,.1)}
.cta.solid kbd{border-color:rgba(43,26,0,.3);background:rgba(255,255,255,.4)}
.cta:focus-visible{outline:3px solid #FFE9A8;outline-offset:3px}

html:not([data-skin="classic"]) .fx-marquee{transform:none;border-radius:18px;background:var(--glass)}
html:not([data-skin="classic"]) .fx-track span{color:var(--fg);font-weight:700}
html:not([data-skin="classic"]) .tool-ic{border:1px solid var(--glass-bd);border-radius:20px;transform:none;box-shadow:0 14px 34px -12px color-mix(in srgb,var(--acc) 70%,transparent);
  background:linear-gradient(140deg,color-mix(in srgb,var(--acc) 38%,#fff),color-mix(in srgb,var(--acc) 18%,transparent))}
html[data-fxbg="malam"] .tool-ic{background:linear-gradient(140deg,color-mix(in srgb,var(--acc) 50%,transparent),color-mix(in srgb,var(--acc) 15%,transparent))}
html:not([data-skin="classic"]) .fx-fav[aria-pressed="true"]{background:linear-gradient(135deg,#FFF1A8,#FFB36B);border-color:transparent}

/* tombol, input, tab */
html:not([data-skin="classic"]) .stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button{
  border:1px solid var(--bd);border-radius:14px;box-shadow:var(--soft);background:var(--glass);
  -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);transition:transform .22s,box-shadow .22s,background .22s}
html:not([data-skin="classic"]) .stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button:hover{transform:translateY(-2px);box-shadow:var(--soft-hv)}
html:not([data-skin="classic"]) .stApp :is(.stButton,.stDownloadButton,[data-testid="stFormSubmitButton"]) button:active{transform:translateY(0) scale(.98);box-shadow:var(--soft)}
html:not([data-skin="classic"]) .stApp button[data-testid="stBaseButton-primary"],
html:not([data-skin="classic"]) .stApp button[data-testid="stBaseButton-primaryFormSubmit"]{
  background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 52%,#A855F7))!important;border-color:transparent;
  box-shadow:0 14px 30px -10px color-mix(in srgb,var(--acc) 75%,transparent)}
html:not([data-skin="classic"]) .stApp div[data-baseweb="input"],html:not([data-skin="classic"]) .stApp div[data-baseweb="base-input"],
html:not([data-skin="classic"]) .stApp div[data-baseweb="textarea"],html:not([data-skin="classic"]) .stApp div[data-baseweb="select"]>div{
  border-radius:14px;border:1px solid var(--bd)!important;background-color:var(--surface2)!important}
html:not([data-skin="classic"]) .stApp div[data-baseweb="base-input"]{border:0!important}
html:not([data-skin="classic"]) .stApp div[data-baseweb="tab-list"]{background:var(--glass);border:1px solid var(--glass-bd);border-radius:16px;padding:4px;gap:4px;
  -webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:var(--soft)}
html:not([data-skin="classic"]) .stApp button[data-baseweb="tab"]{border-radius:12px;padding:.35rem .95rem}
html:not([data-skin="classic"]) .stApp button[data-baseweb="tab"][aria-selected="true"]{background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#A855F7))}
html:not([data-skin="classic"]) .stApp button[data-baseweb="tab"][aria-selected="true"] :is(p,span){color:#fff!important}
html:not([data-skin="classic"]) .stApp :is(div[data-baseweb="tab-highlight"],div[data-baseweb="tab-border"]){display:none}
html:not([data-skin="classic"]) .stApp [data-testid="stButtonGroup"] button{border:1px solid var(--bd);background:var(--glass);box-shadow:none}
html:not([data-skin="classic"]) .stApp :is([data-testid="stBaseButton-pillsActive"],[data-testid="stBaseButton-segmented_controlActive"]){
  background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#A855F7))!important;border-color:transparent;color:#fff}
html:not([data-skin="classic"]) .stApp :is([data-testid="stBaseButton-pillsActive"],[data-testid="stBaseButton-segmented_controlActive"]) :is(p,span){color:#fff!important}

/* kartu hasil, level, dock, panel pengaturan */
html:not([data-skin="classic"]) .bigres{box-shadow:0 30px 60px -28px color-mix(in srgb,var(--acc) 60%,transparent),var(--soft);border-radius:26px}
html:not([data-skin="classic"]) .bigres.good{box-shadow:0 30px 60px -28px color-mix(in srgb,var(--good) 60%,transparent),var(--soft)}
html:not([data-skin="classic"]) .bigres.bad{box-shadow:0 30px 60px -28px color-mix(in srgb,var(--bad) 60%,transparent),var(--soft)}
html:not([data-skin="classic"]) .bigres.warn{box-shadow:0 30px 60px -28px color-mix(in srgb,var(--warn) 60%,transparent),var(--soft)}
html:not([data-skin="classic"]) .br-v{background:linear-gradient(95deg,var(--fg) 20%,color-mix(in srgb,var(--acc) 75%,var(--fg)));-webkit-background-clip:text;background-clip:text;color:transparent}
html:not([data-skin="classic"]) .stamp{border:0;background:var(--stc,var(--acc));color:#fff;border-radius:999px;padding:.18rem .8rem;font-size:.78rem;box-shadow:0 8px 20px -6px var(--stc,var(--acc))}
html:not([data-skin="classic"]) .lvl-bar,html:not([data-skin="classic"]) .qt-bar{border:0;background:color-mix(in srgb,var(--fg) 10%,transparent)}
html:not([data-skin="classic"]) .lvl-bar i,html:not([data-skin="classic"]) .qt-bar i{background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 50%,#A855F7));border-radius:99px}
html:not([data-skin="classic"]) .fx-dk{border:1px solid var(--glass-bd);background:var(--glass);box-shadow:var(--soft);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
html:not([data-skin="classic"]) #fx-set,html:not([data-skin="classic"]) .fx-ov-box,html:not([data-skin="classic"]) .tr-card{border:1px solid var(--glass-bd);box-shadow:var(--soft-hv);
  background:color-mix(in srgb,var(--paper) 78%,transparent);-webkit-backdrop-filter:blur(22px) saturate(1.5);backdrop-filter:blur(22px) saturate(1.5)}
html:not([data-skin="classic"]) #fx-set,html:not([data-skin="classic"]) .tr-card{border-radius:22px}
html:not([data-skin="classic"]) .fx-opt{border:1px solid var(--bd);background:var(--glass)}
html:not([data-skin="classic"]) .fx-opt[aria-pressed="true"]{background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#A855F7));color:#fff;border-color:transparent}
html:not([data-skin="classic"]) #fx-wipe{background:linear-gradient(135deg,#1B1448,#3B1F8E 60%,#14316B);box-shadow:0 -14px 40px rgba(124,92,255,.6)}
html:not([data-skin="classic"]) #fx-prog{background:linear-gradient(90deg,#7C5CFF,#38BDF8,#F472B6);height:3px}
html:not([data-skin="classic"]) .tr-hole{border-color:#fff}
html:not([data-skin="classic"]) .stApp .st-key-back_home button{border-radius:999px}
html:not([data-skin="classic"]) #fx-mascot .mc-body{fill:var(--acc)}

/* panel masukan/hasil yang dipakai semua tool */
[class*="st-key-panel"]{background:var(--surface);border:2px solid var(--bd);border-radius:var(--r);box-shadow:5px 5px 0 var(--sh);padding:1rem 1.15rem 1.1rem;margin:.2rem 8px 1rem 0}
[class*="st-key-panel"] > [data-testid="stVerticalBlock"]{gap:.75rem}
.fx-sec{display:flex;align-items:center;gap:.7rem;margin:2.2rem 0 .3rem;color:var(--fg)}
.fx-sec .dot{width:12px;height:12px;border-radius:50%;background:var(--ca,var(--acc));box-shadow:0 0 0 5px color-mix(in srgb,var(--ca,var(--acc)) 22%,transparent)}
.fx-sec b{font:800 1.35rem var(--font-h);letter-spacing:-.02em}
.fx-sec .cnt{margin-left:auto;font-size:.8rem;color:var(--muted);font-weight:700}
.br-copy{position:absolute;right:1rem;bottom:.75rem;font-size:.78rem;font-weight:700;padding:.12rem .7rem;border-radius:999px;border:1px solid var(--bd);color:var(--muted);cursor:pointer;user-select:none;-webkit-user-select:none;background:var(--surface)}
.br-copy:hover{color:var(--fg)}
.br-copy:focus-visible{outline:3px solid var(--acc-ui);outline-offset:2px}

/* tombol kembali ke atas */
#fx-top{position:fixed;right:14px;bottom:96px;z-index:2147479400;width:44px;height:44px;border-radius:50%;border:2px solid var(--bd);background:var(--surface);color:var(--fg);
  box-shadow:3px 3px 0 var(--sh);display:grid;place-items:center;cursor:pointer;opacity:0;transform:translateY(14px) scale(.9);pointer-events:none;
  transition:opacity .25s,transform .3s cubic-bezier(.22,1,.36,1);font-size:1.15rem;padding:0}
#fx-top.on{opacity:1;transform:none;pointer-events:auto}
#fx-top:hover{transform:translateY(-3px)}
#fx-top:focus-visible{outline:3px solid var(--acc-ui);outline-offset:3px}
html:not([data-skin="classic"]) #fx-top{border:1px solid var(--glass-bd);background:var(--glass);box-shadow:var(--soft);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.fx-nomascot #fx-top{bottom:24px}
html:not([data-skin="classic"]) .fx-grid,html:not([data-skin="classic"]) .bdg-grid{transform:skewY(calc(var(--sk,0) * 1deg));transition:transform .2s ease-out}

/* layar pembuka */
#fx-intro{position:fixed;inset:0;z-index:2147483600;display:grid;place-items:center;overflow:hidden}
#fx-intro .in-panel{position:absolute;left:0;right:0;height:50.6%;background:linear-gradient(135deg,#1B1448,#3B1F8E 60%,#14316B);transition:transform .95s cubic-bezier(.77,0,.18,1)}
#fx-intro .in-panel.top{top:0}#fx-intro .in-panel.bot{bottom:0}
#fx-intro .in-panel::after{content:'';position:absolute;inset:0;background:radial-gradient(60% 80% at 50% 50%,rgba(124,92,255,.35),transparent 70%)}
#fx-intro.open .in-panel.top{transform:translateY(-102%)}
#fx-intro.open .in-panel.bot{transform:translateY(102%)}
.in-core{position:relative;z-index:2;text-align:center;color:#fff;transition:opacity .45s,transform .7s cubic-bezier(.22,1,.36,1)}
#fx-intro.open .in-core{opacity:0;transform:scale(1.25)}
.in-logo{width:86px;height:86px;margin:0 auto 20px;border-radius:28px;display:grid;place-items:center;font-size:2.7rem;
  background:linear-gradient(135deg,#FFF1A8,#FF9F6B);box-shadow:0 22px 70px rgba(255,160,90,.55);animation:inPop .9s cubic-bezier(.2,1.6,.4,1) both}
.in-word{display:flex;justify-content:center;font:800 clamp(2.3rem,9vw,4.2rem)/1 var(--font-h);letter-spacing:.07em}
.in-word span{display:inline-block;opacity:0;transform:translateY(46px) rotate(6deg);animation:inLet .65s cubic-bezier(.22,1,.36,1) forwards;animation-delay:calc(.3s + var(--i) * .075s)}
.in-sub{margin-top:.7rem;opacity:0;letter-spacing:.38em;text-transform:uppercase;font:600 .76rem var(--font-b);color:#C7D2FE;animation:inFade .6s .95s forwards}
.in-bar{width:min(230px,62vw);height:4px;border-radius:4px;background:rgba(255,255,255,.18);margin:24px auto 0;overflow:hidden}
.in-bar i{display:block;height:100%;width:100%;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,#A78BFA,#38BDF8,#F472B6);animation:inBar 1.3s cubic-bezier(.6,0,.2,1) .15s forwards}
@keyframes inPop{from{transform:scale(.2) rotate(-40deg);opacity:0}}
@keyframes inLet{to{opacity:1;transform:none}}
@keyframes inFade{to{opacity:1}}
@keyframes inBar{to{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){
  #fx-aurora i,.in-logo,.in-word span,.in-sub,.in-bar i{animation:none!important}
  html:not([data-skin="classic"]) .fx-grid,html:not([data-skin="classic"]) .bdg-grid{transform:none}
  html:not([data-skin="classic"]) .fx-card:hover{transform:none}
  .hero-inner,#fx-aurora i{translate:none!important}
}
@media (max-width:640px){
  html:not([data-skin="classic"]) .stApp .hero{border-radius:28px}
  #fx-aurora i{filter:blur(52px)}
  #fx-top{bottom:84px}
  .fx-sec b{font-size:1.15rem}
}


/* komponen tool: callout, ubin nilai, warna, pengukur, kebiasaan, diff, regex, gradien, gambar geometri */
.callout{border-radius:16px;padding:.7rem 1rem;margin:.2rem 8px .8rem 0;line-height:1.5;color:var(--fg);
  background:color-mix(in srgb,var(--acc) 10%,var(--surface));border:1px solid color-mix(in srgb,var(--acc) 26%,transparent)}
.kv{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:.7rem;margin:.3rem 8px .8rem 0}
.kv-i{border:1px solid var(--bd);border-radius:16px;padding:.65rem .85rem;background:var(--surface)}
.kv-i span{display:block;font-size:.78rem;color:var(--muted);font-weight:600}
.kv-i b{font:800 1.12rem var(--font-h);color:var(--fg);word-break:break-word}
.sw-row{display:flex;flex-wrap:wrap;gap:.6rem;margin:.3rem 8px .9rem 0}
.sw{flex:1 1 92px;min-width:84px;border-radius:16px;overflow:hidden;border:1px solid var(--bd);background:var(--surface)}
.sw i{display:block;height:64px}.sw b{display:block;padding:.4rem .55rem 0;font:700 .8rem var(--font-b);color:var(--fg)}
.sw small{display:block;padding:0 .55rem .45rem;color:var(--muted);font-size:.72rem}
.gauge{position:relative;height:16px;border-radius:99px;margin:2.2rem 8px .4rem 0;background:linear-gradient(90deg,#60A5FA 0 22%,#34D399 22% 50%,#FBBF24 50% 68%,#F87171 68% 100%)}
.gauge-pin{position:absolute;top:-8px;width:4px;height:32px;border-radius:4px;background:var(--fg);transform:translateX(-50%);box-shadow:0 0 0 3px var(--paper)}
.gauge-pin span{position:absolute;bottom:100%;left:50%;transform:translateX(-50%);font:800 .85rem var(--font-h);white-space:nowrap;padding:0 .3rem 4px;color:var(--fg)}
.gauge-lbl{display:flex;justify-content:space-between;font-size:.72rem;color:var(--muted);font-weight:600;margin:0 8px 1rem 0}
.habit-strip{display:flex;gap:4px;flex-wrap:wrap;margin:.2rem 0 .3rem}
.habit-strip i{width:16px;height:16px;border-radius:5px;background:color-mix(in srgb,var(--fg) 13%,transparent)}
.habit-strip i.on{background:var(--acc)}.habit-strip i.today{outline:2px solid var(--fg);outline-offset:1px}
.diff,.rx{white-space:pre-wrap;word-break:break-word;line-height:1.75;padding:.9rem 1rem;border-radius:16px;border:1px solid var(--bd);background:var(--surface);color:var(--fg);margin:.2rem 8px .8rem 0}
.diff ins{background:color-mix(in srgb,var(--good) 30%,transparent);text-decoration:none;border-radius:4px;padding:0 2px}
.diff del{background:color-mix(in srgb,var(--bad) 28%,transparent);border-radius:4px;padding:0 2px}
.rx{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.92rem}
.rx mark{background:color-mix(in srgb,var(--acc) 30%,transparent);color:inherit;border-radius:4px;padding:0 1px;box-shadow:0 0 0 1px color-mix(in srgb,var(--acc) 55%,transparent)}
.grad-prev{height:160px;border-radius:22px;border:1px solid var(--bd);box-shadow:var(--soft);margin:.2rem 8px .8rem 0}
.geo{display:flex;justify-content:center;padding:.5rem;border-radius:18px;background:var(--surface);border:1px solid var(--bd);margin:.2rem 8px .8rem 0}
.geo svg{width:100%;max-width:360px;height:auto;display:block}
.geo .fill{fill:color-mix(in srgb,var(--acc) 22%,transparent);stroke:var(--acc);stroke-width:2.6;stroke-linejoin:round}
.geo .fill2{fill:color-mix(in srgb,var(--acc) 10%,transparent);stroke:var(--acc);stroke-width:1.6;stroke-dasharray:5 4}
.geo .dim{stroke:var(--muted);stroke-width:1.4;stroke-dasharray:4 4;fill:none}
.geo text{fill:var(--fg);font:700 12.5px var(--font-b);text-anchor:middle}
.tile-note{color:var(--muted);font-size:.85rem;margin:.1rem 0 .6rem}


/* ===== hero ala landing page, navbar melayang, partikel jaringan, kartu fitur ===== */
html:not([data-skin="classic"]) .stApp .block-container{padding-top:4.8rem}
html[data-skin="classic"] :is(.hero-art,.hero-badge,.hero-stats,#fx-nav,#fx-net){display:none}
#fx-net{position:fixed;inset:0;width:100%;height:100%;z-index:0;pointer-events:none;opacity:0;transition:opacity .9s}
html:not([data-fxbg]) #fx-net,html[data-fxbg="malam"] #fx-net{opacity:1}
html.fx-lite #fx-net{display:none}
html:not([data-skin="classic"]) .stApp .hero{
  display:grid;grid-template-columns:minmax(0,1.04fr) minmax(0,.96fr);align-items:center;gap:1.4rem;
  border:0;border-radius:0;box-shadow:none;background:none;overflow:visible;margin:0 0 1rem;
  padding:clamp(.4rem,2vw,1.4rem) 0 1.2rem;min-height:min(80vh,660px)}
html:not([data-skin="classic"]) .hero .hero-inner{max-width:none}
html:not([data-skin="classic"]) .hero :is(.hero-shape,.hero-logo){display:none}
.hero-badge{display:inline-flex;align-items:center;gap:.55rem;padding:.38rem .95rem;border-radius:999px;font:700 .82rem var(--font-b);color:var(--fg);margin:0 0 1.15rem;
  border:1px solid color-mix(in srgb,var(--acc) 42%,transparent);background:color-mix(in srgb,var(--acc) 13%,transparent)}
.hero-badge i{width:8px;height:8px;border-radius:50%;background:#34D399;box-shadow:0 0 0 4px rgba(52,211,153,.25),0 0 14px #34D399;animation:pulseDot 2.2s ease-in-out infinite}
@keyframes pulseDot{50%{box-shadow:0 0 0 7px rgba(52,211,153,.08),0 0 20px #34D399}}
html:not([data-skin="classic"]) .stApp .hero .fx-title.fx-hero{font-size:clamp(2.3rem,5.2vw,4.2rem);font-weight:300;line-height:1.1;letter-spacing:-.025em;color:var(--fg);margin:0 0 1.1rem}
html:not([data-skin="classic"]) .stApp .hero .fx-title .wi{font-weight:300;background:none;color:var(--fg);-webkit-text-fill-color:currentColor}
html:not([data-skin="classic"]) .stApp .hero .fx-title .wi.hl{font-weight:800;background:linear-gradient(95deg,#60A5FA,#A78BFA 55%,#F0ABFC);
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
html:not([data-skin="classic"]) .stApp .hero p{color:var(--muted);font-size:1.08rem;line-height:1.65;max-width:35rem;margin:0 0 .9rem}
html:not([data-skin="classic"]) .stApp .hero .hero-line{color:var(--fg);font-size:1.12rem;margin:0 0 .4rem}
html:not([data-skin="classic"]) .stApp .hero .hero-hint{display:none}
html:not([data-skin="classic"]) .rot b{color:#A78BFA}
html:not([data-skin="classic"]) .cta{color:var(--fg);border-color:var(--bd);background:var(--glass)}
html:not([data-skin="classic"]) .cta:hover{background:color-mix(in srgb,var(--acc) 18%,var(--glass))}
html:not([data-skin="classic"]) .cta.solid{background:linear-gradient(135deg,#3B82F6,#8B5CF6);color:#fff;border-color:transparent;box-shadow:0 16px 36px -10px rgba(99,102,241,.85)}
html:not([data-skin="classic"]) .cta kbd{border-color:var(--bd);background:var(--surface2);color:var(--muted)}
html:not([data-skin="classic"]) .cta.solid kbd{border-color:rgba(255,255,255,.4);background:rgba(255,255,255,.14);color:#fff}
.hero-stats{display:flex;flex-wrap:wrap;gap:.6rem 2rem;margin-top:1.8rem}
.hero-stats span{color:var(--muted);font-size:.85rem;font-weight:600}
.hero-stats b{display:block;font:800 1.55rem var(--font-h);color:var(--fg);letter-spacing:-.02em}
.hero-art{position:relative;display:grid;place-items:center}
.hero-art::before{content:'';position:absolute;inset:8% 8%;background:radial-gradient(circle,rgba(99,102,241,.5),transparent 66%);filter:blur(34px)}
.hero-art svg{position:relative;width:100%;max-width:560px;height:auto;filter:drop-shadow(0 30px 60px rgba(90,70,255,.38))}
.art-f{animation:artF 7s ease-in-out infinite alternate;transform-box:fill-box}
.art-f.f1{animation-duration:6s}.art-f.f2{animation-duration:8s;animation-delay:-2s}.art-f.f3{animation-duration:7s;animation-delay:-4s}
@keyframes artF{to{transform:translateY(-12px)}}
.tw{animation:twk 3.2s ease-in-out infinite}@keyframes twk{50%{opacity:.25}}
.fx-feats{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:.4rem 8px 1.2rem 0}
.fx-feat{padding:1.15rem 1.25rem;border-radius:22px;border:1px solid var(--glass-bd);background:var(--glass);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);
  box-shadow:var(--soft);transition:transform .35s cubic-bezier(.22,1,.36,1),border-color .35s}
.fx-feat:hover{transform:translateY(-5px);border-color:color-mix(in srgb,var(--c) 55%,var(--glass-bd))}
.fx-feat .ft-ic{width:44px;height:44px;border-radius:13px;display:grid;place-items:center;font-size:1.25rem;margin-bottom:.8rem;
  background:color-mix(in srgb,var(--c) 22%,transparent);border:1px solid color-mix(in srgb,var(--c) 40%,transparent)}
.fx-feat b{display:block;font:800 1.05rem var(--font-h);margin-bottom:.3rem;color:var(--fg)}
.fx-feat p{margin:0;color:var(--muted);font-size:.93rem;line-height:1.55}
.fx-center{text-align:center}.fx-center .fx-title{margin-left:auto;margin-right:auto}
.fx-sub-c{text-align:center;color:var(--muted);margin:-.4rem 0 1.2rem}

#fx-nav{position:fixed;top:10px;left:12px;right:64px;z-index:2147479800;display:flex;align-items:center;gap:.5rem;padding:.42rem .6rem .42rem .85rem;
  border-radius:18px;border:1px solid var(--glass-bd);background:var(--glass);-webkit-backdrop-filter:blur(18px) saturate(1.5);backdrop-filter:blur(18px) saturate(1.5);
  box-shadow:var(--soft);transition:transform .5s cubic-bezier(.22,1,.36,1),opacity .3s}
#fx-nav.hide{transform:translateY(-140%)}
.nv-brand{display:flex;align-items:center;gap:.55rem;cursor:pointer;border:0;background:none;padding:0;color:var(--fg);font:800 1.08rem var(--font-h);letter-spacing:.03em}
.nv-logo{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;font-size:1rem;background:linear-gradient(135deg,#FFF1A8,#FF9F6B);box-shadow:0 8px 20px -6px rgba(255,150,80,.65);user-select:none;-webkit-user-select:none}
.nv-brand b{background:linear-gradient(95deg,#60A5FA,#A78BFA 60%,#F0ABFC);-webkit-background-clip:text;background-clip:text;color:transparent}
.nv-links{display:flex;gap:.15rem;margin-left:.9rem}
.nv-link{border:0;background:none;color:var(--muted);font:600 .9rem var(--font-b);padding:.45rem .8rem;border-radius:12px;cursor:pointer;transition:background .2s,color .2s}
.nv-link:hover{background:color-mix(in srgb,var(--fg) 9%,transparent);color:var(--fg)}
.nv-link[aria-current="page"]{color:var(--fg);background:color-mix(in srgb,var(--acc) 20%,transparent)}
.nv-sp{flex:1}
.nv-ic{width:38px;height:38px;border-radius:12px;border:1px solid var(--bd);background:var(--surface);color:var(--fg);cursor:pointer;display:grid;place-items:center;font-size:1rem;padding:0;line-height:1}
.nv-ic:hover{background:color-mix(in srgb,var(--acc) 18%,var(--surface))}
.nv-burger{display:none}
#fx-nav :is(button):focus-visible{outline:3px solid var(--acc-ui);outline-offset:2px}
@media (max-width:760px){
  html:not([data-skin="classic"]) .stApp .hero{grid-template-columns:1fr;min-height:auto;gap:.4rem}
  .hero-art{order:2;max-height:340px}.hero-art svg{max-width:380px}
  .nv-burger{display:grid}
  .nv-links{display:none;position:absolute;top:calc(100% + 8px);left:0;right:0;flex-direction:column;margin:0;padding:.5rem;border-radius:16px;
    border:1px solid var(--glass-bd);background:color-mix(in srgb,var(--paper) 88%,transparent);-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);box-shadow:var(--soft-hv)}
  .nv-links.open{display:flex}.nv-link{text-align:left;padding:.65rem .9rem}
  #fx-nav{right:58px}
}
@media (prefers-reduced-motion:reduce){.art-f,.tw,.hero-badge i{animation:none!important}#fx-nav{transition:none}}


html:not([data-skin="classic"]) .sym.hl{opacity:.2}
html:not([data-skin="classic"]) #fx-dk-search{display:none}
.bigres.long .br-v{font-size:clamp(1.25rem,4vw,1.9rem);font-weight:800;line-height:1.35;letter-spacing:-.01em;padding-bottom:1.6rem}
.geo .ln{stroke:var(--acc);stroke-width:2.8;fill:none;stroke-linecap:round}
.geo .ax{stroke:var(--muted);stroke-width:1;fill:none}
.geo .pt{fill:var(--acc);stroke:var(--paper);stroke-width:2}
.geo .arc{stroke:var(--acc);stroke-width:2;fill:color-mix(in srgb,var(--acc) 14%,transparent)}
.geo text.lg{font-size:14px}
@media (max-width:640px){
  .fx-grid{grid-template-columns:repeat(2,1fr);gap:.9rem}
  .fx-card-in{padding:.9rem .85rem 1rem}.fx-card-d{font-size:.85rem}
  .tool-ic{width:52px;height:52px;font-size:1.6rem}
  .tool-head{flex-wrap:wrap}.fx-fav{order:3}
  #fx-mascot{width:50px;height:54px}.mc-bubble{bottom:60px;max-width:170px}
  .fx-dk{width:42px;height:42px}#fx-set{bottom:68px}
  .br-l{padding-right:7rem}
}
@media (prefers-reduced-motion:reduce){
  .fx-title .wi{opacity:1!important;animation:none!important}
  .fxr{opacity:1!important}
  .fx-track,.tool-ic,.sym,#fx-mascot,.e-idle,.bigres,.stamp,.fx-shake{animation:none!important}
  .stamp{opacity:.92}
  .tr-hole{transition:none}
}

"""

FX_JS = r"""
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement;
  if (w.__fairusFX) return;
  w.__fairusFX = true;

  var reduce = !!(w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches);
  var coarse = !!(w.matchMedia && w.matchMedia('(pointer: coarse)').matches);
  var fx = {};

  /* ===== util ===== */
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function mk(tag, cls, html) { var e = d.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function ls(k, v) { try { if (v === undefined) return w.localStorage.getItem(k); w.localStorage.setItem(k, v); } catch (e) {} return null; }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function nowMs() { return Date.now(); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function cssVar(n, fb) { var v = w.getComputedStyle(root).getPropertyValue(n).trim(); return v || fb; }

  /* ===== pengaturan (disimpan di browser) ===== */
  var UI = { bg: 'malam', lastLight: 'aurora', pack: 'soft', vol: 0.7, sound: true, haptic: true, mascot: true, symbols: true, lite: false, intro: true };
  var BGS = { aurora: 'Aurora', senja: 'Senja', samudra: 'Samudra', malam: 'Malam', grid: 'Kertas petak', ruled: 'Buku tulis', blueprint: 'Blueprint', dots: 'Titik-titik', dark: 'Gelap klasik' };
  var MODERN = { aurora: 1, senja: 1, samudra: 1, malam: 1 };
  var BG_COL = { aurora: '#C4B5FD', senja: '#FDBA74', samudra: '#67E8F9', malam: '#090D1E', grid: '#F3F6FB', ruled: '#FDFCF6', blueprint: '#1640A8', dots: '#F7F8FC', dark: '#0D1220' };
  var PACK_NAME = { soft: 'Lembut', retro: 'Retro 8-bit', marimba: 'Marimba' };
  (function () {
    try {
      var s = JSON.parse(ls('fairus_ui') || '{}');
      for (var k in UI) { if (k in s && typeof s[k] === typeof UI[k]) UI[k] = s[k]; }
    } catch (e) {}
    if (ls('fairus_snd') === '0' && !ls('fairus_ui')) UI.sound = false;
  })();
  function saveUI() { ls('fairus_ui', JSON.stringify(UI)); }
  function applyUI() {
    if (!BGS[UI.bg]) UI.bg = 'grid';
    if (!PACK_NAME[UI.pack]) UI.pack = 'soft';
    root.setAttribute('data-fxbg', UI.bg);
    root.setAttribute('data-skin', MODERN[UI.bg] ? 'modern' : 'classic');
    root.classList.toggle('fx-lite', !!UI.lite);
    root.classList.toggle('fx-nosym', !UI.symbols);
    root.classList.toggle('fx-nomascot', !UI.mascot);
    if (typeof paintNav === 'function') paintNav();
  }
  applyUI();

  /* ===== suara (Web Audio, tanpa file) ===== */
  var AC = w.AudioContext || w.webkitAudioContext, ctx = null, master = null;
  function audio() {
    if (!AC) return null;
    if (!ctx) { ctx = new AC(); master = ctx.createGain(); master.connect(ctx.destination); }
    master.gain.value = clamp(UI.vol, 0, 1) * 1.2;
    if (ctx.state === 'suspended') ctx.resume();
    return ctx;
  }
  var PACKS = {
    soft: { wave: 'sine', att: 0.012, gain: 1, mode: 'env' },
    retro: { wave: 'square', att: 0.003, gain: 0.45, mode: 'gate' },
    marimba: { wave: 'sine', att: 0.004, gain: 1.35, mode: 'bell' }
  };
  function note(f, t0, dur, vol, bend) {
    var c = audio(); if (!c) return;
    var pk = PACKS[UI.pack] || PACKS.soft, t = c.currentTime + t0;
    function osc(type, freq, v, len) {
      var o = c.createOscillator(), g = c.createGain();
      o.type = type; o.frequency.setValueAtTime(freq, t);
      if (bend) o.frequency.exponentialRampToValueAtTime(Math.max(20, bend * (freq / f)), t + len);
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(Math.max(0.0002, v), t + pk.att);
      if (pk.mode === 'gate') g.gain.setValueAtTime(Math.max(0.0002, v), t + len * 0.7);
      g.gain.exponentialRampToValueAtTime(0.0001, t + len);
      o.connect(g); g.connect(master); o.start(t); o.stop(t + len + 0.03);
    }
    var v = vol * pk.gain;
    if (pk.mode === 'bell') { osc('sine', f, v, dur * 1.1); osc('sine', f * 3.99, v * 0.28, dur * 0.35); }
    else osc(pk.wave, f, v, dur);
  }
  var N = { C5: 523.25, E5: 659.25, G5: 783.99, B5: 987.77, C6: 1046.5, E6: 1318.5, G6: 1568 };
  var SFX = {
    click: function () { note(N.G5, 0, 0.08, 0.1, N.E5); },
    tick: function () { note(N.E6, 0, 0.035, 0.04); },
    key: function () { note(820 + Math.random() * 260, 0, 0.03, 0.025); },
    nav: function () { [N.C5, N.E5, N.G5, N.C6].forEach(function (f, i) { note(f, i * 0.06, 0.1, 0.08); }); },
    ok: function () { [N.C5, N.E5, N.G5, N.C6].forEach(function (f, i) { note(f, i * 0.09, 0.2, 0.11); }); },
    bad: function () { note(230, 0, 0.18, 0.09, 150); note(200, 0.16, 0.24, 0.09, 120); },
    warn: function () { note(440, 0, 0.14, 0.09); note(440, 0.17, 0.14, 0.09); },
    info: function () { note(700, 0, 0.1, 0.08, 900); },
    coin: function () { note(N.B5, 0, 0.08, 0.12); note(N.E6, 0.08, 0.34, 0.12); },
    pop: function () { note(700 + Math.random() * 600, 0, 0.07, 0.1, 180); },
    stamp: function () { note(120, 0, 0.2, 0.2, 55); note(240, 0, 0.05, 0.08); },
    flip: function () { note(900, 0, 0.04, 0.06); note(600, 0.05, 0.05, 0.05); },
    combo: function (n) {
      n = clamp(n || 3, 3, 8);
      for (var i = 0; i < 5; i++) note(N.C5 * Math.pow(1.1225, i * 2), i * 0.06, 0.12, 0.1);
      note(N.C6 * Math.pow(1.1225, n - 3), 0.32, 0.28, 0.1);
    },
    badge: function () { [N.G5, N.C6, N.E6, N.G6].forEach(function (f, i) { note(f, i * 0.1, 0.22, 0.1); }); }
  };
  function play(n, arg) { if (UI.sound && SFX[n]) { try { SFX[n](arg); } catch (e) {} } }
  fx.play = play;
  w.__fxPlay = play;
  function buzz(ms) { if (UI.haptic && w.navigator && w.navigator.vibrate) { try { w.navigator.vibrate(ms || 8); } catch (e) {} } }

  /* ===== percikan dan hujan simbol (Web Animations, tanpa pustaka) ===== */
  var layer = null;
  function ensureLayer() { if (!layer || !layer.isConnected) { layer = mk('div'); layer.id = 'fx-layer'; d.body.appendChild(layer); } return layer; }
  function bit(x, y, spread, dur, i, fall, glyphs) {
    var L = ensureLayer();
    if (L.childElementCount > 180) return;
    var cols = [cssVar('--fg', '#0F1B3D'), cssVar('--acc', '#2447F5'), cssVar('--mark', '#FFE14D'), '#8FA8FF'];
    var p = mk('i', 'fx-bit'), s = 6 + Math.random() * 8, k = Math.random(), col = cols[i % 4];
    var a = Math.random() * 6.2832, r = spread * (0.4 + Math.random() * 0.6);
    var dx = Math.cos(a) * r, dy = Math.sin(a) * r - (fall ? 60 : 0), rot = (Math.random() - 0.5) * 540;
    if (glyphs && glyphs.length) {
      p.textContent = glyphs[i % glyphs.length];
      p.style.cssText = 'left:' + x + 'px;top:' + y + 'px;font-size:' + (15 + Math.random() * 15) + 'px;color:' + col;
    } else {
      p.style.cssText = 'width:' + s + 'px;height:' + s + 'px;left:' + x + 'px;top:' + y + 'px;background:' + col +
        ';border-radius:' + (k < 0.4 ? '50%' : '2px') + (k > 0.7 ? ';clip-path:polygon(50% 0,100% 100%,0 100%)' : '');
    }
    L.appendChild(p);
    var end = dy + (fall ? 160 : 30), ms = dur * 1000;
    var an = p.animate([
      { transform: 'translate(0,0) scale(0) rotate(0deg)', opacity: 1 },
      { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(1) rotate(' + rot + 'deg)', opacity: 1, offset: 0.4 },
      { transform: 'translate(' + dx + 'px,' + end + 'px) scale(1) rotate(' + rot + 'deg)', opacity: 0 }
    ], { duration: ms, easing: 'cubic-bezier(.2,.7,.3,1)', fill: 'forwards' });
    an.onfinish = function () { p.remove(); };
  }
  function burst(x, y, n, spread, dur, fall, glyphs) {
    if (reduce) return;
    for (var i = 0; i < n; i++) bit(x, y, spread, dur, i, fall, glyphs);
  }
  fx.burst = burst;
  var GLYPHS = ['π', '∑', '√', '∫', '∞', 'Δ', '≈', '±', 'θ', '%'];
  function rain() {
    if (reduce) return;
    var L = ensureLayer(), W = w.innerWidth;
    for (var i = 0; i < 34; i++) {
      (function (i) {
        setTimeout(function () {
          if (L.childElementCount > 220) return;
          var p = mk('i', 'fx-bit'), x = Math.random() * W, sz = 18 + Math.random() * 26;
          p.textContent = pick(GLYPHS);
          p.style.cssText = 'left:' + x + 'px;top:-40px;font-size:' + sz + 'px;color:' + pick([cssVar('--acc', '#2447F5'), cssVar('--mark', '#FFE14D'), cssVar('--fg', '#0F1B3D')]);
          L.appendChild(p);
          var an = p.animate([
            { transform: 'translateY(0) rotate(0deg)', opacity: 1 },
            { transform: 'translateY(' + (w.innerHeight + 90) + 'px) rotate(' + ((Math.random() - 0.5) * 720) + 'deg)', opacity: 0.9 }
          ], { duration: 1800 + Math.random() * 1400, easing: 'cubic-bezier(.3,.1,.6,1)', fill: 'forwards' });
          an.onfinish = function () { p.remove(); };
        }, i * 70);
      })(i);
    }
  }

  /* ===== maskot ===== */
  var SAY = {
    ok: ['Mantap!', 'Yeay, benar!', 'Keren banget!', 'Pintar!', 'Hasilnya pas!'],
    bad: ['Gak apa-apa, coba lagi ya', 'Hampir! Periksa lagi.', 'Semangat, kamu bisa!', 'Ups, cek lagi ya'],
    wow: ['Hmm, perhatikan ini ya', 'Eh, ada peringatan'],
    combo: ['Kombo! 🔥', 'Beruntun terus!', 'Tak terhentikan!'],
    badge: ['Lencana baru! 🏅', 'Wah, dapat lencana!'],
    idle: ['Pilih tool, yuk!', 'Tekan Ctrl+K untuk cari cepat.', 'Ketuk simbol yang melayang itu!', 'Tandai tool favoritmu dengan ★.', 'Coba kuis, ada kombo dan lencana!']
  };
  var mc = null, mcBubble = null, mcTimer = 0;
  var MC_SVG = '<svg viewBox="0 0 64 68" aria-hidden="true">' +
    '<line class="mc-st" x1="32" y1="13" x2="32" y2="6" stroke-width="3" stroke-linecap="round"/><circle class="mc-tip" cx="32" cy="4.5" r="3.5"/>' +
    '<rect class="mc-body" x="7" y="12" width="50" height="46" rx="15"/><rect class="mc-body" x="19" y="55" width="9" height="9" rx="3"/><rect class="mc-body" x="36" y="55" width="9" height="9" rx="3"/>' +
    '<rect class="mc-body" x="7" y="12" width="50" height="46" rx="15" style="stroke:none"/>' +
    '<rect class="mc-face" x="13" y="19" width="38" height="29" rx="10"/>' +
    '<g class="mc-eyes e-idle"><ellipse cx="25" cy="32" rx="3.2" ry="4.2"/><ellipse cx="39" cy="32" rx="3.2" ry="4.2"/></g>' +
    '<g class="e-ok"><path d="M21.5 34 Q25 28 28.5 34"/><path d="M35.5 34 Q39 28 42.5 34"/></g>' +
    '<path class="m-idle" d="M27 40 Q32 44 37 40"/><path class="m-ok" d="M24 38 Q32 49 40 38 Z"/>' +
    '<path class="m-bad" d="M26 44 Q32 37 38 44"/><ellipse class="m-wow" cx="32" cy="41" rx="3.4" ry="4.4"/>' +
    '<path class="tear" d="M44 35 q-2.6 4 0 6.2 q2.6 -2.2 0 -6.2z"/><circle class="ck" cx="18" cy="40" r="2.6"/><circle class="ck" cx="46" cy="40" r="2.6"/></svg>';
  function buildMascot() {
    mc = mk('div'); mc.id = 'fx-mascot'; mc.setAttribute('role', 'img'); mc.setAttribute('aria-label', 'Maskot Pi');
    mc.innerHTML = '<div class="mc-bubble" role="status" aria-live="polite"></div>' + MC_SVG;
    d.body.appendChild(mc);
    mcBubble = $('.mc-bubble', mc);
    mc.addEventListener('click', function () { buzz(10); play('tick'); react('', pick(SAY.idle), 3200); });
    setTimeout(function () { react('', 'Halo! Aku Pi 👋', 3000); }, 1800);
  }
  function react(kind, text, ms) {
    if (!mc || !UI.mascot) return;
    mc.classList.remove('is-ok', 'is-bad', 'is-wow');
    void mc.offsetWidth;
    if (kind) mc.classList.add('is-' + kind);
    clearTimeout(mcTimer);
    if (text) { mcBubble.textContent = text; mc.classList.add('talk'); }
    mcTimer = setTimeout(function () { mc.classList.remove('talk', 'is-ok', 'is-bad', 'is-wow'); }, ms || 2400);
  }

  /* ===== dock + panel pengaturan ===== */
  var dock, setp, snd;
  function paintSnd() {
    snd.textContent = UI.sound ? '🔊' : '🔇';
    snd.setAttribute('aria-pressed', String(UI.sound));
    snd.setAttribute('aria-label', UI.sound ? 'Matikan suara' : 'Nyalakan suara');
  }
  function toggleBtn(key, label) {
    return '<button type="button" class="fx-opt" data-tg="' + key + '" aria-pressed="false">' + label + '</button>';
  }
  function buildDock() {
    dock = mk('div'); dock.id = 'fx-dock';
    dock.innerHTML = '<button type="button" class="fx-dk" id="fx-dk-search" aria-label="Cari tool (Ctrl+K)" title="Cari tool (Ctrl+K)">🔍</button>' +
      '<button type="button" class="fx-dk" id="fx-dk-set" aria-label="Pengaturan" aria-haspopup="dialog" aria-expanded="false" title="Pengaturan">⚙️</button>' +
      '<button type="button" class="fx-dk" id="fx-dk-snd" title="Suara"></button>';
    d.body.appendChild(dock);
    snd = $('#fx-dk-snd', dock); paintSnd();

    setp = mk('div'); setp.id = 'fx-set'; setp.hidden = true;
    setp.setAttribute('role', 'dialog'); setp.setAttribute('aria-label', 'Pengaturan tampilan dan suara');
    function bgBtns(keys) {
      return keys.map(function (k) {
        return '<button type="button" class="fx-opt" data-bg="' + k + '" aria-pressed="false"><span class="fx-sw" style="background:' + BG_COL[k] + '"></span>' + BGS[k] + '</button>';
      }).join('');
    }
    var bgs = bgBtns(['aurora', 'senja', 'samudra', 'malam']) + '</div><div class="fx-opts" style="margin-top:6px">' + bgBtns(['grid', 'ruled', 'blueprint', 'dots', 'dark']);
    var packs = Object.keys(PACK_NAME).map(function (k) {
      return '<button type="button" class="fx-opt" data-pack="' + k + '" aria-pressed="false">' + PACK_NAME[k] + '</button>';
    }).join('');
    setp.innerHTML = '<h4>Latar</h4><div class="fx-opts">' + bgs + '</div>' +
      '<h4>Suara</h4><div class="fx-opts">' + toggleBtn('sound', 'Suara aktif') + packs + '</div>' +
      '<div class="fx-row"><span aria-hidden="true">🔈</span><input id="fx-vol" type="range" min="0" max="100" step="5" aria-label="Volume"><span aria-hidden="true">🔊</span>' +
      '<button type="button" class="fx-opt" id="fx-test">Coba</button></div>' +
      '<h4>Lainnya</h4><div class="fx-opts">' + toggleBtn('haptic', 'Getar di HP') + toggleBtn('symbols', 'Simbol melayang') + toggleBtn('mascot', 'Maskot') + toggleBtn('intro', 'Animasi pembuka') + toggleBtn('lite', 'Mode hemat') +
      '<button type="button" class="fx-opt" id="fx-retour">Ulangi tur</button></div>' +
      '<h4>Pintasan</h4><div class="fx-r-d" style="color:var(--muted);font-size:.85rem;line-height:1.5">Ctrl+K atau / untuk cari cepat. Esc untuk menutup.</div>';
    d.body.appendChild(setp);
    paintSet();

    dock.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      buzz(8);
      if (b.id === 'fx-dk-search') { play('click'); openSearch(); }
      else if (b.id === 'fx-dk-set') { play('click'); toggleSet(); }
      else if (b.id === 'fx-dk-snd') { UI.sound = !UI.sound; saveUI(); paintSnd(); paintSet(); if (UI.sound) play('ok'); }
    });
    setp.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      buzz(8);
      if (b.hasAttribute('data-bg')) { UI.bg = b.getAttribute('data-bg'); applyUI(); }
      else if (b.hasAttribute('data-pack')) { UI.pack = b.getAttribute('data-pack'); }
      else if (b.hasAttribute('data-tg')) {
        var k = b.getAttribute('data-tg'); UI[k] = !UI[k]; applyUI(); paintSnd();
        if (k === 'mascot' && UI.mascot) react('ok', 'Aku kembali!');
      }
      else if (b.id === 'fx-test') { play('ok'); saveUI(); return; }
      else if (b.id === 'fx-retour') { toggleSet(false); startTour(true); return; }
      saveUI(); paintSet(); play('click');
    });
    $('#fx-vol', setp).addEventListener('input', function (e) { UI.vol = clamp(parseInt(e.target.value, 10) / 100, 0, 1); saveUI(); });
    $('#fx-vol', setp).addEventListener('change', function () { play('click'); });
  }
  function paintSet() {
    $$('[data-bg]', setp).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-bg') === UI.bg)); });
    $$('[data-pack]', setp).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-pack') === UI.pack)); });
    $$('[data-tg]', setp).forEach(function (b) { b.setAttribute('aria-pressed', String(!!UI[b.getAttribute('data-tg')])); });
    $('#fx-vol', setp).value = Math.round(UI.vol * 100);
  }
  function toggleSet(force) {
    var show = force === undefined ? setp.hidden : force;
    setp.hidden = !show;
    $('#fx-dk-set', dock).setAttribute('aria-expanded', String(show));
    if (show) { var f = $('[data-bg]', setp); if (f) f.focus(); }
  }

  /* ===== pencarian cepat ===== */
  var sv = { el: null, input: null, list: null, items: [], sel: 0, back: null };
  function matchTools(q) {
    var all = w.__fxTools || [], tk = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!tk.length) {
      var fav = all.filter(function (t) { return t.f; });
      var rec = all.filter(function (t) { return !t.f && t.r; }).sort(function (a, b) { return a.r - b.r; });
      return fav.concat(rec, all.filter(function (t) { return !t.f && !t.r; }));
    }
    var out = [];
    all.forEach(function (t) {
      var name = t.n.toLowerCase(), hay = name + ' ' + t.d.toLowerCase() + ' ' + t.c.toLowerCase(), sc = 0, ok = true;
      tk.forEach(function (k) { var p = hay.indexOf(k); if (p < 0) ok = false; else sc += (name.indexOf(k) >= 0 ? 0 : 60) + p; });
      if (ok) out.push({ t: t, s: sc - (t.f ? 25 : 0) });
    });
    out.sort(function (a, b) { return a.s - b.s; });
    return out.map(function (o) { return o.t; });
  }
  function renderResults() {
    sv.items = matchTools(sv.input.value);
    sv.sel = clamp(sv.sel, 0, Math.max(0, sv.items.length - 1));
    sv.list.innerHTML = '';
    if (!sv.items.length) { sv.list.appendChild(mk('li', 'fx-r-none')).textContent = 'Tidak ada tool yang cocok.'; return; }
    sv.items.forEach(function (t, i) {
      var li = mk('li', 'fx-r'); li.setAttribute('role', 'option'); li.setAttribute('aria-selected', String(i === sv.sel)); li.tabIndex = -1;
      var box = mk('div'); var a = mk('div', 'fx-r-t'), b = mk('div', 'fx-r-d');
      a.textContent = t.n; b.textContent = t.d; box.appendChild(a); box.appendChild(b); li.appendChild(box);
      var tag = mk('span', 'fx-r-tag'); tag.textContent = t.f ? '★ Favorit' : (t.r ? 'Terakhir' : t.c); li.appendChild(tag);
      li.addEventListener('pointermove', function () { if (sv.sel !== i) { sv.sel = i; markSel(); } });
      li.addEventListener('click', function () { chooseTool(i); });
      sv.list.appendChild(li);
    });
  }
  function markSel() {
    $$('.fx-r', sv.list).forEach(function (li, i) {
      li.setAttribute('aria-selected', String(i === sv.sel));
      if (i === sv.sel && li.scrollIntoView) li.scrollIntoView({ block: 'nearest' });
    });
  }
  function buildSearch() {
    sv.el = mk('div', 'fx-ov'); sv.el.id = 'fx-search'; sv.el.hidden = true;
    sv.el.innerHTML = '<div class="fx-ov-box" role="dialog" aria-modal="true" aria-label="Cari tool">' +
      '<input id="fx-q" type="text" autocomplete="off" spellcheck="false" placeholder="Cari tool: matriks, kuis, password..." aria-label="Cari tool">' +
      '<ul id="fx-res" role="listbox"></ul><div class="fx-ov-hint">↑ ↓ pilih · Enter buka · Esc tutup</div></div>';
    d.body.appendChild(sv.el);
    sv.input = $('#fx-q', sv.el); sv.list = $('#fx-res', sv.el);
    sv.input.addEventListener('input', function () { sv.sel = 0; renderResults(); play('key'); });
    sv.input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); sv.sel = Math.min(sv.items.length - 1, sv.sel + 1); markSel(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sv.sel = Math.max(0, sv.sel - 1); markSel(); }
      else if (e.key === 'Enter') { e.preventDefault(); chooseTool(sv.sel); }
    });
    sv.el.addEventListener('pointerdown', function (e) { if (e.target === sv.el) closeSearch(); });
  }
  function openSearch() {
    if (!sv.el.hidden) return;
    toggleSet(false);
    sv.el.hidden = false; sv.input.value = ''; sv.sel = 0; renderResults();
    setTimeout(function () { sv.input.focus(); }, 30);
  }
  function closeSearch() { if (sv.el && !sv.el.hidden) { sv.el.hidden = true; sv.input.blur(); } }
  function chooseTool(i) {
    var t = sv.items[i]; if (!t) return;
    closeSearch(); goIdx(t.i);
  }
  function goIdx(i) {
    var tries = 0;
    (function attempt() {
      var btn = $('.st-key-jump_' + i + ' button');
      if (btn) { play('nav'); transition(function () { btn.click(); }); }
      else if (tries++ < 25) setTimeout(attempt, 100);
    })();
  }
  function transition(action) { if (fx.runTransition) fx.runTransition(action); else action(); }

  /* ===== simbol matematika melayang (bisa meletus) ===== */
  var syms = [];
  var SYM_DEF = [[5, 12, 'π', 64, ''], [88, 16, '∑', 58, 'ol'], [12, 58, '√', 70, 'hl'], [91, 62, '∫', 72, ''], [47, 5, '∞', 52, 'ol'],
                 [74, 86, 'Δ', 54, ''], [26, 88, '≈', 48, 'hl'], [62, 36, 'θ', 44, 'ol'], [3, 84, '±', 46, ''], [96, 38, '%', 40, 'ol']];
  function symStyle(el, fresh) {
    function r(a, b) { return a + Math.random() * (b - a); }
    el.style.setProperty('--d', r(5, 9).toFixed(1) + 's');
    el.style.setProperty('--dl', (-r(0, 6)).toFixed(1) + 's');
    el.style.setProperty('--dx', r(-26, 26).toFixed(0) + 'px');
    el.style.setProperty('--dy', r(14, 38).toFixed(0) + 'px');
    el.style.setProperty('--r0', r(-18, 0).toFixed(0) + 'deg');
    el.style.setProperty('--r1', r(0, 20).toFixed(0) + 'deg');
    if (fresh) { el.style.left = r(3, 94).toFixed(1) + '%'; el.style.top = r(4, 90).toFixed(1) + '%'; }
  }
  function buildSymbols() {
    if (d.getElementById('fx-syms')) return;
    var app = $('[data-testid="stApp"]') || d.body;
    var wrap = mk('div', 'fx-doodles'); wrap.id = 'fx-syms'; wrap.setAttribute('aria-hidden', 'true');
    SYM_DEF.forEach(function (df) {
      var s = mk('i', 'sym' + (df[4] ? ' ' + df[4] : '')); s.textContent = df[2];
      s.style.left = df[0] + '%'; s.style.top = df[1] + '%'; s.style.fontSize = df[3] + 'px';
      symStyle(s, false); wrap.appendChild(s); syms.push(s);
    });
    var ref = d.getElementById('fx-aurora');
    app.insertBefore(wrap, ref ? ref.nextSibling : app.firstChild);
  }
  function covered(x, y) {
    var el = d.elementFromPoint(x, y), app = $('[data-testid="stApp"]') || d.body;
    if (el && el.closest && el.closest('#fx-set,#fx-search,#fx-tour,#fx-dock,#fx-mascot')) return true;
    while (el && el !== app && el !== d.body && el !== root) {
      var bg = w.getComputedStyle(el).backgroundColor;
      if (bg && bg !== 'transparent') {
        var m = /rgba?\(([^)]+)\)/.exec(bg);
        if (m) { var p = m[1].split(','); if ((p.length > 3 ? parseFloat(p[3]) : 1) > 0.6) return true; }
      }
      el = el.parentElement;
    }
    return false;
  }
  var lastPop = 0;
  function popSym(s) {
    if (s.classList.contains('pop') || reduce && s.style.visibility === 'hidden') return;
    var r = s.getBoundingClientRect();
    s.classList.remove('back'); s.classList.add('pop');
    burst(r.left + r.width / 2, r.top + r.height / 2, 11, 70, 0.8, false, [s.textContent, '✦', '•']);
    if (nowMs() - lastPop > 110) { play('pop'); buzz(12); lastPop = nowMs(); }
    setTimeout(function () { s.style.visibility = 'hidden'; }, reduce ? 0 : 300);
    setTimeout(function () {
      symStyle(s, true); s.style.visibility = ''; s.classList.remove('pop'); s.classList.add('back');
    }, 2300 + Math.random() * 2200);
  }
  function hitSym(x, y) {
    if (!UI.symbols) return;
    for (var i = 0; i < syms.length; i++) {
      var s = syms[i]; if (s.classList.contains('pop')) continue;
      var r = s.getBoundingClientRect();
      if (x >= r.left - 8 && x <= r.right + 8 && y >= r.top - 8 && y <= r.bottom + 8 && !covered(x, y)) { popSym(s); return; }
    }
  }

  /* ===== angka naik dari 0 ===== */
  var NUM_RE = /^([^\d\-\u2212+]{0,4}?)([\-\u2212+]?\d[\d,]*(?:\.\d+)?)(\s?[%a-zA-Z\u00B2\u00B3\u00B0]{0,10})$/;
  function leafText(el) {
    var e = el;
    while (e.children.length === 1 && e.childNodes.length === 1) e = e.children[0];
    return (e.childNodes.length === 1 && e.firstChild.nodeType === 3) ? e.firstChild : null;
  }
  function parseNum(s) {
    var m = NUM_RE.exec(s); if (!m) return null;
    var raw = m[2], sign = '', c0 = raw.charAt(0);
    if (c0 === '-' || c0 === '\u2212' || c0 === '+') { sign = c0; raw = raw.slice(1); }
    var clean = raw.replace(/,/g, ''), dot = clean.indexOf('.'), v = parseFloat(clean);
    if (!isFinite(v) || v > 1e15) return null;
    return { pre: m[1], sign: sign, value: (sign === '' || sign === '+') ? v : -v, dec: dot >= 0 ? clean.length - dot - 1 : 0, group: raw.indexOf(',') >= 0, post: m[3] };
  }
  function numAnim(el) {
    var tn = leafText(el); if (!tn) return;
    var txt = tn.nodeValue;
    if (el.__fxN === txt || el.hasAttribute('data-fxanim')) return;
    el.__fxN = txt;
    if (reduce) return;
    var P = parseNum(txt.trim()); if (!P) return;
    function fmtv(v) {
      var s = Math.abs(v).toLocaleString('en-US', { minimumFractionDigits: P.dec, maximumFractionDigits: P.dec, useGrouping: P.group });
      var sg = /^[0.,]*$/.test(s) ? '' : (P.sign === '+' ? '+' : (P.value < 0 ? (P.sign || '-') : ''));
      return P.pre + sg + s + P.post;
    }
    var t0 = w.performance.now(), dur = clamp(520 + Math.log10(Math.abs(P.value) + 1) * 90, 600, 1100), last = fmtv(0);
    el.setAttribute('data-fxanim', '1');
    tn.nodeValue = last;
    function done(restore) { el.removeAttribute('data-fxanim'); if (restore) tn.nodeValue = txt; }
    (function frame(t) {
      if (!tn.parentNode || tn.nodeValue !== last) { done(false); return; }
      var k = clamp((t - t0) / dur, 0, 1);
      if (k >= 1) { done(true); return; }
      last = fmtv(P.value * (1 - Math.pow(1 - k, 3)));
      tn.nodeValue = last;
      w.requestAnimationFrame(frame);
    })(t0);
  }

  /* ===== peristiwa dari Python, kartu hasil, timer kuis, hidrasi ===== */
  var lastUser = 0, lastBtn = null, lastBtnAt = 0, lastField = null, lastFb = 0;
  function recentUser() { return nowMs() - lastUser < 2400; }
  function pageCat() { var e = $('.fx-page'); return e ? e.getAttribute('data-cat') : ''; }
  function shake(el) {
    if (!el || !el.classList || reduce) return;
    el.classList.remove('fx-shake'); void el.offsetWidth; el.classList.add('fx-shake');
    setTimeout(function () { el.classList.remove('fx-shake'); }, 600);
  }
  var seenEvt = {};
  function evtScan() {
    $$('.fx-evt').forEach(function (el) {
      var id = el.getAttribute('data-id'); if (!id || seenEvt[id]) return;
      seenEvt[id] = 1;
      if (!recentUser()) return;
      var k = el.getAttribute('data-evt'), n = parseInt(el.getAttribute('data-n'), 10) || 0;
      if (k === 'combo') { setTimeout(function () { play('combo', n); react('ok', pick(SAY.combo)); }, 350); }
      else if (k === 'badge') { setTimeout(function () { play('badge'); react('ok', pick(SAY.badge), 3200); }, 700); }
    });
  }
  function bigScan() {
    $$('.bigres').forEach(function (el) {
      var bn = $('.bn', el); if (bn) numAnim(bn);
      if (el.hasAttribute('data-fxs')) return;
      el.setAttribute('data-fxs', '1');
      if (!recentUser()) return;
      var bad = el.classList.contains('bad'), warn = el.classList.contains('warn');
      setTimeout(function () {
        play(bad ? 'bad' : 'stamp');
        if (bad) react('bad', pick(SAY.bad));
        else if (warn) react('wow', pick(SAY.wow));
        else {
          setTimeout(function () { play(pageCat() === 'Keuangan' ? 'coin' : 'ok'); }, 130);
          react('ok', pick(SAY.ok));
          var r = el.getBoundingClientRect(); burst(r.right - 70, r.top + 30, 14, 90, 0.9, false);
        }
      }, 340);
    });
  }
  var T = null, tIv = 0;
  function timerTick() {
    if (!T) return;
    var el = $('.qtimer'); if (!el) { clearInterval(tIv); T = null; return; }
    var rem = Math.max(0, (T.end - nowMs()) / 1000), bar = $('.qt-bar i', el), num = $('.qt-num', el);
    if (bar) bar.style.transform = 'scaleX(' + (rem / T.total).toFixed(4) + ')';
    if (num) num.textContent = String(Math.ceil(rem));
    el.classList.toggle('low', rem <= 5);
    var sec = Math.ceil(rem);
    if (rem > 0 && rem <= 5 && sec !== T.lastSec) { T.lastSec = sec; play('tick'); }
    if (rem <= 0 && !T.fired && T.tries++ < 60) {
      var b = $('.st-key-quiz_timeout button');
      if (b) { T.fired = true; b.click(); }
    }
  }
  function timerScan() {
    var el = $('.qtimer');
    if (!el) { if (T) { clearInterval(tIv); T = null; } return; }
    if (!el.__fxBuilt) {
      el.__fxBuilt = true;
      el.innerHTML = '<div class="qt-bar"><i></i></div><span class="qt-num" aria-live="off"></span>';
      el.setAttribute('role', 'timer');
    }
    var qid = el.getAttribute('data-qid');
    if (!T || T.qid !== qid) {
      clearInterval(tIv);
      var left = parseFloat(el.getAttribute('data-left')), total = parseFloat(el.getAttribute('data-total')) || 20;
      T = { qid: qid, end: nowMs() + (isFinite(left) ? left : total) * 1000, total: total, fired: false, lastSec: -1, tries: 0 };
      tIv = setInterval(timerTick, 100);
    }
    timerTick();
  }
  var hyd = { tries: 0, at: 0, done: false };
  function hydrateScan() {
    if (hyd.done) return;
    if ($('.fx-evts[data-hyd="1"]')) { hyd.done = true; return; }
    var inp = $('.st-key-fx_sync input');
    if (!inp || hyd.tries >= 5 || nowMs() - hyd.at < 2500) return;
    hyd.tries++; hyd.at = nowMs();
    var saved = ls('fairus_state'), val = (saved && saved.length > 1) ? saved : '{}';
    try {
      var setter = Object.getOwnPropertyDescriptor(w.HTMLInputElement.prototype, 'value').set;
      setter.call(inp, val);
      inp.dispatchEvent(new Event('input', { bubbles: true }));
      ['keydown', 'keypress', 'keyup'].forEach(function (t) {
        inp.dispatchEvent(new KeyboardEvent(t, { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, charCode: 13, bubbles: true }));
      });
      inp.dispatchEvent(new FocusEvent('focusout', { bubbles: true }));
    } catch (e) {}
  }
  function baseScan() {
    $$('[data-testid="stMetricValue"], [data-testid="stAlert"] strong').forEach(numAnim);
    bigScan(); evtScan(); timerScan(); hydrateScan(); maybeTour(); revScan();
  }

  /* ===== umpan balik alert: suara, maskot, getar tombol ===== */
  function alertKind(a) {
    var n = a.querySelector('[data-baseweb="notification"]'), k = (n && n.getAttribute('kind')) || '';
    if (!k) { var c = a.querySelector('[data-testid^="stAlertContent"]'); k = c ? c.getAttribute('data-testid') : ''; }
    k = k.toLowerCase();
    if (/positive|success/.test(k)) return 'ok';
    if (/negative|error/.test(k)) return 'bad';
    if (/warning/.test(k)) return 'warn';
    return 'info';
  }
  function feedback(muts) {
    var now = nowMs();
    if (now - lastUser > 1800 || now - lastFb < 350) return;
    var hit = null, added = false;
    for (var i = 0; i < muts.length && !hit; i++) {
      var m = muts[i], t = m.target.nodeType === 1 ? m.target : m.target.parentElement;
      var a = t && t.closest ? t.closest('[data-testid="stAlert"]') : null;
      if (!a && m.addedNodes) {
        for (var j = 0; j < m.addedNodes.length && !a; j++) {
          var nd = m.addedNodes[j];
          if (nd.nodeType === 1) {
            a = nd.matches('[data-testid="stAlert"]') ? nd : nd.querySelector('[data-testid="stAlert"]');
            if (a) added = true;
          }
        }
      }
      if (a) hit = a;
    }
    if (!hit) return;
    lastFb = now;
    var kind = alertKind(hit);
    play(kind === 'ok' && pageCat() === 'Keuangan' ? 'coin' : kind);
    if (kind === 'bad') {
      var target = (lastBtn && lastBtn.isConnected && now - lastBtnAt < 3000) ? lastBtn : lastField;
      shake(target); shake(hit); react('bad', pick(SAY.bad)); buzz([20, 40, 20]);
    } else if (kind === 'ok') {
      react('ok', pick(SAY.ok));
      if (added) { var r = hit.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 2, 24, 160, 1.3, true); }
    } else if (kind === 'warn') react('wow', pick(SAY.wow));
    var M = w.Motion || w.motion;
    if (M && M.animate) M.animate(hit, { scale: [0.95, 1] }, { duration: 0.4, ease: [0.22, 1, 0.36, 1] });
  }

  /* ===== tur singkat 3 langkah ===== */
  var tourEl = null, tourTried = false;
  var STEPS = [
    { sel: '.hero', t: 'Selamat datang di FAIRUS Suite', d: 'Ini Beranda. Gulir ke bawah dan ketuk kartu tool mana pun untuk membukanya. Tool favorit dan yang terakhir kamu pakai akan naik ke atas.' },
    { sel: '#fx-dk-search', t: 'Cari cepat', d: 'Ketuk ikon cari, atau tekan Ctrl+K, lalu lompat ke tool mana pun dari halaman apa saja.' },
    { sel: '#fx-dk-set', t: 'Atur sesukamu', d: 'Ganti latar, paket suara, dan volume, atau matikan maskot. Simbol matematika yang melayang juga bisa kamu ketuk!' }
  ];
  function startTour(force) {
    if (tourEl) return;
    if (!force && ls('fairus_tour')) return;
    var i = 0;
    tourEl = mk('div'); tourEl.id = 'fx-tour';
    tourEl.innerHTML = '<div class="tr-hole"></div><div class="tr-card" role="dialog" aria-modal="true" aria-label="Tur singkat"><h4></h4><p></p>' +
      '<div class="tr-foot"><span class="tr-n"></span><button type="button" class="fx-tr-btn" data-a="skip">Lewati</button>' +
      '<button type="button" class="fx-tr-btn go" data-a="next">Lanjut</button></div></div>';
    d.body.appendChild(tourEl);
    var hole = $('.tr-hole', tourEl), card = $('.tr-card', tourEl);
    function end() { ls('fairus_tour', '1'); if (tourEl) { tourEl.remove(); tourEl = null; } }
    function show() {
      var s = STEPS[i], t = $(s.sel), W = w.innerWidth, H = w.innerHeight;
      $('h4', card).textContent = s.t; $('p', card).textContent = s.d;
      $('.tr-n', card).textContent = (i + 1) + ' / ' + STEPS.length;
      $('.go', card).textContent = i === STEPS.length - 1 ? 'Mulai' : 'Lanjut';
      var r = t ? t.getBoundingClientRect() : { left: W / 2, top: H / 2, width: 0, height: 0, bottom: H / 2 };
      if (t && (r.bottom < 0 || r.top > H)) { try { t.scrollIntoView({ block: 'center' }); } catch (e) {} r = t.getBoundingClientRect(); }
      var pad = t ? 8 : 0, top = Math.max(0, r.top - pad), bottom = Math.min(H, r.top + r.height + pad);
      hole.style.cssText = 'left:' + (r.left - pad) + 'px;top:' + top + 'px;width:' + (r.width + pad * 2) + 'px;height:' + Math.max(0, bottom - top) + 'px';
      var ch = card.offsetHeight, cy = (bottom + ch + 16 < H) ? bottom + 12 : Math.max(12, top - ch - 12);
      if (!t || (cy < top && cy + ch > top)) cy = Math.max(12, H / 2 - ch / 2);
      cy = clamp(cy, 12, Math.max(12, H - ch - 12));
      card.style.top = cy + 'px';
      card.style.left = clamp(r.left + r.width / 2 - card.offsetWidth / 2, 12, W - card.offsetWidth - 12) + 'px';
      $('.go', card).focus();
    }
    tourEl.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      play('click'); buzz(8);
      if (b.getAttribute('data-a') === 'skip') end();
      else if (i >= STEPS.length - 1) { end(); react('ok', 'Selamat menjelajah! 🎉', 3000); }
      else { i++; show(); }
    });
    show();
  }
  function maybeTour() {
    if (tourTried || ls('fairus_tour')) return;
    if ($('.hero') && $('.fx-grid')) { tourTried = true; setTimeout(function () { startTour(false); }, 1500); }
  }

  /* ===== easter egg: ketuk logo 5 kali ===== */
  var egg = { n: 0, t: 0 };
  function eggTap(e) {
    var now = nowMs();
    egg.n = (now - egg.t < 1400) ? egg.n + 1 : 1; egg.t = now;
    if (egg.n < 5) return;
    egg.n = 0;
    play('badge'); play('combo', 8); buzz([30, 40, 30, 40, 60]);
    rain();
    react('ok', 'Kamu menemukan rahasiaku! π ≈ 3,14159265…', 5200);
    root.classList.add('fx-rainbow');
    setTimeout(function () { root.classList.remove('fx-rainbow'); }, 5500);
  }

  /* ===== interaksi global ===== */
  function bindGlobal() {
    ['pointerdown', 'keydown', 'change'].forEach(function (ev) {
      d.addEventListener(ev, function () { lastUser = nowMs(); }, true);
    });
    d.addEventListener('pointerdown', function (e) {
      audio();
      var t = e.target;
      if (t && t.closest) {
        if (t.closest('button, [role="button"], [role="tab"], .fx-card, label, [data-baseweb="select"]')) buzz(8);
        if (t.closest('.hero-logo, .tool-ic, .nv-logo')) eggTap(e);
      }
      if (e.pointerType !== 'mouse') hitSym(e.clientX, e.clientY);
      if (setp && !setp.hidden && !t.closest('#fx-set, #fx-dk-set')) toggleSet(false);
    }, true);
    d.addEventListener('focusin', function (e) {
      lastField = e.target.closest ? e.target.closest('[data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"]') : null;
    });
    var mv = 0, mx = 0, my = 0;
    d.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      mx = e.clientX; my = e.clientY;
      if (!mv) mv = w.requestAnimationFrame(function () { mv = 0; hitSym(mx, my); });
    });
    d.addEventListener('click', function (e) {
      if (!e.isTrusted) return;
      var t = e.target; if (!t.closest || t.closest('#fx-dock, #fx-set, #fx-search, #fx-tour, #fx-mascot')) return;
      var cp = t.closest('.br-copy');
      if (cp) { doCopy(cp); return; }
      var ct = t.closest('.cta[data-act]');
      if (ct) { play('click'); doCta(ct); return; }
      var fav = t.closest('.fx-fav');
      if (fav) { var fb = $('.st-key-fav_toggle button'); if (fb) { play('click'); fb.click(); } return; }
      var card = t.closest('.fx-card[data-go]');
      if (card) { openCard(card); return; }
      if (t.closest('.st-key-back_home button')) { play('nav'); transition(function () {}); return; }
      var hit = t.closest('button, [role="tab"], [role="option"], [data-baseweb="checkbox"], [data-baseweb="radio"], [data-baseweb="select"]');
      if (!hit) return;
      play('click');
      if (hit.matches('button')) { lastBtn = hit; lastBtnAt = nowMs(); }
      if (hit.matches('button, [role="tab"]')) burst(e.clientX, e.clientY, 7, 38, 0.7, false);
    }, true);
    d.addEventListener('keydown', function (e) {
      var tg = e.target, typing = tg && tg.matches && tg.matches('input, textarea, select, [contenteditable="true"]');
      if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); openSearch(); return; }
      if (e.key === '/' && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); openSearch(); return; }
      if (e.key === 'Escape') {
        if (sv.el && !sv.el.hidden) closeSearch();
        else if (setp && !setp.hidden) { toggleSet(false); $('#fx-dk-set', dock).focus(); }
        else if (tourEl) { ls('fairus_tour', '1'); tourEl.remove(); tourEl = null; }
        return;
      }
      if ((e.key === 'Enter' || e.key === ' ') && tg && tg.matches) {
        if (tg.matches('.fx-card[data-go]')) { e.preventDefault(); openCard(tg); }
        else if (tg.matches('.cta[data-act]')) { e.preventDefault(); play('click'); doCta(tg); }
        else if (tg.matches('.br-copy')) { e.preventDefault(); doCopy(tg); }
        else if (tg.matches('.fx-fav')) { e.preventDefault(); var fb = $('.st-key-fav_toggle button'); if (fb) { play('click'); fb.click(); } }
      }
    }, true);
    var lastHover = null, lastKey = 0;
    d.addEventListener('pointerover', function (e) {
      if (e.pointerType !== 'mouse' || !e.target.closest) return;
      var c = e.target.closest('.fx-card, .stButton button');
      if (c && c !== lastHover) { lastHover = c; if (ctx && ctx.state === 'running') play('tick'); }
      else if (!c) { lastHover = null; }
    });
    d.addEventListener('input', function (e) {
      var now = nowMs();
      if (now - lastKey < 70) return;
      lastKey = now;
      if (e.target.matches && e.target.matches('input, textarea') && !e.target.closest('#fx-search')) play('key');
    }, true);
  }
  function openCard(card) {
    var btn = $('.st-key-go_' + card.getAttribute('data-go') + ' button');
    if (!btn) return;
    play('nav');
    var r = card.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top + r.height / 2, 12, 80, 0.8, false);
    transition(function () { btn.click(); });
  }


  /* ===== aurora, layar pembuka, scroll (arah, kecepatan, parallax, muncul sesuai arah) ===== */
  var aur = null, progEl = null, topBtn = null;
  function buildAurora() {
    if (d.getElementById('fx-aurora')) return;
    var app = $('[data-testid="stApp"]') || d.body;
    aur = mk('div'); aur.id = 'fx-aurora'; aur.setAttribute('aria-hidden', 'true');
    aur.innerHTML = '<i class="b1"></i><i class="b2"></i><i class="b3"></i><i class="b4"></i>';
    app.insertBefore(aur, app.firstChild);
  }
  function intro() {
    if (reduce || !UI.intro) return;
    try { if (w.sessionStorage.getItem('fairus_intro')) return; w.sessionStorage.setItem('fairus_intro', '1'); } catch (e) {}
    var el = mk('div'); el.id = 'fx-intro'; el.setAttribute('aria-hidden', 'true');
    var word = 'FAIRUS'.split('').map(function (c, i) { return '<span style="--i:' + i + '">' + c + '</span>'; }).join('');
    el.innerHTML = '<div class="in-panel top"></div><div class="in-panel bot"></div><div class="in-core"><div class="in-logo">⚡</div>' +
      '<div class="in-word">' + word + '</div><div class="in-sub">Ultimate Suite</div><div class="in-bar"><i></i></div></div>';
    d.body.appendChild(el);
    function openNow() { el.classList.add('open'); }
    el.addEventListener('pointerdown', openNow);
    setTimeout(openNow, 1700);
    setTimeout(function () { if (el.parentNode) el.remove(); }, 2900);
  }
  var sc = { el: null, found: false, y: 0, dir: 1, raf: 0, t: 0 };
  function scroller() {
    if (sc.found && (!sc.el || sc.el.isConnected)) return sc.el;
    var e = $('[data-testid="stMainBlockContainer"], .block-container');
    sc.el = null;
    while (e && e !== d.body && e !== root) {
      var oy = w.getComputedStyle(e).overflowY;
      if (oy === 'auto' || oy === 'scroll') { sc.el = e; break; }
      e = e.parentElement;
    }
    sc.found = !!e || !!$('[data-testid="stMainBlockContainer"], .block-container');
    return sc.el;
  }
  function curY() { var s = scroller(); return s ? s.scrollTop : (w.pageYOffset || 0); }
  function scrollFrame() {
    sc.raf = 0;
    var s = scroller(), y = curY(), dy = y - sc.y;
    if (dy !== 0) sc.dir = dy > 0 ? 1 : -1;
    sc.y = y;
    var max = (s ? s.scrollHeight - s.clientHeight : root.scrollHeight - w.innerHeight) || 1;
    if (progEl) progEl.style.transform = 'scaleX(' + clamp(y / max, 0, 1).toFixed(4) + ')';
    if (aur) aur.style.setProperty('--sy', y);
    $$('.hero-inner').forEach(function (h) { h.style.setProperty('--sy', y); });
    if (topBtn) topBtn.classList.toggle('on', y > 520);
    if (navEl && !(navEl.querySelector('.nv-links.open'))) {
      if (y > 140 && dy > 2) navEl.classList.add('hide'); else if (dy < -2 || y < 100) navEl.classList.remove('hide');
    }
    var sk = reduce ? 0 : clamp(dy * 0.05, -1.4, 1.4);
    $$('.fx-grid, .bdg-grid').forEach(function (g) { g.style.setProperty('--sk', sk.toFixed(2)); });
    clearTimeout(sc.t);
    sc.t = setTimeout(function () { $$('.fx-grid, .bdg-grid').forEach(function (g) { g.style.setProperty('--sk', 0); }); }, 130);
  }
  function onScroll() { if (!sc.raf) sc.raf = w.requestAnimationFrame(scrollFrame); }
  function toTop() {
    if (fx.lenis) { try { fx.lenis.scrollTo(0, { duration: 1.1 }); return; } catch (e) {} }
    var s = scroller();
    try { (s || w).scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); } catch (e) { (s || w).scrollTo(0, 0); }
  }
  function buildScroll() {
    progEl = mk('div'); progEl.id = 'fx-prog'; d.body.appendChild(progEl);
    topBtn = mk('button'); topBtn.id = 'fx-top'; topBtn.type = 'button'; topBtn.textContent = '↑';
    topBtn.setAttribute('aria-label', 'Kembali ke atas'); d.body.appendChild(topBtn);
    topBtn.addEventListener('click', function () { play('tick'); buzz(8); toTop(); });
    d.addEventListener('scroll', onScroll, true);
    w.addEventListener('scroll', onScroll, { passive: true });
    scrollFrame();
  }
  var revIO = null, revSeen = new WeakSet();
  function skipRev(el) {
    if (/st-key-(go_|jump_|fav_toggle|quiz_timeout|fx_sync)/.test(String(el.className))) return true;
    return !!el.querySelector('.hero, .fx-grid, .tool-head, .fx-marquee, .fx-evts, .fx-accent, .qtimer, .fx-title, iframe[height="0"]');
  }
  function reveal(el, first, i) {
    el.classList.remove('fxr');
    if (reduce || !el.animate) return;
    var dir = sc.dir, dist = first ? 46 : 16;
    el.animate([
      { opacity: first ? 0 : 0.35, transform: 'translate3d(0,' + (dir * dist) + 'px,0) scale(' + (first ? 0.965 : 0.985) + ')', filter: first ? 'blur(6px)' : 'blur(1.5px)' },
      { opacity: 1, transform: 'none', filter: 'blur(0)' }
    ], { duration: first ? 720 : 380, delay: Math.min(i, 8) * 45, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' });
  }
  function onRev(entries) {
    var vis = entries.filter(function (e) { return e.isIntersecting; });
    vis.sort(function (a, b) { return (a.boundingClientRect.top - b.boundingClientRect.top) * sc.dir; });
    vis.forEach(function (e, i) {
      var el = e.target, first = !revSeen.has(el);
      revSeen.add(el); reveal(el, first, i);
    });
  }
  function tilt(el) {
    el.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse' || reduce) return;
      var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.style.setProperty('--mx', (x * 100) + '%'); el.style.setProperty('--my', (y * 100) + '%');
      el.style.setProperty('--rx', ((0.5 - y) * 9).toFixed(1) + 'deg'); el.style.setProperty('--ry', ((x - 0.5) * 9).toFixed(1) + 'deg');
    });
    el.addEventListener('pointerleave', function () { el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg'); });
  }
  function revScan() {
    var main = $('[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"]');
    var list = $$('.fx-card');
    if (main) list = list.concat(Array.prototype.slice.call(main.children));
    if (!revIO && w.IntersectionObserver && !reduce) revIO = new IntersectionObserver(onRev, { threshold: 0.08, rootMargin: '0px 0px -5% 0px' });
    list.forEach(function (el) {
      if (el.__fxRv) return;
      el.__fxRv = true;
      var card = el.classList.contains('fx-card');
      if (card) tilt(el);
      if (!revIO || (!card && skipRev(el))) return;
      el.classList.add('fxr'); revIO.observe(el);
    });
  }
  setInterval(function () {
    $$('.fxr').forEach(function (el) { var r = el.getBoundingClientRect(); if (r.bottom > 0 && r.top < w.innerHeight && !revSeen.has(el)) { el.classList.remove('fxr'); } });
  }, 3000);
  function copyText(text, done) {
    function fallback() {
      var ta = mk('textarea'); ta.value = text; ta.style.cssText = 'position:fixed;opacity:0;left:-999px';
      d.body.appendChild(ta); ta.select(); try { d.execCommand('copy'); } catch (e) {} ta.remove(); done();
    }
    if (w.navigator.clipboard && w.navigator.clipboard.writeText) w.navigator.clipboard.writeText(text).then(done, fallback); else fallback();
  }
  function doCopy(btn) {
    var br = btn.closest('.bigres'), bn = br && $('.bn', br); if (!bn) return;
    var tn = leafText(bn), text = bn.__fxN || (tn ? tn.nodeValue : bn.textContent);
    copyText(text, function () {
      play('ok'); var lt = leafText(btn); if (!lt) return;
      var old = lt.nodeValue; lt.nodeValue = 'Disalin ✓';
      setTimeout(function () { if (lt.nodeValue === 'Disalin ✓') lt.nodeValue = old; }, 1400);
    });
  }
  function doCta(btn) {
    var act = btn.getAttribute('data-act');
    if (act === 'search') openSearch();
    else if (act === 'tools') scrollToTools();
  }



  /* ===== navbar melayang + partikel jaringan ===== */
  var navEl = null, net = null;
  var NAV_LINKS = [['Beranda', 'home'], ['Tool', 'tools'], ['Kuis', 'Kuis'], ['Flashcard', 'Flashcard'], ['Tentang', 'Tentang']];
  function isDarkBg() { return UI.bg === 'malam' || UI.bg === 'dark' || UI.bg === 'blueprint'; }
  function paintNav() {
    if (!navEl) return;
    var t = $('#nv-theme', navEl);
    if (t) { t.textContent = isDarkBg() ? '☀️' : '🌙'; t.setAttribute('aria-label', isDarkBg() ? 'Pakai tema terang' : 'Pakai tema gelap'); }
    $$('.nv-link', navEl).forEach(function (b) {
      var home = b.getAttribute('data-nv') === 'home';
      if (home && $('.hero')) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
    });
  }
  function scrollToTools() {
    var t = $('.fx-sec') || $('.fx-grid'); if (!t) return;
    if (fx.lenis) { try { fx.lenis.scrollTo(t, { offset: -80, duration: 1.2 }); return; } catch (e) {} }
    t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }
  function navGo(key) {
    toggleMenu(false);
    if (key === 'home') {
      var b = $('.st-key-jump_home button') || $('.st-key-back_home button');
      if (b) { play('nav'); transition(function () { b.click(); }); }
      return;
    }
    if (key === 'tools') {
      if ($('.hero')) scrollToTools(); else { navGo('home'); setTimeout(scrollToTools, 1500); }
      return;
    }
    var t = (w.__fxTools || []).filter(function (x) { return x.n.indexOf(key) >= 0; })[0];
    if (t) goIdx(t.i);
  }
  function toggleMenu(force) {
    var ls2 = $('.nv-links', navEl), bg = $('#nv-burger', navEl); if (!ls2) return;
    var open = force === undefined ? !ls2.classList.contains('open') : force;
    ls2.classList.toggle('open', open); bg.setAttribute('aria-expanded', String(open));
  }
  function toggleTheme() {
    if (isDarkBg()) { UI.bg = MODERN[UI.lastLight] || BGS[UI.lastLight] ? UI.lastLight : 'aurora'; }
    else { UI.lastLight = UI.bg; UI.bg = 'malam'; }
    applyUI(); saveUI(); paintSet && paintSet(); play('click');
  }
  function buildNav() {
    navEl = mk('header'); navEl.id = 'fx-nav';
    navEl.innerHTML = '<button type="button" class="nv-brand" data-nv="home" aria-label="FAIRUS, ke Beranda"><span class="nv-logo" role="img" aria-label="Logo">⚡</span><b>FAIRUS</b></button>' +
      '<nav class="nv-links" aria-label="Menu utama">' + NAV_LINKS.map(function (l) { return '<button type="button" class="nv-link" data-nv="' + l[1] + '">' + l[0] + '</button>'; }).join('') + '</nav>' +
      '<span class="nv-sp"></span><button type="button" class="nv-ic" id="nv-search" aria-label="Cari tool">🔍</button>' +
      '<button type="button" class="nv-ic" id="nv-theme"></button>' +
      '<button type="button" class="nv-ic nv-burger" id="nv-burger" aria-label="Menu" aria-expanded="false">☰</button>';
    d.body.appendChild(navEl);
    navEl.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      buzz(8);
      if (b.hasAttribute('data-nv')) { play('click'); navGo(b.getAttribute('data-nv')); }
      else if (b.id === 'nv-search') { play('click'); openSearch(); }
      else if (b.id === 'nv-theme') toggleTheme();
      else if (b.id === 'nv-burger') toggleMenu();
    });
    paintNav();
  }
  function buildNet() {
    if (net || reduce || !w.HTMLCanvasElement) return;
    var app = $('[data-testid="stApp"]') || d.body, c = mk('canvas');
    c.id = 'fx-net'; c.setAttribute('aria-hidden', 'true');
    var ref = d.getElementById('fx-aurora'); app.insertBefore(c, ref ? ref.nextSibling : app.firstChild);
    var cx = c.getContext('2d'); if (!cx) return;
    net = { c: c, cx: cx, pts: [], W: 0, H: 0, mx: -999, my: -999, last: 0 };
    function mkPt() {
      var k = Math.random();
      return { x: Math.random() * net.W, y: Math.random() * net.H, vx: (Math.random() - 0.5) * 0.24, vy: (Math.random() - 0.5) * 0.24,
               r: 0.8 + Math.random() * 1.7, c: k < 0.5 ? '103,232,249' : (k < 0.8 ? '167,139,250' : '240,171,252') };
    }
    function size() {
      var dpr = Math.min(w.devicePixelRatio || 1, 1.5);
      net.W = w.innerWidth; net.H = w.innerHeight; c.width = Math.round(net.W * dpr); c.height = Math.round(net.H * dpr);
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = clamp(Math.round(net.W * net.H / 24000), 22, 64);
      while (net.pts.length < n) net.pts.push(mkPt());
      net.pts.length = n;
    }
    size(); w.addEventListener('resize', size);
    d.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') { net.mx = e.clientX; net.my = e.clientY; } });
    function frame(t) {
      w.requestAnimationFrame(frame);
      var dark = !root.hasAttribute('data-fxbg') || root.getAttribute('data-fxbg') === 'malam';
      if (!dark || UI.lite || d.hidden || t - net.last < (coarse ? 42 : 24)) return;
      net.last = t;
      var P = net.pts, W = net.W, H = net.H, i, j, a, b, dx, dy, dist;
      cx.clearRect(0, 0, W, H);
      for (i = 0; i < P.length; i++) {
        a = P[i]; a.x += a.vx; a.y += a.vy;
        if (a.x < -10) a.x = W + 10; else if (a.x > W + 10) a.x = -10;
        if (a.y < -10) a.y = H + 10; else if (a.y > H + 10) a.y = -10;
        cx.fillStyle = 'rgba(' + a.c + ',.85)'; cx.beginPath(); cx.arc(a.x, a.y, a.r, 0, 6.2832); cx.fill();
        for (j = i + 1; j < P.length; j++) {
          b = P[j]; dx = a.x - b.x; dy = a.y - b.y; dist = Math.sqrt(dx * dx + dy * dy);
          if (dist < 125) { cx.strokeStyle = 'rgba(103,232,249,' + ((1 - dist / 125) * 0.26).toFixed(3) + ')'; cx.lineWidth = 1; cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(b.x, b.y); cx.stroke(); }
        }
        dx = a.x - net.mx; dy = a.y - net.my; dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 170) { cx.strokeStyle = 'rgba(167,139,250,' + ((1 - dist / 170) * 0.5).toFixed(3) + ')'; cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(net.mx, net.my); cx.stroke(); }
      }
    }
    w.requestAnimationFrame(frame);
  }

  /* ===== bagian dasar: jalan tanpa pustaka luar ===== */
  var baseObs = null;
  function base() {
    buildAurora(); buildNet(); buildDock(); buildNav(); buildSearch(); buildMascot(); buildSymbols(); buildScroll(); bindGlobal();
    intro(); revScan();
    baseScan();
    setInterval(hydrateScan, 1200);
    var raf = 0, app = $('[data-testid="stApp"]') || d.body;
    baseObs = new MutationObserver(function (muts) {
      var own = muts.every(function (m) {
        var t = m.target.nodeType === 1 ? m.target : m.target.parentElement;
        return t && t.closest && t.closest('[data-fxanim], .qtimer, #fx-layer');
      });
      if (own) return;
      feedback(muts);
      if (raf) return;
      raf = w.requestAnimationFrame(function () { raf = 0; baseScan(); if (fx.scan) fx.scan(); });
    });
    baseObs.observe(app, { childList: true, subtree: true, characterData: true });
  }

  /* ===== bagian animasi (GSAP, ScrollTrigger, Lenis) ===== */
  var CDN = 'https://cdn.jsdelivr.net/npm/';
  function load(src) {
    return new Promise(function (ok, fail) {
      var s = d.createElement('script');
      s.src = CDN + src; s.async = false; s.onload = ok;
      s.onerror = function () { fail(new Error(src)); };
      d.head.appendChild(s);
    });
  }
  function optional(src) { return load(src).catch(function () { console.warn('FAIRUS FX: gagal memuat ' + src); }); }

  function start() {
    var gsap = w.gsap, ScrollTrigger = w.ScrollTrigger, Lenis = w.Lenis;
    gsap.registerPlugin(ScrollTrigger);
    var app = $('[data-testid="stApp"]') || d.body;
    var block = $('[data-testid="stMainBlockContainer"], .block-container');
    var scrl = scroller();
    if (scrl) ScrollTrigger.defaults({ scroller: scrl });
    var busy = false, lastMut = 0;

    var lenis = null;
    if (Lenis) {
      lenis = new Lenis({
        wrapper: scrl || w, content: scrl ? (block || scrl) : root, duration: 1.1,
        easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true,
        prevent: function (node) {
          return !!(node.closest && node.closest('textarea, [data-testid="stDataFrame"], [data-testid="stDataFrameResizable"], [data-lenis-prevent], #fx-set, #fx-search'));
        }
      });
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
      fx.lenis = lenis;
    }
    function jumpTop() {
      try { if (lenis) lenis.scrollTo(0, { immediate: true, force: true }); } catch (e) {}
      if (scrl) scrl.scrollTop = 0; else w.scrollTo(0, 0);
    }

    var wipe = mk('div'); wipe.id = 'fx-wipe'; d.body.appendChild(wipe);
    gsap.set(wipe, { yPercent: 100 });

    if (w.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      var cur = mk('div'); cur.id = 'fx-cur'; d.body.appendChild(cur);
      var qx = gsap.quickTo(cur, 'x', { duration: 0.25, ease: 'power3' }), qy = gsap.quickTo(cur, 'y', { duration: 0.25, ease: 'power3' });
      d.addEventListener('pointermove', function (e) { qx(e.clientX); qy(e.clientY); cur.style.opacity = 1; });
      d.addEventListener('pointerover', function (e) {
        var hot = e.target.closest && e.target.closest('a, button, [role="button"], [role="tab"], input, textarea, .fx-card, .cta');
        cur.classList.toggle('hot', !!hot);
      });
      d.documentElement.addEventListener('mouseleave', function () { cur.style.opacity = 0; });
    }

    function runTransition(action) {
      if (busy) return;
      busy = true;
      wipe.style.pointerEvents = 'auto';
      var guard = setTimeout(function () { busy = false; wipe.style.pointerEvents = 'none'; gsap.set(wipe, { yPercent: 100 }); }, 6000);
      gsap.to(wipe, { yPercent: 0, duration: 0.34, ease: 'power3.in', onComplete: function () {
        var t0 = nowMs(); lastMut = t0; action();
        (function wait() {
          var now = nowMs();
          if ((now - lastMut > 260 && now - t0 > 420) || now - t0 > 2600) {
            clearTimeout(guard); jumpTop(); busy = false; scan();
            gsap.to(wipe, { yPercent: -100, duration: 0.55, ease: 'power3.out', onComplete: function () {
              gsap.set(wipe, { yPercent: 100 }); wipe.style.pointerEvents = 'none';
            } });
          } else { setTimeout(wait, 60); }
        })();
      } });
    }
    fx.runTransition = runTransition;
    new MutationObserver(function () { lastMut = nowMs(); }).observe(app, { childList: true, subtree: true });

    function revealTitles() {
      var n = 0;
      $$('.fx-title').forEach(function (el) {
        var sig = el.textContent;
        if (el.__fxSig === sig) return;
        if (el.__fxTween) { if (el.__fxTween.scrollTrigger) el.__fxTween.scrollTrigger.kill(); el.__fxTween.kill(); }
        el.__fxSig = sig; n++;
        el.__fxTween = gsap.fromTo(el.querySelectorAll('.wi'), { yPercent: 115, opacity: 0 },
          { yPercent: 0, opacity: 1, duration: 0.9, ease: 'power4.out', stagger: 0.08,
            scrollTrigger: { trigger: el, start: 'top 92%', toggleActions: 'play none none reverse' } });
      });
      return n;
    }
    function heroShapes() {
      var n = 0;
      $$('.hero:not([data-fxp])').forEach(function (h) {
        h.setAttribute('data-fxp', '1'); n++;
        var st = { trigger: h, start: 'top top', end: 'bottom top', scrub: true };
        var shifts = [{ y: 110, rotation: 40 }, { y: -70, rotation: -25 }, { y: 50, rotation: 60 }];
        var shapes = h.querySelectorAll('.hero-shape');
        shapes.forEach(function (s, i) { var to = shifts[i % shifts.length]; gsap.to(s, { y: to.y, rotation: to.rotation, ease: 'none', scrollTrigger: st }); });
        h.addEventListener('pointermove', function (e) {
          if (e.pointerType !== 'mouse') return;
          var r = h.getBoundingClientRect(), nx = (e.clientX - r.left) / r.width - 0.5, ny = (e.clientY - r.top) / r.height - 0.5;
          shapes.forEach(function (s, i) { gsap.to(s, { xPercent: -nx * (30 + i * 18), yPercent: -ny * (30 + i * 18), duration: 0.6, ease: 'power2.out', overwrite: 'auto' }); });
        });
      });
      return n;
    }
    function rotators() {
      var n = 0;
      $$('.rot:not([data-fxr])').forEach(function (r) {
        r.setAttribute('data-fxr', '1'); n++;
        var items = r.querySelectorAll('b'), i = 0;
        if (items.length < 2) return;
        gsap.set(items, { yPercent: 110, opacity: 0 });
        gsap.set(items[0], { yPercent: 0, opacity: 1 });
        var iv = setInterval(function () {
          if (!r.isConnected) { clearInterval(iv); return; }
          var cu = items[i], nx = items[(i + 1) % items.length];
          i = (i + 1) % items.length;
          gsap.to(cu, { yPercent: -110, opacity: 0, duration: 0.5, ease: 'power3.in' });
          gsap.fromTo(nx, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.55, ease: 'power3.out', delay: 0.15 });
        }, 2400);
      });
      return n;
    }
    var refreshTimer = 0;
    function scan() {
      if (busy) return;
      ScrollTrigger.getAll().forEach(function (t) { if (t.trigger && !t.trigger.isConnected) t.kill(); });
      var fresh = revealTitles() + heroShapes() + rotators();
      if (fresh) {
        clearTimeout(refreshTimer);
        refreshTimer = setTimeout(function () { ScrollTrigger.refresh(); if (lenis) lenis.resize(); }, 250);
      }
    }
    fx.scan = scan;
    root.classList.add('fx-ready');
    scan();
  }

  base();
  if (reduce) return;
  load('gsap@3.13.0/dist/gsap.min.js')
    .then(function () { return load('gsap@3.13.0/dist/ScrollTrigger.min.js'); })
    .then(function () { return optional('lenis@1.3.4/dist/lenis.min.js'); })
    .then(start)
    .catch(function (e) { console.warn('FAIRUS FX animasi nonaktif:', e); });
})();

"""

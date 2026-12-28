#!/usr/bin/env python3
"""Construye El Mensajero Noticias: index.html liviano + data/*.json por seccion.

La pagina carga los contenidos via fetch() para que cada archivo del repo
quede por debajo del limite de subida y las ediciones semanales se publiquen
en varios pushes chicos.
"""
import json, html, pathlib, base64, shutil

BASE = pathlib.Path(__file__).parent
DATA = BASE / "data"
LOGO_URI = "data:image/jpeg;base64," + base64.b64encode(
    (BASE / "../your_files/radio-intensa/assets/logo.jpg").read_bytes()).decode()
AMC_URI = "data:image/jpeg;base64," + base64.b64encode(
    (BASE / "assets-amc/amc-logo.jpg").read_bytes()).decode()

SECTIONS = [
    ("locales", "LOCALES", "Río Cuarto · Córdoba y la provincia", "Mariana Quiroga"),
    ("policiales", "POLICIALES", "Los hechos que sacudieron a la Argentina", "Redacción El Mensajero"),
    ("politica", "POLÍTICA", "Toda la Argentina", "Martín Echeverri"),
    ("internacionales", "INTERNACIONALES", "El mundo, semana a semana", "Diego Almada"),
    ("actualidad", "ACTUALIDAD", "Sucesos · Naturaleza · Ciencia · Sociedad", "Javier Roldán"),
    ("espectaculos", "ESPECTÁCULOS", "Cine · Música · Cultura", "Lucía Ferrer"),
    ("deportes", "DEPORTES", "Fútbol y todos los deportes", "Caro Méndez"),
    ("economia", "ECONOMÍA", "Bolsillos · Dólar · Mercados", "Paula Sosa"),
    ("paranormal", "PARANORMAL", "Misterios · Ovnis · Duendes", "Víctor Salazar"),
    ("arte", "ARTE Y POESÍA", "Poesía · Literatura · Artes visuales", "Emilio Duarte"),
]
NAV = ([("inicio", "INICIO")] + [(s, t) for s, t, _, _ in SECTIONS]
       + [("entrevistas", "ENTREVISTAS"), ("horoscopo", "HORÓSCOPO"),
          ("efemerides", "EFEMÉRIDES"), ("curiosidades", "CURIOSIDADES"),
          ("frase", "FRASE DE LA SEMANA")])

# --- Copiar datos ---
DATA.mkdir(exist_ok=True)
for slug, _, _, _ in SECTIONS:
    shutil.copy(BASE / f"articles-{slug}.json", DATA / f"{slug}.json")
for extra in ("horoscopo", "efemerides", "curiosidades"):
    shutil.copy(BASE / f"articles-{extra}.json", DATA / f"{extra}.json")
shutil.copy(BASE / "frase-semana.json", DATA / "frase.json")
shutil.copy(BASE / "edicion.json", DATA / "edicion.json")

nav_html = "".join(f'<a href="#{s}">{t}</a>' for s, t in NAV)

SECTIONS_JS = json.dumps(
    [{"slug": s, "title": t, "desc": d, "byline": b} for s, t, d, b in SECTIONS],
    ensure_ascii=False)

html_doc = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>El Mensajero Noticias · Semanario Digital Argentino</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📰</text></svg>">
<meta name="description" content="El Mensajero Noticias — semanario digital argentino. La verdad puede más que la razón.">
<script>try{var _t=localStorage.getItem('mensajero-theme');if(_t==='dark')document.documentElement.setAttribute('data-theme','dark');}catch(e){}</script>
<style>
:root{--navy:#16265c;--gold:#c9a227;--paper:#faf8f2;--ink:#1c1c28;--mut:#6b6b76;--line:#e5ddcb}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--paper);color:var(--ink);font-family:Georgia,'Times New Roman',serif;line-height:1.55}
a{color:inherit;text-decoration:none}
.topbar{background:var(--navy);color:#fff;font-family:Arial,Helvetica,sans-serif;font-size:.8rem;display:flex;justify-content:space-between;align-items:center;padding:.45rem 1rem;gap:.5rem;flex-wrap:wrap}
.topbar .ed{letter-spacing:.06em}
.counter{display:flex;align-items:center;gap:.5rem}
.counter img{height:30px;border-radius:6px}
.counter b{color:var(--gold);font-size:1rem}
.masthead{text-align:center;padding:1.4rem 1rem .8rem;border-bottom:3px double var(--navy)}
.masthead img.logo{max-width:520px;width:92%;height:auto}
.slogan{font-style:italic;color:var(--navy);font-size:1.15rem;margin-top:.4rem;letter-spacing:.02em}
.slogan b{color:var(--gold)}
nav{position:sticky;top:0;z-index:50;background:var(--navy);display:flex;flex-wrap:wrap}
nav a{color:#fff;font-family:Arial,Helvetica,sans-serif;font-size:.78rem;font-weight:700;letter-spacing:.08em;padding:.8rem 1rem;white-space:nowrap;border-right:1px solid rgba(255,255,255,.12)}
nav a:hover{background:var(--gold);color:var(--navy)}
@media (max-width:820px){nav a{font-size:.7rem;padding:.65rem .7rem;letter-spacing:.04em}}
.wrap{max-width:1120px;margin:0 auto;padding:0 1rem}
.tapa{margin:1.4rem 0 .6rem;background:#fff;border:6px solid #c9a227;outline:3px solid var(--navy);outline-offset:5px;border-radius:16px;padding:1.4rem 1.5rem 1.5rem;box-shadow:0 0 0 2px #ffe9a8,0 18px 44px rgba(201,162,39,.45);position:relative}
.tapa::after{content:"";position:absolute;inset:7px;border:1px solid var(--gold);border-radius:11px;pointer-events:none}
.tapa-top{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;margin-bottom:1rem}
.tapa-fecha{font-family:Arial,Helvetica,sans-serif;font-size:.8rem;color:var(--mut);letter-spacing:.04em}
.tapa .kicker{display:inline-block;background:var(--navy);color:var(--gold);font-family:Arial,sans-serif;font-weight:800;letter-spacing:.22em;font-size:1rem;padding:.7rem 1.4rem;box-shadow:0 0 18px rgba(201,162,39,.7);border-radius:999px;margin-bottom:0}
.hero{display:grid;grid-template-columns:1.6fr 1fr;gap:1.2rem}
.hero .main h1{font-size:2.5rem;line-height:1.15;margin:.5rem 0}
.hero .main img{width:100%;border-radius:8px}
.hero .side{display:flex;flex-direction:column;gap:1rem}.tapa-extra{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-top:1rem}@media(max-width:760px){.tapa-extra{grid-template-columns:1fr}}
.mini{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:.75rem .85rem}
.mini-tag{font-family:Arial,Helvetica,sans-serif;font-size:.68rem;font-weight:800;letter-spacing:.18em;color:var(--navy);margin-bottom:.3rem}
.mini img{width:100%;border-radius:6px;margin-bottom:.4rem}
.mini h3{font-size:1.05rem}
.tapa-mas{display:flex;gap:1rem;margin-top:1.1rem;padding-top:1.1rem;border-top:1px solid var(--line);cursor:pointer}
.hero .main .tapa-mas img{width:38%;border-radius:8px;object-fit:cover}
.tapa-mas h3{font-size:1.25rem;line-height:1.25;margin:.15rem 0 .4rem}
@media(max-width:760px){.tapa-mas{display:none}}
.seccion{padding:1.8rem 0 .4rem;border-top:1px solid var(--line);margin-top:1rem}
.sechead{display:flex;align-items:baseline;gap:.8rem;border-bottom:3px solid var(--navy);margin-bottom:1rem;padding-bottom:.35rem;flex-wrap:wrap}
.sechead h2{font-size:1.5rem;letter-spacing:.06em;color:var(--navy)}
.sechead span{font-family:Arial,sans-serif;font-size:.8rem;color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1.1rem}
.card{background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 2px 8px rgba(22,38,92,.06)}
.card.lead{grid-column:1/-1;flex-direction:row}
.card.lead .imgwrap{flex:1.1;min-height:220px}
.card .imgwrap{background:#e9e4d6;min-height:150px}
.card img{width:100%;height:100%;object-fit:cover;display:block;aspect-ratio:16/9}
.card.lead img{aspect-ratio:auto;min-height:220px}
.card .txt{padding:.9rem 1rem;display:flex;flex-direction:column;gap:.45rem;flex:1}
.card h3{font-size:1.08rem;line-height:1.3}
.card.lead h3{font-size:1.35rem}
.card p{font-size:.94rem;color:#333}
.byline{font-family:Arial,sans-serif;font-size:.72rem;color:var(--mut);margin-top:auto;padding-top:.4rem}
.src{font-family:Arial,sans-serif;font-size:.7rem;color:#9a9aa5}
.btn{display:inline-block;background:var(--gold);color:var(--navy);font-family:Arial,sans-serif;font-weight:800;padding:.7rem 1.4rem;border-radius:999px;margin-top:.7rem;letter-spacing:.04em}
.btn:hover{background:#fff}
.social{display:flex;gap:.8rem;margin-top:.8rem;flex-wrap:wrap}
.social a{font-family:Arial,sans-serif;font-size:.82rem;font-weight:700;border:1px solid rgba(255,255,255,.4);padding:.45rem .9rem;border-radius:999px}
.social a:hover{background:rgba(255,255,255,.15)}
.adbox{margin:2rem 0;border:2px dashed var(--gold);border-radius:12px;padding:2rem;text-align:center;color:var(--mut);font-family:Arial,sans-serif}
.adbox b{color:var(--navy);letter-spacing:.15em}
.entrev{margin:1rem 0;background:#fff;border:1px solid var(--line);border-radius:10px;padding:2rem;text-align:center}
.entrev h3{color:var(--navy);font-size:1.4rem;margin-bottom:.5rem}
.entrev p{color:var(--mut);font-family:Arial,sans-serif;font-size:.95rem;max-width:560px;margin:0 auto}
.horogrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:1rem}
.signo{background:#fff;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:8px;padding:1rem}
.signo h4{color:var(--navy);margin-bottom:.4rem;font-size:1.02rem}
.signo p{font-size:.9rem;color:#333}
footer{background:var(--navy);color:#dfe3f5;margin-top:2.5rem;padding:2rem 1rem;font-family:Arial,sans-serif;font-size:.85rem}
footer .wrap{display:flex;justify-content:space-between;gap:1.5rem;flex-wrap:wrap}
footer a{color:var(--gold)}
footer .fbrand{font-family:Georgia,serif;font-size:1.2rem;color:#fff;margin-bottom:.4rem}
.amc-brand{text-align:center}
.amc-logo{width:92px;height:92px;border-radius:50%;box-shadow:0 0 20px rgba(201,162,39,.55)}
.amc-name{font-family:Georgia,serif;font-size:1.02rem;letter-spacing:.32em;color:var(--gold);margin-top:.55rem;font-weight:700;text-indent:.32em}
.amc-sub{font-family:Georgia,serif;font-style:italic;font-size:.85rem;color:#dfe3f5;opacity:.85;letter-spacing:.06em;margin-top:.15rem}
.amc-legal{margin-top:1.4rem;text-align:center;font-size:.84rem;letter-spacing:.04em;opacity:.92}
.amc-legal span{opacity:.7;font-size:.78rem}
/* Banner radio destacado */
.banner-radio{margin:2.2rem 0;background:linear-gradient(120deg,#07070f,#101a35 55%,#2a1040);color:#fff;border-radius:16px;padding:2rem;display:flex;align-items:center;gap:1.8rem;flex-wrap:wrap;border:1px solid rgba(0,229,255,.35);box-shadow:0 0 34px rgba(0,229,255,.18),0 0 60px rgba(255,47,214,.12);position:relative;overflow:hidden}
.br-logo{width:130px;height:130px;border-radius:50%;flex:none;box-shadow:0 0 26px rgba(0,229,255,.55),0 0 70px rgba(255,47,214,.30)}
.br-kicker{font-family:Arial,Helvetica,sans-serif;font-weight:800;font-size:.75rem;letter-spacing:.25em;color:#00e5ff;margin-bottom:.4rem}
.banner-radio h3{font-size:2rem;margin-bottom:.3rem;background:linear-gradient(90deg,#00e5ff,#ff2fd6);-webkit-background-clip:text;background-clip:text;color:transparent}
.banner-radio p{font-family:Arial,Helvetica,sans-serif;font-size:.95rem;opacity:.93;max-width:560px}
.btn-escuchar{display:inline-block;background:linear-gradient(90deg,#00e5ff,#ff2fd6);color:#0a0a14;font-family:Arial,Helvetica,sans-serif;font-weight:800;font-size:1.05rem;padding:.85rem 2rem;border-radius:999px;margin-top:.9rem;letter-spacing:.05em;animation:pulso 2s infinite}
@keyframes pulso{0%{box-shadow:0 0 0 0 rgba(0,229,255,.55)}70%{box-shadow:0 0 0 16px rgba(0,229,255,0)}100%{box-shadow:0 0 0 0 rgba(0,229,255,0)}}
.social a.yt{background:#c00;border-color:#c00;color:#fff;font-size:.9rem;padding:.55rem 1.1rem}
/* Boton leer mas */
.leer-mas{margin-top:.5rem;background:none;border:1px solid var(--navy);color:var(--navy);font-family:Arial,Helvetica,sans-serif;font-weight:700;font-size:.8rem;padding:.5rem 1rem;border-radius:999px;cursor:pointer;align-self:flex-start}
.leer-mas:hover{background:var(--navy);color:#fff}
.card{cursor:pointer}
/* Modal nota completa */
.modal-ov{position:fixed;inset:0;background:rgba(10,14,30,.74);display:none;align-items:flex-start;justify-content:center;z-index:200;padding:4vh 1rem;overflow-y:auto}
.modal-ov.open{display:flex}
.modal{background:var(--paper);max-width:760px;width:100%;border-radius:12px;padding:2rem 2rem 2.4rem;position:relative}
.modal img{width:100%;max-height:320px;object-fit:cover;border-radius:8px;margin-bottom:1rem}
.modal-kicker{font-family:Arial,Helvetica,sans-serif;font-size:.72rem;letter-spacing:.2em;color:var(--gold);font-weight:800}
.modal h2{font-size:1.65rem;margin:.4rem 0 .6rem;color:var(--navy);line-height:1.25}
.modal .byline{margin-bottom:1rem}
.modal-body p{margin-bottom:1rem;font-size:1.02rem}
.modal-x{position:sticky;top:0;float:right;border:none;background:var(--navy);color:#fff;width:38px;height:38px;border-radius:50%;font-size:1.1rem;cursor:pointer;margin:-1rem -1rem 0 0}
/* Efemerides */
.efem{display:flex;flex-direction:column;gap:.2rem}
.efe{display:flex;gap:1rem;padding:.8rem 0;border-bottom:1px solid var(--line);align-items:flex-start}
.efe:last-child{border-bottom:none}
.efe-dia{flex:none;background:var(--navy);color:var(--gold);font-family:Arial,Helvetica,sans-serif;font-weight:800;font-size:.75rem;letter-spacing:.06em;padding:.45rem .8rem;border-radius:8px;white-space:nowrap}
.efe-txt h4{font-size:1.02rem;color:var(--navy);margin-bottom:.2rem}
.efe-txt p{font-size:.92rem;color:#333}
/* Frase de la semana */
.frase-box{background:linear-gradient(120deg,#16265c,#2a3f8f);color:#fff;border-radius:14px;padding:2.6rem 2rem;text-align:center;border:1px solid var(--gold)}
.frase-kicker{font-family:Arial,Helvetica,sans-serif;font-size:.72rem;letter-spacing:.3em;color:var(--gold);font-weight:800;margin-bottom:1rem}
.frase-txt{font-size:1.5rem;font-style:italic;line-height:1.45;max-width:640px;margin:0 auto}
.frase-autor{margin-top:1rem;font-family:Arial,Helvetica,sans-serif;color:var(--gold);font-weight:700}
.cargando{padding:3rem 0;text-align:center;color:var(--mut);font-family:Arial,sans-serif}
@media(max-width:760px){
.hero{grid-template-columns:1fr}
.card.lead{flex-direction:column}
.hero .main h1{font-size:1.5rem}
.banner-radio{justify-content:center;text-align:center}
.br-logo{width:100px;height:100px}
.frase-txt{font-size:1.15rem}
.modal{padding:1.4rem}
.grid{grid-template-columns:1fr;gap:.9rem}
.horogrid{grid-template-columns:1fr 1fr;gap:.7rem}
.card img{height:180px}
.card h3{font-size:1.05rem}
.sec-head h2{font-size:1.3rem}
.wrap{padding:0 .8rem}
.counter img{height:24px}
nav{overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch}
nav a{flex-shrink:0}
}
@media(max-width:400px){
.horogrid{grid-template-columns:1fr}
.hero .main h1{font-size:1.25rem}
.card h3{font-size:1rem}
}
@media(max-width:760px){.tapa{padding:1.1rem .95rem}.hero .main h1{font-size:1.65rem}}
@media(max-width:400px){.hero .main h1{font-size:1.4rem}}

html[data-theme="dark"]{--paper:#131328;--ink:#eceaf6;--mut:#a8a8c2;--line:#2e2e50}
html[data-theme="dark"] .card,html[data-theme="dark"] .entrev,html[data-theme="dark"] .signo,html[data-theme="dark"] .tapa{background:#1c1c38}
html[data-theme="dark"] .card p,html[data-theme="dark"] .signo p,html[data-theme="dark"] .efe-txt p,html[data-theme="dark"] .entrev p{color:#d8d8ea}
html[data-theme="dark"] .card .imgwrap{background:#262640}
html[data-theme="dark"] .tapa{border-color:#3d3d6e}
html[data-theme="dark"] .sechead h2,html[data-theme="dark"] .signo h4,html[data-theme="dark"] .efe-txt h4{color:#e8e6ff}
html[data-theme="dark"] .mini-tag{color:#9fb4ff}
html[data-theme="dark"] .slogan{color:#e8e6ff}
.seccion{scroll-margin-top:64px}
html[data-theme="dark"] .masthead img.logo{background:#faf8f2;border-radius:12px;padding:.3rem .6rem}
html[data-theme="dark"] .btn:hover{background:#2a2a4a;color:var(--gold)}
.theme-btn{background:transparent;border:1px solid rgba(255,255,255,.5);color:#fff;border-radius:999px;padding:.35rem .8rem;font-size:1rem;cursor:pointer;font-family:Arial,Helvetica,sans-serif}
.theme-btn:hover{background:rgba(255,255,255,.15)}
/* Proteccion anti-copia */
body{-webkit-user-select:none;user-select:none}
input,textarea{-webkit-user-select:text;user-select:text}
img{-webkit-user-drag:none;user-drag:none}
#protToast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(20px);background:#1a1a2e;border:1px solid #c9a227;color:#fff;padding:10px 22px;border-radius:999px;font-size:14px;font-weight:600;opacity:0;pointer-events:none;transition:.3s;z-index:9999;box-shadow:0 0 18px rgba(201,162,39,.4);font-family:Georgia,serif}
#protToast.show{opacity:1;transform:translateX(-50%) translateY(0)}
</style>
</head>
<body id="inicio">
<div class="topbar">
  <div class="ed" id="edicion">EL MENSAJERO NOTICIAS</div>
  <div class="counter"><img src="assets/mate-bandera.gif" alt="Mate argentino"><span>VISITAS&nbsp;<b id="visitas">…</b></span></div>
  <button id="shareBtn" type="button" style="background:#c9a227;color:#131328;font-weight:800;border:2px solid #ffe9a8;border-radius:999px;padding:.45rem 1rem;cursor:pointer;font-family:Georgia,serif">🔗 Compartir enlace</button><button id="themeToggle" class="theme-btn" type="button" aria-label="Cambiar entre modo día y noche">🌙</button>
</div>
<header class="masthead">
  <img class="logo" src="assets/logo-mensajero.webp" alt="El Mensajero Noticias">
  <div class="slogan">&ldquo;La verdad <b>puede más</b> que la razón&rdquo;</div>
</header>
<nav>
""" + nav_html + """
</nav>
<div class="wrap">
  <div id="tapa"></div>
  <div class="banner-radio" id="radio">
    <img class="br-logo" src=""" + LOGO_URI + """ alt="Logo Radio Intensa">
    <div class="b">
      <div class="br-kicker">● EN VIVO · TODOS LOS DÍAS</div>
      <h3>RADIO INTENSA</h3>
      <p>La radio que te acompaña todo el día: programas en vivo, música y la mejor compañía. ¡Sumate a la comunidad!</p>
      <a class="btn-escuchar" href="https://radio-intensa.vercel.app" target="_blank" rel="noopener">▶ ESCUCHAR AHORA</a>
      <div class="social">
        <a class="yt" href="https://www.youtube.com/@intensaradio" target="_blank" rel="noopener">▶ YouTube</a>
        <a href="https://www.instagram.com/intensaradio24.7" target="_blank" rel="noopener">📸 Instagram</a>
      </div>
    </div>
  </div>
  <div id="secciones"></div>
  <section id="entrevistas" class="seccion">
    <div class="sechead"><h2>ENTREVISTAS</h2><span>mano a mano</span></div>
    <div class="entrev">
      <h3>🎙️ La primera entrevista se está cocinando…</h3>
      <p>Muy pronto, mano a mano con los protagonistas de la semana. ¿A quién te gustaría que entrevistemos? Escribinos a través de Radio Intensa y lo hacemos realidad.</p>
    </div>
  </section>
  <div id="extras"></div>
  <div class="adbox">
    <b>ESPACIO PUBLICITARIO</b><br>
    ¿Querés que tu comercio o empresa aparezca acá?<br>Escribinos y te contamos cómo anunciar en El Mensajero Noticias.
  </div>
</div>
<footer>
  <div class="wrap">
    <div>
      <div class="fbrand">El Mensajero Noticias</div>
      <div><i>&ldquo;La verdad puede más que la razón&rdquo;</i></div>
      <div style="margin-top:.5rem" id="edicionFoot">Semanario digital argentino</div>
    </div>
    <div class="amc-brand">
      <img class="amc-logo" src=""" + AMC_URI + """ alt="Almafuerte medios y contenidos">
      <div class="amc-name">ALMAFUERTE</div>
      <div class="amc-sub">medios y contenidos</div>
    </div>
    <div>
      <div><a href="https://radio-intensa.vercel.app" target="_blank" rel="noopener">📻 Radio Intensa</a></div>
      <div><a href="https://www.youtube.com/@intensaradio" target="_blank" rel="noopener">▶ YouTube</a></div>
      <div><a href="https://www.instagram.com/intensaradio24.7" target="_blank" rel="noopener">📸 Instagram</a></div>
    </div>
  </div>
  <div class="wrap amc-legal">© 2026 El Mensajero Noticias · Todos los derechos reservados<br><span>Almafuerte medios y contenidos es propietaria de El Mensajero Noticias y de Radio Intensa. Queda prohibida la reproducción total o parcial de los contenidos sin autorización expresa.</span></div>
</footer>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
(function(){
  var el=document.getElementById('visitas');
  try{
    var c=supabase.createClient('https://lhatspnvxujisxyigvbp.supabase.co','sb_publishable_mtsrlTdaQCgMKzfOobIpiQ_G_Io0CiH');
    c.rpc('bump_semanario_visits').then(function(r){
      if(r.error||typeof r.data!=='number') throw 0;
      el.textContent=Number(r.data).toLocaleString('es-AR');
    }).catch(function(){el.textContent='340';});
  }catch(e){el.textContent='340';}
})();
</script>
<div class="modal-ov" id="modalOv">
  <div class="modal">
    <button class="modal-x" id="modalX" type="button" aria-label="Cerrar">✕</button>
    <img id="mImg" alt="">
    <div class="modal-kicker" id="mKick"></div>
    <h2 id="mTitle"></h2>
    <div class="byline" id="mBy"></div>
    <div class="modal-body" id="mBody"></div>
  </div>
</div>
<script>
var SECTIONS = """ + SECTIONS_JS + """;
var DATA = {};
function esc(s){
  return String(s==null?"":s).replace(/[&<>"']/g,function(c){
    return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];
  });
}
function excerpt(body,n){
  n=n||300;
  var t=String(body||"").split(/\\s+/).join(" ");
  if(t.length>n){ t=t.slice(0,n).split(" ").slice(0,-1).join(" ")+"…"; }
  return t;
}
function srcLine(a){
  return '<div class="src">Fuente: El Mensajero</div>';
}
function cardHTML(a,byline,sec,idx,lead){
  var cls=lead?"card lead":"card";
  return '<article class="'+cls+'" data-sec="'+sec+'" data-idx="'+idx+'">'
    +'<div class="imgwrap"><img loading="lazy" src="'+esc(a.image_url||"")+'" alt="'+esc(a.headline||"")+'" onerror="this.style.display=\\'none\\'"></div>'
    +'<div class="txt"><h3>'+esc(a.headline)+'</h3>'
    +'<p>'+esc(excerpt(a.body))+'</p>'
    +'<div class="byline">Por <b>'+esc(byline)+'</b> · El Mensajero Noticias</div>'+srcLine(a)
    +'<button class="leer-mas" type="button">Leer nota completa →</button></div></article>';
}
function renderTapa(){
  var pol=(DATA.politica.articles||[])[0], inter=(DATA.internacionales.articles||[])[0], loc=(DATA.locales.articles||[])[0], para=(DATA.paranormal.articles||[])[0], eco=(DATA.economia.articles||[])[0], dep=(DATA.deportes.articles||[])[0];
  if(!pol) return;
  var mas = eco ? '<div class="tapa-mas" data-sec="economia" data-idx="0">'
    +'<img src="'+esc(eco.image_url||"")+'" alt="" onerror="this.style.display=\\'none\\'">'
    +'<div><div class="mini-tag">ECONOMÍA</div><h3>'+esc(eco.headline)+'</h3>'
    +'<p>'+esc(excerpt(eco.body,220))+'</p>'
    +'<div class="byline">Por <b>'+esc(eco.byline||"Paula Sosa")+'</b></div></div></div>' : "";
  if(dep){ mas += '<div class="tapa-mas" data-sec="deportes" data-idx="0">'
    +'<img src="'+esc(dep.image_url||"")+'" alt="" onerror="this.style.display=\\'none\\'">'
    +'<div><div class="mini-tag">DEPORTES</div><h3>'+esc(dep.headline)+'</h3>'
    +'<p>'+esc(excerpt(dep.body,220))+'</p>'
    +'<div class="byline">Por <b>'+esc(dep.byline||"Caro Méndez")+'</b></div></div></div>'; }
  var side=[["internacionales",inter],["locales",loc],["paranormal",para]].map(function(x){
    var s=x[0],a=x[1]; if(!a) return "";
    var meta=SECTIONS.find(function(m){return m.slug===s;});
    return '<div class="mini" data-sec="'+s+'" data-idx="0" style="cursor:pointer">'
      +'<img src="'+esc(a.image_url||"")+'" alt="" onerror="this.style.display=\\'none\\'">'
      +'<div class="mini-tag">'+esc(meta.title)+'</div><h3>'+esc(a.headline)+'</h3><div class="byline">Por <b>'+esc(a.byline||meta.byline)+'</b></div></div>';
  }).join("");
  document.getElementById('tapa').innerHTML =
    '<div class="tapa"><div class="tapa-top"><div class="kicker">📰 EN TAPA HOY</div><div class="tapa-fecha">Edición Nº '+((DATA.edicion&&DATA.edicion.numero)||'')+' · '+((DATA.edicion&&DATA.edicion.fecha)||'')+'</div></div><div class="hero">'
    +'<div class="main" data-sec="politica" data-idx="0" style="cursor:pointer">'
    +'<img src="'+esc(pol.image_url||"")+'" alt="'+esc(pol.headline||"")+'" onerror="this.style.display=\\'none\\'">'
    +'<h1>'+esc(pol.headline)+'</h1><p>'+esc(excerpt(pol.body,340))+'</p>'
    +'<div class="byline">Por <b>Martín Echeverri</b> · El Mensajero Noticias</div>'
    +'<button class="leer-mas" type="button">Leer nota completa →</button>'+mas+'</div>'
    +'<div class="side">'+side+'</div></div></div>';
}
function renderSecciones(){
  document.getElementById('secciones').innerHTML = SECTIONS.map(function(m){
    var arts=(DATA[m.slug].articles||[]);
    var cards=arts.map(function(a,i){ return cardHTML(a,a.byline||m.byline,m.slug,i,i===0); }).join("");
    return '<section id="'+m.slug+'" class="seccion"><div class="sechead"><h2>'+esc(m.title)+'</h2><span>'+esc(m.desc)+'</span></div>'
      +'<div class="grid">'+cards+'</div></section>';
  }).join("");
}
function renderExtras(){
  var h="";
  var horo=(DATA.horoscopo.articles||[]).map(function(a){
    return '<div class="signo"><h4>'+esc(a.headline)+'</h4><p>'+esc(a.body)+'</p><div class="byline">Por <b>Estela Vidal</b></div></div>';
  }).join("");
  h+='<section id="horoscopo" class="seccion"><div class="sechead"><h2>HORÓSCOPO</h2><span>la semana signo por signo</span></div><div class="horogrid">'+horo+'</div></section>';
  var efem=(DATA.efemerides.articles||[]).map(function(a){
    var dia=esc(String(a.headline||"").split(":")[0]);
    return '<div class="efe"><div class="efe-dia">'+dia+'</div><div class="efe-txt"><h4>'+esc(a.headline)+'</h4><p>'+esc(a.body)+'</p></div></div>';
  }).join("");
  h+='<section id="efemerides" class="seccion"><div class="sechead"><h2>EFEMÉRIDES</h2><span>la semana día por día</span></div><div class="efem">'+efem+'</div></section>';
  var curios=(DATA.curiosidades.articles||[]).map(function(a,i){
    return cardHTML(a,"Emilio Duarte","curiosidades",i,false);
  }).join("");
  h+='<section id="curiosidades" class="seccion"><div class="sechead"><h2>CURIOSIDADES</h2><span>para compartir en la mesa</span></div><div class="grid">'+curios+'</div></section>';
  var f=DATA.frase||{};
  h+='<section id="frase" class="seccion"><div class="frase-box"><div class="frase-kicker">FRASE DE LA SEMANA</div>'
    +'<div class="frase-txt">&ldquo;'+esc(f.texto)+'&rdquo;</div><div class="frase-autor">— '+esc(f.autor)+'</div></div></section>';
  document.getElementById('extras').innerHTML=h;
}
function renderEdicion(){
  var e=DATA.edicion||{};
  var t="EDICIÓN Nº "+(e.numero||"")+" · "+(e.fecha||"");
  document.getElementById('edicion').textContent=t;
  document.getElementById('edicionFoot').textContent="Semanario digital argentino · Edición Nº "+(e.numero||"");
  document.title="El Mensajero Noticias · Edición Nº "+(e.numero||"");
}
function parrafos(t){
  var parts=String(t||"").split(/\\n\\n+/), out=[], cur="";
  if(parts.length<2){
    String(t||"").split(/(?<=[.!?])\\s+/).forEach(function(s){
      cur+=(cur?" ":"")+s; if(cur.length>420){out.push(cur);cur="";}
    });
    if(cur) out.push(cur);
    parts=out.length?out:[String(t||"")];
  }
  return parts.map(function(p){return "<p>"+esc(p)+"</p>";}).join("");
}
function notaDe(sec,idx){
  var meta=sec==="curiosidades"?{byline:"Emilio Duarte",title:"CURIOSIDADES"}:SECTIONS.find(function(m){return m.slug===sec;});
  var a=((DATA[sec]||{}).articles||[])[idx];
  if(!a||!meta) return null;
  return {h:a.headline,b:a.body,img:a.image_url||"",by:(a.byline||meta.byline),sec:meta.title};
}
function abrirNota(sec,idx){
  var n=notaDe(sec,idx); if(!n) return;
  document.getElementById('mKick').textContent=n.sec;
  document.getElementById('mTitle').textContent=n.h;
  document.getElementById('mBy').innerHTML='Por <b>'+esc(n.by)+'</b> · El Mensajero Noticias';
  var im=document.getElementById('mImg');
  if(n.img){ im.src=n.img; im.style.display=''; im.onerror=function(){im.style.display='none';}; }
  else { im.style.display='none'; }
  document.getElementById('mBody').innerHTML=parrafos(n.b);
  document.getElementById('modalOv').classList.add('open');
  document.body.style.overflow='hidden';
  document.getElementById('modalOv').scrollTop=0;
}
function cerrarModal(){
  document.getElementById('modalOv').classList.remove('open');
  document.body.style.overflow='';
}
document.getElementById('modalX').addEventListener('click',function(e){e.stopPropagation();cerrarModal();});
document.getElementById('modalOv').addEventListener('click',function(e){if(e.target===this)cerrarModal();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')cerrarModal();});
document.addEventListener('click',function(e){
  if(e.target.closest('.leer-mas')) return;
  var x=e.target.closest('[data-sec]');
  if(x){ abrirNota(x.getAttribute('data-sec'),parseInt(x.getAttribute('data-idx'),10)); }
});
document.addEventListener('click',function(e){
  var b=e.target.closest('.leer-mas');
  if(!b) return;
  e.stopPropagation();
  var x=b.closest('[data-sec]');
  if(x){ abrirNota(x.getAttribute('data-sec'),parseInt(x.getAttribute('data-idx'),10)); }
});
function cargar(){
  var archivos=["locales","policiales","politica","internacionales","actualidad","espectaculos","deportes","economia","paranormal","arte","horoscopo","efemerides","curiosidades"];
  var ps=archivos.map(function(s){
    return fetch("data/"+s+".json").then(function(r){return r.json();}).then(function(d){DATA[s]=d;});
  });
  ps.push(fetch("data/frase.json").then(function(r){return r.json();}).then(function(d){DATA.frase=d;}));
  ps.push(fetch("data/edicion.json").then(function(r){return r.json();}).then(function(d){DATA.edicion=d;}));
  Promise.all(ps).then(function(){
    renderEdicion(); renderTapa(); renderSecciones(); renderExtras();
  }).catch(function(){
    document.getElementById('tapa').innerHTML='<div class="cargando">No se pudo cargar la edición. Revisá tu conexión e intentá de nuevo.</div>';
  });
}

(function(){try{document.getElementById('shareBtn').onclick=function(){var d={title:'El Mensajero Noticias',text:'El Mensajero Noticias',url:location.href};if(navigator.share){navigator.share(d).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(location.href);this.textContent='✅ Enlace copiado'}};var b=document.getElementById('themeToggle');if(!b)return;function upd(){var d=document.documentElement.getAttribute('data-theme')==='dark';b.textContent=d?'\u2600\ufe0f':'\U0001f319';b.title=d?'Modo d\u00eda':'Modo noche';}b.addEventListener('click',function(){var d=document.documentElement.getAttribute('data-theme')==='dark';if(d){document.documentElement.removeAttribute('data-theme');try{localStorage.setItem('mensajero-theme','light');}catch(e){}}else{document.documentElement.setAttribute('data-theme','dark');try{localStorage.setItem('mensajero-theme','dark');}catch(e){}}upd();});upd();}catch(e){}})();
/* Proteccion anti-copia */
(function(){
  var toast=document.createElement("div");
  toast.id="protToast"; toast.textContent="\U0001F512 Contenido protegido \u00b7 El Mensajero Noticias";
  document.body.appendChild(toast);
  var tt=null;
  function aviso(){ toast.classList.add("show"); clearTimeout(tt); tt=setTimeout(function(){toast.classList.remove("show");},1800); }
  document.addEventListener("contextmenu",function(e){ e.preventDefault(); aviso(); });
  document.addEventListener("dragstart",function(e){ e.preventDefault(); });
  document.addEventListener("copy",function(e){ var el=e.target; if(!(el&&(el.tagName==="INPUT"||el.tagName==="TEXTAREA"))){ e.preventDefault(); aviso(); } });
  document.addEventListener("keydown",function(e){
    var el=e.target, inField=el&&(el.tagName==="INPUT"||el.tagName==="TEXTAREA");
    if(e.key==="F12"){ e.preventDefault(); aviso(); return; }
    if((e.ctrlKey||e.metaKey)&&!inField){
      var k=e.key.toLowerCase();
      if(k==="u"||k==="s"||k==="p"||(e.shiftKey&&(k==="i"||k==="j"||k==="c"))){ e.preventDefault(); aviso(); }
    }
  });
})();
cargar();
</script>
</body>
</html>
"""
(BASE / "index.html").write_text(html_doc)
n_data = len(list(DATA.glob("*.json")))
print("OK ->", BASE / "index.html", len(html_doc), "bytes |", n_data, "archivos en data/")

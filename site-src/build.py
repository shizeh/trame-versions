"""Fabrique le site de Trame en français, anglais et espagnol.

Le site reste statique (Cloudflare Pages publie le dossier site/). Ce script écrit :
  site/index.html, site/en/index.html, site/es/index.html          (accueil)
  site/nouveautes/, site/en/whats-new/, site/es/novedades/          (nouveautés)

    python3 site-src/build.py

Pour rafraîchir les nouveautés depuis l'application :
    python3 site-src/export_releases.py /chemin/vers/trame && python3 site-src/build.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SRC = Path(__file__).resolve().parent
URL = "https://trame.shizeh.com"  # adresse du site (liens canoniques, hreflang, sitemap)
SHIZEH = "https://shizeh.com"

DL = "https://github.com/shizeh/trame-versions/releases/latest"
DL_MAC = "https://github.com/shizeh/trame-versions/releases/download/mac/Trame.dmg"
DL_ANDROID = "/telecharger/android"
DL_DEB = "/telecharger/linux-deb"
DL_APPIMAGE = "/telecharger/linux-appimage"
STORE_GET = "https://get.microsoft.com/installer/download/9n85tsx3h531?referrer=appbadge"
STORE_PAGE = "https://apps.microsoft.com/detail/9n85tsx3h531"
ISSUES = "https://github.com/shizeh/trame-versions/issues/new/choose"
RELEASES = "https://github.com/shizeh/trame-versions/releases"
PRIVACY = "https://github.com/shizeh/trame-versions/blob/main/CONFIDENTIALITE.md"
INSTAGRAM = "https://www.instagram.com/baptisteshizeh/"
GITHUB = "https://github.com/shizeh"

LANGS = {
    "fr": {"home": "/", "install": "/installer/", "windows": "/windows/", "store": "/windows/store/", "mac": "/mac/", "android": "/android/", "linux": "/linux/", "news": "/nouveautes/", "badge": "fr-fr", "pdf": "/exemple/mira.pdf", "img": "/img/"},
    "en": {"home": "/en/", "install": "/en/install/", "windows": "/en/windows/", "store": "/en/windows/store/", "mac": "/en/mac/", "android": "/en/android/", "linux": "/en/linux/", "news": "/en/whats-new/", "badge": "en-us", "pdf": "/exemple/mira-en.pdf", "img": "/img/en/"},
    "es": {"home": "/es/", "install": "/es/instalar/", "windows": "/es/windows/", "store": "/es/windows/store/", "mac": "/es/mac/", "android": "/es/android/", "linux": "/es/linux/", "news": "/es/novedades/", "badge": "es-es", "pdf": "/exemple/mira-es.pdf", "img": "/img/es/"},
}

T = json.loads((SRC / "texts.json").read_text(encoding="utf-8"))

DOWNLOAD_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a1 1 0 0 1 1 1v9.59l3.3-3.3a1 1 0 1 1 1.4 1.42l-5 5a1 1 0 0 1-1.4 0l-5-5a1 1 0 1 1 1.4-1.42l3.3 3.3V4a1 1 0 0 1 1-1Zm-8 15a1 1 0 0 1 1 1v1h14v-1a1 1 0 1 1 2 0v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-2a1 1 0 0 1 1-1Z"/></svg>'
CHEVRON = '<svg class="chev" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="m9 6 6 6-6 6"/></svg>'
LAPTOP = '<svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M4.5 6.5a1.5 1.5 0 0 1 1.5-1.5h12a1.5 1.5 0 0 1 1.5 1.5V16h-15V6.5ZM2.5 16h19l-1 2.5h-17l-1-2.5Z"/></svg>'
PHONE = '<svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="2.8" width="11" height="18.4" rx="2.4" fill="none" stroke="currentColor" stroke-width="1.6"/><path stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M10.5 18h3"/></svg>'
INSTA_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4Zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6Zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0ZM12 4.2c2.5 0 2.8 0 3.8.1 2.6.1 3.8 1.3 3.9 3.9.1 1 .1 1.3.1 3.8s0 2.8-.1 3.8c-.1 2.6-1.3 3.8-3.9 3.9-1 .1-1.3.1-3.8.1s-2.8 0-3.8-.1c-2.6-.1-3.8-1.3-3.9-3.9-.1-1-.1-1.3-.1-3.8s0-2.8.1-3.8C4.4 5.6 5.6 4.4 8.2 4.3c1-.1 1.3-.1 3.8-.1ZM12 2.5c-2.6 0-2.9 0-3.9.1-3.5.2-5.4 2.1-5.6 5.6-.1 1-.1 1.3-.1 3.8s0 2.9.1 3.9c.2 3.5 2.1 5.4 5.6 5.6 1 .1 1.3.1 3.9.1s2.9 0 3.9-.1c3.5-.2 5.4-2.1 5.6-5.6.1-1 .1-1.3.1-3.9s0-2.8-.1-3.8c-.2-3.5-2.1-5.4-5.6-5.6-1-.1-1.3-.1-3.9-.1Z"/></svg>'
GITHUB_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.6 2.4 1.1 2.9.8.1-.6.4-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.3 4.7-4.6 5 .4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A10 10 0 0 0 12 2.2Z"/></svg>'


def e(s):
    """Texte à mettre dans le HTML. Les chaînes de texts.json peuvent déjà contenir des balises simples."""
    return s


def attr(s):
    return html.escape(s, quote=True)


def jsonld(lang):
    """Données structurées (schema.org) : l'application, le site et son auteur."""
    t = T[lang]
    L = LANGS[lang]
    try:
        version = json.loads((SRC / "releases.json").read_text(encoding="utf-8"))[0]["version"]
    except Exception:
        version = None
    author = {
        "@type": "Person",
        "@id": f"{URL}/#auteur",
        "name": "Baptiste Shizeh",
        "alternateName": "Shizeh",
        "url": SHIZEH,
        "sameAs": [SHIZEH, INSTAGRAM, GITHUB],
    }
    app = {
        "@type": "SoftwareApplication",
        "@id": f"{URL}/#app",
        "name": "Trame",
        "alternateName": ["Trame app", "Trame Shizeh"],
        "description": t["description"],
        "url": f"{URL}{L['home']}",
        "applicationCategory": "DesignApplication",
        "applicationSubCategory": t["seo_category"],
        "operatingSystem": "Windows 10, Windows 11, macOS 11+",
        "inLanguage": ["fr", "en", "es", "de", "pt", "it", "nl", "pl", "sv"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "downloadUrl": DL,
        "installUrl": STORE_PAGE,
        "screenshot": f"{URL}/img/og.jpg",
        "image": f"{URL}/logo.svg",
        "author": {"@id": f"{URL}/#auteur"},
        "publisher": {"@id": f"{URL}/#auteur"},
    }
    if version:
        app["softwareVersion"] = version
    site = {
        "@type": "WebSite",
        "@id": f"{URL}/#site",
        "name": "Trame",
        "alternateName": "Trame app",
        "url": f"{URL}/",
        "inLanguage": lang,
        "publisher": {"@id": f"{URL}/#auteur"},
    }
    data = {"@context": "https://schema.org", "@graph": [app, site, author]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


GATE = {
    "fr": dict(kick="Vendredi 4 décembre", h="Trame sort <em>à minuit.</em>", tz="", p="Le logiciel gratuit pour écrire, mettre en page et publier votre livre.",
               u=["heures", "minutes", "secondes"], done="C’est parti."),
    "en": dict(kick="Friday, December 4", h="Trame launches <em>at midnight.</em>", tz="Paris time", p="The free app to write, typeset and publish your book.",
               u=["hours", "minutes", "seconds"], done="Here we go."),
    "es": dict(kick="Viernes 4 de diciembre", h="Trame sale <em>a medianoche.</em>", tz="hora de París", p="La aplicación gratuita para escribir, maquetar y publicar su libro.",
               u=["horas", "minutos", "segundos"], done="¡Ya está aquí!"),
}


def gate(lang):
    g = GATE[lang]
    cells = "".join(f'<div class="gc"><span class="gn" data-g="{k}">00</span><span class="gu">{u}</span></div>' for k, u in zip("hms", g["u"]))
    tz = f'<p class="gtz">({g["tz"]})</p>' if g["tz"] else ""
    return f"""<div id="gate" role="timer" aria-live="off">
  <div class="gbrand"><img src="/logo.svg" alt="" width="44" height="44"><span>trame</span></div>
  <p class="gkick">{g['kick']}</p>
  <h1 class="gh">{g['h']}</h1>{tz}
  <div class="gcount">{cells}</div>
  <p class="gp">{g['p']}</p>
  <div class="gchips"><span>Windows</span><span>Mac</span><span>Android</span><span>Linux</span></div>
  <p class="gdone" hidden>{g['done']}</p>
  <p class="gfoot">trame.shizeh.com · Baptiste Shizeh</p>
</div>
<script>(function(){{var h=document.documentElement;if(!h.classList.contains("gated"))return;
var pad=function(n){{return(n<10?"0":"")+n}},el={{}};"hms".split("").forEach(function(k){{el[k]=document.querySelector('[data-g="'+k+'"]')}});
function tick(){{var d=Math.max(0,TRAME_OPEN-Date.now()),s=Math.floor(d/1000);
el.h.textContent=pad(Math.floor(s/3600));el.m.textContent=pad(Math.floor(s%3600/60));el.s.textContent=pad(s%60);
if(d<=0){{clearInterval(t);var g=document.getElementById("gate");g.querySelector(".gdone").hidden=false;g.classList.add("open");
setTimeout(function(){{h.classList.remove("gated");g.remove();window.scrollTo(0,0)}},1600)}}}}
var t=setInterval(tick,250);tick()}})();</script>"""


def head(lang, page, title, description):
    L = LANGS[lang]
    alts = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{URL}{LANGS[l][page]}">' for l in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{URL}{LANGS["fr"][page]}">'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{attr(title)}</title>
<meta name="description" content="{attr(description)}">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(description)}">
<meta name="author" content="Baptiste Shizeh">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:site_name" content="Trame">
<meta property="og:url" content="{URL}{L[page]}">
<meta property="og:image" content="{URL}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{attr(title)}">
<meta name="twitter:description" content="{attr(description)}">
<meta name="twitter:image" content="{URL}/img/og.jpg">
<meta property="og:locale" content="{ {'fr': 'fr_FR', 'en': 'en_US', 'es': 'es_ES'}[lang] }">
<meta name="theme-color" content="#7A2E5C">
<link rel="canonical" href="{URL}{L[page]}">
{alts}
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/EBGaramond-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/SchibstedGrotesk-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
{jsonld(lang) if page == "home" else ""}
<script>/* Compte à rebours de la sortie : le site s'ouvre tout seul à l'heure dite (?apercu pour passer). */
window.TRAME_OPEN=Date.parse("2026-12-03T23:00:00Z");if(Date.now()<TRAME_OPEN&&!/apercu/.test(location.search))document.documentElement.classList.add("gated");</script>
<style>#gate{{display:none}}html.gated body>*:not(#gate){{display:none!important}}html.gated #gate{{display:flex}}</style>
</head>
<body data-lang="{lang}">
{gate(lang)}
"""


def topbar(lang, page, t, on_home):
    L = LANGS[lang]
    anchor = "" if on_home else L["home"]
    switch = "".join(
        f'<a href="{LANGS[l][page]}" hreflang="{l}" lang="{l}" data-setlang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>'
        for l in LANGS
    )
    return f"""
<header class="top">
  <a class="brand" href="{L['home']}" aria-label="{attr(t['brand_label'])}">
    <img src="/logo.svg" alt="" width="32" height="32">
    <span>trame</span>
  </a>
  <nav class="top-nav" aria-label="{attr(t['nav_label'])}">
    <a href="{anchor}#parcours">{t['nav_discover']}</a>
    <a href="{anchor}#faq">{t['nav_faq']}</a>
    <a href="{L['news']}">{t['nav_news']}</a>
    <a href="{L['install']}">{t['nav_install']}</a>
    <span class="langs" role="group" aria-label="{attr(t['lang_label'])}">{switch}</span>
    <a class="top-cta" href="{L['install']}" data-choose>{t['nav_download']}</a>
  </nav>
</header>
"""


def chooser(lang, t):
    """Le choix de l'appareil : Windows (Store ou direct), Mac, Android. Chaque lien mène à son guide."""
    L = LANGS[lang]
    return f"""<div class="choose-list">
  <div class="os" data-os="win">
    <div class="os-head">{LAPTOP}<div><h3>Windows <span class="os-yours">{t['yours']}</span></h3><p>{t['win_req']}</p></div></div>
    <a class="opt" href="{L['store']}"><span class="opt-text"><strong>{t['store_opt_h']} <span class="tag">{t['recommended']}</span></strong><small>{t['store_opt_p']}</small></span>{CHEVRON}</a>
    <a class="opt" href="{L['windows']}"><span class="opt-text"><strong>{t['direct_opt_h']}</strong><small>{t['direct_opt_p']}</small></span>{CHEVRON}</a>
  </div>
  <a class="os os-link" data-os="mac" href="{L['mac']}">
    <span class="os-head">{LAPTOP}<span><span class="os-name">Mac <span class="os-yours">{t['yours']}</span></span><small>{t['mac_card']}</small></span></span>{CHEVRON}
  </a>
  <a class="os os-link" data-os="android" href="{L['android']}">
    <span class="os-head">{PHONE}<span><span class="os-name">Android <span class="os-yours">{t['yours']}</span></span><small>{t['android_card']}</small></span></span>{CHEVRON}
  </a>
    <a class="os os-link" data-os="linux" href="{L['linux']}">
    <span class="os-head">{LAPTOP}<span><span class="os-name">Linux <span class="os-yours">{t['yours']}</span></span><small>{t['linux_card']}</small></span></span>{CHEVRON}
  </a>
</div>"""


def choose_dialog(lang, t):
    return f"""
<dialog class="choose" id="choose" aria-labelledby="choose-h">
  <div class="choose-box">
    <div class="choose-top">
      <div><h2 id="choose-h">{t['choose_h']}</h2><p>{t['choose_p']}</p></div>
      <button type="button" class="choose-close" data-close aria-label="{attr(t['close'])}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M6 6l12 12M18 6 6 18"/></svg></button>
    </div>
    {chooser(lang, t)}
  </div>
</dialog>
"""


def footer(lang, t):
    L = LANGS[lang]
    return f"""
<footer class="foot">
  <div class="foot-who">
    <p>{t['foot_by']}</p>
    <div class="social">
      <a href="{INSTAGRAM}" rel="me noopener" aria-label="Instagram @baptisteshizeh">{INSTA_ICON}<span>@baptisteshizeh</span></a>
      <a href="{GITHUB}" rel="me noopener" aria-label="GitHub @shizeh">{GITHUB_ICON}<span>@shizeh</span></a>
    </div>
  </div>
  <nav aria-label="{attr(t['foot_label'])}">
    <a href="{ISSUES}">{t['foot_issue']}</a>
    <a href="{L['news']}">{t['nav_news']}</a>
    <a href="{RELEASES}">{t['foot_releases']}</a>
    <a href="{PRIVACY}">{t['foot_privacy']}</a>
    <a class="foot-beta" href="/atelier/" rel="nofollow">{t['foot_beta']}</a>
  </nav>
</footer>

{choose_dialog(lang, t)}
<script src="/main.js" defer></script>
</body>
</html>
"""


def store_badge(lang, href, label, lazy=False):
    b = LANGS[lang]["badge"]
    return (f'<a class="store" href="{href}" aria-label="{attr(label)}">'
            f'<img src="https://get.microsoft.com/images/{b}%20dark.svg" '
            f"onerror=\"this.onerror=null;this.src='https://get.microsoft.com/images/en-us%20dark.svg'\" "
            f'width="168" height="62" alt=""{" loading=\"lazy\"" if lazy else ""}></a>')


def shot(lang, name, alt, sizes="(max-width: 900px) 100vw, 640px", lazy=True):
    d = LANGS[lang]["img"]
    return (f'<figure class="window"><img src="{d}{name}-780.webp" srcset="{d}{name}-780.webp 780w, {d}{name}.webp 1560w" '
            f'sizes="{sizes}" width="1560" height="848"{" loading=\"lazy\"" if lazy else ""} alt="{attr(alt)}"></figure>')


def home(lang):
    t = T[lang]
    L = LANGS[lang]
    tabs, panels = [], []
    for i, m in enumerate(t["modes"]):
        sel = i == 0
        tabs.append(f'<button role="tab" id="tab-{m["id"]}" aria-controls="panel-{m["id"]}" aria-selected="{str(sel).lower()}"{"" if sel else " tabindex=\"-1\""}>{m["tab"]}</button>')
        items = "".join(f"<li>{x}</li>" for x in m["items"])
        if m["id"] == "export":
            fig = ('<figure class="files" aria-hidden="true">'
                   + "".join(f'<div class="file"><span class="file-ext">{ext}</span><span class="file-name">{name}</span></div>' for ext, name in t["files"])
                   + "</figure>")
        else:
            fig = shot(lang, m["img"], m["alt"])
        panels.append(f"""
  <div class="panel" role="tabpanel" id="panel-{m['id']}" aria-labelledby="tab-{m['id']}"{"" if sel else " hidden"}>
    <div class="panel-text">
      <h3>{m['title']}</h3>
      <p>{m['text']}</p>
      <ul>{items}</ul>
    </div>
    {fig}
  </div>""")
    aussi = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["aussi"])
    faq = "".join(f'<details><summary>{q}</summary><div class="faq-a">{a}</div></details>' for q, a in t["faq"])
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["steps"])
    steps = steps.replace("{DL}", DL)
    faq = faq.replace("{MAC}", L["mac"]).replace("{ANDROID}", L["android"]).replace("{ISSUES}", ISSUES).replace("{INSTAGRAM}", INSTAGRAM).replace("{STORE}", STORE_PAGE)
    body = f"""
<main>

<section class="hero">
  <div class="hero-text">
    <h1>{t['h1']}</h1>
    <p class="lede">{t['lede']}</p>
    <div class="hero-actions">
      <a class="btn btn-big" href="{L['install']}" data-choose>{DOWNLOAD_ICON} {t['dl_btn']}</a>
      <p class="hero-meta">{t['hero_meta']} <span data-version>{t['windows']}</span></p>
    </div>
  </div>
  <figure class="hero-video">
    <video autoplay muted loop playsinline preload="metadata" poster="/video/trame-{lang}.webp" aria-label="{attr(t['video_label'])}">
      <source src="/video/trame-{lang}.mp4" type="video/mp4">
    </video>
  </figure>
</section>

<section class="parcours" id="parcours" aria-labelledby="parcours-h">
  <div class="section-head">
    <h2 id="parcours-h">{t['parcours_h']}</h2>
    <p>{t['parcours_p']}</p>
  </div>
  <div class="modes" role="tablist" aria-label="{attr(t['modes_label'])}">
    {''.join(tabs)}
  </div>
  {''.join(panels)}
</section>

<section class="aussi" aria-labelledby="aussi-h">
  <h2 id="aussi-h">{t['aussi_h']}</h2>
  <dl class="aussi-list">{aussi}</dl>
  <div class="aussi-shot">{shot(lang, 'carnet', t['carnet_alt'], '(max-width: 900px) 100vw, 900px')}</div>
</section>

<section class="sample" aria-labelledby="sample-h">
  <div class="sample-book" aria-hidden="true"><span>{t['sample_book']}</span></div>
  <div class="sample-text">
    <h2 id="sample-h">{t['sample_h']}</h2>
    <p>{t['sample_p']}</p>
    <a class="btn btn-light" href="{L['pdf']}" download>{DOWNLOAD_ICON} {t['sample_btn']}</a>
  </div>
</section>

<section class="prive" aria-labelledby="prive-h">
  <h2 id="prive-h">{t['prive_h']}</h2>
  <p>{t['prive_p']} <a href="{PRIVACY}">{t['prive_link']}</a></p>
</section>

<section class="faq" id="faq" aria-labelledby="faq-h">
  <h2 id="faq-h">{t['faq_h']}</h2>
  <div class="faq-list">{faq}</div>
</section>

<section class="author" aria-labelledby="author-h">
  <h2 id="author-h">{t['author_h']}</h2>
  <p>{t['author_p']}</p>
  <a class="btn btn-light" href="{SHIZEH}" rel="author">{t['author_btn']}</a>
</section>

<section class="installer" id="installer" aria-labelledby="installer-h">
  <div class="installer-intro">
    <h2 id="installer-h">{t['install_h']}</h2>
    <p class="installer-p">{t['choose_p']}</p>
  </div>
  {chooser(lang, t)}
</section>

</main>
"""
    return head(lang, "home", t["title"], t["description"]) + topbar(lang, "home", t, True) + body + footer(lang, t)


def news(lang):
    t = T[lang]
    rel = json.loads((SRC / "releases.json").read_text(encoding="utf-8"))
    items = []
    for i, r in enumerate(rel):
        x = r[lang]
        lis = "".join(f"<li>{html.escape(s)}</li>" for s in x["items"])
        items.append(f"""
  <article class="release">
    <p class="release-v">{t['version']} {r['version']}{f' <span class="release-new">{t["latest"]}</span>' if i == 0 else ''}</p>
    <h2>{html.escape(x['title'])}</h2>
    <ul>{lis}</ul>
  </article>""")
    body = f"""
<main class="news">
<section class="news-head">
  <h1>{t['news_h']}</h1>
  <p class="lede">{t['news_p']}</p>
  <p class="news-all"><a href="{RELEASES}">{t['news_all']}</a></p>
</section>
<section class="news-list">{''.join(items)}
</section>
<section class="news-cta">
  <a class="btn" href="{LANGS[lang]['install']}" data-choose>{DOWNLOAD_ICON} {t['dl_btn']}</a>
</section>
</main>
"""
    return head(lang, "news", t["news_title"], t["news_p"]) + topbar(lang, "news", t, False) + body + footer(lang, t)


def windows(lang):
    t = T[lang]
    steps = "".join(
        f"""
  <li class="release mac-step">
    <h2>{h}</h2>
    <p>{p}</p>
  </li>"""
        for h, p in t["win_steps"]
    )
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['win_h']}</h1>
  <p class="lede">{t['win_p']}</p>
  <p class="news-all"><a class="btn" href="{DL}" data-download>{DOWNLOAD_ICON} {t['download_windows']}</a></p>
</section>
<section>
<ol class="news-list mac-steps">{steps}
</ol>
</section>
<section class="news-list">
  <div class="release"><h2>{t['win_or']}</h2><p>{t['win_or_p']} <a href="{LANGS[lang]['store']}">{t['win_or_link']}</a></p></div>
  <div class="release"><h2>{t['mac_why_h']}</h2><p>{t['win_why']}</p></div>
</section>
</main>
"""
    return head(lang, "windows", t["win_title"], t["win_p"]) + topbar(lang, "windows", t, False) + body + footer(lang, t)


def mac(lang):
    t = T[lang]
    steps = "".join(
        f"""
  <li class="release mac-step">
    <h2>{h}</h2>
    <p>{p}</p>{f'<img src="/img/mac-dmg.webp" width="720" height="460" alt="{attr(t["mac_img_alt"])}" loading="lazy">' if i == 1 else ''}
  </li>"""
        for i, (h, p) in enumerate(t["mac_steps"])
    )
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['mac_h']}</h1>
  <p class="lede">{t['mac_p']}</p>
  <p class="news-all"><a class="btn" href="{DL_MAC}">{DOWNLOAD_ICON} {t['download_mac']}</a></p>
</section>
<section>
<ol class="news-list mac-steps">{steps}
</ol>
</section>
<section class="news-list">
  <div class="release"><h2>{t['mac_tip_h']}</h2><p>{t['mac_tip']}</p></div>
  <div class="release"><h2>{t['mac_why_h']}</h2><p>{t['mac_why']}</p></div>
</section>
</main>
"""
    return head(lang, "mac", t["mac_title"], t["mac_p"]) + topbar(lang, "mac", t, False) + body + footer(lang, t)


def android(lang):
    t = T[lang]
    steps = "".join(
        f"""
  <li class="release mac-step">
    <h2>{h}</h2>
    <p>{p}</p>
    <img class="phone-shot" src="/img/android-{i}{'' if lang == 'fr' else '-' + lang}.webp" width="720" height="460" alt="{attr(re.sub('<[^>]+>', '', h))}" loading="lazy">
  </li>"""
        for i, (h, p) in enumerate(t["android_steps"], 1)
    )
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['android_h']}</h1>
  <p class="lede">{t['android_p']}</p>
  <p class="news-all"><a class="btn" href="{DL_ANDROID}">{DOWNLOAD_ICON} {t['download_android']}</a></p>
</section>
<section>
<ol class="news-list mac-steps">{steps}
</ol>
</section>
<section class="news-list">
  <div class="release"><h2>{t['android_upd_h']}</h2><p>{t['android_upd']}</p></div>
  <div class="release"><h2>{t['android_what_h']}</h2><p>{t['android_what']}</p></div>
  <div class="release"><h2>{t['android_why_h']}</h2><p>{t['android_why']}</p></div>
</section>
</main>
"""
    return head(lang, "android", t["android_title"], t["android_p"]) + topbar(lang, "android", t, False) + body + footer(lang, t)


def installer(lang):
    t = T[lang]
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['inst_h']}</h1>
  <p class="lede">{t['inst_p']}</p>
</section>
<section class="inst-page">
{chooser(lang, t)}
</section>
</main>
"""
    return head(lang, "install", t["inst_title"], t["inst_p"]) + topbar(lang, "install", t, False) + body + footer(lang, t)


def store(lang):
    t = T[lang]
    steps = "".join(
        f"""
  <li class="release mac-step">
    <h2>{h}</h2>
    <p>{p}</p>
  </li>"""
        for h, p in t["store_steps"]
    )
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['store_h']}</h1>
  <p class="lede">{t['store_p']}</p>
  <p class="news-all">{store_badge(lang, STORE_GET, t['store_get'])}</p>
</section>
<section>
<ol class="news-list mac-steps">{steps}
</ol>
</section>
<section class="news-list">
  <div class="release"><h2>{t['store_upd_h']}</h2><p>{t['store_upd']}</p></div>
  <div class="release"><h2>{t['store_or']}</h2><p><a href="{LANGS[lang]['windows']}">{t['store_or_link']}</a></p></div>
</section>
</main>
"""
    return head(lang, "store", t["store_title"], t["store_p"]) + topbar(lang, "store", t, False) + body + footer(lang, t)


def linux(lang):
    t = T[lang]
    steps = "".join(
        f"""
  <li class="release mac-step">
    <h2>{h}</h2>
    <p>{p}</p>
    <img src="/img/linux-{i}{'' if lang == 'fr' else '-' + lang}.webp" width="720" height="460" alt="{attr(re.sub('<[^>]+>', '', h))}" loading="lazy">
  </li>"""
        for i, (h, p) in enumerate(t["linux_steps"], 1)
    )
    body = f"""
<main class="news mac-guide">
<section class="news-head">
  <h1>{t['linux_h']}</h1>
  <p class="lede">{t['linux_p']}</p>
  <div class="linux-dl">
    <a class="btn" href="{DL_DEB}">{DOWNLOAD_ICON} {t['linux_deb']}</a><span>{t['linux_deb_p']}</span>
    <a class="btn btn-light" href="{DL_APPIMAGE}">{DOWNLOAD_ICON} {t['linux_ai']}</a><span>{t['linux_ai_p']}</span>
  </div>
</section>
<section>
<ol class="news-list mac-steps">{steps}
</ol>
</section>
<section class="news-list">
  <div class="release"><h2>{t['linux_ai_h']}</h2><p>{t['linux_ai_txt']}</p></div>
  <div class="release"><h2>{t['linux_upd_h']}</h2><p>{t['linux_upd']}</p></div>
  <div class="release"><h2>{t['linux_term_h']}</h2><p>{t['linux_term']}</p></div>
</section>
</main>
"""
    return head(lang, "linux", t["linux_title"], t["linux_p"]) + topbar(lang, "linux", t, False) + body + footer(lang, t)


def sitemap():
    rows = []
    for page in ("home", "news", "install", "windows", "store", "mac", "android", "linux"):
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{URL}{LANGS[l][page]}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL}{LANGS["fr"][page]}"/>'
        for l in LANGS:
            rows.append(f"  <url><loc>{URL}{LANGS[l][page]}</loc>{alts}</url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(rows) + "\n</urlset>\n")


(SITE / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /atelier/\n\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
print("→ site/sitemap.xml, site/robots.txt")

for lang, L in LANGS.items():
    for page, fn in (("home", home), ("news", news), ("windows", windows), ("mac", mac), ("android", android), ("install", installer), ("store", store), ("linux", linux)):
        out = SITE / L[page].strip("/") / "index.html" if L[page] != "/" else SITE / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(lang), encoding="utf-8")
        print("→", out.relative_to(ROOT))

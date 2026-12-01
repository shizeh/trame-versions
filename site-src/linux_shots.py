"""Illustrations du guide Linux du site : écrans d'un bureau Linux dessinés (sans logos de marque).
Sortie : site/img/linux-{1..4}[-en|-es].webp (1440×920).
Polices : Roboto (npm @fontsource/roboto dans /tmp/andr), logo du site."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/trame-versions/site/img")
FONT = "/tmp/andr/node_modules/@fontsource/roboto/files/roboto-latin"
LOGO = open("/home/claude/trame-versions/site/logo.svg").read()

TX = {
    "fr": dict(dl="Téléchargements", done="Terminé", size="40 Mo", store="Logithèque", desc="Écrire, mettre en page et publier votre livre.",
               install="Installer", local="Fichier local", auth="Authentification requise", authp="Une authentification est requise pour installer des logiciels.",
               pw="Mot de passe", cancel="Annuler", ok="S’authentifier", search="trame", apps="Applications"),
    "en": dict(dl="Downloads", done="Completed", size="40 MB", store="Software", desc="Write, typeset and publish your book.",
               install="Install", local="Local file", auth="Authentication Required", authp="Authentication is required to install software.",
               pw="Password", cancel="Cancel", ok="Authenticate", search="trame", apps="Applications"),
    "es": dict(dl="Descargas", done="Completado", size="40 MB", store="Software", desc="Escribir, maquetar y publicar su libro.",
               install="Instalar", local="Archivo local", auth="Se necesita autenticación", authp="Se necesita autenticación para instalar software.",
               pw="Contraseña", cancel="Cancelar", ok="Autenticar", search="trame", apps="Aplicaciones"),
}

CSS = f"""
@font-face {{ font-family: R; src: url(file://{FONT}-400-normal.woff2); font-weight: 400; }}
@font-face {{ font-family: R; src: url(file://{FONT}-500-normal.woff2); font-weight: 500; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 720px; height: 460px; overflow: hidden; font-family: R, sans-serif; color: #241f31; position: relative;
  background: linear-gradient(150deg, #3b1630 0%, #7a2e5c 55%, #b5617f 100%); }}
.bar {{ position: absolute; left: 0; right: 0; top: 0; height: 26px; background: #111; color: #eee; font-size: 12px; font-weight: 500;
  display: flex; align-items: center; justify-content: center; }}
.bar b {{ position: absolute; left: 14px; font-weight: 500; }} .bar i {{ position: absolute; right: 14px; font-style: normal; opacity: .8; }}
.win {{ position: absolute; left: 70px; right: 70px; top: 54px; bottom: 34px; border-radius: 14px; background: #fafafa; overflow: hidden;
  box-shadow: 0 24px 60px -20px rgb(0 0 0 / .6), 0 0 0 1px rgb(0 0 0 / .1); }}
.tb {{ height: 46px; display: flex; align-items: center; justify-content: center; position: relative; background: #ebebeb; font-weight: 500; font-size: 14px; border-bottom: 1px solid #d8d8d8; }}
.tb .x {{ position: absolute; right: 12px; top: 12px; width: 22px; height: 22px; border-radius: 50%; background: #d4d4d4; }}
.tb .x::after {{ content: "×"; position: absolute; inset: 0; display: grid; place-items: center; font-size: 15px; line-height: 22px; text-align: center; }}
.dlrow {{ display: flex; align-items: center; gap: 14px; margin: 18px 22px; padding: 14px 16px; border-radius: 12px; background: #fff; box-shadow: 0 0 0 1px #e2e2e2; }}
.file {{ width: 40px; height: 48px; border-radius: 6px; background: #ece4ea; position: relative; flex: none; }}
.file::after {{ content: ".deb"; position: absolute; bottom: 6px; left: 0; right: 0; text-align: center; font-size: 11px; font-weight: 500; color: #7a2e5c; }}
.file.jpg::after {{ content: ".jpg"; color: #888; }}
.dlrow strong {{ display: block; font-weight: 500; font-size: 15px; }} .dlrow small {{ color: #6b6b6b; font-size: 12.5px; }}
.muted {{ opacity: .45; }}
.hit {{ position: relative; }}
.hit::after {{ content: ""; position: absolute; inset: -6px; border-radius: 16px; border: 3px solid #7a2e5c; box-shadow: 0 0 0 6px rgb(122 46 92 / .18); }}
.app {{ display: flex; gap: 22px; padding: 30px 34px; align-items: center; }}
.app svg {{ width: 96px; height: 96px; border-radius: 22px; flex: none; }}
.app h2 {{ font-size: 28px; font-weight: 500; }} .app p {{ margin-top: 6px; color: #5e5c64; font-size: 14px; }}
.btn {{ display: inline-block; margin-top: 16px; padding: 10px 26px; border-radius: 10px; background: #7a2e5c; color: #fff; font-weight: 500; font-size: 14px; }}
.pills {{ display: flex; gap: 10px; padding: 0 34px; }} .pills span {{ padding: 6px 12px; border-radius: 99px; background: #eee; font-size: 12px; color: #5e5c64; }}
.shot {{ margin: 20px 34px 0; height: 90px; border-radius: 10px; background: linear-gradient(90deg,#ecebe8 0 30%, #fff 30% 100%); box-shadow: 0 0 0 1px #e2e2e2; }}
.dim {{ position: absolute; inset: 26px 0 0 0; background: rgb(0 0 0 / .35); }}
.auth {{ position: absolute; left: 50%; top: 92px; width: 380px; margin-left: -190px; border-radius: 16px; background: #fafafa; padding: 26px 26px 18px; text-align: center;
  box-shadow: 0 24px 60px -16px rgb(0 0 0 / .6); }}
.lock {{ width: 44px; height: 44px; margin: 0 auto 10px; border-radius: 50%; background: #ece4ea; display: grid; place-items: center; }}
.auth h3 {{ font-size: 17px; font-weight: 500; }} .auth p {{ margin-top: 8px; font-size: 13px; color: #5e5c64; line-height: 1.4; }}
.field {{ margin-top: 16px; height: 38px; border-radius: 8px; background: #fff; box-shadow: 0 0 0 2px #7a2e5c; text-align: left; padding: 10px 12px; font-size: 13px; color: #5e5c64; letter-spacing: 3px; }}
.row2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 18px; }} .row2 span {{ padding: 10px; border-radius: 9px; background: #e6e6e6; font-size: 13.5px; font-weight: 500; }}
.row2 .go {{ background: #7a2e5c; color: #fff; }}
.over {{ position: absolute; inset: 26px 0 0 0; background: rgb(24 18 24 / .82); }}
.search {{ position: absolute; left: 50%; top: 66px; width: 300px; margin-left: -150px; height: 40px; border-radius: 20px; background: rgb(255 255 255 / .14); color: #fff;
  display: flex; align-items: center; padding: 0 18px; font-size: 15px; }}
.grid {{ position: absolute; left: 0; right: 0; top: 150px; display: flex; justify-content: center; gap: 46px; }}
.ic {{ width: 96px; text-align: center; color: #fff; font-size: 13.5px; }}
.ic div {{ width: 76px; height: 76px; margin: 0 auto 10px; border-radius: 20px; background: rgb(255 255 255 / .12); }}
.ic svg {{ width: 76px; height: 76px; border-radius: 18px; display: block; margin: 0 auto 10px; }}
.ic.hit::after {{ inset: -10px 2px -6px; }}
"""

LOCK = '<svg width="20" height="20" viewBox="0 0 24 24"><path fill="#7a2e5c" d="M7 10V8a5 5 0 0 1 10 0v2h1a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zm2 0h6V8a3 3 0 0 0-6 0z"/></svg>'


def bar():
    return '<div class="bar">18:30<i>▾</i></div>'


def scenes(t):
    s1 = f"""{bar()}<div class="win"><div class="tb">{t['dl']}<span class="x"></span></div>
<div class="dlrow hit"><span class="file"></span><div><strong>Trame.deb</strong><small>{t['done']} · {t['size']}</small></div></div>
<div class="dlrow muted"><span class="file jpg" style="background:#eee"></span><div><strong>photo-vacances.jpg</strong><small>{t['done']}</small></div></div></div>"""
    s2 = f"""{bar()}<div class="win"><div class="tb">{t['store']}<span class="x"></span></div>
<div class="app">{LOGO}<div><h2>Trame</h2><p>{t['desc']}</p><span class="btn hit">{t['install']}</span></div></div>
<div class="pills"><span>{t['local']}</span><span>Trame.deb</span><span>2.12.0</span></div><div class="shot"></div></div>"""
    s3 = f"""{bar()}<div class="win"><div class="tb">{t['store']}<span class="x"></span></div>
<div class="app">{LOGO}<div><h2>Trame</h2><p>{t['desc']}</p><span class="btn">{t['install']}</span></div></div></div>
<div class="dim"></div><div class="auth"><div class="lock">{LOCK}</div><h3>{t['auth']}</h3><p>{t['authp']}</p>
<div class="field">••••••••</div><div class="row2"><span>{t['cancel']}</span><span class="go hit">{t['ok']}</span></div></div>"""
    s4 = f"""{bar()}<div class="over"></div><div class="search">⌕&nbsp;&nbsp;{t['search']}</div>
<div class="grid"><div class="ic hit">{LOGO}Trame</div><div class="ic muted"><div></div>{t['dl']}</div><div class="ic muted"><div></div>{t['store']}</div></div>"""
    return [s1, s2, s3, s4]


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 720, "height": 460}, device_scale_factor=2)
    for lang, t in TX.items():
        for i, sc in enumerate(scenes(t), 1):
            pg.set_content(f"<html><head><style>{CSS}</style></head><body>{sc}</body></html>")
            pg.wait_for_timeout(150)
            suffix = "" if lang == "fr" else f"-{lang}"
            png = f"/tmp/linux-{i}{suffix}.png"
            pg.screenshot(path=png)
            Image.open(png).save(OUT / f"linux-{i}{suffix}.webp", "WEBP", quality=88, method=6)
    b.close()
print("ok")

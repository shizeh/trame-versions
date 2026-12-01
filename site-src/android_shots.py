"""Illustrations du guide Android du site : écrans d'Android dessinés (pas de logos de marque).
Sortie : site/img/android-{1..4}[-en|-es].webp, 1440×920 comme l'image du guide Mac."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
FONT = "/tmp/andr/node_modules/@fontsource/roboto/files/roboto-latin"
LOGO = open("/home/claude/trame-versions/site/logo.svg").read()

TX = {
    "fr": dict(
        title="Installer Trame sur Android", mb="84 Mo", dl="Télécharger pour Android",
        d1h="Télécharger le fichier\u00a0?", d1p="Ce type de fichier peut endommager votre appareil. Téléchargez-le seulement s’il provient d’une source fiable.",
        cancel="Annuler", d1b="Télécharger quand même",
        n2h="Téléchargement terminé", n2s="Appuyez pour ouvrir", now="maintenant", files="Fichiers",
        s3h="Installer des applis inconnues", s3t="Autoriser cette source", s3p="Votre téléphone et vos données personnelles sont plus vulnérables aux attaques d’applications inconnues.",
        d4p="Voulez-vous installer cette application\u00a0?", d4b="Installer",
    ),
    "en": dict(
        title="Install Trame on Android", mb="84 MB", dl="Download for Android",
        d1h="Download file?", d1p="This type of file can harm your device. Only download it if it comes from a source you trust.",
        cancel="Cancel", d1b="Download anyway",
        n2h="Download complete", n2s="Tap to open", now="now", files="Files",
        s3h="Install unknown apps", s3t="Allow from this source", s3p="Your phone and personal data are more vulnerable to attack by unknown apps.",
        d4p="Do you want to install this app?", d4b="Install",
    ),
    "es": dict(
        title="Instalar Trame en Android", mb="84 MB", dl="Descargar para Android",
        d1h="¿Descargar el archivo?", d1p="Este tipo de archivo puede dañar tu dispositivo. Descárgalo solo si viene de una fuente de confianza.",
        cancel="Cancelar", d1b="Descargar de todos modos",
        n2h="Descarga completada", n2s="Toca para abrir", now="ahora", files="Archivos",
        s3h="Instalar apps desconocidas", s3t="Permitir de esta fuente", s3p="Tu teléfono y tus datos personales son más vulnerables a los ataques de apps desconocidas.",
        d4p="¿Quieres instalar esta aplicación?", d4b="Instalar",
    ),
}

CSS = f"""
@font-face {{ font-family: R; src: url(file://{FONT}-400-normal.woff2); font-weight: 400; }}
@font-face {{ font-family: R; src: url(file://{FONT}-500-normal.woff2); font-weight: 500; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 720px; height: 460px; overflow: hidden; background: #f2e7ee; font-family: R, sans-serif; position: relative; }}
.phone {{ position: absolute; left: 50%; top: 34px; width: 300px; height: 620px; margin-left: -150px; border-radius: 44px;
  background: #17161a; padding: 10px; box-shadow: 0 30px 60px -20px rgb(59 22 48 / .55); }}
.screen {{ position: relative; width: 100%; height: 100%; border-radius: 34px; overflow: hidden; background: #fff; color: #1c1b1f; }}
.status {{ height: 30px; display: flex; align-items: center; justify-content: space-between; padding: 0 22px; font-size: 12px; font-weight: 500; }}
.status i {{ display: inline-block; width: 7px; height: 7px; border-radius: 50%; background: #17161a; margin: 0 auto; position: absolute; left: 50%; top: 11px; }}
.dots {{ display: flex; gap: 4px; }} .dots b {{ width: 14px; height: 9px; border-radius: 2px; background: #1c1b1f; opacity: .8; }}
.url {{ margin: 4px 12px 0; height: 36px; border-radius: 18px; background: #eef0f3; display: flex; align-items: center; padding: 0 16px; font-size: 13px; color: #44474e; }}
.page {{ padding: 22px 20px; }}
.brand {{ display: flex; align-items: center; gap: 8px; font-weight: 500; font-size: 16px; }}
.brand svg {{ width: 26px; height: 26px; }}
.page h1 {{ margin-top: 26px; font-family: Georgia, serif; font-weight: 400; font-size: 27px; line-height: 1.15; }}
.page .btn {{ display: inline-block; margin-top: 18px; padding: 12px 18px; border-radius: 10px; background: #7a2e5c; color: #fff; font-weight: 500; font-size: 14px; }}
.lines span {{ display: block; height: 9px; border-radius: 5px; background: #e6e3df; margin-top: 12px; }}
.scrim {{ position: absolute; inset: 0; background: rgb(0 0 0 / .42); }}
.dialog {{ position: absolute; left: 14px; right: 14px; top: 84px; border-radius: 26px; background: #f4eff4; padding: 22px 22px 14px; }}
.dialog h2 {{ font-size: 19px; font-weight: 400; line-height: 1.25; }}
.dialog p {{ margin-top: 12px; font-size: 13.5px; line-height: 1.45; color: #49454f; }}
.actions {{ display: flex; justify-content: flex-end; gap: 4px; margin-top: 18px; flex-wrap: wrap; }}
.actions span {{ position: relative; padding: 10px 12px; font-size: 13.5px; font-weight: 500; color: #6750a4; border-radius: 20px; }}
.hit {{ position: relative; }}
.hit::after {{ content: ""; position: absolute; inset: -6px; border-radius: 26px; border: 3px solid #7a2e5c; box-shadow: 0 0 0 6px rgb(122 46 92 / .18); }}
.home {{ position: absolute; inset: 0; background: linear-gradient(160deg, #d9cfe0, #e9e1d8); }}
.shade {{ position: absolute; left: 0; right: 0; top: 0; padding: 40px 12px 18px; background: #f0ecf2; border-radius: 0 0 28px 28px; }}
.clock {{ font-size: 34px; font-weight: 400; padding: 0 10px 14px; }}
.notif {{ background: #fff; border-radius: 22px; padding: 14px 16px; display: flex; gap: 12px; align-items: flex-start; }}
.notif .ic {{ flex: none; width: 34px; height: 34px; border-radius: 50%; background: #7a2e5c; display: grid; place-items: center; }}
.notif small {{ display: block; font-size: 11.5px; color: #6b6870; }}
.notif strong {{ display: block; margin-top: 2px; font-size: 14px; font-weight: 500; }}
.notif em {{ display: block; margin-top: 2px; font-style: normal; font-size: 13px; color: #49454f; }}
.bar {{ display: flex; align-items: center; gap: 14px; padding: 14px 18px; font-size: 18px; }}
.app {{ display: flex; align-items: center; gap: 14px; padding: 10px 22px 18px; font-size: 15px; font-weight: 500; }}
.app .icon {{ width: 40px; height: 40px; border-radius: 50%; background: #e8eaed; display: grid; place-items: center; }}
.app .icon b {{ width: 18px; height: 18px; border-radius: 50%; border: 4px solid #9aa0a6; }}
.toggle {{ margin: 0 14px; padding: 16px 14px; border-radius: 18px; display: flex; align-items: center; justify-content: space-between; font-size: 15px; }}
.sw {{ width: 52px; height: 32px; border-radius: 16px; background: #7a2e5c; position: relative; flex: none; }}
.sw::after {{ content: ""; position: absolute; right: 4px; top: 4px; width: 24px; height: 24px; border-radius: 50%; background: #fff; }}
.note {{ padding: 6px 28px; font-size: 12.5px; line-height: 1.5; color: #5f5c63; }}
.d4 {{ text-align: center; top: 118px; }}
.d4 .ticon svg {{ width: 52px; height: 52px; }}
.d4 h2 {{ margin-top: 10px; font-size: 20px; }}
.d4 .actions {{ justify-content: flex-end; }}
"""

DL_ICON = '<svg width="18" height="18" viewBox="0 0 24 24"><path fill="#fff" d="M11 4h2v9.2l3.6-3.6L18 11l-6 6-6-6 1.4-1.4L11 13.2z M5 18h14v2H5z"/></svg>'


def status():
    return '<div class="status"><span>9:41</span><i></i><span class="dots"><b></b><b></b></span></div>'


def site(t):
    return f"""{status()}<div class="url">trame.shizeh.com/android</div>
<div class="page"><div class="brand">{LOGO}<span>trame</span></div><h1>{t['title']}</h1><span class="btn">{t['dl']}</span>
<div class="lines"><span style="width:90%"></span><span style="width:76%"></span><span style="width:84%"></span><span style="width:60%"></span></div></div>"""


def scenes(t):
    s1 = site(t) + f"""<div class="scrim"></div><div class="dialog"><h2>{t['d1h']}</h2><p><b style="font-weight:500;color:#1c1b1f">Trame.apk</b> · {t['mb']}<br>{t['d1p']}</p>
<div class="actions"><span>{t['cancel']}</span><span class="hit">{t['d1b']}</span></div></div>"""
    s2 = f"""<div class="home"></div><div class="shade">{status().replace('class="status"', 'class="status" style="position:absolute;top:0;left:0;right:0"')}
<div class="clock">9:41</div><div class="notif hit"><span class="ic">{DL_ICON}</span><div><small>{t['files']} · {t['now']}</small><strong>{t['n2h']}</strong><em>Trame.apk · {t['n2s']}</em></div></div></div>"""
    s3 = f"""{status()}<div class="bar">←<span style="font-size:17px">{t['s3h']}</span></div>
<div class="app"><span class="icon"><b></b></span>Chrome</div>
<div class="toggle hit" style="background:#f4eff4"><span>{t['s3t']}</span><span class="sw"></span></div>
<p class="note">ⓘ {t['s3p']}</p>"""
    s4 = f"""{status()}<div class="bar" style="font-size:17px">{t['files']}</div><div class="page" style="padding-top:4px"><div class="lines"><span></span><span style="width:70%"></span><span></span><span style="width:80%"></span></div></div>
<div class="scrim"></div><div class="dialog d4"><div class="ticon">{LOGO}</div><h2>Trame</h2><p>{t['d4p']}</p>
<div class="actions"><span>{t['cancel']}</span><span class="hit">{t['d4b']}</span></div></div>"""
    return [s1, s2, s3, s4]


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 720, "height": 460}, device_scale_factor=2)
    for lang, t in TX.items():
        for i, sc in enumerate(scenes(t), 1):
            pg.set_content(f'<html><head><style>{CSS}</style></head><body><div class="phone"><div class="screen">{sc}</div></div></body></html>')
            pg.wait_for_timeout(150)
            suffix = "" if lang == "fr" else f"-{lang}"
            png = OUT / f"android-{i}{suffix}.png"
            pg.screenshot(path=str(png))
    b.close()
print("ok")

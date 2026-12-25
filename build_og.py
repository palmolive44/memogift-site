"""
Images d'aperçu des liens (WhatsApp, iMessage, Facebook…), une par langue :
assets/og-image-fr.png, -de, -es, -it, à partir de l'image anglaise assets/og-image.png
(logo, nom et bande dorée gardés ; seuls le slogan et la description changent).

Usage, seulement si un texte change (demande « pip install playwright » et Chromium) :
    python3 build_og.py
"""
import base64
import pathlib

from playwright.sync_api import sync_playwright

ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
TEXTS = {
    "fr": ("Chaque cadeau compte", "Cartes cadeaux, envies et idées cadeaux,", "avec des rappels avant expiration."),
    "de": ("Jedes Geschenk zählt", "Gutscheine, Wunschlisten & Geschenkideen,", "mit Erinnerungen, bevor sie ablaufen."),
    "es": ("Cada regalo cuenta", "Tarjetas regalo, deseos e ideas de regalo,", "con recordatorios antes de que caduquen."),
    "it": ("Ogni regalo conta", "Buoni regalo, desideri e idee regalo,", "con promemoria prima della scadenza."),
}
# PT, NL, SV, FI, NO (25/12/2026) : textes dans texts_<langue>.py (clé "og").
import importlib  # noqa: E402
for _l in ("pt", "nl", "sv", "fi", "no"):
    TEXTS[_l] = importlib.import_module(f"texts_{_l}").texts("", "", "", "")["og"]
ONLY = __import__("sys").argv[1:]  # ex. python3 build_og.py pt nl : seulement ces langues


def data(name: str, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode((ASSETS / name).read_bytes()).decode()


def html(slogan: str, line1: str, line2: str) -> str:
    esc = lambda s: s.replace("&", "&amp;")  # noqa: E731
    return f"""<style>
@font-face {{ font-family: L; src: url({data('fonts/Lato_400Regular_Italic.woff2', 'font/woff2')}); }}
@font-face {{ font-family: D; src: url({data('fonts/DMSans_400Regular.woff2', 'font/woff2')}); }}
body {{ margin: 0; width: 1200px; height: 630px; background: url({data('og-image.png', 'image/png')}); position: relative; }}
div {{ position: absolute; left: 474px; white-space: nowrap; }}
.cache {{ top: 312px; width: 726px; height: 190px; background: #FDF6EC; }}
.s {{ top: 317px; font: 44px/54px L; color: #5E0137; }}
.t {{ top: 393px; font: 32px/45px D; color: #6E5A64; }}
</style><div class="cache"></div><div class="s">{esc(slogan)}</div><div class="t">{esc(line1)}<br>{esc(line2)}</div>"""


with sync_playwright() as p:
    browser = p.chromium.launch()
    tab = browser.new_page(viewport={"width": 1200, "height": 630})
    for lang, texts in TEXTS.items():
        if ONLY and lang not in ONLY:
            continue
        tab.set_content(html(*texts))
        tab.evaluate("document.fonts.ready")
        out = ASSETS / f"og-image-{lang}.png"
        tab.screenshot(path=str(out))
        print("écrit :", out.name)
    browser.close()

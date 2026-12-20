#!/usr/bin/env python3
"""Baut Pinterest-Pins (1000x1500) aus products.json und den vorhandenen Keyvisuals.

Warum ueberhaupt im Repo: Die Pins behaupten Zahlen ("28 Euro", "3.167
Bewertungen", "3 von 28"). Wuerde man die in einem Design-Werkzeug per Hand
tippen, waeren sie nach dem naechsten Preis-Update still falsch. Hier kommt
jede Zahl aus products.json, und BELEGE prueft sie vor dem Rendern. Weicht der
Datenkern ab, bricht das Skript ab, statt einen falschen Pin zu bauen.

Gerendert wird mit headless Chrome, weil auf dem Rechner kein SVG- oder
Bildwerkzeug liegt (kein rsvg, kein ImageMagick, kein cairosvg) und Chrome
ohnehin da ist. Zwei Fallstricke stecken darum fest verdrahtet drin:
  * Bilder werden als data:-URI eingebettet. Headless Chrome laedt aus einer
    file://-Seite KEINE file://-Unterressourcen, auch nicht mit
    --allow-file-access-from-files; sonst bleibt der Pin eine leere Textflaeche.
  * Die Fensterbreite muss zur Breite im SVG/HTML passen, sonst sitzt das
    Motiv klein in der oberen linken Ecke.

Aufruf:  python3 scripts/gen_pins.py [zielordner]
         python3 scripts/gen_pins.py --check    (nur Zahlen pruefen, nichts rendern)
"""
import base64
import html
import json
import mimetypes
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import produktdaten as pd  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BREITE, HOEHE = 1000, 1500

VORLAGE = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
  * {{ margin:0; padding:0; box-sizing:border-box }}
  html,body {{ width:{b}px; height:{h}px; overflow:hidden }}
  body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    background:#0b2540; color:#fff; position:relative }}
  .foto {{ position:absolute; inset:0; background:url("{bild}") center/cover no-repeat }}
  .schleier {{ position:absolute; inset:0; background:linear-gradient(180deg,
    rgba(11,37,64,.72) 0%, rgba(11,37,64,.55) 38%, rgba(11,37,64,.96) 72%, #0b2540 100%) }}
  .inhalt {{ position:absolute; inset:0; display:flex; flex-direction:column;
    justify-content:space-between; padding:70px 68px 64px }}
  .marke {{ display:flex; align-items:center; gap:18px }}
  .marke img {{ width:74px; height:74px; border-radius:18px; display:block }}
  .marke span {{ font-size:27px; font-weight:700; opacity:.95 }}
  .eyebrow {{ display:inline-block; align-self:flex-start; background:#0a7ef0; font-size:26px;
    font-weight:800; letter-spacing:1.4px; text-transform:uppercase; padding:13px 24px;
    border-radius:10px; margin-bottom:30px }}
  h1 {{ font-size:{groesse}px; line-height:1.06; font-weight:800; letter-spacing:-1.4px }}
  .unter {{ margin-top:30px; font-size:34px; line-height:1.4; color:#cfe3f7; font-weight:500;
    max-width:810px }}
  .fuss {{ display:flex; align-items:center; justify-content:space-between;
    border-top:3px solid rgba(255,255,255,.22); padding-top:28px }}
  .fuss .dom {{ font-size:31px; font-weight:800 }}
  .fuss .cta {{ font-size:27px; font-weight:700; color:#0b2540; background:#fff;
    padding:15px 28px; border-radius:999px }}
</style></head><body>
  <div class="foto"></div><div class="schleier"></div>
  <div class="inhalt">
    <div class="marke"><img src="{logo}"><span>smartphone-controller.com</span></div>
    <div><div class="eyebrow">{eyebrow}</div><h1>{titel}</h1><div class="unter">{unter}</div></div>
    <div class="fuss"><span class="dom">smartphone-controller.com</span>
      <span class="cta">{cta}</span></div>
  </div>
</body></html>"""


def datauri(pfad):
    typ = mimetypes.guess_type(pfad)[0] or "application/octet-stream"
    with open(pfad, "rb") as f:
        return f"data:{typ};base64," + base64.b64encode(f.read()).decode()


def werte():
    """Liest die Zahlen, die in den Pins stehen, aus products.json."""
    ps = json.load(open(os.path.join(ROOT, 'assets/data/products.json'), encoding='utf-8'))

    def hole(slug):
        p = next(x for x in ps if pd.text(x, 'slug') == slug)
        return pd.bewertung(p), pd.preis_zahl(p)

    w = {}
    w['sleeves'], w['p_sleeves'] = hole('risoka-finger-sleeves')
    w['kuehler_teuer'], w['p_kuehler_teuer'] = hole('razer-phone-cooler')
    w['guenstig'], w['p_guenstig'] = hole('8bitdo-ultimate-2c')
    _, w['p_kuehler_gut'] = hole('black-shark-funcooler')
    w['n_tablet'] = sum(1 for p in ps if 'tablet' in (p.get('worksOn') or []))
    w['n_ctrl'] = sum(1 for p in ps if pd.text(p, 'type') == 'controller')
    return w


# Was in den Pins steht, muss hier stimmen. Aendert sich der Datenkern, bricht
# gen_pins ab, statt einen Pin mit veralteter Zahl zu rendern.
BELEGE = {
    'sleeves_anzahl': 3167, 'p_sleeves': 14,
    'p_kuehler_teuer': 70, 'kuehler_teuer_sterne': 3.3, 'p_kuehler_gut': 30,
    'p_guenstig': 28, 'guenstig_sterne': 4.6,
    'n_tablet': 3, 'n_ctrl': 28,
}


def pruefe(w):
    ist = {
        'sleeves_anzahl': w['sleeves'][1], 'p_sleeves': w['p_sleeves'],
        'p_kuehler_teuer': w['p_kuehler_teuer'],
        'kuehler_teuer_sterne': w['kuehler_teuer'][0],
        'p_kuehler_gut': w['p_kuehler_gut'],
        'p_guenstig': w['p_guenstig'], 'guenstig_sterne': w['guenstig'][0],
        'n_tablet': w['n_tablet'], 'n_ctrl': w['n_ctrl'],
    }
    abweichung = {k: (v, ist[k]) for k, v in BELEGE.items() if ist[k] != v}
    return abweichung


def pins(w):
    S, A = pd.sterne_text, pd.anzahl_text
    return [
        ("de-android", "blog/was-ist-ein-smartphone-controller.jpg", "Bestenliste 2026",
         "Die besten Android-Controller 2026",
         "Mit Preisen, Amazon-Bewertungen und mindestens zwei echten Schwächen pro Modell.",
         "Zur Bestenliste", 90),
        ("de-iphone", "blog/controller-iphone-15-16-usb-c.jpg", "Bestenliste 2026",
         "Die besten iPhone-Controller 2026",
         "USB-C seit dem iPhone 15. Welcher Controller passt, und was er nicht kann.",
         "Zur Bestenliste", 90),
        ("de-budget", "blog/guenstige-handy-controller.jpg", "Unter 50 Euro",
         "Gute Handy-Controller unter 50 Euro",
         f"Der bestbewertete Controller im Test kostet {w['p_guenstig']} Euro "
         f"und hat {S(w['guenstig'][0])} Sterne.", "Preise ansehen", 86),
        ("de-sleeves", "blog/finger-sleeves-sinnvoll.jpg", "Überraschend",
         f"Das meistbewertete Produkt im Test kostet {w['p_sleeves']} Euro",
         f"{A(w['sleeves'][1])} Amazon-Bewertungen bei {S(w['sleeves'][0])} Sternen. "
         "Kein Controller kommt da ran.", "Warum das so ist", 84),
        ("de-kuehler", "blog/handy-kuehler-sinnvoll.jpg", "Ehrlich geprüft",
         "Beim Handy-Kühler ist der teuerste der schlechteste",
         f"{w['p_kuehler_teuer']} Euro, {S(w['kuehler_teuer'][0])} Sterne. Der bestbewertete "
         f"kostet {w['p_kuehler_gut']}. Alle Zahlen offen.", "Vergleich ansehen", 82),
        ("de-tablet", "blog/controller-fuer-tablet.jpg", "Nachgezählt",
         f"Nur {w['n_tablet']} von {w['n_ctrl']} Controllern passen ans Tablet",
         "Und nur bei einem einzigen steht die Größengrenze im Datenblatt.",
         "Welche das sind", 84),
    ]


def rendere(ziel, name, bild, eyebrow, titel, unter, cta, groesse):
    doc = VORLAGE.format(
        b=BREITE, h=HOEHE, groesse=groesse,
        bild=datauri(os.path.join(ROOT, 'assets/img', bild)),
        logo=datauri(os.path.join(ROOT, 'assets/img/brand/logo-mark-512.png')),
        eyebrow=html.escape(eyebrow), titel=html.escape(titel),
        unter=html.escape(unter), cta=html.escape(cta))
    htmlpfad = os.path.join(ziel, f"{name}.html")
    with open(htmlpfad, 'w', encoding='utf-8') as f:
        f.write(doc)
    png = os.path.join(ziel, f"{name}.png")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                    "--user-data-dir=/tmp/spc-chrome-pins",
                    f"--screenshot={png}", f"--window-size={BREITE},{HOEHE}",
                    f"file://{htmlpfad}"], capture_output=True)
    os.remove(htmlpfad)
    return png


def main():
    nur_pruefen = '--check' in sys.argv
    w = werte()
    abweichung = pruefe(w)
    if abweichung:
        for k, (soll, ist) in sorted(abweichung.items()):
            print(f"  ABWEICHUNG {k}: Pin sagt {soll}, products.json sagt {ist}")
        print(f"\n{len(abweichung)} Befund(e): Pin-Texte und Datenkern stimmen nicht mehr "
              "ueberein. BELEGE und die Pin-Texte anpassen, dann neu rendern und die "
              "betroffenen Pins auf Pinterest ersetzen.")
        return 1
    if nur_pruefen:
        print(f"Pin-Zahlen gegen products.json geprueft: {len(BELEGE)} Werte, 0 Befunde")
        return 0

    ziel = next((a for a in sys.argv[1:] if not a.startswith('-')), None)
    if not ziel:
        print("Zielordner angeben: python3 scripts/gen_pins.py <ordner>")
        return 2
    os.makedirs(ziel, exist_ok=True)
    if not os.path.exists(CHROME):
        print(f"Chrome nicht gefunden: {CHROME}")
        return 2
    for p in pins(w):
        print(" ", rendere(ziel, *p))
    print(f"\n{len(pins(w))} Pins in {ziel}")
    return 0


if __name__ == '__main__':
    sys.exit(main())

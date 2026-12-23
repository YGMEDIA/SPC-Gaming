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

BEIM HOCHLADEN NICHT VERGESSEN (Yasin, 20.12.2026): Alle Bilder, aus denen Pins
gebaut werden, sind KI-generiert. Jeder Pin bekommt auf Pinterest den Schalter
"Als KI-modifiziert markieren". Nachtraeglich geht das ueber das Drei-Punkte-Menue
des Pins, "Pin bearbeiten"; die URL /pin/<id>/edit/ funktioniert nicht.

Die Unter-Checkbox "KI-generierte Person oder Stimme" haengt an der Bildquelle:
  * Keyvisuals aus assets/img/blog/ (Saetze A bis C): bleibt AUS. Es sind
    Produktaufnahmen ohne Menschen, bis auf Finger in Sleeves.
  * Lebensfotos aus SPC-Gaming-Visuals/pins/ (Satz D): wird GESETZT. Auf jedem
    dieser Bilder ist ein Mensch zu sehen, bei de4-cloud Kopf und Schulter.

VORSCHRIFT FUER JEDEN PIN-TEXT, aus zwei Pruefbefunden vom 21.12.2026. Sie gilt
fuer ALLE Saetze, also fuer pins(), pins2(), pins3() und pins4() gleichermassen:
  1. Jede Aussage muss im SICHTBAREN Text der Zielseite stehen. Meta-Beschreibung,
     og:description und Titel zaehlen nicht, die sind selbst nur Behauptung. Eine
     fruehere Fassung nannte die Meta-Beschreibungen als Pruefweg. Genau daher kamen
     zwei von vier Befunden.
  2. Eine Aussage ueber "jedes" oder "alle" wird AUSGEZAEHLT, nicht gelesen. Dass
     "Preis und Bewertung" sichtbar auf einer Seite stehen, heisst nicht, dass sie bei
     jeder Karte stehen. Auf /produkte/ tragen 42 von 42 Karten einen Preis, aber nur
     27 von 42 eine Bewertung. Regel 1 allein haette diesen Satz durchgelassen, und hat
     es beim ersten Reparaturversuch auch getan.
  3. Das gilt auch fuer die Schlagzeile und die grosse Zahl, nicht nur fuer den
     Untertitel. Eine Zahl auf einem Pin ist ein Versprechen an der Tuer.

Aufruf:  python3 scripts/gen_pins.py [zielordner]
         python3 scripts/gen_pins.py --check    (nur Zahlen pruefen, nichts rendern)
"""
import base64
import html
import re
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

# Vorlage B: Foto oben in voller Staerke, Text darunter auf Navy.
# Warum zweigeteilt statt Vollflaeche mit Schleier: Die Keyvisuals liegen als
# 1600x900 vor. Ein randfuellender 1000x1500-Pin muesste sie auf 167 Prozent
# hochrechnen, das wird weich und braucht dann einen dunklen Schleier, der das
# Foto ohnehin zudeckt. Das 1000x790-Panel ist in beiden Achsen eine
# Verkleinerung, bleibt also scharf, und das Foto bleibt sichtbar.
VORLAGE_FOTO = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
  * {{ margin:0; padding:0; box-sizing:border-box }}
  html,body {{ width:{b}px; height:{h}px; overflow:hidden }}
  body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    background:#0b2540; color:#fff }}
  .panel {{ position:relative; height:790px; background:url("{bild}") center/cover no-repeat }}
  .panel .oben {{ position:absolute; inset:0 0 auto 0; height:210px;
    background:linear-gradient(180deg, rgba(11,37,64,.82) 0%, rgba(11,37,64,0) 100%) }}
  .panel .unten {{ position:absolute; inset:auto 0 0 0; height:240px;
    background:linear-gradient(180deg, rgba(11,37,64,0) 0%, #0b2540 100%) }}
  .marke {{ position:absolute; top:46px; left:62px; z-index:2;
    display:flex; align-items:center; gap:16px }}
  .marke img {{ width:62px; height:62px; border-radius:15px; display:block }}
  .marke span {{ font-size:26px; font-weight:700 }}
  .eyebrow {{ position:absolute; left:62px; bottom:50px; z-index:2; background:#0a7ef0;
    font-size:25px; font-weight:800; letter-spacing:1.4px; text-transform:uppercase;
    padding:12px 23px; border-radius:9px }}
  .text {{ height:710px; padding:46px 62px 54px; display:flex; flex-direction:column }}
  .kopf {{ margin:auto 0 }}
  h1 {{ font-size:{groesse}px; line-height:1.07; font-weight:800; letter-spacing:-1.5px }}
  .unter {{ margin-top:26px; font-size:33px; line-height:1.42; color:#cfe3f7; font-weight:500 }}
  .fuss {{ display:flex; align-items:center; justify-content:space-between;
    border-top:3px solid rgba(255,255,255,.2); padding-top:26px }}
  .fuss .dom {{ font-size:30px; font-weight:800 }}
  .fuss .cta {{ font-size:26px; font-weight:700; color:#0b2540; background:#fff;
    padding:14px 27px; border-radius:999px }}
</style></head><body>
  <div class="panel">
    <div class="oben"></div><div class="unten"></div>
    <div class="marke"><img src="{logo}"><span>smartphone-controller.com</span></div>
    <div class="eyebrow">{eyebrow}</div>
  </div>
  <div class="text">
    <div class="kopf"><h1>{titel}</h1><div class="unter">{unter}</div></div>
    <div class="fuss"><span class="dom">smartphone-controller.com</span>
      <span class="cta">{cta}</span></div>
  </div>
</body></html>"""

# Vorlage C: hell statt dunkel, Zahl als Held, Text dominiert die obere Haelfte.
# Warum der Bruch mit Vorlage A und B: Eine Suche auf Pinterest nach
# "geschenke fuer gamer", "gaming geschenke ideen" und "handy controller gaming"
# zeigt in den vorderen Ergebnissen fast durchgehend dasselbe Muster: heller
# Grund, eine grosse Zahl in der Schlagzeile ("34 Christmas Gifts", "31
# Gamer-Approved", "12 Geschenke fuer Gamer"), Text ueber die halbe Flaeche, und
# der Text liegt auf dem Bild statt daneben. Unsere dunklen Navy-Pins sind sauber
# gebaut, treten im hellen Feed aber zurueck und haben zu kleinen Text.
# Die Zahl ist optional: ohne sie faellt der Block weg (.zahl:empty) und die
# Schlagzeile trägt allein.
VORLAGE_HELL = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{b}px;height:{h}px;background:#eef4fb;color:#0b2540;
  font-family:-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  display:flex;flex-direction:column;padding:60px 58px 52px}}
.chip{{align-self:flex-start;background:#0a6ed1;color:#fff;font-size:25px;font-weight:800;
  letter-spacing:1.4px;text-transform:uppercase;padding:12px 23px;border-radius:9px}}
.kopf{{margin-top:32px}}
.zahl{{font-size:186px;line-height:.84;font-weight:900;color:#0a6ed1;letter-spacing:-8px}}
.zahl:empty{{display:none}}
h1{{font-size:{groesse}px;line-height:1.04;font-weight:800;letter-spacing:-1.8px;margin-top:16px}}
.unter{{margin-top:24px;font-size:31px;line-height:1.4;color:#3c5a7a;font-weight:500}}
.foto{{flex:1;margin-top:34px;border-radius:26px;background:url("{bild}") center/cover no-repeat}}
.fuss{{margin-top:30px;display:flex;align-items:center;justify-content:space-between}}
.marke{{display:flex;align-items:center;gap:15px}}
.marke img{{width:56px;height:56px;border-radius:14px;display:block}}
.marke span{{font-size:26px;font-weight:700}}
.cta{{background:#0b2540;color:#fff;font-size:28px;font-weight:700;padding:17px 30px;border-radius:999px}}
</style></head><body>
<div class="chip">{eyebrow}</div>
<div class="kopf"><div class="zahl">{zahl}</div><h1>{titel}</h1><div class="unter">{unter}</div></div>
<div class="foto"></div>
<div class="fuss">
  <div class="marke"><img src="{logo}"><span>smartphone-controller.com</span></div>
  <div class="cta">{cta}</div>
</div>
</body></html>"""

# Vorlage D: das Foto traegt den ganzen Pin, der Text liegt darauf.
#
# Warum eine vierte Vorlage: Die Pinterest-Recherche vom 20.12. nannte sechs Merkmale
# reichweitenstarker Pins. Vorlage C bedient fuenf davon. Punkt 6, "Menschen und echte
# Raeume statt freigestelltem Produkt im Nichts", war mit unseren Keyvisuals nicht zu
# machen: alle 14 sind dunkle Studio-Renderings ohne Menschen. Diese Vorlage setzt
# deshalb auf eigens erzeugte Lebensfotos aus SPC-Gaming-Visuals/pins/.
#
# Der Text sitzt auf einer eigenen warm-weissen Flaeche am unteren Rand, mit einem
# 150px-Verlauf darueber. Die erste Fassung hatte stattdessen einen Verlauf ueber die
# unteren 66 Prozent, direkt auf dem Foto. Das sah bei drei von sechs Pins gut aus und
# bei den anderen drei schlecht: Liegt das Motiv in der unteren Bildhaelfte, wie das
# Gamepad in der Handflaeche oder die drei Controller auf dem Tisch (letzteres Bild ist
# inzwischen aus dem Repo, siehe Docstring von pins4), wusch der Verlauf genau das weg,
# worum es ging. Eine Vorlage, deren Ergebnis davon abhaengt, wo in der
# Vorlage zufaellig das Motiv sitzt, ist keine Vorlage. Die Flaeche ist unabhaengig
# davon lesbar und gibt dem Foto den ganzen Rest.
#
# Weiss statt Navy ist der Unterschied zu Vorlage A, die das Foto unter einem dunklen
# Schleier begrub: Der Pin bleibt hell genug, um im Feed nicht zurueckzutreten
# (Recherchepunkt 1), und der Mensch im Bild bleibt sichtbar (Punkt 6).
VORLAGE_LEBEN = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{b}px;height:{h}px;overflow:hidden}}
body{{position:relative;color:#0b2540;
  font-family:-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}}
.foto{{position:absolute;inset:0;background:url("{bild}") center/cover no-repeat}}
.inhalt{{position:absolute;left:0;right:0;bottom:0;background:#fcfbf9;padding:36px 58px 52px}}
.verlauf{{position:absolute;left:0;right:0;bottom:100%;height:150px;
  background:linear-gradient(180deg,rgba(252,251,249,0),#fcfbf9)}}
.chip{{display:inline-block;background:#0a6ed1;color:#fff;font-size:25px;font-weight:800;
  letter-spacing:1.4px;text-transform:uppercase;padding:12px 23px;border-radius:9px}}
.zahl{{font-size:172px;line-height:.82;font-weight:900;color:#0a6ed1;letter-spacing:-8px;
  margin-top:26px}}
.zahl:empty{{display:none}}
h1{{font-size:{groesse}px;line-height:1.04;font-weight:800;letter-spacing:-1.8px;margin-top:20px}}
.unter{{margin-top:22px;font-size:30px;line-height:1.4;color:#52617a;font-weight:500}}
.fuss{{margin-top:34px;display:flex;align-items:center;justify-content:space-between}}
.marke{{display:flex;align-items:center;gap:15px}}
.marke img{{width:54px;height:54px;border-radius:13px;display:block}}
.marke span{{font-size:25px;font-weight:700}}
.cta{{background:#0b2540;color:#fff;font-size:28px;font-weight:700;padding:17px 30px;
  border-radius:999px;white-space:nowrap}}
.cta::after{{content:"  →"}}
</style></head><body>
<div class="foto"></div>
<div class="inhalt">
  <div class="verlauf"></div>
  <div class="chip">{eyebrow}</div>
  <div class="zahl">{zahl}</div>
  <h1>{titel}</h1>
  <div class="unter">{unter}</div>
  <div class="fuss">
    <div class="marke"><img src="{logo}"><span>smartphone-controller.com</span></div>
    <div class="cta">{cta}</div>
  </div>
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
    ctrl = [p for p in ps if pd.text(p, 'type') == 'controller']
    # Nur Controller: Der Trigger-Griff von Ozkak passt auch nur an Tablets, ist aber keiner.
    w['n_tablet'] = sum(1 for p in ctrl if 'tablet' in (p.get('worksOn') or []))
    w['n_ctrl'] = len(ctrl)

    # Hall-Effect zaehlt NUR ueber die Zeile ["Sticks", "Hall-Effect"]. Der Razer
    # Kishi Ultra fuehrt ["Trigger", "Hall-Effect"] und gehoert deshalb nicht dazu.
    # Eine Textsuche nach "hall" wuerde ihn mitzaehlen und 12 statt 11 ergeben,
    # im Widerspruch zu /blog/hall-effect-erklaert/.
    def hall_sticks(p):
        return any(len(z) > 1 and z[0] == 'Sticks' and 'Hall' in str(z[1])
                   for z in (p.get('specs') or []))

    hs = [p for p in ctrl if hall_sticks(p)]
    w['n_hall'] = len(hs)
    w['p_hall_billig'] = min(pd.preis_zahl(p) for p in hs)
    kpreise = [pd.preis_zahl(p) for p in ctrl if pd.preis_zahl(p)]
    w['p_ctrl_min'], w['p_ctrl_max'] = min(kpreise), max(kpreise)
    w['p_min_alles'] = min(pd.preis_zahl(p) for p in ps if pd.preis_zahl(p))
    w['n_alles'] = len(ps)
    w['n_zubehoer'] = sum(1 for p in ps if pd.text(p, 'type') == 'zubehoer')
    # Der Testsieger der Duell-Seite. Eine fruehere Fassung des Pins warb mit
    # "5 GameSir gegen 3 Backbone": Nachgezaehlt war davon nur die 5 ungedeckt.
    # Die Seite nennt 4 der 5 GameSir namentlich, aber alle DREI Backbone
    # ("Backbone startet bei 63 € fuer den One, die PlayStation Edition liegt bei
    # 75 €, und der kabellose Backbone Pro kostet stolze 190 €"). Ungedeckt war
    # ausserdem das Verhaeltnis "5:3", das als solches nirgends steht. Regel 1.
    # Der Testsieger-Preis dagegen steht sichtbar im Lead.
    _, w['p_testsieger'] = hole('gamesir-g8-galileo')

    return w

# Was in den Pins steht, muss hier stimmen. Aendert sich der Datenkern, bricht
# gen_pins ab, statt einen Pin mit veralteter Zahl zu rendern.
BELEGE = {
    'sleeves_anzahl': 3167, 'p_sleeves': 14,
    'p_kuehler_teuer': 70, 'kuehler_teuer_sterne': 3.3, 'p_kuehler_gut': 30,
    'p_guenstig': 28, 'guenstig_sterne': 4.6,
    'n_tablet': 5, 'n_ctrl': 28,
    'n_hall': 13, 'p_hall_billig': 28,
    'p_ctrl_min': 23, 'p_ctrl_max': 190, 'p_min_alles': 7,
    'n_alles': 42, 'n_zubehoer': 14, 'p_testsieger': 68,
}

def pruefe(w):
    ist = {
        'sleeves_anzahl': w['sleeves'][1], 'p_sleeves': w['p_sleeves'],
        'p_kuehler_teuer': w['p_kuehler_teuer'],
        'kuehler_teuer_sterne': w['kuehler_teuer'][0],
        'p_kuehler_gut': w['p_kuehler_gut'],
        'p_guenstig': w['p_guenstig'], 'guenstig_sterne': w['guenstig'][0],
        'n_tablet': w['n_tablet'], 'n_ctrl': w['n_ctrl'],
        'n_hall': w['n_hall'], 'p_hall_billig': w['p_hall_billig'],
        'p_ctrl_min': w['p_ctrl_min'], 'p_ctrl_max': w['p_ctrl_max'],
        'p_min_alles': w['p_min_alles'],
        'n_alles': w['n_alles'], 'n_zubehoer': w['n_zubehoer'],
        'p_testsieger': w['p_testsieger'],
    }
    abweichung = {k: (v, ist[k]) for k, v in BELEGE.items() if ist[k] != v}
    return abweichung


# Deutsche Zahlwoerter, mit denen eine Seite dieselbe Zahl schreiben darf. Die
# Tablet-Seite sagt "drei der 28 Controller", der Pin sagt "3 von 28". Dieselbe
# Aussage, andere Schreibweise, und ohne diese Liste waere das ein Fehlalarm.
ZAHLWORT = {1: 'ein', 2: 'zwei', 3: 'drei', 4: 'vier', 5: 'fünf', 6: 'sechs',
            7: 'sieben', 8: 'acht', 9: 'neun', 10: 'zehn', 11: 'elf',
            12: 'zwölf', 13: 'dreizehn', 14: 'vierzehn'}


def seitentext(url):
    """Sichtbarer Text einer Zielseite. Scripte, Stile und Kommentare fliegen raus,
    denn genau dort steht auch die Meta-Beschreibung, die laut Vorschrift Regel 1
    NICHT als Beleg zaehlt."""
    pfad = os.path.join(ROOT, url.strip('/'), 'index.html')
    if not os.path.exists(pfad):
        return None
    h = open(pfad, encoding='utf-8').read()
    h = re.sub(r'<(script|style|template)\b.*?</\1>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<!--.*?-->', ' ', h, flags=re.S)
    h = re.sub(r'<head\b.*?</head>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h))


def steht_drin(seite, form):
    """Steht diese Zahl als EIGENES Wort auf der Seite, nicht als Teilstueck?

    §A5 Vorschrift 3: Wo eine Identitaet gemeint ist, gehoert ein Gleichheitszeichen
    hin, kein Teilstring. Die erste Fassung dieser Pruefung hat genau dagegen
    verstossen: Sie suchte "elf" (das Zahlwort zu 11) per `in` und fand es in
    "helfen". Ebenso "ein" in "deinem", "acht" in "beachten", "vier" in "vierzehn".
    Drei der damals 24 gruenen Treffer waren solche Zufaelle. Ein Gate, das den
    Fehler begeht, vor dem die Constitution warnt, ist schlimmer als keines.
    """
    if form[0].isdigit():
        # Links kein Trennzeichen und keine Ziffer, rechts weder Ziffer noch ein
        # Trennzeichen mit Ziffer dahinter: 14 trifft weder in 142 noch in 14,90.
        return re.search(r'(?<![\d.,])' + re.escape(form) + r'(?![\d]|[.,]\d)',
                         seite) is not None
    # Zahlwoerter ohne Ruecksicht auf Gross-/Kleinschreibung: /blog/hall-effect-erklaert/
    # beginnt den Satz mit "Dreizehn der 28 Controller". Die strengere Wortgrenze hat
    # diesen Fall beim ersten Lauf gemeldet, und zwar zu Recht: Der Pin stimmt,
    # der Vergleich war zu eng.
    return re.search(r'\b' + re.escape(form) + r'\b', seite, re.IGNORECASE) is not None


def pruefe_zielseiten(w):
    """Jede Zahl auf einem Pin muss auf seiner Zielseite sichtbar vorkommen.

    Das ist das Maschinen-Gate zu Regel 1 der Vorschrift oben. pruefe() vergleicht
    die Pin-Zahlen mit products.json und merkt deshalb NICHT, wenn eine Zahl zwar
    stimmt, auf der Zielseite aber nirgends auftaucht. Genau so stand wochenlang
    "5 GameSir gegen 3 Backbone" live: im Datenkern richtig, auf der Duell-Seite
    unsichtbar. Hier faellt das auf.

    WAS DIESES GATE NICHT KANN, damit niemand mehr hineinliest als drinsteht:
      * Einstellige Zahlen werden uebersprungen. Eine "5" steht auf fast jeder
        Seite irgendwo ("4,2 von 5 Sternen"), der Treffer beweist also nichts.
        Der alte Pin "5 GameSir gegen 3 Backbone" waere hier NICHT aufgefallen;
        gefunden hat ihn Handarbeit. Lieber uebersprungen als ein Gruen, das
        nichts bedeutet.
      * Zahlwoerter im Pin ("Zwei Modelle") werden nicht geprueft, nur Ziffern.
        Umgekehrt darf die SEITE ihre Zahl als Wort schreiben, aber nur bei ganzen
        Zahlen und wegen der Einstelligen-Regel praktisch nur fuer 10 bis 14.
        Nie fuer Dezimalzahlen: "vier" ist kein Beleg fuer 4,6.
      * Eine Aussage ueber "jedes" oder "alle" bleibt ganz Handarbeit, dafuer
        gibt es Regel 2. Ein Gate kann zaehlen, aber nicht lesen, worauf sich
        das "jedes" bezieht.
      * ES PRUEFT ANWESENHEIT, NICHT BEDEUTUNG, und das ist die wichtigste
        Grenze. Gemessen ueber alle 23 Zielseiten steht im Mittel rund ein
        Fuenftel aller zweistelligen Zahlen irgendwo auf einer beliebigen Seite,
        auf /produkte/ sogar weit ueber die Haelfte; dreistellig faellt das auf
        etwa ein Prozent, dort ist die Pruefung scharf. Ein Gruen bei einer
        zweistelligen Zahl kann also Zufall sein: Die 14 von de3-zubehoer trifft
        auch den Preis "7 € bis 14 €" statt der Stueckzahl. Und "42 Modelle im
        Sortiment" steht im Kopf fast jeder Seite, eine falsche 42 kann das Gate
        nirgends fangen. §A5 vierte Belegpruefung (stimmt die Umgebung des
        Treffers mit der Richtung der Aussage ueberein?) bleibt Handarbeit.
    Es faengt also eine Sorte Fehler, und auch die nicht luckenlos: mehrstellige
    Zahlen, die der Pin behauptet und die Zielseite nirgends zeigt. Das sind die,
    die beim naechsten Preis-Update still auseinanderlaufen. Wer mehr daraus
    liest, als hier steht, verlaesst sich auf ein Gruen, das es nicht gibt.
    """
    befunde = []
    geprueft = 0
    alle = pins(w) + pins2(w) + pins3(w) + pins4(w)
    for eintrag in alle:
        slug = eintrag[0]
        url = ZIELE[slug]
        seite = seitentext(url)
        if seite is None:
            befunde.append((slug, url, 'Zielseite fehlt'))
            continue
        # NICHT str(f).isdigit(): das warf auch die Heldenzahl '42' raus, also genau
        # das Feld, fuer das Regel 3 der Vorschrift geschrieben wurde. Die Schrift-
        # groesse ist der einzige int, die Heldenzahl immer str.
        text = ' '.join(str(f) for f in eintrag[2:] if not isinstance(f, int))
        for roh in re.findall(r'\d[\d.]*(?:,\d+)?', text):
            if roh.rstrip('.') in ('2026', '2025'):      # Jahreszahl im Eyebrow
                continue
            if len(re.sub(r'\D', '', roh)) < 2:          # einstellig, siehe oben
                continue
            geprueft += 1
            formen = {roh, roh.replace('.', ''), roh.replace(',', '.')}
            # NUR fuer ganze Zahlen. Eine fruehere Fassung schnitt bei 4,6 alles ab
            # dem Komma ab und liess "vier" als Schreibweise gelten. Da jede Sternzahl
            # in diesem Sortiment mit 3 oder 4 beginnt und "drei" auf 14 von 23
            # Zielseiten eigenstaendig vorkommt, waere eine FALSCHE Bewertung auf gut
            # der Haelfte der Seiten allein dadurch gruen geworden, dass die Seite
            # irgendwo "drei" schreibt. §A5 Vorschrift 1: Wer eine Ableitung erlaubt,
            # misst ihren Deckungsraum.
            if roh.isdigit() and int(roh) in ZAHLWORT:
                formen.add(ZAHLWORT[int(roh)])
            if not any(f and steht_drin(seite, f) for f in formen):
                befunde.append((slug, url, f'"{roh}" steht nicht im sichtbaren Text'))
    return befunde, geprueft

def pins(w):
    S, A = pd.sterne_text, pd.anzahl_text
    return [
        ("de-android", "blog/was-ist-ein-smartphone-controller.jpg", "Bestenliste 2026",
         "Die besten Android-Controller 2026",
         "Sortiert nach Plattform-Reichweite, Stick-Technik, Verbindung und Preis, nicht "
         "nach der Sternzahl. Mit Bewertung und Anzahl bei jedem Platz.",
         "Zur Bestenliste", 90),
        ("de-iphone", "blog/controller-iphone-15-16-usb-c.jpg", "Bestenliste 2026",
         "Die besten iPhone-Controller 2026",
         "USB-C seit dem iPhone 15. Welcher Controller passt, und was er nicht kann.",
         "Zur Bestenliste", 90),
        ("de-budget", "blog/guenstige-handy-controller.jpg", "Unter 50 Euro",
         "Gute Handy-Controller unter 50 Euro",
         f"Der bestbewertete Controller im Sortiment kostet {w['p_guenstig']} Euro "
         f"und hat {S(w['guenstig'][0])} Sterne.", "Preise ansehen", 86),
        ("de-sleeves", "blog/finger-sleeves-sinnvoll.jpg", "Überraschend",
         f"Das meistbewertete Produkt im Sortiment kostet {w['p_sleeves']} Euro",
         f"{A(w['sleeves'][1])} Amazon-Bewertungen bei {S(w['sleeves'][0])} Sternen. "
         "Kein Controller kommt da ran.", "Warum das so ist", 84),
        ("de-kuehler", "blog/handy-kuehler-sinnvoll.jpg", "Ehrlich geprüft",
         "Beim Handy-Kühler ist der teuerste der schlechteste",
         f"{w['p_kuehler_teuer']} Euro, {S(w['kuehler_teuer'][0])} Sterne. Der bestbewertete "
         f"kostet {w['p_kuehler_gut']}. Alle Zahlen offen.", "Vergleich ansehen", 82),
        ("de-tablet", "blog/controller-fuer-tablet.jpg", "Nachgezählt",
         f"{w['n_tablet']} Controller, die auch ans Tablet passen",
         "Alle fünf nennen eine Grenze, aber in verschiedenen Maßen: 8 bis 8,8 Zoll "
         "bei dreien, 213 und 215 mm bei zweien.",
         "Welche das sind", 84),
    ]

# Satz B: sechs Fragen, die Leute wirklich stellen, auf Seiten, die es gibt.
# Drei Quellen: die Fragencluster aus der KeywordTool-Recherche vom 20.12.
# ("are mobile controllers worth it", "what mobile games have controller
# support"), die Search-Console-Nachfrage (hall effect joystick/controller/
# sticks zusammen 22 Impressionen, der groesste echte Cluster) und der
# Pinterest-Klassiker Geschenkeratgeber.
def pins2(w):
    return [
        ("de2-lohnt", "blog/was-ist-ein-smartphone-controller.jpg", "Grundlagen",
         "Lohnt sich ein Handy-Controller wirklich?",
         "Was er bringt, was er nicht bringt, und für wen er sich nicht lohnt. "
         "Clip-Controller und Bluetooth-Gamepad im Vergleich.", "Antwort lesen", 76),
        ("de2-spiele", "blog/controller-mit-handy-verbinden.jpg", "Spiele-Liste",
         "Welche Handyspiele unterstützen einen Controller?",
         "Die große Übersicht, nach iPhone und Android getrennt. Mit den Spielen, "
         "bei denen es offiziell nicht geht.", "Zur Liste", 70),
        ("de2-hall", "blog/hall-effect-vs-tmr.jpg", "Nachgezählt",
         f"{w['n_hall']} von {w['n_ctrl']} Controllern haben Hall-Effect-Sticks",
         f"Drift-Schutz gibt es ab {w['p_hall_billig']} Euro. Woran du ihn erkennst, "
         "und wann er dir nichts bringt.", "Erklärung lesen", 74),
        ("de2-verbindet", "blog/controller-verbindet-nicht.jpg", "Problemlösung",
         "Controller verbindet sich nicht mit dem Handy?",
         "Die häufigsten Ursachen der Reihe nach, von der Hülle bis zum falschen "
         "Bluetooth-Modus.", "Zur Lösung", 72),
        ("de2-preis", "blog/guenstige-handy-controller.jpg", "Preise 2026",
         "Was kostet ein guter Handy-Controller?",
         f"Die {w['n_ctrl']} Controller im Sortiment kosten zwischen "
         f"{w['p_ctrl_min']} und {w['p_ctrl_max']} Euro. "
         "Wo der Aufpreis etwas bringt, und wo nicht.", "Preise ansehen", 78),
        ("de2-geschenk", "blog/mobile-gaming-setup.jpg", "Geschenkideen",
         "Geschenke für Mobile Gamer, ehrlich sortiert",
         f"Ab {w['p_min_alles']} Euro geht es los, nach oben ist viel Luft. "
         "Nach Preisklassen sortiert, mit den zwei klassischen Fehlkäufen.",
         "Ideen ansehen", 76),
    ]

# Wohin jeder Pin verlinkt. Steht hier, damit das Ziel beim Hochladen nicht aus
# dem Gedaechtnis kommt; main() druckt es mit aus.
def pins3(w):
    """Satz C: helle Vorlage, Zahl als Held. Sechs Themen, die noch keinen Pin haben.
    Der achte Wert je Zeile ist die grosse Zahl; leer heisst, die Schlagzeile trägt allein."""
    return [
        ("de3-sortiment", "blog/mobile-gaming-setup.jpg", "Das Sortiment",
         "Modelle im Sortiment, ehrlich sortiert",
         f"{w['n_ctrl']} Controller und {w['n_zubehoer']} Zubehörteile auf einer Seite, "
         "jedes mit Preis und eigenem Kurzcheck oder Test.",
         "Alle ansehen", 72, str(w['n_alles'])),

        ("de3-duell", "blog/gamesir-oder-backbone.jpg", "Markenduell",
         "GameSir oder Backbone?",
         f"Der Testsieger kostet {w['p_testsieger']} Euro und kommt von GameSir. "
         "Backbone liegt bei Verarbeitung, Gewicht und App vorn.",
         "Zum Duell", 72, f"{w['p_testsieger']} €"),

        ("de3-zubehoer", "blog/finger-sleeves-sinnvoll.jpg", "Zubehör",
         f"Zubehör fürs Handy-Gaming, ab {w['p_min_alles']} Euro",
         f"{w['n_zubehoer']} Artikel in drei Kategorien: Finger Sleeves, Trigger und "
         "Kühler. Welches Zubehör sich lohnt und welches nicht.",
         "Zum Zubehör", 68, str(w['n_zubehoer'])),

        ("de3-setup", "blog/mobile-gaming-setup.jpg", "Komplettanleitung",
         "Das komplette Mobile-Gaming-Setup",
         "Was du wirklich brauchst, in welcher Reihenfolge du es kaufst, und worauf "
         "du getrost verzichten kannst.",
         "Setup ansehen", 74, ""),

        ("de3-huelle", "blog/huellen-kompatibilitaet.jpg", "Häufiger Fehler",
         "Muss die Hülle runter?",
         "Das hängt vom Controller ab: Manche nehmen das Handy samt Hülle, andere "
         "nur ohne. Mit Tabelle, Modell für Modell.",
         "Nachlesen", 82, ""),

        ("de3-finder", "blog/was-ist-ein-smartphone-controller.jpg", "Kaufhilfe",
         "Welcher Controller passt zu dir?",
         "Drei Fragen: Handy, Budget und was dir wichtig ist. Danach bleiben die "
         "Modelle übrig, die wirklich passen.",
         "Finder starten", 76, ""),
    ]

def pins4(w):
    """Satz D: Lebensfotos, Vorlage D. Fuenf Seiten, die noch keinen Pin hatten.

    Ein sechster Pin fuer /controller/beste/ war gebaut und wurde wieder herausgenommen:
    Sein Motiv (drei Controller von oben) hatte eine Hand mit drei Fingern, die Geraete
    lagen genau auf der Kante der Textflaeche, und eines davon war ein Konsolen-Pad statt
    eines Handy-Controllers. Drei Maengel in einem Bild. Das Bildkontingent war zum
    Zeitpunkt der Korrektur erschoepft; der Pin kommt mit einem neuen Motiv nach, dann
    auch wieder mit den Zahlen 10 (deklariertes numberOfItems der Seite) und 27
    (Controller ab A6_SCHWELLE, die Menge aus der die Liste waehlt). NICHT 28: Die Seite
    waehlt aus 27, und ausfuehrlich getestet sind 13.

    Themenwahl nach einem Kriterium: Taugt das Thema fuer ein Bild mit einem Menschen
    darin? Die Markenduelle (/vergleich/...) bleiben deshalb aussen vor, die leben von
    Tabellen, nicht von Haenden.

    Es gilt die VORSCHRIFT FUER JEDEN PIN-TEXT oben in der Modul-Docstring.
    """
    return [
        ("de4-cloud", "pins/wohnzimmer-haende-controller.jpg", "Cloud Gaming",
         "Dein Handy wird zur Konsole",
         "Xbox Game Pass, GeForce NOW und PS Remote Play am Controller. Was flüssig "
         "läuft und was du wirklich dafür brauchst.",
         "Guide lesen", 78, ""),

        ("de4-trigger", "pins/trigger-am-handy.jpg", "Ehrliche Antwort",
         "Sind Trigger bei PUBG Mobile erlaubt?",
         "Im Turnier nur mit Genehmigung, im normalen Match nennt sie keine Regel, die "
         "wir gefunden haben. Alle Quellen im Artikel.",
         "Nachlesen", 68, ""),

        ("de4-usbc", "pins/usb-c-stecker.jpg", "Anschluss",
         "USB-C oder Bluetooth?",
         "USB-C ist meist etwas schneller und lädt oft das Handy mit. Bluetooth "
         "passt auch an ältere iPhones. Wann welcher der bessere ist.",
         "Vergleich lesen", 80, ""),

        ("de4-mini", "pins/mini-gamepad-hand.jpg", "Unterwegs",
         "Wenn der Controller in die Tasche passen muss",
         "Ein 56-Gramm-Controller, der per Magnet am Handy haftet, und Modelle zum "
         "Ausziehen, nach Gewicht sortiert.",
         "Modelle ansehen", 64, ""),

        ("de4-universal", "pins/handy-einsetzen.jpg", "Multi-Plattform",
         "Ein Controller für iPhone, Android, PC und Switch",
         "Die besten Multi-Plattform-Modelle im Vergleich. Zu jedem der Preis und ein "
         "eigener Check, mit dem was ihm fehlt.",
         "Modelle ansehen", 58, ""),
    ]

ZIELE = {
    "de-android": "/vergleich/beste-android-controller/",
    "de-iphone": "/vergleich/beste-iphone-controller/",
    "de-budget": "/vergleich/beste-budget-controller/",
    "de-sleeves": "/zubehoer/finger-sleeves/",
    "de-kuehler": "/zubehoer/handy-kuehler/",
    "de-tablet": "/controller/tablet/",
    "de2-lohnt": "/blog/was-ist-ein-smartphone-controller/",
    "de2-spiele": "/blog/welche-spiele-controller/",
    "de2-hall": "/blog/hall-effect-erklaert/",
    "de2-verbindet": "/blog/controller-verbindet-nicht/",
    "de2-preis": "/blog/was-kostet-ein-handy-controller/",
    "de2-geschenk": "/blog/geschenke-fuer-mobile-gamer/",
    "de3-sortiment": "/produkte/",
    "de3-duell": "/blog/gamesir-oder-backbone/",
    "de3-zubehoer": "/zubehoer/",
    "de3-setup": "/blog/mobile-gaming-setup/",
    "de3-huelle": "/blog/huellen-kompatibilitaet/",
    "de3-finder": "/controller-finder/",
    "de4-cloud": "/blog/cloud-gaming-smartphone/",
    "de4-trigger": "/blog/trigger-erlaubt-pubg/",
    "de4-usbc": "/blog/usb-c-vs-bluetooth/",
    "de4-mini": "/controller/mini-gamepad/",
    "de4-universal": "/controller/universal/",
}

# Zwei Bildquellen, mit Absicht getrennt.
#   assets/img/...          Keyvisuals, die auch auf Seiten der Website stehen.
#                           Werden mit deployt, weil sie dort gebraucht werden.
#   SPC-Gaming-Visuals/...  Reiner Rohstoff fuer Pins. Git-versioniert, also
#                           reproduzierbar, aber vom Deploy ausgenommen
#                           (.github/workflows/deploy.yml). Die Lebensfotos liegen
#                           hier, weil sie auf keiner Seite vorkommen: ausgeliefert
#                           waeren sie tote Last unter der eigenen Domain, offen
#                           abrufbar und bildindexierbar, ohne Seite drumherum und
#                           ohne die KI-Kennzeichnung, die nur auf Pinterest mitreist.
def bildpfad(name):
    wurzel = 'SPC-Gaming-Visuals' if name.startswith('pins/') else 'assets/img'
    pfad = os.path.join(ROOT, wurzel, name)
    # Ohne diesen Waechter stirbt ein falscher Pfad mitten im Lauf als nackter
    # FileNotFoundError, nachdem schon die halben Pins geschrieben sind.
    if not os.path.exists(pfad):
        raise SystemExit(f"Pin-Bild fehlt: {os.path.relpath(pfad, ROOT)}")
    return pfad

def rendere(ziel, vorlage, name, bild, eyebrow, titel, unter, cta, groesse, zahl=''):
    doc = vorlage.format(
        b=BREITE, h=HOEHE, groesse=groesse,
        bild=datauri(bildpfad(bild)),
        logo=datauri(os.path.join(ROOT, 'assets/img/brand/logo-mark-512.png')),
        eyebrow=html.escape(eyebrow), titel=html.escape(titel),
        unter=html.escape(unter), cta=html.escape(cta), zahl=html.escape(str(zahl)))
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
    ziele, n_zahlen = pruefe_zielseiten(w)
    if ziele:
        for slug, url, was in ziele:
            print(f"  UNGEDECKT {slug} -> {url}: {was}")
        print(f"\n{len(ziele)} Befund(e): Ein Pin verspricht eine Zahl, die seine "
              "Zielseite nicht sichtbar nennt. Vorschrift Regel 1. Entweder den "
              "Pin-Text auf die Seite ziehen oder den Pin umhaengen.")
        return 1
    if nur_pruefen:
        print(f"Pin-Zahlen gegen products.json geprueft: {len(BELEGE)} Werte, 0 Befunde")
        n_pins = len(pins(w)) + len(pins2(w)) + len(pins3(w)) + len(pins4(w))
        print(f"Pin-Zahlen gegen den sichtbaren Text der Zielseiten geprueft: "
              f"{n_zahlen} Vorkommen mehrstelliger Zahlen auf {n_pins} Pins, 0 Befunde "
              "(einstellige uebersprungen, siehe pruefe_zielseiten)")
        return 0

    ziel = next((a for a in sys.argv[1:] if not a.startswith('-')), None)
    if not ziel:
        print("Zielordner angeben: python3 scripts/gen_pins.py <ordner>")
        return 2
    os.makedirs(ziel, exist_ok=True)
    if not os.path.exists(CHROME):
        print(f"Chrome nicht gefunden: {CHROME}")
        return 2
    alle = ([(VORLAGE, p) for p in pins(w)]
            + [(VORLAGE_FOTO, p) for p in pins2(w)]
            + [(VORLAGE_HELL, p) for p in pins3(w)]
            + [(VORLAGE_LEBEN, p) for p in pins4(w)])
    for vorlage, p in alle:
        print(f"  {rendere(ziel, vorlage, *p)}  ->  {ZIELE[p[0]]}")
    print(f"\n{len(alle)} Pins in {ziel}")
    return 0

if __name__ == '__main__':
    sys.exit(main())

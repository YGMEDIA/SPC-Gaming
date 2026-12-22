#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_mini_hub.py — Gewichtstabelle auf /controller/mini-gamepad/ (22.12.2026)

Warum: Mit dem Abgleich gegen die Listings ist der 8BitDo Ultimate Mobile aus dem
Mini-Hub gefallen. Er nimmt das Handy zwischen die Griffe und ist damit ein Klemm-
Controller. Uebrig bleibt EIN Mini-Gamepad, und wer nach "klein und leicht" sucht,
braucht eine Antwort, die ueber ein Produkt hinausgeht. Die gibt der Datenkern her:
Seit dem 22.12.2026 fuehren sieben empfehlenswerte Controller ein belegtes Gewicht.

Regel fuer die Aufnahme: Controller, Spec-Feld `Gew.` in Gramm, lieferbar, mindestens
3,8 Sterne (dieselbe Schwelle wie auf der ganzen Site). Wer ein Gewicht hat und an der
Schwelle scheitert, wird im Hinweis namentlich genannt statt still weggelassen.

Eigenschaften (wie P-18/P-19):
  · IDEMPOTENT  — Marker-Bloecke GEW und GEW-CSS, bei jedem Lauf ersetzt.
  · §A1         — jede Zahl aus products.json, Zahlwort und Verb aus derselben Zahl.
  · §A2         — die Balken sind reines CSS, die Zahl steht als Text daneben. Ohne
                  Stylesheet bleibt eine lesbare Tabelle.

Was KEIN Gate dieser Datei pruefen kann, durch Lesen geprueft:
  1. Der Satz zum Backbone One ("Das Listing nennt mehr als das Doppelte") vergleicht zwei
     Quellen ausserhalb von products.json. Beide Zahlen stehen mit Fundstelle in
     brain/03-research/raw/amazon/2026-12-22-controller-gegen-listing.md. Auf der Seite stehen
     sie nicht: Das Gewichts-Gate laesst dort nur Zahlen zu, die der Datenkern fuehrt.
  2. "Ein Platzhalter" fuer das Gewicht des G8 Galileo ist unsere Wertung der Angabe
     "1 x 1 x 1 cm; 520 Gramm" im Listing von B0CXHVCTW9.

Aufruf:  python3 scripts/gen_mini_hub.py [--check]
         --check schreibt nichts und endet mit 1, wenn die Seite abweicht.
         verify.py ruft genau das auf.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import produktdaten as pd                                   # noqa: E402
from gen_tablet_hub import KURZNAME                         # noqa: E402
from seitenbau import eur, zw                               # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRODUCTS = os.path.join(ROOT, 'assets', 'data', 'products.json')
DATEI = 'controller/mini-gamepad/index.html'
SCHWELLE = 3.8

START = ('<!-- GEW:START (generiert von scripts/gen_mini_hub.py, '
         'nicht von Hand editieren) -->')
END = '<!-- GEW:END -->'
CSS_START = '<!-- GEW-CSS:START -->'
CSS_END = '<!-- GEW-CSS:END -->'
# Anker fuer den ersten Lauf: Der Block steht vor der FAQ-Sektion.
ANKER = '<section class="section"><div class="container" style="max-width:820px">\n  <h2>Häufige Fragen</h2>'

CSS = (
    CSS_START + '\n<style>\n'
    '.gew-ext p{color:var(--ink-soft);line-height:1.7;margin-bottom:14px}\n'
    '.gew-table{width:100%;border-collapse:collapse;margin:18px 0 6px;font-size:14px}\n'
    # Der Ort steht in :where(), damit die Klasse .gew-name gewinnt (P-20).
    ':where(.gew-table) th{text-align:left;padding:9px 0;border-bottom:2px solid var(--line);'
    'color:var(--ink-soft);font-weight:700;font-size:13px}\n'
    ':where(.gew-table) td{padding:12px 0;border-bottom:1px solid var(--line);vertical-align:middle}\n'
    '.gew-name{width:46%;padding-right:14px}\n'
    '.gew-name a{font-weight:700;color:var(--ink)}\n'
    '.gew-name small{display:block;color:var(--ink-soft);font-size:12.5px;margin-top:2px}\n'
    '.gew-zelle{display:flex;align-items:center;gap:9px}\n'
    '.gew-balken{flex:0 0 auto;width:calc((100% - 58px) * var(--g));height:12px;'
    'background:var(--blue);border-radius:0 4px 4px 0}\n'
    '.gew-zahl{white-space:nowrap;font-weight:700;color:var(--ink);font-size:15px}\n'
    '.gew-note{font-size:.9rem}\n'
    '</style>\n' + CSS_END
)


def load_products():
    with open(PRODUCTS, encoding='utf-8') as f:
        data = json.load(f)
    return data['products'] if isinstance(data, dict) and 'products' in data else data


def gramm(p):
    """Das Gewicht als ganze Zahl, oder None. Ein anderes Format ist ein Abbruch, keine Luecke:
    "138 g laut Datenblatt" stand schon einmal in einer Tabelle, und kein Muster sah es."""
    w = pd.spec(p, 'Gew.')
    if not w:
        return None
    m = re.fullmatch(r'(\d+) g', w)
    if not m:
        raise SystemExit(f'FEHLER: Gewicht "{w}" bei {pd.text(p, "slug")} ist nicht "<Zahl> g"')
    return int(m.group(1))


def zeilen(products):
    """(aufgenommen, abgelehnt), beide nach Gewicht aufsteigend."""
    rein, raus = [], []
    for p in products:
        if pd.text(p, 'type') != 'controller':
            continue
        g = gramm(p)
        if g is None:
            continue
        r, _n = pd.bewertung(p)
        preis = pd.preis_zahl(p)
        if r is None or preis is None:
            raise SystemExit(f'FEHLER: Preis oder Bewertung fehlt bei {pd.text(p, "slug")}')
        eintrag = {'p': p, 'g': g, 'r': r, 'preis': preis, 'slug': pd.text(p, 'slug'),
                   'verb': pd.spec(p, 'Verb.'), 'mini': 'mini' in pd.liste(p, 'worksOn')}
        (rein if r >= SCHWELLE and pd.stock(p) == 'ja' else raus).append(eintrag)
    return sorted(rein, key=lambda e: e['g']), sorted(raus, key=lambda e: e['g'])


# Der Datenkern fuehrt "Backbone One (2. Gen)" schon mit Marke im Namen, "M4 Snap-On" ohne.
# Ein doppelter Markenname waere ein sichtbarer Fehler. Den langen Namen des S8 kuerzt
# dieselbe Tabelle wie im Tablet-Hub.
def kurz(e):
    if e['slug'] in KURZNAME:
        return KURZNAME[e['slug']]
    name = pd.text(e['p'], 'name')
    marke = pd.text(e['p'], 'brand')
    return name if name.lower().startswith(marke.lower()) else f'{marke} {name}'


def link(e, text=None):
    return f'<a href="{pd.text(e["p"], "detail")}">{text or kurz(e)}</a>'


def zeile_html(e, maximum):
    anteil = f'{e["g"] / maximum:.3f}'.rstrip('0').rstrip('.')
    return ('      <tr>'
            f'<td class="gew-name">{link(e)}<small>{e["verb"]} · {eur(e["preis"]).replace(" ", "&nbsp;")}</small></td>'
            f'<td><div class="gew-zelle"><span class="gew-balken" style="--g:{anteil}" '
            f'aria-hidden="true"></span><span class="gew-zahl">{e["g"]} g</span></div></td></tr>')


def baue(products):
    rein, raus = zeilen(products)
    if len(rein) < 3:
        raise SystemExit(f'FEHLER: nur {len(rein)} Controller mit Gewicht, eine Tabelle braucht mehr')
    greifer = [e for e in rein if not e['mini']]
    winzig = [e for e in rein if e['mini']]
    if not greifer or not winzig:
        raise SystemExit('FEHLER: Der Text vergleicht ein Mini-Gamepad mit einem Klemm-Controller, '
                         'dafuer braucht es beides in der Tabelle')
    m, k = winzig[0], greifer[0]
    if m['g'] >= k['g']:
        raise SystemExit(f'FEHLER: {kurz(k)} wiegt weniger als das Mini-Gamepad, der Text passt nicht mehr')

    n = len(rein)
    intro = (f'Soll der Controller das Handy halten und trotzdem in die Jackentasche passen, zählt jedes '
             f'Gramm. Von den {zw(n)} Modellen in dieser Liste ist der {link(m)} mit {m["g"]} Gramm der '
             f'leichteste, er haftet aber nur per Magnet an der Rückseite des Handys. Der leichteste darunter, '
             f'der das Handy zwischen die Griffe nimmt, ist der {link(k)}: {k["g"]} Gramm für {eur(k["preis"])}.')

    hinweis = ['Gewicht ohne Handy, laut Hersteller oder Amazon-Listing.']
    if any(e['slug'] == 'backbone-one-2' for e in rein):
        hinweis.append('Beim Backbone One widersprechen sich die Quellen: Das Listing nennt mehr als das '
                       'Doppelte, hier steht die Angabe aus dem Testbericht von TechRadar.')
    ohne = next((p for p in products if pd.text(p, 'slug') == 'gamesir-g8-galileo'), None)
    if ohne is not None and gramm(ohne) is None:
        hinweis.append('Unser Testsieger, der GameSir G8 Galileo, fehlt: Das Gewicht in seinem Listing ist '
                       'erkennbar ein Platzhalter.')
    for e in raus:
        if e['r'] < SCHWELLE:
            hinweis.append(f'Der {link(e)} wiegt {e["g"]} Gramm und steht nicht in der Liste, weil wir ihn mit '
                           f'{str(e["r"]).replace(".", ",")} Sternen nicht empfehlen.')
        else:
            hinweis.append(f'Der {link(e)} ({e["g"]} Gramm) ist gerade nicht lieferbar und fehlt deshalb.')
    if any(gramm(p) is None for p in products
           if pd.text(p, 'type') == 'controller' and p is not ohne):
        hinweis.append('Die übrigen Modelle fehlen, weil ihr Listing kein brauchbares Gewicht nennt oder wir die Angabe noch nicht geprüft haben.')

    maximum = rein[-1]['g']
    tabelle = '\n'.join(zeile_html(e, maximum) for e in rein)
    return (f'{START}\n'
            '<section class="section"><div class="container gew-ext" style="max-width:820px">\n'
            f'  <h2>Handy-Controller nach Gewicht: von {rein[0]["g"]} bis {rein[-1]["g"]} Gramm</h2>\n'
            f'  <p>{intro}</p>\n'
            '  <table class="gew-table">\n'
            '    <thead><tr><th class="gew-name" scope="col">Controller</th><th scope="col">Gewicht</th></tr></thead>\n'
            '    <tbody>\n' + tabelle + '\n    </tbody>\n  </table>\n'
            f'  <p class="gew-note">{" ".join(hinweis)}</p>\n'
            '</div></section>\n'
            f'{END}')


def setze(s, block, start, ende, anker, davor):
    """Den Block zwischen den Markern ersetzen, beim ersten Lauf vor dem Anker einsetzen."""
    if start in s:
        a = s.index(start)
        b = s.index(ende, a) + len(ende)
        return s[:a] + block + s[b:]
    if s.count(anker) != 1:
        raise SystemExit(f'FEHLER: Anker {s.count(anker)}-mal in {DATEI}: {anker[:60]}')
    return s.replace(anker, (block + '\n' + anker) if davor else (anker + '\n' + block), 1)


def neue_seite(s, products):
    s = setze(s, CSS, CSS_START, CSS_END, '</head>', True)
    return setze(s, baue(products), START, END, ANKER, True)


def main():
    pfad = os.path.join(ROOT, DATEI)
    alt = open(pfad, encoding='utf-8').read()
    neu = neue_seite(alt, load_products())
    if '--check' in sys.argv:
        if neu != alt:
            print(f'ABWEICHUNG: {DATEI} entspricht nicht dem Stand aus products.json')
            sys.exit(1)
        print(f'{DATEI}: Gewichtstabelle aktuell')
        return
    if neu != alt:
        open(pfad, 'w', encoding='utf-8').write(neu)
    print(f'✓ {DATEI}: Gewichtstabelle {"neu geschrieben" if neu != alt else "unverändert"}')


if __name__ == '__main__':
    main()

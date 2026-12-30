#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_zubehoer_sections.py — Zubehoer-Ast ausbauen (01.11.2026)

Baut die vier Seiten des Zubehoer-Asts von Thin Pages auf Standard aus:

    /zubehoer/                41 Woerter
    /zubehoer/handy-kuehler/ 163 Woerter   <- staerkste Seite der Site (GSC-Lauf 8)
    /zubehoer/finger-sleeves/168 Woerter
    /zubehoer/trigger/       294 Woerter

Anlass ist GSC-Lauf 8 (brain/03-research/raw/gsc/2026-11-01.md): handy-kuehler
traegt mit 18 Impressionen/28T die meiste Nachfrage der ganzen Site, das
Kuehler-Cluster 17 Prozent aller Impressionen. Dasselbe Muster wie Lauf 6
(mini-gamepad, 118 W) und Lauf 7 (vier Marken-Seiten, 59-138 W).

Eigenschaften (dieselben sechs Pflicht-Mechanismen wie P-18):
  · IDEMPOTENT  — der Block steht zwischen Markern und wird je Lauf ersetzt.
  · §A1         — jede Zahl stammt aus products.json. Das Drift-Gate laesst nur
                  Zahlen durch, die in den Daten DIESER Kategorie vorkommen.
  · §A4         — ItemList und FAQPage werden aus dem finalen HTML gerendert,
                  Schema und sichtbarer Text koennen nicht auseinanderlaufen.
  · §A5         — keine Aussage ohne Deckung. Was products.json nicht sagt,
                  steht nicht auf der Seite.
  · §A6         — die Kategorien sind schwach bewertet, und das steht da:
                  vier der 14 Artikel liegen unter 3,8 Sternen.
  · AUSSAGEN-GATE — die Vergleichssaetze ("der teuerste ist der schlechtest
                  bewertete") werden gegen die Daten nachgerechnet, nicht nur
                  ihre Zahlen. Genau diese Klasse kippte am 30.09. zweimal.

Seit 22.12.2026 zeigt jede Kategorie eine Grafik aus dem Datenkern: Handydicke je Trigger-Set,
Halterung je Kuehler, Preis je Huelse. Statisches HTML mit CSS, der Wert steht immer als Text
daneben. verify.py rechnet Dicken-Balken und Huelsenpreise ein zweites Mal.

Seit 23.12.2026 steht auf /zubehoer/ aus jeder Kategorie eine Karte (P-28): die erste der Kategorieseite,
wenn sie zu kaufen und zu empfehlen ist. Vorher hatte die Uebersicht keinen einzigen Kaufknopf.

Aufruf:  python3 scripts/gen_zubehoer_sections.py [--check]
         --check schreibt nichts und endet mit 1, wenn eine Datei abweicht.
         verify.py ruft genau das auf (seit 21.12.2026).
"""

import html
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import messwerte as mw  # noqa: E402
import triggerwahl                                           # noqa: E402
import produktdaten as pd                                    # noqa: E402
from seitenbau import (absatz, anteil, check_units, die_mz, eur,  # noqa: E402
                       faq_block, faqpage_schema, gross, itemlist_schema, komma,
                       mz, mz_dativ, spanne, strip_tags, und_liste, vb, zw, zwn)
from gen_bestenliste import vollname                         # noqa: E402
from gen_hubs import _div_ende                               # noqa: E402
from produktkarte import karte, kaufbar                      # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRODUCTS = os.path.join(ROOT, 'assets', 'data', 'products.json')

# Der Marker steht im ausgelieferten HTML, also gilt hier dieselbe Regel wie fuer
# die Copy: kein Em-Dash. Das `assert` unten prueft nur den Inhalt ZWISCHEN den
# Markern und haette den Kommentar nie erwischt (Pruefbericht 01.11., Hinweis 10).
START = ('<!-- ZUB-EXT:START (generiert von scripts/gen_zubehoer_sections.py, '
         'nicht von Hand editieren) -->')
END = '<!-- ZUB-EXT:END -->'
# Der zweite Block auf /zubehoer/, direkt vor ZUB-EXT.
WAHL_START = ('<!-- ZUB-WAHL:START (generiert von scripts/gen_zubehoer_sections.py, '
              'nicht von Hand editieren) -->')
WAHL_END = '<!-- ZUB-WAHL:END -->'
CSS_START = '<!-- ZUB-CSS:START -->'
CSS_END = '<!-- ZUB-CSS:END -->'

# Seiten-CSS nach dem Muster der Marken-Hubs. Nur bestehende Design-Tokens aus
# style.css; .faq-item/.faq-a/.faq-list sind dort bereits global definiert.
# Trigger-Grafik: rechtes Ende der Achse in Millimetern, eine Stufe ueber der groessten Angabe.
ACHSE_MM = 14

CSS = (
    CSS_START + '\n<style>\n'
    '.zub-ext p{color:var(--ink-soft);line-height:1.7;margin-bottom:14px}\n'
    '.zub-ext h3{margin-top:26px;margin-bottom:6px}\n'
    '.zub-table{width:100%;border-collapse:collapse;margin:18px 0;font-size:14px}\n'
    '.zub-table th,.zub-table td{padding:11px 13px;border:1px solid var(--line);text-align:left}\n'
    '.zub-table th{background:var(--navy);color:#fff;font-weight:700;font-size:13px}\n'
    '.zub-table tr:nth-child(even) td{background:var(--surface-2)}\n'
    '.zub-table tr.is-weak td{background:var(--surface-2);color:var(--ink-dim)}\n'
    '.zub-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch}\n'
    '.zub-note{color:var(--ink-soft);font-size:.9rem;margin-top:10px}\n'
    # Trigger: Balken "Wie dick darf dein Handy sein?" (22.12.2026)
    '.zub-dick{display:grid;gap:14px;margin:18px 0 12px;padding:18px 18px 16px;background:var(--surface);'
    'border:1px solid var(--line);border-radius:var(--radius-lg)}\n'
    '.zub-dick-zeile{display:grid;grid-template-columns:minmax(0,230px) minmax(0,1fr) 118px;gap:4px 16px;'
    'align-items:center}\n'
    '.zub-dick-name{font-size:14px;line-height:1.35}\n'
    '.zub-dick-name a,.zub-passt-kopf a{color:var(--blue);text-decoration:underline;'
    'text-decoration-thickness:1px;text-underline-offset:3px}\n'
    '.zub-dick-name small{display:block;color:var(--ink-soft);font-size:12.5px;margin-top:3px}\n'
    '.zub-dick-spur{position:relative;height:12px;border-radius:4px;background:var(--bg);overflow:hidden}\n'
    # Haarlinien bei 5 und 10 mm, aus derselben Konstante wie die Balken und die Achse.
    + ''.join(f'.zub-dick-spur::{seite}{{content:"";position:absolute;z-index:1;top:0;bottom:0;width:2px;'
              f'margin-left:-1px;left:{mm / ACHSE_MM * 100:.1f}%;background:var(--surface)}}\n'
              for seite, mm in (('before', 5), ('after', 10))) +
    '.zub-dick-balken{position:absolute;top:0;bottom:0;background:var(--blue);border-radius:4px}\n'
    '.zub-dick-balken.is-offen{border-radius:0 4px 4px 0;'
    'background:linear-gradient(90deg,transparent,var(--blue) 38%)}\n'
    '.zub-dick-wert{font-weight:700;color:var(--ink);font-size:14px;white-space:nowrap}\n'
    '.zub-dick-achse{position:relative;height:18px;font-size:12px;color:var(--ink-soft)}\n'
    '.zub-dick-achse span{position:absolute;transform:translateX(-50%)}\n'
    '.zub-dick-achse span:first-child{transform:none}\n'
    '@media(max-width:640px){.zub-dick-zeile{grid-template-columns:minmax(0,1fr) auto}'
    '.zub-dick-spur,.zub-dick-achse{grid-column:1/-1;grid-row:2}}\n'
    # Kuehler: Kacheln "Was bringt ein Handy-Kuehler?", und die Karten einer Kategorie fuellen die Zeile
    '.zub-werte{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:18px 0 16px}\n'
    '.zub-wert{border:1px solid var(--line);border-radius:var(--radius-lg);background:var(--surface);padding:16px 18px}\n'
    '.zub-wert strong{display:block;font-size:16px;color:var(--ink)}\n'
    '.zub-wert-paar{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0 0}\n'
    '.zub-wert-paar b{display:block;font-size:24px;line-height:1.15;color:var(--ink);font-variant-numeric:tabular-nums;white-space:nowrap}\n'
    '.zub-wert-paar small{display:block;margin-top:2px;font-size:12.5px;color:var(--ink-soft)}\n'
    '.zub-wert-ohne{border-top:4px solid #c2410c;padding-top:9px}\n'
    '.zub-wert-mit{border-top:4px solid var(--blue);padding-top:9px}\n'
    '.zub-ext .zub-wert p{margin:12px 0 8px;font-size:14px;line-height:1.5}\n'
    '.zub-wert>small{font-size:12.5px;color:var(--ink-soft)}\n'
    '.zub-wert>small a{color:var(--blue);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}\n'
    '@media(min-width:900px){.section>.container>.grid-auto{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}}\n'
    # Kuehler: Karten "Welcher Kuehler haelt an deinem Handy?"
    '.zub-passt{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:18px 0 12px}\n'
    '.zub-passt-karte{border:1px solid var(--line);border-radius:var(--radius-lg);background:var(--surface);'
    'padding:16px 16px 14px}\n'
    '.zub-passt-kopf{display:flex;justify-content:space-between;gap:10px;align-items:baseline;'
    'padding-bottom:10px;margin-bottom:10px;border-bottom:1px solid var(--line);font-size:15px;line-height:1.35}\n'
    '.zub-passt-kopf b{white-space:nowrap;color:var(--ink)}\n'
    '.zub-passt-liste{list-style:none;margin:0;padding:0;display:grid;gap:9px}\n'
    '.zub-passt-liste li{display:grid;grid-template-columns:22px minmax(0,1fr);gap:10px;font-size:14px;'
    'line-height:1.45;color:var(--ink)}\n'
    '.zub-passt-liste small{display:block;color:var(--ink-soft);font-size:12.5px}\n'
    '.zub-ico{width:22px;height:22px;color:var(--blue)}\n'
    '.zub-ico.is-ja{color:var(--good)}\n'
    '.zub-ico.is-nein{color:var(--red)}\n'
    # Finger Sleeves: Balken "Was kostet eine Huelse?"
    '.zub-stueck{width:100%;border-collapse:collapse;margin:14px 0 22px;font-size:14px}\n'
    ':where(.zub-stueck) th{text-align:left;padding:9px 0;border-bottom:2px solid var(--line);'
    'color:var(--ink-soft);font-weight:700;font-size:13px}\n'
    ':where(.zub-stueck) td{padding:12px 0;border-bottom:1px solid var(--line);vertical-align:middle}\n'
    '.zub-stueck-name{width:46%;padding-right:14px}\n'
    '.zub-stueck-name small{display:block;color:var(--ink-soft);font-size:12.5px;margin-top:2px}\n'
    '.zub-stueck-zelle{display:flex;align-items:center;gap:9px}\n'
    '.zub-stueck-balken{flex:0 0 auto;width:calc((100% - 62px) * var(--g));height:12px;'
    'background:var(--blue);border-radius:0 4px 4px 0}\n'
    '.zub-stueck-zahl{white-space:nowrap;font-weight:700;color:var(--ink);font-size:15px}\n'
    '</style>\n' + CSS_END
)

# Jede CSS-Klasse, die der Generator ins Markup schreibt, braucht oben eine Regel.
# Ausgenommen sind Klassen, die style.css global fuehrt (gemessen, nicht geraten).
GLOBAL_KLASSEN = {'section', 'container', 'faq-list', 'faq-item', 'faq-a'}
RATGEBER_KUEHLER = '<a href="/blog/handy-kuehler-sinnvoll/">Handy-Kühler sinnvoll?</a>'

# Zahlen, die weder Preis noch Bewertung noch Spec sind. Jede weitere Zahl im Text
# muss aus products.json kommen.
FREIE_ZAHLEN = {
    '5',      # "von 5 Sternen"
    '3,8',    # die §A6-Schwelle aus der Constitution
    '2026',   # Jahreszahl
}

KATEGORIEN = {
    'kuehler': dict(
        datei='zubehoer/handy-kuehler/index.html',
        wort='Handy-Kühler', plural='Handy-Kühler', dativ='Handy-Kühlern',
        ratgeber='/blog/handy-kuehler-sinnvoll/',
        listenname='Handy-Kühler im Sortiment 2026'),
    'finger-sleeves': dict(
        datei='zubehoer/finger-sleeves/index.html',
        wort='Finger Sleeves', plural='Sets', dativ='Finger Sleeves',
        ratgeber='/blog/finger-sleeves-sinnvoll/',
        listenname='Finger Sleeves im Sortiment 2026'),
    'trigger': dict(
        datei='zubehoer/trigger/index.html',
        wort='Trigger', plural='Trigger-Sets', dativ='Trigger-Aufsätzen',
        ratgeber='/blog/trigger-erlaubt-pubg/',
        listenname='Trigger-Aufsätze im Sortiment 2026'),
}

HUB = 'zubehoer/index.html'
# Reihenfolge und Namen der Kacheln auf /zubehoer/. Die vierte Kachel fuehrt zu den Mini-Gamepads: Deren Seite
# baut gen_mini_hub.py, sie hat ein einziges Modell. verify.py vergleicht mit den ersten Karten der vier Seiten.
# Fuehrt auf /gaming-phones/. Die WebP-Quelle schreibt sync_bilder.py genauso, dessen --check meldet jede Abweichung.
BAND = '''  <section class="section-sm"><div class="container">
    <a class="handy-streifen" href="/gaming-phones/">
      <span class="streifen-bild band-bild"><picture><source type="image/webp" srcset="/assets/img/zeichnung/gaming-handy-nachruesten-480.webp 480w, /assets/img/zeichnung/gaming-handy-nachruesten-800.webp 800w, /assets/img/zeichnung/gaming-handy-nachruesten-1200.webp 1200w" sizes="(max-width: 640px) 100vw, 560px"><img src="/assets/img/zeichnung/gaming-handy-nachruesten.jpg" width="1600" height="900" alt="Illustration: Lüfter, zwei Auslöser und ein Akku fliegen auf ein Handy zu, auf dem ein Drache kämpft" loading="lazy"></picture></span>
      <span class="streifen-text"><strong>Gaming-Handy kaufen oder nachrüsten?</strong>
        <span>Lüfter, Auslöser und Akku steckst du auch an dein jetziges Handy. Was damit geht und was nur ein neues kann.</span>
        <b>Vergleichen →</b></span>
    </a>
  </div></section>
'''
WAHL = (('finger-sleeves', 'Finger Sleeves'), ('trigger', 'Trigger'), ('kuehler', 'Handy-Kühler'))
WAHL_MINI = ('abxylute-m4-snapon', 'Mini-Gamepad')

# Die Prosa-Form der vier Verfuegbarkeitswerte. `pd.STOCK_LABEL` traegt die Form fuer
# die Tabelle ("Nur gebraucht"), fuer einen Satz braucht es eine Praedikativform.
# Geschrieben wird sie hier, aber NICHT frei: Die Schluessel werden gegen den Datenkern
# geprueft, damit ein fuenfter Wert nicht stillschweigend als "nicht kaufbar" durchgeht.
#
# Der Befund dahinter: `stock != 'ja'` wurde als "nicht kaufbar" formuliert, waehrend
# die Tabelle derselben Seite "Nur gebraucht" bzw. "Nur Drittanbieter" zeigte. Beide
# Werte sind im Datenkern in Gebrauch (Turtle Beach Atom, ShanWan metallisch-braun),
# die Seite haette sich also selbst widersprochen (Pruefbericht 01.11., Blocker 3).
STOCK_PROSA = {
    'nein': 'derzeit nicht kaufbar',
    'gebraucht': 'derzeit nur gebraucht erhältlich',
    'drittanbieter': 'derzeit nur über Drittanbieter erhältlich',
}
if set(STOCK_PROSA) | {'ja'} != set(pd.STOCK_LABEL):
    raise SystemExit(
        'FEHLER: STOCK_PROSA deckt andere Werte ab als produktdaten.STOCK_LABEL '
        f'({sorted(set(STOCK_PROSA) | {"ja"})} gegen {sorted(pd.STOCK_LABEL)}) -- '
        'ein neuer stock-Wert braucht hier seine eigene Formulierung')


def lage(row):
    """Wie die Verfuegbarkeit dieses Produkts im Fliesstext heisst."""
    return STOCK_PROSA[row['stock']]


def load_products():
    with open(PRODUCTS, encoding='utf-8') as f:
        data = json.load(f)
    return data['products'] if isinstance(data, dict) and 'products' in data else data


def zeile(p):
    """Eine Produktzeile mit allem, was der Text braucht. Alles aus produktdaten.py,
    nichts hier nachgebaut — die Regeln fuer Preis, Bewertung und Verfuegbarkeit
    gehoeren an EINE Stelle (Lehre aus verify.py Abschnitt 6)."""
    r, c = pd.bewertung(p)
    return {
        'p': p,
        'slug': pd.text(p, 'slug'),
        'name': vollname(p),
        'kurz': pd.text(p, 'name'),
        'detail': pd.text(p, 'detail'),
        'preis': pd.preis_zahl(p),
        'rating': r,
        'count': c or 0,          # ein neues Modell ohne Bewertung zaehlt 0
        'stock': pd.stock(p),
        'claim': pd.text(p, 'claim'),
        'specs': pd.spec_paare(p),
    }


def rows_of(products, platform):
    """Die Produkte einer Zubehoer-Kategorie, aufsteigend nach Preis."""
    sel = [zeile(p) for p in products
           if pd.text(p, 'type') == 'zubehoer' and pd.text(p, 'platform') == platform]
    fehlend = [r['slug'] for r in sel if r['preis'] is None or r['rating'] is None]
    if fehlend:
        raise SystemExit(f'FEHLER: {platform}: Preis oder Bewertung fehlt bei {fehlend}')
    # Die Seiten vergleichen durchgehend: "das teuerste ist das am schlechtesten
    # bewertete", "der bestbewertete liegt preislich in der Mitte", "ein Vergleich von
    # drei gegen eins". Mit einem einzigen Produkt ist davon kein Satz mehr wahr, und
    # sieben Mengenangaben stuenden als "ein Sets" da. Die Antwort darauf ist kein
    # Singular-Zweig an sieben Stellen, sondern ein anderer Seitentyp -- deshalb bricht
    # der Generator hier ab, statt eine Einproduktseite zu schreiben.
    if len(sel) < 2:
        raise SystemExit(
            f'FEHLER: Kategorie "{platform}" fuehrt nur {len(sel)} Produkt. Diese Seite '
            f'ist durchgehend vergleichend gebaut und braucht mindestens zwei. Bei einem '
            f'Produkt gehoert dorthin ein anderer Seitentyp, keine gebeugte Zahl.')
    return sorted(sel, key=lambda r: r['preis'])


def spec_of(row, anfang, default=''):
    return pd.spec_wie(row['p'], anfang, default)


def stueckzahl(row):
    """"10 Stück" -> 10. Nur fuer Finger Sleeves; ohne Angabe None."""
    m = re.search(r'(\d+)', spec_of(row, 'Set'))
    return int(m.group(1)) if m else None


def link(row):
    return f'<a href="{row["detail"]}">{row["name"]}</a>'


def best(rows):
    return max(rows, key=lambda r: r['rating'])


def schlechtest(rows):
    return min(rows, key=lambda r: r['rating'])


def teuerst(rows):
    return max(rows, key=lambda r: r['preis'])


def guenstigst(rows):
    return min(rows, key=lambda r: r['preis'])


def ohne_akku_belegt(rows):
    """Produkte, deren Daten AUSDRUECKLICH sagen, dass kein Akku verbaut ist.

    Der Satz hiess zuerst "keiner der drei bringt einen eigenen Akku mit". Belegt
    ist das bei zweien (Spec "USB (kein Akku)" und Claim "hat keinen Akku"); beim
    dritten nennt products.json nur ein Netzteil und schweigt zum Akku. Eine
    dokumentierte Abwesenheit zu behaupten, wo die Quelle schweigt, ist derselbe
    Fehlertyp, der in diesem Projekt dreimal live gegangen ist (§A5).
    """
    return [r for r in rows
            if 'kein Akku' in ' '.join(v for _k, v in r['specs'])
            or 'keinen Akku' in r['claim']]


def schwache(rows):
    """Produkte unter der §A6-Schwelle von 3,8 Sternen."""
    return [r for r in rows if r['rating'] < 3.8]


def nicht_kaufbar(rows):
    return [r for r in rows if r['stock'] != 'ja']


# ---------------------------------------------------------------- Textschicht

def tabelle(rows, spalte3, wert3):
    """Die Produkttabelle einer Kategorie. Dritte Spalte je Kategorie verschieden,
    die ersten beiden und die letzten zwei sind ueberall gleich."""
    tr = []
    for r in rows:
        weak = ' class="is-weak"' if r['rating'] < 3.8 else ''
        verf = pd.STOCK_LABEL.get(r['stock'], '')
        tr.append(
            f'      <tr{weak}><td>{link(r)}</td><td>{eur(r["preis"])}</td>'
            f'<td>{wert3(r)}</td>'
            f'<td>{pd.sterne_text(r["rating"])} ({pd.anzahl_text(r["count"])})</td>'
            f'<td>{verf}</td></tr>')
    return (
        '    <div class="zub-wrap"><table class="zub-table">\n'
        f'      <thead><tr><th scope="col">Modell</th><th scope="col">Preis</th>'
        f'<th scope="col">{spalte3}</th><th scope="col">Bewertung</th>'
        f'<th scope="col">Verfügbar</th></tr></thead>\n'
        '      <tbody>\n' + '\n'.join(tr) + '\n      </tbody>\n'
        '    </table></div>\n'
        '    <p class="zub-note">Preise und Bewertungen stammen aus unserem letzten '
        'Amazon-Abgleich und stehen so in unserem Datenkern.'
        + (f' Grau hinterlegt ist, was unter {komma(3.8, 1)} Sternen liegt: Diese '
           f'Modelle empfehlen wir nicht, wir führen sie, damit die Lücke sichtbar '
           f'bleibt.' if any(r['rating'] < 3.8 for r in rows) else '')
        + '</p>\n'
    )


# Inline-SVG statt Emoji: gleiche Strichstaerke, Farbe aus dem Token, kein Nachladen (§A2).
ICONS = {
    'halt': '<rect x="8" y="3" width="8" height="18" rx="2"/><path d="M4 8v8M20 8v8M4 12h4M16 12h4"/>',
    'kabel': '<path d="M9 3v5M15 3v5M7 8h10v3a5 5 0 0 1-10 0zM12 16v5"/>',
    'strom': '<path d="M13 3 5 13h6l-1 8 9-11h-6z"/>',
    'ja': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'nein': '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
}


def icon(art):
    klasse = 'zub-ico' + (f' is-{art}' if art in ('ja', 'nein') else '')
    return (f'<svg class="{klasse}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICONS[art]}</svg>')


def fest(text):
    """Zahl und Einheit brechen nicht auseinander: "20&nbsp;W", "z.&nbsp;B.", "4,2&nbsp;Sterne"."""
    text = re.sub(r'(\d) (?=(?:mm|cm|m|W|€|Zoll|Sterne|Stück)\b|€)', r'\1&nbsp;', text)
    return text.replace('z. B.', 'z.&nbsp;B.')


def passt_karten(rows):
    """Drei Karten: Wie haelt der Kuehler, was liegt bei, an welches Handy passt er. Jede Zeile ist
    ein Spec-Feld. Fehlt eins der Pflichtfelder, bricht der Lauf ab statt eine halbe Karte zu zeigen."""
    karten = []
    for r in rows:
        zeilen = []
        for art, titel, feld in (('halt', 'Hält per', 'Montage'), ('kabel', 'Kabel', 'Kabel'),
                                 ('strom', 'Strom', 'Anschluss'), ('ja', 'Passt an', 'Für'),
                                 ('nein', 'Passt nicht an', 'Nicht für')):
            wert = pd.spec(r['p'], feld)
            if not wert:
                if feld == 'Nicht für':
                    continue
                raise SystemExit(f'FEHLER: {r["slug"]} fuehrt kein Feld "{feld}", die Karte '
                                 f'"Welcher Kühler hält an deinem Handy?" braucht es')
            zeilen.append(f'        <li>{icon(art)}<span><small>{titel}</small>{fest(html.escape(wert))}</span></li>')
        karten.append(
            '      <div class="zub-passt-karte">\n'
            f'        <div class="zub-passt-kopf">{link(r)}<b>{eur(r["preis"])}</b></div>\n'
            '        <ul class="zub-passt-liste">\n' + '\n'.join(zeilen) + '\n        </ul>\n      </div>')
    return ('    <h3 id="halterung">Welcher Kühler hält an deinem Handy?</h3>\n'
            '    <p>Das ist die erste Frage vor dem Kauf. Ein Magnet hält nur, wo ein Magnetring oder ein '
            'Magnetaufkleber sitzt. Eine Klammer hält auch ohne, dafür muss die Breite stimmen.</p>\n'
            '    <div class="zub-passt">\n' + '\n'.join(karten) + '\n    </div>\n'
            '    <p class="zub-note">Angaben der Händler auf Amazon.</p>\n')


def nur_magnet(row):
    """Haelt der Kuehler nur per Magnet, gehoert das zu jeder Empfehlung: Ohne Ring haelt er nicht."""
    if not spec_of(row, 'Montage').startswith('Magnet'):
        return ''
    return 'Er hält aber nur per Magnet: Dein Handy braucht einen Magnetring oder einen Magnetaufkleber. '


def kuehler_messwerte():
    """Was ein Kuehler bringt, gemessen von anderen. Zahlen und Quellen: scripts/messwerte.py."""
    return (
        '    <h2>Was bringt ein Handy-Kühler?</h2>\n'
        '    <p>Er lohnt sich, wenn dein Handy beim Spielen heiß wird und dann ruckelt. Dann bleibt es mit Kühler kälter oder '
        'schneller. Ruckelt bei dir nichts, bekommst du kaum mehr Bilder pro Sekunde.</p>\n'
        + mw.kacheln_html() +
        f'    <p>Das sind fremde Messungen, wir haben nicht selbst gemessen. Alle {mw.ZAHLWORT[len(mw.TESTS)]} Tests und eine '
        f'Anleitung, wie du es an deinem Handy in einer halben Stunde prüfst, stehen im Ratgeber {RATGEBER_KUEHLER}</p>\n')


def kuehler_text(rows, L):
    n = len(rows)
    bst, sch = best(rows), schlechtest(rows)
    teu, gue = teuerst(rows), guenstigst(rows)
    schw = schwache(rows)
    ohne_akku = ohne_akku_belegt(rows)
    akku = L('ozkak-trigger-set')
    return (
        f'    <p>Wir führen {zw(n)} Handy-Kühler, von {eur(gue["preis"])} bis '
        f'{eur(teu["preis"])}. '
        + (f'Die wichtigste Zahl dieser Seite ist unbequem: '
           f'<strong>{gross(anteil(len(schw), n, "Geräte"))} '
           f'{vb(len(schw), "liegt", "liegen")} unter {komma(3.8, 1)} Sternen</strong>, '
           f'und das teuerste Gerät ist zugleich das am schlechtesten bewertete.'
           if schw else
           f'Auffällig ist vor allem eins: Das teuerste Gerät ist zugleich das am '
           f'schlechtesten bewertete.')
        + f' Der {link(teu)} kostet {eur(teu["preis"])} und steht bei '
          f'{pd.sterne_text(teu["rating"])} aus {pd.anzahl_text(teu["count"])} '
          f'Bewertungen.</p>\n'
        f'    <p>Am besten kommt der {link(bst)} weg: '
        f'{pd.sterne_text(bst["rating"])} aus {pd.anzahl_text(bst["count"])} Bewertungen '
        f'bei {eur(bst["preis"])}. {nur_magnet(bst)}Er liegt preislich in der Mitte, nicht oben. Wer also '
        f'nach der Regel "teurer gleich besser" kauft, landet in dieser Kategorie beim '
        f'falschen Gerät.</p>\n'
        f'    <p><strong>Zwei Dinge gelten {"für beide" if n == 2 else "für alle " + zw(n)}:'
        f'</strong> Sie arbeiten mit '
        f'einem Peltier-Element, kühlen also aktiv herunter statt nur Luft zu bewegen. '
        f'Und sie hängen am Kabel: Alle {zw(n)} beziehen ihren Strom über USB. '
        f'{gross(zwn(len(ohne_akku)))} von ihnen '
        f'{vb(len(ohne_akku), "sagt", "sagen")} ausdrücklich, dass kein eigener Akku '
        f'verbaut ist, bei {mz_dativ(n - len(ohne_akku), "Gerät", "Geräten")} nennen '
        f'unsere Daten ein Netzteil als Stromquelle. '
        f'Wer Kühlung und Akku in einem Gerät sucht, findet das in unserem Zubehör nur '
        f'beim <a href="{akku["detail"]}">{vollname(akku)}</a>, einem Trigger-Griff für '
        f'{eur(pd.preis_zahl(akku))} aus der '
        f'<a href="/zubehoer/trigger/">Trigger-Kategorie</a>.</p>\n'
        + passt_karten(rows)
    )


def je_stueck(row):
    """Preis pro Huelse."""
    return row['preis'] / stueckzahl(row)


KARTEN_RASTER = '<div class="grid-auto">'
KARTEN_HINWEIS = ('<!-- Karten generiert von scripts/gen_zubehoer_sections.py, '
                  'nicht von Hand editieren -->')


# Was auf der Karte steht: das Merkmal, an dem sich das Passen entscheidet, und immer die Bewertung.
# Hubs und /produkte/ zeigen die ersten drei Merkmale; bei acht der zehn Kühler- und Trigger-Karten fehlten so die Sterne.
def karten_reihenfolge(rows):
    """Kaufbar vor nicht kaufbar, dann Sterne, dann Zahl der Bewertungen.

    Bis zum 22.12.2026 stand die Reihenfolge von Hand auf den Seiten: der Kuehler mit den wenigsten
    Sternen auf Platz 2, das nicht empfohlene 40er-Pack vor dem Set mit 4,2 Sternen, der nicht
    lieferbare Trigger mitten in der Liste."""
    return sorted(rows, key=lambda r: (r['stock'] != 'ja', -r['rating'], -r['count'], r['slug']))


def abzeichen(rows):
    """{slug: Markup}. Beide Abzeichen folgen aus den Daten.

    "#1 Empfehlung" traegt das bestbewertete kaufbare Modell ab der §A6-Schwelle. "Preistipp" gibt es nur,
    wo eine Stueckzahl den Preis vergleichbar macht: das Set mit dem niedrigsten Preis je Huelse. Bei den
    Triggern waere es sonst der Aufsatz fuer 10 Euro gewesen, der zwei statt vier Ausloeser hat und nur ohne
    Huelle haelt. "Keine Empfehlung" setzt die Kartenvorlage selbst (produktkarte.py),
    auf jeder Seite. Vorher stand auf zwei Karten
    "#1 Bestseller" und "Bestseller": Den Verkaufsrang belegt ein Abzug vom Juli fuer ein Set, fuer das andere
    nichts."""
    aus = {}
    gut = [r for r in karten_reihenfolge(rows) if r['stock'] == 'ja' and r['rating'] >= pd.A6_SCHWELLE]
    if not gut:
        return aus
    aus[gut[0]['slug']] = '<span class="pcard-badge badge-top">#1 Empfehlung</span>'
    rest = [r for r in gut[1:] if stueckzahl(r) and je_stueck(r) < je_stueck(gut[0])]
    if rest:
        tipp = min(rest, key=lambda r: (je_stueck(r), r['slug']))
        aus[tipp['slug']] = '<span class="pcard-badge badge-budget">Preistipp</span>'
    return aus


def karten_setzen(html, rows, key, wo):
    """Das Kartenraster der Seite neu schreiben, mit derselben Kartenfunktion wie Hubs und /produkte/."""
    if html.count(KARTEN_RASTER) != 1:
        raise SystemExit(f'FEHLER: {wo}: {html.count(KARTEN_RASTER)} Kartenraster statt genau eines')
    a = html.index(KARTEN_RASTER)
    marken = abzeichen(rows)
    karten = ''.join('\n' + karte(r['p'], klasse='featured' if i == 0 else '', schild=marken.get(r['slug'], ''))
                     for i, r in enumerate(karten_reihenfolge(rows)))
    return (html[:a] + KARTEN_RASTER + '\n      ' + KARTEN_HINWEIS + karten + '\n    </div>'
            + html[_div_ende(html, a):])


def stueck_grafik(rows):
    """Preis je Huelse als Balken, teuerste zuerst. Zahl und Sterne stehen als Text daneben."""
    je = sorted(((r['preis'] / stueckzahl(r), r) for r in rows if stueckzahl(r)),
                key=lambda t: (-t[0], t[1]['preis']))
    if len(je) != len(rows):
        raise SystemExit('FEHLER: Ein Sleeve-Set hat keine Stückzahl, die Grafik je Hülse wäre unvollständig')
    hoch = je[0][0]
    zeilen = []
    for wert, r in je:
        g = f'{wert / hoch:.3f}'.rstrip('0').rstrip('.')
        zeilen.append(
            f'      <tr><td class="zub-stueck-name">{link(r)}<small>'
            + fest(f'{stueckzahl(r)} Stück für {eur(r["preis"])} · {pd.sterne_text(r["rating"])} Sterne')
            + '</small></td>'
            f'<td><div class="zub-stueck-zelle"><span class="zub-stueck-balken" style="--g:{g}" '
            f'aria-hidden="true"></span><span class="zub-stueck-zahl">{komma(wert)}&nbsp;€</span></div></td></tr>')
    return ('    <h3>Was kostet eine Hülse?</h3>\n'
            '    <table class="zub-stueck">\n'
            '      <thead><tr><th class="zub-stueck-name" scope="col">Set</th><th scope="col">Preis pro Hülse</th>'
            '</tr></thead>\n      <tbody>\n' + '\n'.join(zeilen) + '\n      </tbody>\n    </table>\n')


def sleeves_text(rows, L, alle):
    n = len(rows)
    bst, sch = best(rows), schlechtest(rows)
    teu, gue = teuerst(rows), guenstigst(rows)
    schw = schwache(rows)
    pro = {r['slug']: r['preis'] / stueckzahl(r) for r in rows if stueckzahl(r)}
    teuerst_stueck = max(pro, key=pro.get)
    guenstigst_stueck = min(pro, key=pro.get)
    zweiter = sorted(alle, key=lambda r: -r['count'])[1]
    # Der Material-Vergleich zaehlt MATERIALIEN, nicht Bewertungen. Vorher stand hier
    # "ein Vergleich von {n - len(schw)} gegen {len(schw)}", also die Mengen der
    # Bewertungsschwelle: Heute sind beide zufaellig gleich, weil genau das
    # Polyester-Set unter 3,8 liegt. Faellt ein zweites Set unter die Schwelle, haette
    # der Satz "zwei gegen zwei" gesagt und damit einen Vergleich beschrieben, den der
    # Satz davor gar nicht zieht (Pruefbericht 01.11., Runde 5).
    poly = [r for r in rows if 'Polyester' in spec_of(r, 'Material')]
    andere = [r for r in rows if r not in poly]
    material_satz = ''
    if poly and andere:
        # "Gefaelle" ist eine Aussage ueber die Daten, keine Ueberschrift: Sie gilt nur,
        # solange die beiden Bewertungsspannen sich nicht ueberlappen. Ohne diese
        # Unterscheidung haette der Satz bei 3,6-4,2 gegen 4,2-4,4 weiter ein Gefaelle
        # behauptet und im Schlussteil einen "Unterschied", den es nicht gibt.
        getrennt = (max(r['rating'] for r in poly)
                    < min(r['rating'] for r in andere))
        material_satz = (
            (f'Beim Material zeigt unsere Datenlage ein Gefälle, das zu dieser '
             f'Preisrechnung passt: ' if getrennt else
             f'Beim Material liegen die Bewertungen näher beieinander: ')
            + f'{gross(die_mz(len(andere), "Set", "Sets"))} ohne Polyesterfaser '
              f'{vb(len(andere), "steht", "stehen")} {spanne(andere)}, '
              f'{die_mz(len(poly), "Set", "Sets")} aus Polyesterfaser '
              f'{vb(len(poly), "liegt", "liegen")} {spanne(poly)}.'
            + (f' Das ist ein Vergleich von {zwn(len(andere))} gegen '
               f'{zwn(len(poly))}, also kein Beweis, aber der Unterschied steht in den '
               f'Bewertungen.' if getrennt else ''))
    ts = next(r for r in rows if r['slug'] == teuerst_stueck)
    gs = next(r for r in rows if r['slug'] == guenstigst_stueck)
    return (
        f'    <p>Das meistbewertete Produkt unserer ganzen Seite ist kein Controller für '
        f'{eur(teuerst(alle)["preis"])}, sondern ein Beutel Stoffhülsen: Das Set {link(bst)} '
        f'trägt {pd.anzahl_text(bst["count"])} Amazon-Bewertungen und steht bei '
        f'{pd.sterne_text(bst["rating"])} Sternen. Das zweitmeistbewertete unserer '
        f'{zw(len(alle))} Produkte liegt bei {pd.anzahl_text(zweiter["count"])} '
        f'Bewertungen: {zweiter["name"]}.</p>\n'
        f'    <p>Wir führen {zw(n)} Sets von {eur(gue["preis"])} bis '
        f'{eur(teu["preis"])}. Der Preis pro Set sagt dabei wenig, weil die Packungen '
        f'unterschiedlich groß sind. Pro Hülse gerechnet reicht die Spanne von '
        f'{komma(pro[guenstigst_stueck])} bis {komma(pro[teuerst_stueck])} Euro, und '
        f'hier wird es interessant: <strong>Das teuerste Set pro Hülse ist das am besten '
        f'bewertete, das günstigste pro Hülse das am schlechtesten bewertete.</strong> '
        f'Das Set {link(ts)} kostet {eur(ts["preis"])} für {stueckzahl(ts)} Hülsen, '
        f'also {komma(pro[ts["slug"]])} Euro je Stück, bei '
        f'{pd.sterne_text(ts["rating"])} Sternen. Das Set {link(gs)} kostet '
        f'{eur(gs["preis"])} für {stueckzahl(gs)} Hülsen, also '
        f'{komma(pro[gs["slug"]])} Euro je Stück, bei '
        f'{pd.sterne_text(gs["rating"])}.</p>\n'
        + stueck_grafik(rows)
        + absatz(
            (f'{gross(anteil(len(schw), n, "Sets"))} '
             f'{vb(len(schw), "liegt", "liegen")} unter {komma(3.8, 1)} Sternen. '
             if schw else '')
            + material_satz)
        + '    <p>Wofür die Hülsen überhaupt gut sind und wann sie nichts bringen, '
          'steht hier: <a href="/blog/finger-sleeves-sinnvoll/">Helfen Gaming Finger '
          'Sleeves wirklich?</a></p>\n'
    )


def trigger_text(rows, L):
    n = len(rows)
    bst = best(rows)
    teu, gue = teuerst(rows), guenstigst(rows)
    schw = schwache(rows)
    weg = nicht_kaufbar(rows)
    vier = [r for r in rows if ausloeser(r) == 4]
    zwei = [r for r in rows if ausloeser(r) == 2]
    return (
        f'    <p>Trigger bringen Schultertasten ans Handy, auch in Spielen, die keinen '
        f'Controller unterstützen: Sie tippen aufs Display, wo sonst dein Finger tippt. '
        f'Wir führen {zw(n)} Sets von '
        f'{eur(gue["preis"])} bis {eur(teu["preis"])}'
        + (f', das günstigste davon ist {lage(weg[0])}' if weg else '')
        + '.</p>\n'
        f'    <p>Dasselbe Muster wie bei den Kühlern: <strong>Das teuerste Set ist das am '
        f'schlechtesten bewertete.</strong> Der {link(teu)} kostet {eur(teu["preis"])} '
        f'und steht bei {pd.sterne_text(teu["rating"])} aus '
        f'{pd.anzahl_text(teu["count"])} Bewertungen. Vorn liegt der {link(bst)} mit '
        f'{pd.sterne_text(bst["rating"])} aus {pd.anzahl_text(bst["count"])} Bewertungen '
        f'bei {eur(bst["preis"])}. Er ist das einzige unserer {zw(n)} Sets mit Lüfter und '
        f'Akku.</p>\n'
        + f'    <p><strong>Zwei oder vier Auslöser?</strong> '
          f'{gross(anteil(len(vier), n, "Sets"))} {vb(len(vier), "hat", "haben")} vier'
        + (f', {zwn(len(zwei))} {vb(len(zwei), "hat", "haben")} zwei' if zwei else '')
        + f'. Vier Auslöser sind die Voraussetzung für die 6-Finger-Steuerung.'
        + (' Zwei reichen, wenn nur Schießen und Zielen auf die Schultern wandern '
           'sollen.' if zwei else '')
        + '</p>\n'
        + dicken_grafik(rows)
        + (f'    <p>{gross(anteil(len(schw), n, "Sets"))} '
           f'{vb(len(schw), "liegt", "liegen")} unter {komma(3.8, 1)} Sternen und '
           f'{vb(len(schw), "ist", "sind")} deshalb in der Tabelle grau '
           f'hinterlegt.</p>\n' if schw else '')
        + '    <p>Willst du damit in einem Turnier spielen, frag vorher die Turnierleitung. '
          'Was die Regeln von PUBG Mobile und Call of Duty: Mobile sagen, steht hier: '
          '<a href="/blog/trigger-erlaubt-pubg/">Sind Trigger bei PUBG Mobile '
          'erlaubt?</a></p>\n'
    )


def handydicken(rows):
    """(handy, tablet, ohne): wer eine Handydicke nennt, wer eine Tablet-Dicke, wer gar nichts.

    `handy` traegt (Untergrenze oder None, Obergrenze, "unter"?, Zeile). Das Feld entscheidet ueber
    die Art der Angabe, nicht die Groesse der Zahl. Ein Haendler, der nur "bis 11mm" schreibt, nennt
    keine Untergrenze: Dann steht hier None und auf der Seite "bis 11 mm". Die Fassung bis zum
    22.12.2026 las aus "bis 11mm" die Spanne 11 bis 11.
    """
    handy, tablet, ohne = [], [], []
    for r in rows:
        feld = spec_of(r, 'Für') or spec_of(r, 'Kompatibel')
        if not feld:
            ohne.append(r)
            continue
        # Ein Feld, das BEIDES nennt ("Smartphone/Tablet 5-13mm"), traegt eine
        # Handy-Angabe und gehoert nicht in den Tablet-Topf -- sonst faellt die
        # Handy-Angabe stillschweigend aus der Grafik.
        if re.search(r'(?i)tablet|ipad', feld) \
                and not re.search(r'(?i)smartphone|handy|phone', feld):
            tablet.append(r)
            continue
        m = re.fullmatch(r'\D*?(?:(\d+)\s*(?:–|-|bis)\s*(\d+)|(bis|unter|<)\s*(\d+))\s*mm', feld)
        if not m:
            raise SystemExit(f'FEHLER: "{feld}" nennt keine lesbare Millimeter-Angabe '
                             f'({r["slug"]}) -- Text und Gate muessen angepasst werden')
        if m.group(1):
            handy.append((int(m.group(1)), int(m.group(2)), False, r))
        else:
            handy.append((None, int(m.group(4)), m.group(3) != 'bis', r))
    if not handy:
        raise SystemExit('FEHLER: kein einziges Set nennt eine Handydicke')
    return handy, tablet, ohne


def dicke_text(tief, hoch, unter):
    if tief is not None:
        return f'{tief} bis {hoch}&nbsp;mm'
    return f'{"unter" if unter else "bis"} {hoch}&nbsp;mm'


def huelle_art(row):
    """'zaehlt', 'ab' oder '' (der Haendler sagt nichts). Ein dritter Wert ist ein Abbruch."""
    wert = pd.spec(row['p'], 'Hülle')
    if not wert:
        return ''
    if wert.startswith('zählt zur Dicke mit'):
        return 'zaehlt'
    if wert.startswith('muss ab'):
        return 'ab'
    raise SystemExit(f'FEHLER: Hülle "{wert}" ({row["slug"]}) kennt der Text nicht')


HUELLE_CHIP = {'zaehlt': 'Hülle zählt mit', 'ab': 'Hülle muss ab', '': 'zur Hülle keine Angabe'}


def huellen_satz(handy):
    """"Bei vier Sets zählt die Hülle zur Dicke mit, beim … muss sie ab." Es zaehlen nur die Sets mit
    Handydicke, also die in der Grafik. Mengen ohne Treffer entfallen."""
    z = {k: [r for _t, _h, _u, r in handy if huelle_art(r) == k] for k in HUELLE_CHIP}
    wer = lambda gr: (f'beim {link(gr[0])}' if len(gr) == 1 else f'bei {mz_dativ(len(gr), "Set", "Sets")}')
    teile = []
    if z['zaehlt']:
        teile.append(f'{wer(z["zaehlt"])} zählt die Hülle laut Händler zur Dicke mit')
    if z['ab']:
        teile.append(f'{wer(z["ab"])} muss sie ab')
    if z['']:
        teile.append(f'{wer(z[""])} steht dazu nichts im Angebot')
    return gross(und_liste(teile)) + '.'


def dicken_grafik(rows):
    """Balken je Set auf einer Achse von 0 bis 14 mm. Eine Farbe, der Wert steht als Text daneben."""
    handy, tablet, ohne = handydicken(rows)
    if max(h for _t, h, _u, _r in handy) >= ACHSE_MM:
        raise SystemExit('FEHLER: Eine Handydicke reicht bis ans Ende der Achse, ACHSE_MM erhöhen')
    if ohne:
        raise SystemExit(f'FEHLER: {[r["slug"] for r in ohne]} nennt weder Handy- noch Tablet-Dicke, '
                         f'die Grafik zeigt sonst nicht alle Sets')
    proz = lambda mm: f'{mm / ACHSE_MM * 100:.1f}'.rstrip('0').rstrip('.')
    zeilen = []
    for tief, hoch, unter, r in sorted(handy, key=lambda t: (-t[1], t[2], t[3]['stock'] != 'ja', t[0] or 0,
                                                             t[3]['preis'])):
        zusatz = HUELLE_CHIP[huelle_art(r)] + ('' if r['stock'] == 'ja' else f' · {lage(r)}')
        offen = tief is None
        zeilen.append(
            '      <div class="zub-dick-zeile">'
            f'<div class="zub-dick-name">{link(r)}<small>{zusatz}</small></div>'
            f'<div class="zub-dick-spur" aria-hidden="true"><span class="zub-dick-balken{" is-offen" if offen else ""}" '
            f'style="left:{proz(tief or 0)}%;width:{proz(hoch - (tief or 0))}%"></span></div>'
            f'<div class="zub-dick-wert">{dicke_text(tief, hoch, unter)}</div></div>')
    marken = ''.join(f'<span style="left:{proz(m)}%">{m}{" mm" if m else ""}</span>' for m in (0, 5, 10))
    zeilen.append('      <div class="zub-dick-zeile" aria-hidden="true"><div class="zub-dick-name"></div>'
                  f'<div class="zub-dick-achse">{marken}</div><div class="zub-dick-wert"></div></div>')
    tab = ''
    if tablet:
        teile = []
        for r in tablet:
            m = re.fullmatch(r'Tablet/iPad <(\d+)mm', spec_of(r, 'Für'))
            zoll = pd.spec(r['p'], 'Displaygröße')
            if not m or not zoll:
                raise SystemExit(f'FEHLER: {r["slug"]}: Tablet-Angabe nicht lesbar')
            teile.append(f'{link(r)} für Tablets von {fest(zoll)}, die dünner als {m.group(1)} Millimeter sind')
        tab = f' Nicht in der Grafik: der {und_liste(teile)}.'
    offen_satz = (' Läuft ein Balken nach links aus, nennt der Händler keine Untergrenze.'
                  if any(t is None for t, _h, _u, _r in handy) else '')
    return (f'    <h3 id="{triggerwahl.DICKE}">Wie dick darf dein Handy sein?</h3>\n'
            '    <p>Daran entscheidet sich, ob ein Set überhaupt passt. Miss dein Handy, bevor du bestellst. '
            f'{huellen_satz(handy)}</p>\n'
            '    <div class="zub-dick">\n' + '\n'.join(zeilen) + '\n    </div>\n'
            f'    <p class="zub-note">Angaben der Händler auf Amazon.{offen_satz}{tab}</p>\n')


def passiv(rows):
    """Sets, deren Daten eine rein passive Uebertragung nennen (Mechanik, Kapazitiv,
    Kontakte). Alles andere wird NICHT als "braucht keinen Strom" gelesen."""
    out = []
    for r in rows:
        # Zwei Schreibweisen im Datenkern: die Bauart steht entweder als WERT unter
        # "Typ" ("Kapazitiv", "Mechanisch/Silikon", "Mechanisch (wie Maustasten)") oder als eigenes
        # FELD "Kontakte" mit dem Wert "vergoldet". Die erste Fassung las nur Werte
        # und hat die beiden Sets mit Kontakte-Feld übersehen.
        if re.search(r'(?i)mechanisch|kapazitiv|kontakt', spec_of(r, 'Typ')) \
                or any(k.startswith('Kontakte') for k, _v in r['specs']):
            out.append(r)
    return out


def ausloeser(row):
    """Die Zahl der Ausloeser aus dem specs-Feld. Zwei Kategorien fuehren sie unter
    verschiedenen Schluesseln ("Auslöser", "Buttons", "Trigger")."""
    for anfang in ('Auslöser', 'Buttons', 'Trigger'):
        v = spec_of(row, anfang)
        if v:
            m = re.search(r'(\d+)', v)
            if m:
                return int(m.group(1))
    return None


def wahl_block(alles, L):
    """Vier Karten fuer /zubehoer/. Eine Kategorie ohne empfehlenswertes, lieferbares Modell bekommt keine."""
    paare = [(karten_reihenfolge(alles[key])[0]['p'], wort) for key, wort in WAHL] + [(L_zeile(L, WAHL_MINI[0])['p'], WAHL_MINI[1])]
    karten = [karte(p, ebene='h3', schild=f'<span class="pcard-badge badge-top">{wort}</span>') for p, wort in paare if kaufbar(p)]
    if not karten:
        raise SystemExit('FEHLER: keine Kategorie hat ein Modell, das wir empfehlen und das lieferbar ist')
    return (f'{WAHL_START}\n  <section class="section"><div class="container">\n'
            '    <h2>Aus jeder Kategorie eine Empfehlung</h2>\n'
            '    <p class="hub-regel">Je Kategorie das lieferbare Modell mit der besten Bewertung. Ausgewählt nach den Sternen bei '
            'Amazon, nicht nach einem eigenen Test.</p>\n'
            '    <div class="grid-auto" style="margin-top:20px">\n' + '\n'.join(karten) + '\n    </div>\n'
            '    <p class="hub-regel"><strong>Trigger fürs Turnier?</strong> In offiziellen Turnieren von PUBG Mobile brauchen Zusatzgeräte eine '
            'Genehmigung. <a href="/blog/trigger-erlaubt-pubg/">Was die Regeln sagen</a></p>\n'
            '    <p class="kauf-notiz">Affiliate-Links · keine Zusatzkosten für dich</p>\n'
            f'  </div></section>\n{BAND}{WAHL_END}\n')


def hub_text(alles, L):
    """Der Hub nennt, was die drei Kategorien unterscheidet, und den Befund, der
    sich durch zwei von ihnen zieht."""
    kue, sle, tri = alles['kuehler'], alles['finger-sleeves'], alles['trigger']
    n_ges = len(kue) + len(sle) + len(tri)
    umgekehrt = [k for k, rows in alles.items() if teuerst(rows) is schlechtest(rows)]
    schw_ges = sum(len(schwache(r)) for r in alles.values())
    meist = max(sle, key=lambda r: r['count'])
    return (
        f'    <p>Wir führen {zw(n_ges)} Zubehör-Artikel in {zw(len(alles))} Kategorien: '
        f'{zw(len(sle))} Sets <a href="/zubehoer/finger-sleeves/">Finger Sleeves</a> '
        f'({eur(guenstigst(sle)["preis"])} bis {eur(teuerst(sle)["preis"])}), '
        f'{zw(len(kue))} <a href="/zubehoer/handy-kuehler/">Handy-Kühler</a> '
        f'({eur(guenstigst(kue)["preis"])} bis {eur(teuerst(kue)["preis"])}) und '
        f'{zw(len(tri))} <a href="/zubehoer/trigger/">Trigger-Sets</a> '
        f'({eur(guenstigst(tri)["preis"])} bis {eur(teuerst(tri)["preis"])}).</p>\n'
        f'    <p><strong>Ein Befund zieht sich durch '
        f'{anteil(len(umgekehrt), len(alles), "Kategorien")}:</strong> Das teuerste '
        f'Produkt ist dort das am '
        f'schlechtesten bewertete. Bei den Kühlern trifft es den '
        f'{link(teuerst(kue))} für {eur(teuerst(kue)["preis"])} mit '
        f'{pd.sterne_text(teuerst(kue)["rating"])} Sternen, bei den Triggern den '
        f'{link(teuerst(tri))} für {eur(teuerst(tri)["preis"])} mit '
        f'{pd.sterne_text(teuerst(tri)["rating"])}. Nur bei den Finger Sleeves zahlt '
        f'sich der höhere Preis aus.</p>\n'
        + (f'    <p>Zubehör ist der Teil unseres Sortiments mit den schwächsten '
           f'Bewertungen: {anteil(schw_ges, n_ges, "Artikel")} '
           f'{vb(schw_ges, "liegt", "liegen")} unter {komma(3.8, 1)} Sternen. Wir '
           f'nehmen sie trotzdem auf, weil eine Kategorie ohne die schwachen Modelle '
           f'so aussieht, als gäbe es sie nicht. In den Tabellen der Unterseiten sind '
           f'sie grau hinterlegt.</p>\n' if schw_ges else '')
        + f'    <p>Der Gegenpol dazu steht in derselben Abteilung: Das Set {link(meist)} ist '
        f'mit {pd.anzahl_text(meist["count"])} Bewertungen das meistbewertete Produkt '
        f'unseres gesamten Sortiments.</p>\n'
    )


def kategorie_tabelle(alles):
    tr = []
    for key, rows in alles.items():
        k = KATEGORIEN[key]
        tr.append(
            f'      <tr><td><a href="/{os.path.dirname(k["datei"])}/">{k["wort"]}</a></td>'
            f'<td>{len(rows)}</td>'
            f'<td>{eur(guenstigst(rows)["preis"])} bis {eur(teuerst(rows)["preis"])}</td>'
            f'<td>{pd.sterne_text(best(rows)["rating"])}</td>'
            f'<td>{len(schwache(rows))}</td></tr>')
    return (
        '    <div class="zub-wrap"><table class="zub-table">\n'
        '      <thead><tr><th scope="col">Kategorie</th><th scope="col">Artikel</th>'
        '<th scope="col">Preisspanne</th><th scope="col">Beste Bewertung</th>'
        '<th scope="col">Unter 3,8</th></tr></thead>\n'
        '      <tbody>\n' + '\n'.join(tr) + '\n      </tbody>\n'
        '    </table></div>\n'
    )


# ---------------------------------------------------------------- FAQ

def faqs_kuehler(rows, L):
    bst, teu = best(rows), teuerst(rows)
    watt = re.search(r'über (\d+) W', spec_of(bst, 'Anschluss'))
    schw = schwache(rows)
    fragen = [
        ('Bringt ein Handy-Kühler wirklich etwas?',
         'Ja, wenn dein Handy beim Spielen heiß und dann langsamer wird. Ein Asus ROG Phone 8 Pro hielt im Dauertest von '
         f'Notebookcheck mit Kühler {mw.kacheln()[1][2]} seiner Leistung, ohne waren es {mw.kacheln()[1][1]}. Läuft dein Spiel '
         f'schon flüssig, bringt er kaum mehr Bilder: In Call of Duty: Mobile waren es bei Digital Trends mit und ohne Kühler '
         f'{mw.CODM_FPS} pro Sekunde. Mehr dazu im Ratgeber {RATGEBER_KUEHLER}'),
        ('Welcher Handy-Kühler ist der beste?',
         f'Nach der Bewertungslage in dieser Kategorie führt der '
         f'{bst["name"]} mit {pd.sterne_text(bst["rating"])} Sternen aus '
         f'{pd.anzahl_text(bst["count"])} Bewertungen bei {eur(bst["preis"])}. {nur_magnet(bst)}Der '
         f'teuerste Kühler bei uns ist nicht der beste: Der {teu["name"]} kostet '
         f'{eur(teu["preis"])} und steht bei {pd.sterne_text(teu["rating"])}.'),
        ('Peltier oder Lüfter: Was ist der Unterschied?',
         'Ein Lüfter bläst Raumluft ans Handy, kälter als die Luft wird es damit nicht. Ein Peltier-Element wird selbst '
         'kalt, beim RedMagic Cooler 6 Pro laut Smartzone in der Luft rund minus 3 Grad. Dafür braucht es durchgehend Strom, und an der '
         'kalten Fläche kann sich Kondenswasser bilden. '
         f'{gross(anteil(len(rows), len(rows), "Kühler"))} in unserem Sortiment '
         f'{vb(len(rows), "arbeitet", "arbeiten")} mit einem Peltier-Element.'),
        ('Braucht ein Handy-Kühler eine Steckdose?',
         f'Eine Stromquelle braucht er in jedem Fall: '
         f'{gross(anteil(len(rows), len(rows), "Kühler"))} in unserem Sortiment '
         f'{vb(len(rows), "hängt", "hängen")} während des Spielens am USB-Kabel, und '
         f'{zwn(len(ohne_akku_belegt(rows)))} von ihnen '
         f'{vb(len(ohne_akku_belegt(rows)), "nennt", "nennen")} ausdrücklich, dass kein '
         f'eigener Akku verbaut ist.'
         + (f' Für volle Leistung nennt der Hersteller beim {bst["name"]} mehr als {watt.group(1)} Watt. '
            f'Laut einer Rezension läuft er auch an einer Powerbank, laut einer anderen aber nicht am Anschluss des Handys. Wo '
            f'das geht, leert es den Akku: Bei Macwelt kosteten zehn Minuten Spielen mit einem anderen Black-Shark-Kühler so '
            f'rund ein Viertel der Ladung.'
            if watt and bst['slug'] == 'black-shark-funcooler' else '')),
    ]
    if schw:
        fragen.append(
            ('Warum führt ihr Kühler mit schwachen Bewertungen?',
             f'Weil {anteil(len(schw), len(rows), "Modelle")} in dieser Kategorie unter '
             f'{komma(3.8, 1)} Sternen {vb(len(schw), "liegt", "liegen")} und eine '
             f'Liste ohne sie so aussähe, als wäre das Angebot besser als es ist. Wir '
             f'kennzeichnen sie in der Tabelle und empfehlen sie nicht.'))
    return fragen


def faqs_sleeves(rows, L, alle):
    bst, sch = best(rows), schlechtest(rows)
    pro = {r['slug']: r['preis'] / stueckzahl(r) for r in rows if stueckzahl(r)}
    gross = max(rows, key=lambda r: stueckzahl(r) or 0)
    return [
        ('Was bringen Finger Sleeves beim Handy-Gaming?',
         'Sie halten Schweiß vom Display fern, damit der Daumen nicht kleben bleibt. '
         'Das ist kein Leistungsgewinn, sondern eine Reibungsfrage, spürbar vor allem '
         'in langen Runden und im Sommer. Mehr dazu: '
         '<a href="/blog/finger-sleeves-sinnvoll/">Helfen Gaming Finger Sleeves wirklich?</a>'),
        ('Welche Finger Sleeves sind die besten?',
         f'Das Set {bst["name"]}: {pd.sterne_text(bst["rating"])} Sterne aus '
         f'{pd.anzahl_text(bst["count"])} Bewertungen, die größte Bewertungsbasis '
         f'unseres gesamten Sortiments. Es kostet {eur(bst["preis"])} für '
         f'{stueckzahl(bst)} Hülsen, also {komma(pro[bst["slug"]])} Euro je Stück, und '
         f'ist damit das teuerste Set pro Stück, das wir führen.'),
        ('Sind teure Sleeves ihr Geld wert?',
         f'In dieser Kategorie deutet die Bewertungslage darauf hin: Das teuerste Set '
         f'pro Hülse ist das am besten bewertete, das günstigste pro Hülse das am '
         f'schlechtesten. Die Spanne reicht von {komma(min(pro.values()))} bis '
         f'{komma(max(pro.values()))} Euro pro Hülse. Bei unseren Kühlern und Triggern '
         'ist es übrigens genau andersherum.'),
        ('Wie viele Hülsen brauche ich?',
         f'Zwei pro Hand, also vier für die 4-Finger-Steuerung. Die Sets reichen von '
         f'{min(stueckzahl(r) for r in rows if stueckzahl(r))} bis '
         f'{stueckzahl(gross)} Stück. Gekauft wird also Vorrat, nicht Bedarf. '
         'Wie lange eine Hülse hält, geht in den Rezensionen weit auseinander: von ein paar '
         'Tagen bis zu einem halben Jahr.'),
    ]


def faqs_trigger(rows, L):
    bst, teu = best(rows), teuerst(rows)
    zwei = [r for r in rows if ausloeser(r) == 2]
    handy, tablet, _ohne = handydicken(rows)
    grenzen = [h for _t, h, _u, _r in handy]
    weg = nicht_kaufbar(rows)
    fragen = [
        ('Sind Trigger in PUBG Mobile erlaubt?',
         'Im offiziellen Turnier nicht ohne Genehmigung, die braucht dort jedes Zusatzgerät. '
         'Für normale Matches haben wir keine Regel gefunden, die Trigger-Aufsätze erlaubt '
         'oder verbietet. Ausführlich, mit Quellen: '
         '<a href="/blog/trigger-erlaubt-pubg/">Sind Trigger bei PUBG Mobile '
         'erlaubt?</a>'),
        ('Brauchen Trigger Bluetooth oder einen Akku?',
         f'Meist nicht. {gross(anteil(len(passiv(rows)), len(rows), "Sets"))} '
         f'{vb(len(passiv(rows)), "überträgt", "übertragen")} den Druck laut Datenblatt '
         f'rein mechanisch, kapazitiv oder über Kontakte: aufstecken, fertig, ohne '
         f'Kopplung. {gross(mz(len(rows) - len(passiv(rows)), "Set", "Sets"))} '
         f'{vb(len(rows) - len(passiv(rows)), "hat", "haben")} einen Akku: Der '
         f'{bst["name"]} lädt damit auch dein Handy. Beim {teu["name"]} braucht ihn die linke '
         f'Hälfte. Ist er leer, funktioniert sie nicht.'),
        ('Passen Trigger an jedes Handy?',
         f'Nein, die Dicke entscheidet. {gross(anteil(len(handy), len(rows), "Sets"))} '
         f'{vb(len(handy), "nennt", "nennen")} eine Obergrenze fürs Handy, je nach Set '
         f'{min(grenzen)} bis {max(grenzen)} Millimeter'
         + (f', {zwn(len(tablet))} {vb(len(tablet), "ist", "sind")} für Tablets gebaut' if tablet else '')
         + f'. {huellen_satz(handy)} Miss dein Handy so, wie du damit spielen willst.'),
        ('Welcher Trigger ist der beste?',
         f'Der {bst["name"]}: {pd.sterne_text(bst["rating"])} Sterne aus '
         f'{pd.anzahl_text(bst["count"])} Bewertungen bei {eur(bst["preis"])}. Das '
         f'teuerste Trigger-Set bei uns ist nicht das beste: Der {teu["name"]} '
         f'kostet {eur(teu["preis"])} und steht bei {pd.sterne_text(teu["rating"])}.'
         + (f' Der {weg[0]["name"]} ist {lage(weg[0])}.' if weg else '')),
    ]
    # Die Frage "zwei oder vier?" ergibt nur Sinn, solange es beide Bestueckungen
    # gibt. Ohne ein Zweier-Set riete die Antwort zu etwas, das wir nicht fuehren.
    if zwei:
        fragen.insert(3, (
            'Zwei oder vier Auslöser?',
            f'Vier, wenn du die 6-Finger-Steuerung lernen willst. Zwei reichen, wenn '
            f'nur Schießen und Zielen auf die Schultern sollen. '
            f'{gross(zwn(len(rows) - len(zwei)))} unserer {zw(len(rows))} Trigger-Sets '
            f'{vb(len(rows) - len(zwei), "hat", "haben")} vier Auslöser.'))
    return fragen


def faqs_hub(alles, L):
    n_ges = sum(len(r) for r in alles.values())
    schw_ges = sum(len(schwache(r)) for r in alles.values())
    meist = max(alles['finger-sleeves'], key=lambda r: r['count'])
    fragen = [
        ('Welches Zubehör lohnt sich fürs Handy-Gaming wirklich?',
         'Das hängt vom Problem ab. Schwitzige Finger lösen '
         '<a href="/zubehoer/finger-sleeves/">Finger Sleeves</a> für wenige Euro. '
         'Fehlende Schultertasten lösen '
         '<a href="/zubehoer/trigger/">Trigger-Aufsätze</a>. Vor einem Turnier fragst du '
         'die Turnierleitung, ob sie erlaubt sind. '
         '<a href="/zubehoer/handy-kuehler/">Kühler</a> lohnen sich nur, wenn dein '
         'Handy tatsächlich wegen Hitze drosselt.'),
        ('Was ist das meistbewertete Zubehör?',
         f'Das Set {meist["name"]} mit {pd.anzahl_text(meist["count"])} '
         f'Amazon-Bewertungen bei {pd.sterne_text(meist["rating"])} Sternen. Es ist '
         f'damit nicht nur das '
         'meistbewertete Zubehör, sondern das meistbewertete Produkt unseres gesamten '
         'Sortiments.'),
    ]
    if schw_ges:
        fragen.append(
            ('Warum stehen bei euch Produkte mit schlechten Bewertungen?',
             f'{gross(anteil(schw_ges, n_ges, "Zubehör-Artikel"))} '
             f'{vb(schw_ges, "liegt", "liegen")} unter {komma(3.8, 1)} Sternen. Wir '
             f'führen sie mit Kennzeichnung statt sie wegzulassen, weil eine Kategorie '
             f'ohne ihre schwachen Modelle vollständiger aussieht als sie ist. '
             f'Empfohlen werden sie nicht.'))
    return fragen


# ---------------------------------------------------------------- Rendering



# ---------------------------------------------------------------- Gates

def allowed_numbers(rows, extra, gesamt):
    """Jede Zahl, die der Text dieser Seite tragen darf.

    Bewusst ENG: Es zaehlen die Preise, Bewertungen und Spec-Werte der Produkte
    DIESER Kategorie, dazu die ausdruecklich genannten Fremdprodukte und die
    abgeleiteten Stueckzahlen. Nicht die Daten aller 42 Produkte — ein Gate, das
    fast jede Zahl durchlaesst, ist keins (Lehre aus `_abgeleitet()` am 06.10.,
    das 96 bis 100 Prozent aller Zahlen von 1 bis 2000 erlaubt hat).
    """
    ok = set(FREIE_ZAHLEN)
    ok.add(str(gesamt))          # "keins der 42 Produkte" — Umfang des Sortiments
    for r in list(rows) + list(extra):
        ok.add(str(r['preis']))
        if r['rating'] is not None:          # der Backbone Pro steht hier als Fremdprodukt
            ok.add(pd.sterne_text(r['rating']))
        ok.add(pd.anzahl_text(r['count']))
        ok.add(str(r['count']))
        for _k, v in r['specs']:
            ok |= set(re.findall(r'\d+(?:[.,]\d+)?', v))
        ok |= set(re.findall(r'\d+(?:[.,]\d+)?', r['claim']))
        st = stueckzahl(r)
        if st:
            ok.add(komma(r['preis'] / st))
    # Anzahlen: wie viele Produkte die Kategorie hat, wie viele schwach sind usw.
    for n in range(0, len(rows) + 1):
        ok.add(str(n))
    return ok


def check_numbers(block, rows, extra, wo, gesamt):
    """§A1-Drift-Gate: Jede Zahl im erzeugten Text muss aus products.json kommen."""
    # Fremde Messwerte: Die Kacheln prueft messwerte.py an der fertigen Seite. Im Text und im Schema gilt fuer Saetze, die
    # einen Test nennen, dessen Zahlenliste statt products.json.
    plain = re.sub(r'<figure class="zub-werte">.*?</figure>', ' ', block, flags=re.S)
    plain = mw.ohne_testsaetze(re.sub(r'<[^>]+>', ' ', plain))
    check_units(plain, rows, extra, wo)
    # Produktnamen tragen selbst Ziffern (FunCooler 6, AK77, L1R1, GXT 735G) und sind
    # keine Messwerte. Laengste zuerst, sonst frisst ein kurzer Name den langen an.
    for nm in sorted({r['name'] for r in list(rows) + list(extra)}
                     | {r['kurz'] for r in list(rows) + list(extra)},
                     key=len, reverse=True):
        plain = plain.replace(nm, ' ')
    # Spielnamen und Steuerungs-Begriffe mit Ziffer sind ebenfalls keine Messwerte.
    plain = re.sub(r'\b(PUBG|CoD)\b', ' ', plain)
    plain = plain.replace('6-Finger-Steuerung', ' ').replace('4-Finger-Steuerung', ' ')

    ok = allowed_numbers(rows, extra, gesamt)
    # Token-Regel: nie \b. "4" aus "4,4" und "157" aus einer Bewertungszahl zu lesen
    # war am 06.10. der Fehler, der das halbe Gate wertlos gemacht hat.
    gefunden = re.findall(r'(?<![\w,.-])(\d+(?:[.,]\d+)?)(?![\w,.-])', plain)
    unbelegt = sorted({g for g in gefunden if g not in ok})
    if unbelegt:
        raise SystemExit(
            f'DRIFT-GATE ({wo}): Zahl(en) ohne Deckung in products.json: '
            f'{", ".join(unbelegt)}\n'
            f'   Entweder aus den Daten ziehen oder in FREIE_ZAHLEN aufnehmen.')


def check_claims(alles, L):
    """Die Vergleichsaussagen gegen die Daten nachrechnen.

    Das Drift-Gate prueft nur, ob eine ZAHL belegt ist. Hier geht es darum, ob die
    AUSSAGE noch traegt. Am 30.09. kippte der Amazon-Abgleich zwei Saetze, obwohl
    jede Zahl darin korrekt war.
    """
    kue, sle, tri = alles['kuehler'], alles['finger-sleeves'], alles['trigger']
    alle = L.alle
    f = []

    # Kuehler-Seite
    if teuerst(kue) is not schlechtest(kue):
        f.append('Kühler: das teuerste Modell ist nicht mehr das schlechtest bewertete')
    if best(kue) is teuerst(kue) or best(kue) is guenstigst(kue):
        f.append('Kühler: der bestbewertete liegt nicht mehr preislich in der Mitte')
    if not all('Peltier' in spec_of(r, 'Typ') for r in kue):
        f.append('Kühler: nicht mehr alle arbeiten mit einem Peltier-Element')
    if not all(spec_of(r, 'Anschluss').startswith('USB') for r in kue):
        f.append('Kühler: nicht mehr alle hängen am USB-Kabel')
    # Der Satz nennt zwei Kuehler mit ausdruecklicher Akku-Verneinung und einen, bei
    # dem nur ein Netzteil in den Daten steht. Beide Haelften werden gemessen.
    ohne = ohne_akku_belegt(kue)
    if len(ohne) != 2:
        f.append(f'Kühler: nicht mehr genau zwei Modelle verneinen den Akku '
                 f'ausdrücklich, sondern {len(ohne)} — der Text sagt "zwei von ihnen"')
    rest = [r for r in kue if r not in ohne]
    if len(rest) != 1 or 'Netzteil' not in spec_of(rest[0], 'Anschluss'):
        f.append('Kühler: beim dritten Modell steht kein Netzteil mehr in den Daten, '
                 'der Satz "beim dritten nennen unsere Daten ein Netzteil" trägt nicht')
    mit_akku = [r for r in kue
                if re.search(r'(?<![\w-])Akku(?![\w-])',
                             ' '.join(v for _k, v in r['specs']) + ' ' + r['claim'])
                and r not in ohne]
    if mit_akku:
        f.append(f'Kühler: {[r["slug"] for r in mit_akku]} führt jetzt einen Akku, '
                 f'der Text schließt Akkus in dieser Kategorie aber aus')
    # "nur beim AK77" ist eine Exklusivaussage und wird gemessen, nicht geglaubt.
    luefter_akku = [r for rows in alles.values() for r in rows
                    if re.search(r'(?<![\w-])Akku(?![\w-])',
                                 ' '.join(v for _k, v in r['specs']))
                    and 'kein Akku' not in ' '.join(v for _k, v in r['specs'])
                    and 'Lüfter' in ' '.join(v for _k, v in r['specs'])]
    if [r['slug'] for r in luefter_akku] != ['ozkak-trigger-set']:
        f.append('Zubehör: "Kühlung und Akku nur beim AK77" stimmt nicht mehr, '
                 f'gefunden: {[r["slug"] for r in luefter_akku]}')

    # Sleeves-Seite
    if pd.text(teuerst(alle)['p'], 'type') != 'controller':
        f.append('Sleeves: das teuerste Produkt des Sortiments ist kein Controller '
                 'mehr, der Satz "kein Controller für X Euro" trägt dann nicht')
    meist_alle = max(alle, key=lambda r: r['count'])
    if meist_alle['slug'] != best(sle)['slug']:
        f.append('Sleeves: das meistbewertete Produkt des Sortiments ist nicht mehr '
                 f'das bestbewertete Sleeve-Set, sondern {meist_alle["slug"]}')
    if best(sle) is not max(sle, key=lambda r: r['count']):
        f.append('Sleeves: das bestbewertete Set ist nicht mehr auch das meistbewertete')
    pro = {r['slug']: r['preis'] / stueckzahl(r) for r in sle if stueckzahl(r)}
    if len(pro) != len(sle):
        f.append('Sleeves: ein Set hat keine Stückzahl mehr, der Preis pro Hülse '
                 'ist dann nicht berechenbar')
    else:
        if max(pro, key=pro.get) != best(sle)['slug']:
            f.append('Sleeves: das teuerste Set pro Hülse ist nicht mehr das '
                     'bestbewertete')
        if min(pro, key=pro.get) != schlechtest(sle)['slug']:
            f.append('Sleeves: das günstigste Set pro Hülse ist nicht mehr das '
                     'schlechtest bewertete')
    # Kein Gate mehr darauf, dass genau das Polyester-Set das schlechteste ist: Der
    # Material-Satz nennt seit Runde 5 beide Bewertungsspannen aus den Daten, statt
    # das schlechteste Set als "das Polyester-Set" auszugeben. Das Gate wuerde jetzt
    # nur noch eine korrekte Datenaenderung blockieren.
    # Kein Gate auf die Zahl der schwachen Sets: Der Satz nennt sie aus den Daten,
    # entfaellt bei null ganz und beugt Verb und Zahlwort selbst. Ein Gate haette hier
    # nur die naechste Bewertungsaenderung blockiert.

    # Trigger-Seite
    if teuerst(tri) is not schlechtest(tri):
        f.append('Trigger: das teuerste Set ist nicht mehr das schlechtest bewertete')
    if 'Lüfter' not in ' '.join(v for _k, v in best(tri)['specs']):
        f.append('Trigger: der bestbewertete bringt keinen Lüfter mehr mit')
    weg = nicht_kaufbar(tri)
    if len(weg) > 1:
        f.append(f'Trigger: {len(weg)} Sets sind nicht kaufbar, der Text nennt nur eins')
    # Die Preisspanne beginnt bei einem Set, das man nicht kaufen kann. Das steht so
    # im Satz ("das günstigste davon") und muss deshalb auch so bleiben: Sonst liest
    # die Seite "ab 9 Euro" und verschweigt, dass es diese neun Euro nicht gibt.
    if weg and weg[0] is not guenstigst(tri):
        f.append('Trigger: das nicht kaufbare Set ist nicht mehr das günstigste, der '
                 'Satz "das günstigste davon ist derzeit nicht kaufbar" trägt nicht')
    # Ebenso bei den Triggern: der Absatz steht unter Bedingung und beugt sich selbst.
    vier = [r for r in tri if ausloeser(r) == 4]
    zwei = [r for r in tri if ausloeser(r) == 2]
    if len(vier) + len(zwei) != len(tri):
        f.append('Trigger: nicht jedes Set hat zwei oder vier Auslöser in den Specs')
    if len(vier) <= len(zwei):
        f.append('Trigger: vier Auslöser sind nicht mehr die Regel im Sortiment')

    # Trigger: Die Grafik zeigt jedes Set, das eine Handydicke nennt, das Tablet-Set steht
    # darunter. Ein Schweigen im Datenkern ist keine Zusage (Pruefbericht 01.11., Blocker 3).
    handy, tablet, ohne = handydicken(tri)
    if len(handy) + len(tablet) + len(ohne) != len(tri):
        f.append('Trigger: die Dicken-Zuordnung deckt nicht mehr alle Sets ab')
    # Keine Gates auf die Mengenstaerken: Substantiv und Verb kommen aus `mz_dativ()` und
    # `vb()`, und fehlende Mengen lassen ihren Satzteil weg (Pruefbericht 01.11., Blocker 1).
    # Fehlt einem Set jede Dicken-Angabe, bricht `dicken_grafik()` ab.

    # Trigger: "fuenf uebertragen passiv, zwei haben einen Akku"
    pas = passiv(tri)
    rest_tri = [r for r in tri if r not in pas]
    if {r['slug'] for r in rest_tri} != {best(tri)['slug'], teuerst(tri)['slug']}:
        f.append(f'Trigger: die beiden Sets mit eigener Technik sind nicht mehr das '
                 f'bestbewertete und das teuerste, sondern '
                 f'{[r["slug"] for r in rest_tri]}')
    if pd.spec(teuerst(tri)['p'], 'Strom') != 'linke Hälfte mit Akku':
        f.append('Trigger: beim teuersten Set steht der Akku der linken Hälfte nicht mehr in '
                 'den Daten, die Antwort zu Bluetooth und Akku trägt nicht')
    if 'Powerbank' not in best(tri)['claim'] or 'Akku' not in spec_of(best(tri), 'Extra'):
        f.append('Trigger: das bestbewertete Set lädt laut Datenkern kein Handy mehr')

    # Sleeves: der Text nennt jetzt den Zweitplatzierten mit Zahl
    rang = sorted(alle, key=lambda r: -r['count'])
    if rang[0]['slug'] != best(sle)['slug']:
        f.append('Sleeves: der Spitzenreiter nach Bewertungszahl ist nicht mehr das '
                 'bestbewertete Sleeve-Set')
    if rang[1]['count'] >= rang[0]['count']:
        f.append('Sleeves: Platz eins und zwei nach Bewertungszahl sind gleichauf')

    # Hub
    umgekehrt = [k for k, rows in alles.items() if teuerst(rows) is schlechtest(rows)]
    if set(umgekehrt) != {'kuehler', 'trigger'}:
        f.append(f'Hub: die Preis-Umkehr gilt nicht mehr für Kühler und Trigger, '
                 f'sondern für {umgekehrt}')
    if teuerst(sle) is not best(sle):
        f.append('Hub: bei den Finger Sleeves zahlt sich der höhere Preis nicht mehr aus')

    if f:
        raise SystemExit('AUSSAGEN-GATE: Der Text behauptet etwas, das die Daten nicht '
                         'mehr hergeben:\n   ' + '\n   '.join(f))


# ---------------------------------------------------------------- Anwendung

class Lookup:
    def __init__(self, products):
        self.alle = [zeile(p) for p in products]
        self._by = {r['slug']: r for r in self.alle}

    def __call__(self, slug):
        if slug not in self._by:
            raise SystemExit(f'FEHLER: Produkt "{slug}" fehlt in products.json')
        return self._by[slug]['p']


def block_fuer(key, alles, L, html, canonical):
    """Der komplette Marker-Block einer Seite."""
    if key == 'hub':
        prosa = (
            '  <section class="section"><div class="container zub-ext" style="max-width:820px">\n'
            '    <h2>Welches Zubehör lohnt sich fürs Handy-Gaming?</h2>\n'
            + hub_text(alles, L) +
            '    <h3>Die drei Kategorien im Überblick</h3>\n'
            + kategorie_tabelle(alles) +
            '  </div></section>\n')
        faq = faq_block(faqs_hub(alles, L), 'Häufige Fragen zu Gaming-Zubehör', 'zub-ext')
        itemlist = None
        # Der Hub spricht ueber alle drei Kategorien, also sind alle 14 Artikel seine
        # Datenbasis. Als `extra` gefuehrt waeren sie es auch gewesen, aber dann haette
        # das Drift-Gate die Anzahlen in der Kategorietabelle (3, 4, 7) nur zufaellig
        # durchgelassen -- ueber Ziffern aus Spec-Strings wie "4 (L1R1/L2R2)".
        rows, extra = [r for _rows in alles.values() for r in _rows], []
    else:
        rows = alles[key]
        k = KATEGORIEN[key]
        if key == 'kuehler':
            txt, faqs = kuehler_text(rows, L), faqs_kuehler(rows, L)
            h2 = 'Handy-Kühler kaufen: Darauf kommt es an'
            # "Typ" sagte dreimal Peltier. Wie der Kuehler haelt, unterscheidet sie wirklich.
            spalte, wert = 'Hält per', lambda r: spec_of(r, 'Montage')
            # Der Text nennt den AK77 als einzige Kuehlung mit Akku: seine Zahlen
            # muessen deshalb im Drift-Gate erlaubt sein.
            extra = [L_zeile(L, 'ozkak-trigger-set')]
        elif key == 'finger-sleeves':
            txt = sleeves_text(rows, L, L.alle)
            faqs = faqs_sleeves(rows, L, L.alle)
            h2 = 'Finger Sleeves kaufen: Darauf kommt es an'
            spalte, wert = 'Material · Set', \
                lambda r: f'{spec_of(r, "Material")} · {spec_of(r, "Set")}'
            extra = [teuerst(L.alle), sorted(L.alle, key=lambda r: -r['count'])[1]]
        else:
            txt, faqs = trigger_text(rows, L), faqs_trigger(rows, L)
            h2 = 'Trigger-Aufsätze kaufen: Darauf kommt es an'
            spalte, wert = 'Auslöser', lambda r: spec_of(r, 'Auslöser') or spec_of(r, 'Buttons') \
                or spec_of(r, 'Trigger')
            extra = []
        prosa = (
            '  <section class="section"><div class="container zub-ext" style="max-width:820px">\n'
            + (kuehler_messwerte() if key == 'kuehler' else '') +
            f'    <h2>{h2}</h2>\n' + txt +
            f'    <h3>{gross(anteil(len(rows), len(rows), k["plural"]))} im Vergleich</h3>\n'
            + tabelle(rows, spalte, wert) +
            '  </div></section>\n')
        faq = faq_block(faqs, f'Häufige Fragen zu {k["dativ"]}', 'zub-ext')
        itemlist = itemlist_schema(html, rows, k['listenname'], canonical)

    inhalt = prosa + faq
    schemas = ''
    if itemlist:
        schemas += f'<script type="application/ld+json">\n{itemlist}\n</script>\n'
    schemas += f'<script type="application/ld+json">\n{faqpage_schema(inhalt)}\n</script>\n'
    return f'{START}\n{inhalt}{schemas}{END}\n', rows, extra


def L_zeile(L, slug):
    return next(r for r in L.alle if r['slug'] == slug)


def apply_to_file(path, key, alles, L):
    with open(path, encoding='utf-8') as f:
        original = f.read()
    html = original

    # 1. Alten Block entfernen (Idempotenz). Das nachgestellte \n gehoert zum
    #    Einfuegemuster und muss mit weg, sonst waechst die Datei bei jedem Lauf.
    html = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', html, flags=re.S)
    html = re.sub(re.escape(CSS_START) + r'.*?' + re.escape(CSS_END) + r'\n?', '', html, flags=re.S)
    html = re.sub(re.escape(WAHL_START) + r'.*?' + re.escape(WAHL_END) + r'\n?', '', html, flags=re.S)

    # 1b. Produktkarten der Kategorie. Steht vor Schritt 3, weil die ItemList die Reihenfolge der
    #     sichtbaren Karten uebernimmt.
    if key != 'hub':
        html = karten_setzen(html, alles[key], key, os.path.relpath(path, ROOT))
    if key == 'trigger':
        html = triggerwahl.setze(html, [r['p'] for r in alles[key]], os.path.relpath(path, ROOT))

    # 2. Seiten-CSS vor </head>
    if '</head>' not in html:
        raise SystemExit(f'FEHLER: kein </head> in {path}')
    html = html.replace('</head>', CSS + '\n</head>', 1)

    # 3. Block vor </main>. Die vier Seiten enden unterschiedlich eingerueckt, der
    #    Anker ist deshalb </main> selbst und nicht die Zeile davor.
    if '</main>' not in html:
        raise SystemExit(f'FEHLER: kein </main> in {path}')
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if not canonical:
        raise SystemExit(f'FEHLER: kein canonical in {path}')
    block, rows, extra = block_fuer(key, alles, L, html, canonical.group(1))
    html = html.replace('</main>', (wahl_block(alles, L) if key == 'hub' else '') + block + '</main>', 1)

    # 4. Selbstkontrolle am ENDSTAND, nicht an den Bausteinen. Die Markup-Pruefung
    #    an der Vorstufe zu haengen hat am 06.10. zwei Fehlalarme erzeugt.
    assert html.count(START) == 1 and html.count(END) == 1, 'Block nicht genau einmal da'
    assert html.count(CSS_START) == 1 and html.count(CSS_END) == 1, 'CSS nicht genau einmal da'
    erzeugt = re.search(re.escape(START) + r'(.*?)' + re.escape(END), html, re.S).group(1)

    # Jede Klasse im erzeugten Markup braucht eine Regel — hier oder global.
    for klasse in sorted({c for attr in re.findall(r'class="([^"]+)"', erzeugt)
                          for c in attr.split()}):
        if klasse in GLOBAL_KLASSEN:
            continue
        assert f'.{klasse}' in CSS, f'CSS-Regel fehlt fuer .{klasse}'

    n_details = erzeugt.count('<details class="faq-item">')
    n_fragen = erzeugt.count('"@type": "Question"')
    assert n_details == n_fragen, f'FAQ-Drift: {n_details} sichtbar, {n_fragen} im Schema'
    bloecke = [(START, END), (WAHL_START, WAHL_END), (triggerwahl.START, triggerwahl.ENDE)]
    for a, b in bloecke:
        for text in re.findall(re.escape(a) + r'(.*?)' + re.escape(b), html, re.S):
            assert '—' not in text, f'Em-Dash im erzeugten Text zwischen {a} und {b} (verboten laut CLAUDE.md)'

    check_numbers(erzeugt, rows, extra, os.path.relpath(path, ROOT), len(L.alle))
    return original, html


def main():
    check = '--check' in sys.argv
    products = load_products()
    L = Lookup(products)
    alles = {k: rows_of(products, k) for k in KATEGORIEN}
    check_claims(alles, L)

    ziele = [(os.path.join(ROOT, v['datei']), k) for k, v in KATEGORIEN.items()]
    ziele.append((os.path.join(ROOT, HUB), 'hub'))

    geaendert = []
    for path, key in ziele:
        if not os.path.exists(path):
            raise SystemExit(f'FEHLER: {path} fehlt')
        original, html = apply_to_file(path, key, alles, L)
        rel = os.path.relpath(path, ROOT)
        if html != original:
            geaendert.append(rel)
            if not check:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(html)
        woerter = len(strip_tags(re.search(r'<main>(.*)</main>', html, re.S).group(1)).split())
        print(f'  {rel:<34} {woerter:>4} Wörter · '
              f'{html.count(chr(60) + "details class=" + chr(34) + "faq-item")} FAQs · '
              f'{"geändert" if html != original else "unverändert"}')

    if check:
        print(f'\n[--check] {len(geaendert)} Datei(en) wären geändert worden: '
              f'{", ".join(geaendert) or "keine"}')
    else:
        print(f'\n{len(geaendert)} Zubehör-Seite(n) geschrieben: '
              f'{", ".join(geaendert) or "keine"}')
    # Bis zum 21.12.2026 stand hier `return 0`, auch wenn --check Abweichungen fand.
    return 1 if (check and geaendert) else 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Die große Produktkarte: eine Vorlage für jede Seite (23.12.2026).

Vorher gab es die Karte fünfmal: in gen_hubs.py, in gen_bestenliste.py, dreimal in JavaScript (hub-render.js, produkte.js,
finder.js), dazu von Hand auf neun Seiten. Das Foto kam überall erst mit JavaScript. Die Sterne standen klein zwischen den Merkmalen
oder fehlten. Ein Modell mit 3,5 Sternen trug auf den Übersichten denselben Knopf „Kaufen" wie unsere erste Wahl.

Jetzt baut nur dieses Modul Karten. Im Browser baut keiner mehr eine: produkte.js filtert und sortiert die Karten, die auf der Seite
stehen, finder.js nimmt sie sich von dort. Geschrieben werden sie von den Generatoren der Übersichten und Listen, auf allen anderen
Seiten von sync_product_values.py. Geprüft wird von verify.py: die Funktionen …_befunde() unten, dazu der Zeichenvergleich in
`sync_product_values.py --audit`.

WOHER DIE ANGABEN KOMMEN
  Foto, Name, Satz, Preis, Lieferstatus   products.json
  Sterne                                  Merkmal `Bew.`, immer mit der Zahl der Bewertungen
  Läuft mit                               kompat.py, dieselbe Antwort wie auf der Produktseite
  Merkmale                                die ersten drei aus MERKMALE, die der Datenkern zu dem Produkt kennt
  Nicht für                               was der Händler ausschließt, ganz. Der Finder nannte den abxylute S8 „Bester Match" für Android und
                                          verschwieg das Galaxy S25 Ultra (30.12.2026)
  Schild                                  von der Seite. Unter 3,8 Sternen steht immer „Keine Empfehlung" (§A6)
  Knopf                                   „Kaufen →" nur, wenn das Modell lieferbar ist und mindestens 3,8 Sterne hat. Dieselbe
                                          Regel gilt für den Knopf auf der Produktseite (knopf())

WAS EINE SEITE SELBST BESTIMMT (schlitze())
  Rang der Überschrift, Rahmen (`featured`), Schild, die Plus-Minus-Zeilen. Alles andere kommt aus dem Datenkern.
"""
import json
import re
from html import unescape

from fotokarte import esc, foto, ziel
from kompat import ausschluss, laeuft_mit
from produktdaten import (A6_SCHWELLE, anzahl_text, bewertung, detail_label, liste, preis_zahl, spec_paare, sterne_text, stock,
                          stock_klasse, stock_label, text)

KAUFEN = 'Kaufen →'
ANSEHEN = 'Zu Amazon'
KEINE = '<span class="pcard-badge badge-keine">Keine Empfehlung</span>'
ANZAHL = 3
MERKMALE = {
    'controller': ('Am Handy', 'Verb.', 'Sticks', 'Handylänge', 'Trigger', 'Gew.', 'Extra', 'Akku', 'Multi', 'Bauform', 'App'),
    'finger-sleeves': ('Material', 'Set', 'Größe'),
    'kuehler': ('Montage', 'Anschluss', 'Für'),
    'trigger': ('Auslöser', 'Buttons', 'Trigger', 'Für', 'Breite', 'Displaygröße', 'Typ'),
}
# Der Datenkern kürzt ab, die Karte schreibt aus.
NAMEN = {'Verb.': 'Anschluss', 'Gew.': 'Gewicht', 'Multi': 'Geräte', 'Am Handy': 'Am Handy per'}


def gruppe(p):
    return 'controller' if text(p, 'type') == 'controller' else text(p, 'platform')


def merkmale(p):
    """[(Name, Wert)], wie sie auf der Karte stehen. `Bew.` fehlt: Die Sterne haben eine eigene Zeile."""
    werte = {k: v for k, v in spec_paare(p) if v.strip()}
    aus = [('Läuft mit', laeuft_mit(p))] if laeuft_mit(p) else []
    return aus + [(NAMEN.get(k, k), werte[k]) for k in MERKMALE.get(gruppe(p), ()) if k in werte][:ANZAHL]


def empfehlbar(p):
    """Ab 3,8 Sternen (§A6). Ohne belegte Bewertung empfehlen wir nichts."""
    wert, _ = bewertung(p)
    return wert is not None and wert >= A6_SCHWELLE


def kaufbar(p):
    return empfehlbar(p) and stock(p) == 'ja'


def knopf(p):
    """Der Text auf dem großen Knopf einer Produktseite. Dieselbe Regel wie auf der Karte."""
    return KAUFEN if kaufbar(p) else f'{ANSEHEN} →'


def sterne_zeile(p):
    wert, anzahl = bewertung(p)
    if wert is None:
        return ''
    return (f'<p class="pcard-sterne"><span class="sterne" role="img" aria-label="{sterne_text(wert)} von 5 Sternen" '
            f'style="--s:{wert * 20:.0f}%"></span><strong>{sterne_text(wert)}</strong> <span>({anzahl_text(anzahl)} '
            f'{"Bewertung" if anzahl == 1 else "Bewertungen"})</span></p>')


def geht_mit(p):
    """Die Kategorien, unter denen ein Filter das Produkt findet."""
    return liste(p, 'worksOn') or [text(p, 'platform')]


def arten(p):
    """Wonach /produkte/ den Typ filtert: Controller, oder Zubehör samt seiner Art."""
    return ['controller'] if gruppe(p) == 'controller' else [text(p, 'type'), gruppe(p)]


def karte(p, ebene='h2', klasse='', schild='', zusatz='', sofort=False):
    """Eine Karte. `schild` und `zusatz` sind fertiges Markup der Seite."""
    slug, marke, satz, preis = text(p, 'slug'), text(p, 'brand').strip(), text(p, 'claim'), preis_zahl(p)
    zeilen = [
        f'<article class="pcard{" " + klasse if klasse else ""}" data-product="{esc(slug)}" data-typ="{esc(" ".join(arten(p)))}" '
        f'data-geht="{esc(" ".join(map(str, geht_mit(p))))}" data-marke="{esc(marke)}"'
        + (f' data-preis="{preis:g}"' if preis is not None else '') + '>',
        f'  <div class="pcard-img">{schild if empfehlbar(p) else KEINE}{foto(p, sofort)}</div>',
        '  <div class="pcard-body">',
        f'    <div class="pcard-brand">{esc(marke)}</div>' if marke else '',
        f'    <{ebene} class="pcard-name">{esc(text(p, "name"))}</{ebene}>',
        '    ' + sterne_zeile(p),
        f'    <p class="pcard-claim">{esc(satz)}</p>' if satz else '',
        '    <div class="pcard-specs">' + ''.join(f'<span class="spec-tag"><span class="k">{esc(k)}</span> {esc(v)}</span>'
                                                  for k, v in merkmale(p)) + '</div>',
        f'    <p class="pcard-nicht"><b>Nicht für:</b> {esc(ausschluss(p))}</p>' if ausschluss(p) else '',
        '    ' + zusatz,
        '    <div class="pcard-foot">',
        f'      <div class="price-row"><span class="price">{esc(text(p, "price"))}</span>'
        f'<span class="{stock_klasse(p)}">{esc(stock_label(p))}</span></div>',
        f'      <div class="pcard-actions"><a href="{esc(ziel(p))}" class="btn-detail">{esc(detail_label(ziel(p)))}</a>'
        f'<a class="btn-amazon{"" if kaufbar(p) else " leise"}" data-asin="{esc(text(p, "asin"))}" data-product="{esc(slug)}" '
        f'href="#">{KAUFEN if kaufbar(p) else ANSEHEN}</a></div>',
        '      <p class="pcard-affi">Affiliate-Link zu Amazon</p>',
        '    </div>',
        '  </div>',
        '</article>']
    return '\n'.join(z for z in zeilen if z.strip())


# ---------------------------------------------------------------- Reihenfolge
def reihenfolge(produkte, bestenliste=()):
    """Zuerst die Plätze unserer Bestenliste, dann nach Sternen, bei Gleichstand nach der Zahl der Bewertungen.

    Was es gerade nicht regulär gibt, steht hinter allem Lieferbaren, und was unter 3,8 Sternen liegt, ganz am Ende. Das gilt auch
    für einen Platz aus der Bestenliste."""
    platz = {slug: i for i, slug in enumerate(bestenliste)}

    def schluessel(p):
        wert, anzahl = bewertung(p)
        return (not empfehlbar(p), stock(p) != 'ja', platz.get(text(p, 'slug'), len(platz)), -(wert or 0), -(anzahl or 0),
                preis_zahl(p) or 0, text(p, 'slug'))
    return sorted(produkte, key=schluessel)


# ---------------------------------------------------------------- Karten auf fertigen Seiten
_KARTE = re.compile(r'<article\b[^>]*\bclass="(pcard(?:\s[^"]*)?)"[^>]*>.*?</article>', re.S)
_SCHILD = re.compile(r'<span class="pcard-badge[^"]*">.*?</span>', re.S)
_ZUSATZ = re.compile(r'<div class="pros-cons">(?:\s*<div class="(?:pro|con)">.*?</div>)*\s*</div>', re.S)


def karten(html):
    """Alle Karten einer Seite als (Slug oder '', Anfang, Ende, Markup)."""
    for m in _KARTE.finditer(html):
        slug = re.search(r'\bdata-product="([^"]*)"', m.group(0))
        yield (slug.group(1) if slug else ''), m.start(), m.end(), m.group(0)


def schlitze(markup):
    """Was die Seite an ihrer Karte selbst bestimmt."""
    ebene = re.search(r'<(h[2-6])\b[^>]*\bclass="pcard-name"', markup)
    schild, zusatz = _SCHILD.search(markup), _ZUSATZ.search(markup)
    schild = schild.group(0) if schild else ''
    return dict(ebene=ebene.group(1) if ebene else 'h2',
                klasse=' '.join(_KARTE.match(markup).group(1).split()[1:]),
                schild='' if schild == KEINE else schild,
                zusatz=re.sub(r'\s*\n\s*', '', zusatz.group(0)) if zusatz else '')


def glatt(markup):
    """Zum Vergleichen: Einrückung und Zeilenumbrüche zwischen den Tags zählen nicht."""
    return re.sub(r'\s+', ' ', re.sub(r'>\s+<', '><', markup)).strip()


def soll(p, markup):
    """Die Karte, wie sie an dieser Stelle stehen müsste."""
    return karte(p, **schlitze(markup))


def nachziehen(html, nach_slug):
    """Jede Karte der Seite auf den Stand des Datenkerns bringen. Gibt (html, geänderte Slugs) zurück."""
    geaendert = []
    for slug, a, e, markup in reversed(list(karten(html))):
        if slug in nach_slug:
            neu = soll(nach_slug[slug], markup)
            if glatt(neu) != glatt(markup):
                html = html[:a] + neu + html[e:]
                geaendert.append(slug)
    return html, geaendert[::-1]


# ---------------------------------------------------------------- Prüfen
# Seite -> Zahl der Karten ohne Produkt im Datenkern. Bis zum 29.12.2026 stand hier /gaming-phones/ mit dem ROG Phone 9 Pro.
OHNE_PRODUKT = {}
_AUFFORDERUNG = re.compile(r'(?i)\b(?:kauf|bestell|jetzt\b|sicher|hol|schnapp|greif)')


def _sichtbar(markup):
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', markup))).strip()


def kopf_befunde(datei, html, produkte):
    """Eine Produktseite unter /produkte/ nennt den Ausschluss des Händlers im Seitenkopf, vor dem ersten Kaufknopf."""
    for p in produkte:
        raus = next((str(w).strip() for k, w in spec_paare(p) if k == 'Nicht für'), '')
        if datei != text(p, 'detail').strip('/') + '/index.html' or not datei.startswith('produkte/') or not raus:
            continue
        kopf = re.sub(r'<!--.*?-->', '', html, flags=re.S).split('<aside class="sticky-cta"')[0]
        zeile = _sichtbar((re.search(r'<p class="hero-nicht">(.*?)</p>', kopf, re.S) or ['', ''])[1])
        fehlt = [g for g in [x.strip() for x in raus.split(',')][:2] if g not in zeile]
        if fehlt or not zeile.startswith('Nicht für:'):
            yield f'{datei}: Der Seitenkopf sagt nicht, dass das Angebot {" und ".join(fehlt) or raus} ausschließt. Fix: python3 scripts/gen_pages.py --regen'


def karten_befunde(datei, html, nach_slug):
    """Was an den Karten einer Seite nicht stimmt. Liest die fertige Seite und rechnet selbst nach: Bestätigt die Prüfung nur die Vorlage oben,
    bestätigt sie auch deren Fehler."""
    fremd = 0
    for slug, _a, _e, k in karten(html):
        p = nach_slug.get(slug)
        if p is None:
            fremd += 1
            continue
        wo = f'{datei}: Karte {slug}'
        wert, anzahl = bewertung(p)
        schwach = wert is None or wert < A6_SCHWELLE
        zu_haben = stock(p) == 'ja' and not schwach
        lesbar = _sichtbar(k)
        bild = re.search(r'<div class="pcard-img">.*?<img class="karten-foto" src="(https://m\.media-amazon\.com/images/I/([^"._]+)[^"]*)"', k, re.S)
        eigen = re.search(r'/images/I/([^"._]+)', text(p, 'img'))
        if eigen and not bild:
            yield f'{wo} hat kein Foto im HTML (§A2)'
        elif eigen and bild.group(2) != eigen.group(1):
            yield f'{wo} zeigt das Foto {bild.group(2)}, im Datenkern steht {eigen.group(1)}'
        if 'data-img=' in k:
            yield f'{wo} trägt noch data-img. Das Foto steht fest im HTML'
        name = re.search(r'<h[2-6]\b[^>]*class="pcard-name"[^>]*>(.*?)</h[2-6]>', k, re.S)
        if not name or _sichtbar(name.group(1)) != text(p, 'name').strip():
            yield f'{wo} heißt „{_sichtbar(name.group(1)) if name else ""}", im Datenkern „{text(p, "name")}"'
        preise = [_sichtbar(x) for x in re.findall(r'<span class="price">(.*?)</span>', k, re.S)]
        if preise != [re.sub(r'\s+', ' ', text(p, 'price')).strip()]:
            yield f'{wo} zeigt den Preis {" und ".join(preise) or "nicht"}, im Datenkern steht {text(p, "price")}'
        ziele = re.findall(r'<a href="([^"]*)" class="btn-detail">', k)
        if ziele != [text(p, 'detail')]:
            yield f'{wo} führt zu {" und ".join(ziele) or "keiner Seite"} statt zu {text(p, "detail")}'
        # Mit Grenzen: „4,0 (88" steckt auch in „4,0 (888 Bewertungen)"
        if wert is not None and not re.search(rf'(?<![\d,]){re.escape(sterne_text(wert))} ?\( ?{re.escape(anzahl_text(anzahl))} Bewertung(?:en)? ?\)', lesbar):
            yield f'{wo} zeigt nicht „{sterne_text(wert)} ({anzahl_text(anzahl)} …)"'
        balken = re.search(r'class="sterne"[^>]*style="--s:(\d+)%"', k)
        if wert is not None and (not balken or abs(int(balken.group(1)) - wert * 20) > 1):
            yield f'{wo} füllt den Sternbalken zu {balken.group(1) if balken else 0} %, {sterne_text(wert)} von 5 Sternen sind {wert * 20:.0f} %'
        # Das Wort steht hier noch einmal von Hand. Mit STOCK_LABEL verglichen, fiele ein Fehler in STOCK_LABEL nicht auf.
        if ('>Verfügbar</span>' in k, 'class="in-stock"' in k) != (stock(p) == 'ja',) * 2:
            yield f'{wo} nennt einen anderen Lieferstatus als der Datenkern (stock: {text(p, "stock")})'
        # „Läuft mit" von Hand nachgerechnet: Der Stecker im Griff entscheidet, welches iPhone passt.
        if text(p, 'type') == 'controller':
            felder, geht = dict(spec_paare(p)), liste(p, 'worksOn')
            verb = felder.get('Verb.', '')
            nur_usb = 'USB' in verb and 'BT' not in verb and 'Bluetooth' not in verb
            iphone = ('iPhone bis 14' if 'Lightning' in verb else 'iPhone ab 15' if nur_usb or felder.get('iPhone', '').strip() == '15+' else 'iPhone')
            mit = ', '.join(name for flagge, name in (('ios', iphone), ('android', 'Android'), ('tablet', 'kleine Tablets')) if flagge in geht)
            chip = re.search(r'<span class="k">Läuft mit</span>\s*([^<]*)</span>', k)
            if not chip or _sichtbar(chip.group(1)) != mit:
                yield f'{wo} sagt „Läuft mit {_sichtbar(chip.group(1)) if chip else "…"}", aus dem Datenkern folgt „{mit}"'
        raus = dict(spec_paare(p)).get('Nicht für', '').strip()
        steht = re.search(r'<p class="pcard-nicht">(.*?)</p>', k, re.S)
        if (_sichtbar(steht.group(1)) if steht else '') != (f'Nicht für: {raus}' if raus else ''):
            yield f'{wo} sagt zum Ausschluss „{_sichtbar(steht.group(1)) if steht else ""}", laut Datenkern gilt: Nicht für „{raus}"'
        if schwach and 'Keine Empfehlung' not in lesbar:
            yield f'{wo} warnt nicht, obwohl das Modell unter {sterne_text(A6_SCHWELLE)} Sternen liegt (§A6)'
        if not zu_haben and 'Kaufen' in lesbar:
            yield f'{wo} sagt „Kaufen" zu einem Modell, das es nicht regulär gibt oder das wir nicht empfehlen'
        if zu_haben and 'Kaufen →' not in lesbar:
            yield f'{wo} hat keinen Knopf „Kaufen →"'
        if not re.search(r'</a></div>\s*<p class="pcard-affi">Affiliate-Link zu Amazon</p>', k):
            yield f'{wo} sagt unter den Knöpfen nicht, dass „{ANSEHEN if not zu_haben else KAUFEN}" ein Affiliate-Link ist (§C2)'
        if 'pcard-badge' in k and re.search(r'erste Wahl', lesbar) and not zu_haben:
            yield f'{wo} nennt ein Modell „erste Wahl", das es nicht regulär gibt'
    for tag in re.findall(r'<(?!article\b)(\w+)\b[^>]*\bclass="pcard[\s"]', html):
        yield f'{datei}: Eine Karte steht als <{tag} class="pcard">. Nur <article> wird gepflegt und geprüft'
    if fremd != OHNE_PRODUKT.get(datei, 0):
        yield f'{datei}: {fremd} Karten ohne Produkt im Datenkern, erwartet {OHNE_PRODUKT.get(datei, 0)}'


def knopf_befunde(datei, html, produkte):
    """Kein Link zu Amazon fordert zum Kauf eines Modells auf, das es nicht regulär gibt oder das wir nicht empfehlen, egal wo er steht.
    Und jede Produktseite hat einen Link zu ihrem Produkt."""
    nach_asin = {text(p, 'asin'): p for p in produkte}
    gesehen = set()
    for asin, inhalt in re.findall(r'<a\b[^>]*\bdata-asin="([^"]*)"[^>]*>(.*?)</a>', html, re.S):
        gesehen.add(asin)
        p = nach_asin.get(asin)
        if p is None:
            continue
        wert, _ = bewertung(p)
        if (stock(p) != 'ja' or wert is None or wert < A6_SCHWELLE) and _AUFFORDERUNG.search(_sichtbar(inhalt)):
            yield (f'{datei}: Der Knopf „{_sichtbar(inhalt)[:40]}" führt zu {text(p, "slug")}. Das gibt es nicht regulär, oder es liegt '
                   f'unter {sterne_text(A6_SCHWELLE)} Sternen (§A6). Er heißt „{ANSEHEN} →"')
    for p in produkte:
        if text(p, 'detail').strip('/') + '/index.html' == datei and text(p, 'asin') not in gesehen:
            yield f'{datei}: Kein Link führt zu {text(p, "slug")} bei Amazon'


def listen_befunde(datei, html, nach_slug):
    """Google liest die Karten als ItemList. Sie nennt dieselben Modelle in derselben Folge wie die Seite."""
    soll = [text(nach_slug[slug], 'detail') for slug, *_ in karten(html) if slug in nach_slug]
    for roh in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S) if soll else []:
        try:
            daten = json.loads(roh)
        except ValueError:                      # meldet verify.py an anderer Stelle
            continue
        knoten = daten if isinstance(daten, list) else daten.get('@graph', [daten])
        for liste_ld in (k for k in knoten if isinstance(k, dict) and k.get('@type') == 'ItemList'):
            glieder = [g for g in liste_ld.get('itemListElement') or [] if isinstance(g, dict)]
            ist = [re.sub(r'^https?://[^/]+', '', str(g.get('url') or g.get('item') or '')) for g in glieder]
            fehlt, fremd = [u for u in soll if u not in ist], [u for u in ist if u not in soll]
            if fehlt or fremd:
                yield (f'{datei}: Die ItemList für Google passt nicht zu den Karten. ' + ' '.join(
                    f'{was}: {", ".join(x)}.' for was, x in (('Es fehlt', fehlt), ('Nicht auf der Seite', fremd)) if x))
            elif ist != soll:
                yield f'{datei}: Die ItemList für Google führt die Modelle in anderer Folge als die Karten'


def skript_befunde(datei, js):
    """Kein Skript baut eine Karte: Die zweite Vorlage wäre die, die niemand mitpflegt."""
    teile = [teil for teil in ('pcard-specs', 'pcard-foot', 'pcard-sterne', 'spec-tag', 'price-row') if teil in js]
    # Auch eine Karte aus anderen Teilen beginnt mit dem Rahmen. Erlaubt ist nur der Ersatz im Finder (data-ersatz), den verify.py meldet, sobald er erscheint.
    if re.search(r'<article\b[^>]*\bclass=\\?["\']pcard["\'\s\\](?![^>]*data-ersatz)|\bclassName\s*=\s*["\'`]pcard["\'`\s]|classList\.add\(\s*["\'`]pcard["\'`]', js):
        teile.append('class="pcard"')
    for teil in teile:
        yield f'{datei} baut Produktkarten („{teil}"). Die Vorlage steht in scripts/produktkarte.py, Skripte nehmen die Karten der Seite'


def filter_befunde(js, produkte):
    """Kennt produkte.js jede Art, die auf einer Karte steht? Eine fehlende bekäme keinen Knopf im Filter."""
    block = re.search(r'\bTYPE_LABELS\s*=\s*\{(.*?)\}', js, re.S)
    kennt = set(re.findall(r"['\"]?([\w-]+)['\"]?\s*:\s*['\"]", block.group(1))) if block else set()
    for art in sorted({a for p in produkte for a in arten(p)} - kennt):
        yield f'assets/js/produkte.js: Der Filter kennt die Art „{art}" nicht (TYPE_LABELS)'

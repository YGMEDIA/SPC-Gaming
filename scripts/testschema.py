#!/usr/bin/env python3
"""Das Product-Schema der 13 Testseiten: was Google über den Controller und über unseren Test liest (§A4, seit 23.12.2026).

sync_testschema.py setzt es in die Seiten, verify.py ruft befunde() auf.

WOHER DIE WERTE KOMMEN
  Name, Marke, Bild, Preis, Verfügbarkeit                      assets/data/products.json
  Beschreibung                                                 die Direkt-Antwort auf der Seite
  Vorteile und Nachteile                                       die beiden Listen auf der Seite. Ein Link am Ende fällt weg, wenn davor ein Doppelpunkt oder ein
                                                               fertiger Satz steht
  wer getestet hat                                             die Zeile „Getestet von …" unter der Überschrift

WARUM UNTER `review` KEINE NOTE STEHT: Bis zum 23.12.2026 stand dort auf neun Seiten eine, als Note von smartphone-controller.com. Es war die Zahl von
Amazon. Google zeigt Vor- und Nachteile bei redaktionellen Tests, auch auf Deutsch, und das Beispiel in der Anleitung kommt ohne Note aus
(https://developers.google.com/search/docs/appearance/structured-data/product-snippet, gelesen am 23.12.2026).

NUR DIE TESTSEITEN: Die Seiten unter /produkte/ bekommen kein `review`. Diese Geräte haben wir nicht getestet.

WARUM DIE STERNE VON AMAZON FEHLEN: Bis zum 30.12.2026 standen sie auf allen 42 Produktseiten unter `aggregateRating`. Google will dort keine Bewertungen von anderen
Websites (https://developers.google.com/search/docs/appearance/structured-data/review-snippet). Auf den Seiten selbst stehen sie weiter, auf jeder mindestens einmal mit „Amazon" daneben.

Geprüft wird (befunde()):
  1. Jede Testseite trägt das Schema, das dieses Skript baut.
  2. Auf jeder Seite, aus dem fertigen HTML gelesen und ohne die Funktionen, die es bauen: `review` steht nur auf einer Testseite. Es nennt keine Note, und es nennt
     den Namen aus „Getestet von …". Seine Vor- und Nachteile sind die Punkte aus den Listen der Seite, alle und in derselben Reihenfolge, und von jeder Liste gibt
     es nur eine. Eine Rezension an anderer Stelle im JSON-LD, als eigener Knoten oder an einem anderen Typ, ist auf jeder Seite ein Fehler.
  3. Sterne oder ein Durchschnitt stehen auf keiner Seite in den unsichtbaren Daten, weder im JSON-LD noch in Mikrodaten.

Was das nicht sieht:
  * ob ein Vorteil stimmt. Verglichen werden nur Seite und Schema
  * eine Rezension ohne Sterne in Mikrodaten (itemprop) statt in JSON-LD. Heute trägt keine Seite welche
  * ob Google die Angaben zeigt

Aufruf: python3 scripts/testschema.py    druckt Befunde, Exit 1 bei Fehlern"""
import glob
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fotokarte import voller_name
from produktdaten import STOCK_SCHEMA, preis_zahl, stock
from schema_util import typen_von

DOMAIN = 'https://smartphone-controller.com'
_LD = re.compile(r'(?si)<script\b[^>]*application/ld\+json[^>]*>(.*?)</script>')


def testseiten(wurzel='.'):
    """{Seite: Gerät} für jeden Controller, dessen Produktseite unter /controller/ liegt."""
    with open(os.path.join(wurzel, 'assets', 'data', 'products.json'), encoding='utf-8') as f:
        return {p['detail'].strip('/') + '/index.html': p for p in json.load(f) if p['detail'].startswith('/controller/')}


def _text(stueck):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\b[^>]*>', ' ', stueck)))).strip()


def _punkte(seite, art):
    for punkt in re.findall(rf'''(?s)<li class=["']{art}-item["']>(.*?)</li>''', seite):
        punkt = re.sub(r'(?s)(?::|(?<=[.!?]))\s*<a [^>]*>[^<]*</a>\s*$', '', punkt)
        yield re.sub(r'^[✓✗]\s*', '', _text(punkt))


def product(seite, p):
    """Der Product-Knoten. ValueError, wenn der Seite etwas fehlt, das hinein muss. Was auskommentiert ist, zählt nicht."""
    seite = re.sub(r'(?s)<!--.*?-->', '', seite)
    von = re.search(r'Getestet von\s*<a href="(/[^"]*)">([^<]+)</a>', seite)
    antwort = re.search(r'(?s)<div class="vb-text">(.*?)</div>', seite)
    vor, nach = list(_punkte(seite, 'pro')), list(_punkte(seite, 'con'))
    fehlt = [name for name, da in (('„Getestet von …"', von), ('die Direkt-Antwort', antwort), ('die Vorteile', vor), ('die Nachteile', nach),
                                   ('ein lesbarer Preis', preis_zahl(p)), ('ein gültiger Bestand', stock(p) in STOCK_SCHEMA)) if not da]
    if fehlt:
        raise ValueError(f'{p["slug"]}: Für das Schema fehlt {", ".join(fehlt)}')
    liste = lambda punkte: {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n, 'name': x} for n, x in enumerate(punkte, 1)]}
    return {'@type': 'Product', 'name': voller_name(p), 'image': [p['img']], 'description': _text(antwort.group(1)), 'brand': {'@type': 'Brand', 'name': p['brand']},
            'offers': {'@type': 'Offer', 'price': str(preis_zahl(p)), 'priceCurrency': 'EUR', 'availability': STOCK_SCHEMA[stock(p)], 'url': DOMAIN + p['detail']},
            'review': {'@type': 'Review', 'author': {'@type': 'Person', 'name': von.group(2), 'url': DOMAIN + von.group(1)}, 'positiveNotes': liste(vor), 'negativeNotes': liste(nach)}}


def setze(seite, p):
    """Tauscht den einen Product-Knoten der Seite aus. Was sonst im selben Block steht, bleibt Zeichen für Zeichen."""
    stellen = []
    for block in _LD.finditer(seite):
        for klammer in re.finditer(r'\{', block.group(1)):
            try:
                knoten, laenge = json.JSONDecoder().raw_decode(block.group(1)[klammer.start():])
            except ValueError:
                continue
            if 'Product' in typen_von(knoten):
                a = block.start(1) + klammer.start()
                stellen.append((a, a + laenge, knoten))
                break
    if len(stellen) != 1:
        raise ValueError(f'{p["slug"]}: {len(stellen)} Product-Schemas auf der Testseite, erwartet ist eins')
    a, b, alt = stellen[0]
    kontext = {'@context': alt['@context']} if '@context' in alt else {}
    return seite[:a] + json.dumps({**kontext, **product(seite, p)}, ensure_ascii=False) + seite[b:]


class _Leser(HTMLParser):
    """Liest die Punkte beider Listen und die Zeile „Getestet von …" aus dem fertigen HTML."""

    def __init__(self, seite):
        super().__init__()
        self.punkte, self.von, self.offen, self.link = {'pro': [], 'con': []}, '', None, False
        self.ul, self.listen = 0, {'pro': set(), 'con': set()}
        self.feed(seite)

    def handle_starttag(self, tag, attrs):
        klassen = (dict(attrs).get('class') or '').split()
        self.ul += tag == 'ul'
        if tag == 'li':
            self.offen = next((art for art in self.punkte if art + '-item' in klassen), None)
            if self.offen:
                self.punkte[self.offen].append(['', ''])
                self.listen[self.offen].add(self.ul)
        elif 'article-byline' in klassen:
            self.offen = 'von'
        elif tag == 'br' and self.offen in self.punkte:
            self.punkte[self.offen][-1][0] += ' '
        self.link = tag == 'a'

    def handle_endtag(self, tag):
        if tag in ('li', 'div', 'p'):
            self.offen = None

    def handle_data(self, text):
        if self.offen == 'von':
            self.von += text
        elif self.offen:
            punkt = self.punkte[self.offen][-1]
            punkt[0] += text
            if self.link:
                punkt[1] = text
        self.link = False


def _knoten(o):
    if isinstance(o, dict):
        yield o
    for kind in o.values() if isinstance(o, dict) else o if isinstance(o, list) else ():
        yield from _knoten(kind)


_STERNE = ('aggregateRating', 'AggregateRating')
_MIKRO = re.compile(r'''(?i)\b(?:item(?:prop|type)|property|typeof)\s*=\s*["']?[^"'>]*(?:aggregateRating|ratingValue|reviewCount|ratingCount)''')


def seiten_fehler(datei, seite, test):
    """Was an `review` und an fremden Sternen einer fertigen Seite nicht stimmt. `test`: Ist es eine unserer Testseiten?"""
    reviews, fremd, sterne = [], False, bool(_MIKRO.search(seite))
    for block in _LD.findall(seite):
        sterne |= bool(re.search(r'(?i)aggregateRating"\s*:', block))         # auch wenn der Block kaputt ist
        try:
            knoten = list(_knoten(json.loads(block)))
        except ValueError:
            continue
        sterne |= any(name in k or name in typen_von(k) for k in knoten for name in _STERNE)
        hier = [k['review'] for k in knoten if 'Product' in typen_von(k) and 'review' in k]
        reviews += hier
        fremd |= any('Product' not in typen_von(k) and ('review' in k or any(t.endswith('Review') for t in typen_von(k))) and not any(k is r for r in hier) for k in knoten)
    if sterne:
        yield f'{datei}: In den unsichtbaren Daten steht ein Durchschnitt aus Bewertungen (`aggregateRating`). Unsere Zahlen stammen von Amazon, Google will dort keine fremden'
    if fremd:
        yield f'{datei}: Im Schema steht eine Rezension, die nicht als `review` an einem Product hängt. Unser Test steht nur dort, eine fremde gar nicht'
    if len(reviews) != test or (test and not isinstance(reviews[0], dict)):
        yield f'{datei}: {len(reviews)} Product-Schemas mit `review`, ' + ('genau eins gehört auf eine Testseite' if test else 'die Seite ist aber keiner unserer Tests')
    if not test or not reviews or not isinstance(reviews[0], dict):
        return
    review, leser = reviews[0], _Leser(seite)
    if 'reviewRating' in review:
        yield f'{datei}: Im Schema steht unter `review` eine Note. Die Sterne von Amazon sind nicht unsere, und eine eigene Note gehört dort nicht hin'
    name = (review.get('author') or {}).get('name') or ''
    if not re.search(rf'Getestet von {re.escape(name)} ·', re.sub(r'\s+', ' ', leser.von)):
        yield f'{datei}: Im Schema hat „{name}" getestet, auf der Seite steht „{leser.von.strip()[:60]}"'
    for art, feld, wort in (('pro', 'positiveNotes', 'Vorteile'), ('con', 'negativeNotes', 'Nachteile')):
        if len(leser.listen[art]) > 1:
            yield f'{datei}: {len(leser.listen[art])} Listen mit {wort}n auf der Seite. Im Schema landen die Punkte aller Listen, auch die eines anderen Geräts'
        ist = [x.get('name') for x in (review.get(feld) or {}).get('itemListElement') or []]
        soll = []
        for ganz, letzter_link in leser.punkte[art]:
            ganz, letzter_link = (re.sub(r'\s+', ' ', x).strip() for x in (ganz, letzter_link))
            ganz = ganz.lstrip('✓✗ ')
            ohne = ganz[:-len(letzter_link)].strip() if letzter_link and ganz.endswith(letzter_link) else ganz
            soll.append(ohne.rstrip(':') if ohne != ganz and ohne.endswith((':', '.', '!', '?')) else ganz)
        if ist != soll or not ist:
            anders = next((x for x in ist if x not in soll), next((x for x in soll if x not in ist), 'die Reihenfolge'))
            yield f'{datei}: {wort} im Schema ({len(ist)}) und auf der Seite ({len(soll)}) sind nicht dieselben: „{str(anders)[:80]}"'


_PROBE = ('<div class="article-byline">Getestet von <a href="/redaktion/">Eva Muster</a> · 1 Min.</div><ul><li class="pro-item">✓ <a href="/x/">Hall</a>-Sticks</li></ul>'
          '<ul><li class=\'con-item\'>✗ Teuer. <a href="/x/">Mehr dazu</a></li></ul><script type="application/ld+json">{"@graph":[{"@type":"Product","review":{"author":'
          '{"name":"Eva Muster"},"positiveNotes":{"itemListElement":[{"name":"Hall-Sticks"}]},"negativeNotes":{"itemListElement":[{"name":"Teuer."}]}}}]}</script>')
# (alt, neu, Testseite, Befunde)
FAELLE = (('', '', True, 0), ('', '', False, 1), ('"review"', '"rezension"', True, 1), ('"review"', '"rezension"', False, 0), ('"author":', '"reviewRating":{"ratingValue":"4.1"},"author":', True, 1),
          ('"Eva Muster"', '"smartphone-controller.com"', True, 1), ('"Hall-Sticks"', '"TMR-Sticks"', True, 1), ('{"name":"Teuer."}', '', True, 1), ('"Teuer."', '"Teuer. Mehr dazu"', True, 1),
          ('✗ Teuer.', '✗ Teuer und schwer.', True, 1), ('✓ <a href="/x/">Hall</a>-Sticks', '✓ Leicht</li><li class="pro-item">✓ Hall-Sticks', True, 1), ('"@type":"Product"', '"@type":["Product"]', False, 1),
          ('"@type":"Product"', '"@type":"SoftwareApplication"', False, 1), ('</ul><ul>', '</ul><ul><li class="pro-item">✓ Fremd</li></ul><ul>', True, 2),
          ('</script>', '</script><script id="b" type="application/ld+json">{"@type":"Review","reviewRating":{"ratingValue":"4.1"}}</script>', True, 1),
          ('"review"', '"aggregateRating":{"ratingValue":"4.3","bestRating":"5","reviewCount":"273"},"review"', True, 1), ('"@type":"Product",', '"@type":"Product","aggregateRating":{},', True, 1),
          ('</script>', '</script><script type="application/ld+json">{"@type":"AggregateRating","ratingValue":"4.3"}</script>', True, 1),
          ('<ul>', '<div itemprop="aggregateRating" itemscope></div><ul>', True, 1), ('<ul>', '<p>4,3 von 5 Sternen bei Amazon, 273 Bewertungen</p><ul>', True, 0))


def befunde(wurzel='.'):
    for alt, neu, test, soll in FAELLE:
        ist = len(list(seiten_fehler('', _PROBE.replace(alt, neu, 1) if alt else _PROBE, test)))
        if ist != soll:
            yield f'scripts/testschema.py: Falltabelle, „{alt}" → „{neu}" ergibt {ist} statt {soll} Befunde'
    tests = testseiten(wurzel)
    for pfad in sorted(glob.glob(os.path.join(wurzel, '**', '*.html'), recursive=True)):
        datei = os.path.relpath(pfad, wurzel).replace(os.sep, '/')
        if datei.split('/')[0] in ('SPC-Gaming-Visuals', 'brain', '.git'):
            continue
        with open(pfad, encoding='utf-8', errors='replace') as f:
            seite = f.read()
        yield from seiten_fehler(datei, seite, datei in tests)
        if datei in tests:
            try:
                if setze(seite, tests[datei]) != seite:
                    yield f'{datei}: Das Product-Schema ist veraltet. python3 scripts/sync_testschema.py setzt es neu'
            except ValueError as e:
                yield f'{datei}: {e}'


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    liste = list(befunde())
    print('\n'.join(liste) or 'Schema der Testseiten: stimmt mit Datenkern und Seite überein')
    sys.exit(1 if liste else 0)

#!/usr/bin/env python3
"""Zubehör gegen sein Amazon-Listing und gegen die fertige Seite (§A5, §A6, 22.12.2026).

Bis zum 22.12.2026 standen bei zwei Ozkak-Triggern die Produktfotos vertauscht, der Black Shark hielt laut
unserer Seite „per MagSafe oder Clip" (er hat keine Klammer), und die Seite des Tablet-Griffs empfahl als Ersatz
einen Griff fürs Handy. Aufgefallen ist das erst beim Vergleich mit den Abzügen, kein Gate hat es gesehen.

WAS ES PRÜFT
 1. Jedes der 14 Zubehörteile trägt die ASIN, das Hauptfoto, die Geräte und die Merkmale, die in LISTING stehen.
    LISTING ist aus den Abzügen abgeschrieben (BELEG). Ein Merkmal ohne Eintrag dort ist ein Fehler.
 2. Kein Amazon-Bild gehört zu zwei Produkten.
 3. Die drei Grafiken auf den Kategorieseiten (Dicke, Halterung, Preis pro Hülse) und die Karten dort:
    Reihenfolge, Abzeichen, sichtbare Bewertung. Gerechnet wird hier noch einmal, ohne den Generator.
 4. Der Warnkasten unter 3,8 Sternen nennt nur Ersatz, der ans selbe Gerät passt und kaufbar ist.
 5. „Günstiger und besser bewertet" nennt den Unterschied, an dem das günstigere Modell scheitern kann.
 6. Wer den Black Shark verlinkt, schreibt „Magnet" dazu, wer den kleinen Ozkak verlinkt, „Hülle".
 7. „Trigger ab N €" ist der Preis des günstigsten Modells, das wir empfehlen und das kaufbar ist.
 8. Vergleiche in Handtexten („der beste Wert unter unseren Kühlern") stimmen mit den Daten: VERGLEICHE.
 9. „Welcher passt zu dir?" auf der Trigger-Seite: Jede Zeile trägt das Gerät, das zu ihrem Schild gehört, mit dessen
    Maß, Preis, Sternen und Knopf. Der Satz zum Tablet stimmt, und vor dem ersten Kaufknopf stehen höchstens 200 Wörter.

WAS DAS NICHT KANN: Es liest die Abzüge nicht. Ist LISTING falsch abgeschrieben, bestätigt es den Fehler. Ob ein
Text zum Listing passt, weiß es nur bei den Merkmalen und den Sätzen aus VERGLEICHE. Regel 6 kennt zwei Produkte
und ein Wort, sie sieht nicht, ob der Satz stimmt. Sie prüft nur Links, und nur in p, li, blockquote, auf Karten,
in note und faq-a: Eine Nennung ohne Link, eine Tabellenzelle, eine Überschrift und jedes andere div (Kurzantwort)
sieht sie nicht. Regel 7 liest nur „Trigger … ab N €" in dieser Reihenfolge, nicht „Trigger-Sets ab", „für N €"
oder „Ab N € …".
Drei richtige Sätze meldet das Modul zu Unrecht: „Trigger und Controller ab 23 €", „Trigger mit Hülle gibt es ab 17 €" und ein
„haftet magnetisch" statt des Wortes Magnet.

Aufruf:  python3 scripts/zubehoer_pruefung.py     druckt die Befunde, Exit 1 bei Fehlern
verify.py ruft `befunde()` auf.
"""
import glob
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

from produktdaten import spec_paare

BELEG = 'brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md'
SCHWELLE = 3.8          # §A6
ERSATZ_AB = 4.0         # so gut muss der Ersatz im Warnkasten sein
ACHSE_MM = 14           # die Dicken-Grafik läuft von 0 bis 14 mm

# slug: (ASIN, Geräte, Kennung des Hauptfotos, Merkmale außer der Bewertung)
LISTING = {
    'wllhyf-sleeves': ('B0DTTT23P7', ['universal'], '81YVt1kmfXL', {
        'Material': 'Nylon/Silberfaser', 'Set': '10 Stück', 'Größe': 'Einheitsgröße, dehnbar'}),
    'ouligay-sleeves': ('B0C9D8BB9B', ['universal'], '81F1ufTJi3L', {
        'Material': 'Carbon- oder Silberfaser', 'Set': '30 Stück'}),
    'risoka-finger-sleeves': ('B0BN98QRK2', ['universal'], '91D6F+hPFvL', {
        'Material': 'Silberfaser', 'Set': '10 Stück'}),
    'rxkfigx-sleeves': ('B0D9Y9116S', ['universal'], '71ED-8DQMML', {
        'Material': 'Polyesterfaser', 'Set': '40 Stück'}),
    'magnet-peltier-cooler': ('B0F1FW7BYG', ['universal'], '71QdT4dUIjL', {
        'Typ': 'Peltier + Lüfter', 'Montage': 'Clip + Magnet', 'Anschluss': 'USB (kein Akku)',
        'Kabel': 'liegt bei', 'Für': 'Handys bis 10 cm Breite, Tablets per Magnet'}),
    'black-shark-funcooler': ('B0GWL9QDRG', ['universal'], '71qZ04OnZ-L', {
        'Typ': 'Peltier 20W', 'Montage': 'Magnet, keine Klammer', 'Anschluss': 'USB-C (am besten über 20 W)',
        'Kabel': 'liegt nicht bei', 'Für': 'Handys mit Magnetring, z. B. MagSafe',
        'Nicht für': 'Handys ohne Magnetring oder Magnetaufkleber', 'Gew.': '75 g'}),
    'razer-phone-cooler': ('B09LVF2RYL', ['android'], '718z-leXZdL', {
        'Typ': 'Peltier + Lüfter', 'Montage': 'Klammern, 67 bis 88 mm', 'Anschluss': 'USB-C (Netzteil)',
        'RGB': 'Chroma 12 LEDs', 'Kabel': '1,5 m, liegt bei', 'Für': 'Android-Handys, 67 bis 88 mm breit',
        'Nicht für': 'iPhone (dafür gibt es eine MagSafe-Version)'}),
    'risoka-trigger': ('B0DPQQJYL4', ['universal'], '61vgsEZOweL', {
        'Buttons': '4 (2 pro Seite)', 'Typ': 'Mechanisch/Silikon', 'Für': 'Smartphone bis 11mm'}),
    'ozkak-6finger': ('B0CNPVCJCL', ['universal'], '61LY-tkSPWL', {
        'Auslöser': '4 (L1R1/L2R2)', 'Typ': 'Kapazitiv', 'Für': 'Smartphone 3–12mm',
        'Hülle': 'zählt zur Dicke mit'}),
    'ozkak-trigger-set': ('B086JPTLDD', ['universal'], '61XjzG2nwrL', {
        'Trigger': '4 Stück', 'Extra': 'Lüfter + Akku', 'Für': 'Smartphone unter 12mm', 'Breite': '69 bis 90 mm',
        'Hülle': 'zählt zur Dicke mit', 'Gew.': '350 g'}),
    'ozkak-mini-portable': ('B07ZQ9G7ZX', ['universal'], '610UceC+wkL', {
        'Auslöser': '2 (L1R1)', 'Typ': 'Mechanisch (wie Maustasten)', 'Für': 'Smartphone 5–9mm',
        'Hülle': 'muss ab, Folie darf bleiben'}),
    'ozkak-trigger-l1r1': ('B0BGR4DGSQ', ['universal'], '619xiKhExWL', {
        'Auslöser': '4 (L1R1/L2R2)', 'Kontakte': 'vergoldet', 'Für': 'Smartphone 5–13mm',
        'Hülle': 'zählt zur Dicke mit', 'Nicht für': 'iPad'}),
    'toaluea-trigger-joystick': ('B0F3JF5P5J', ['universal'], '61hIpRuk+7L', {
        'Auslöser': '4 (L1R1/L2R2)', 'Kontakte': 'vergoldet', 'Für': 'Smartphone 5–13mm',
        'Hülle': 'zählt zur Dicke mit'}),
    'ozkak-trigger-gamepad': ('B096S5WV62', ['tablet'], '61McniyZUhL', {
        'Auslöser': '4 (6-Finger)', 'Schnellfeuer': '4 Stufen (nur links oben)', 'Für': 'Tablet/iPad <10mm',
        'Displaygröße': '7 bis 13 Zoll', 'Strom': 'linke Hälfte mit Akku'}),
}
KATEGORIE = {'zubehoer/finger-sleeves/index.html': 'finger-sleeves', 'zubehoer/handy-kuehler/index.html': 'kuehler',
             'zubehoer/trigger/index.html': 'trigger'}
BEDINGUNG = {'black-shark-funcooler': 'Magnet', 'ozkak-mini-portable': 'Hülle'}
# Kategoriepreis in einem Handtext: Welche Wörter meinen welche Kategorie.
AB_PREIS = (('trigger', r'Trigger(?:-Aufsätzen?|-Aufsatz)?'), ('finger-sleeves', r'(?:Finger[- ])?Sleeves|Einfache Sets'),
            ('kuehler', r'(?:Handy-)?Kühler'))


# ------------------------------------------------------------------------------------------------ Seite lesen
_LEER = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


class Knoten:
    def __init__(self, tag, attr, eltern):
        self.tag, self.attr, self.eltern, self.kinder = tag, attr, eltern, []

    def klassen(self):
        return (self.attr.get('class') or '').split()

    def alle(self, tag=None, klasse=None):
        for k in self.kinder:
            if isinstance(k, Knoten):
                if (tag is None or k.tag == tag) and (klasse is None or klasse in k.klassen()):
                    yield k
                yield from k.alle(tag, klasse)

    def erste(self, tag=None, klasse=None):
        return next(self.alle(tag, klasse), None)

    def roh(self):
        if self.tag in ('script', 'style'):
            return ''
        return ' '.join(k.roh() if isinstance(k, Knoten) else k for k in self.kinder)

    def text(self):
        return re.sub(r'[\s\xa0]+', ' ', self.roh()).strip()


class _Leser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.wurzel = self.hier = Knoten('#', {}, None)

    def handle_starttag(self, tag, attrs):
        k = Knoten(tag, dict(attrs), self.hier)
        self.hier.kinder.append(k)
        if tag not in _LEER:
            self.hier = k

    def handle_startendtag(self, tag, attrs):
        self.hier.kinder.append(Knoten(tag, dict(attrs), self.hier))

    def handle_endtag(self, tag):
        k = self.hier
        while k is not self.wurzel and k.tag != tag:
            k = k.eltern
        if k is not self.wurzel:
            self.hier = k.eltern

    def handle_data(self, data):
        self.hier.kinder.append(data)


def baum(quelle):
    leser = _Leser()
    leser.feed(quelle)
    leser.close()
    return leser.wurzel


# ------------------------------------------------------------------------------------------------ Datenkern lesen
class Teil:
    """Ein Produkt aus products.json, so weit diese Prüfung es braucht. Eigene Lesart, nur die Merkmale kommen über
    spec_paare aus produktdaten.py."""

    def __init__(self, p):
        self.slug, self.asin, self.art = p['slug'], p['asin'], p['type']
        self.gruppe, self.geraete, self.da = p['platform'], list(p['worksOn']), p['stock'] == 'ja'
        name = p['name']
        self.name = name if p['brand'].lower() in name.lower() else f"{p['brand']} {name}"
        self.marke = p['brand']
        self.specs = dict(spec_paare(p))
        m = re.search(r'(\d,\d) \(([\d.]+)\)', self.specs.get('Bew.', ''))
        self.sterne = float(m.group(1).replace(',', '.')) if m else None
        self.anzahl = int(m.group(2).replace('.', '')) if m else 0
        m = re.search(r'\d+', p['price'] or '')
        self.preis = int(m.group(0)) if m else None
        self.preis_text = p['price']                    # wie er auf der Karte steht, auch „ca. 27 €"
        self.seite = p['detail'].rstrip('/') + '/'
        video = p.get('video') if isinstance(p.get('video'), dict) else {}
        self.haupt = _bild(p.get('img'))
        self.bilder = [b for b in map(_bild, [p.get('img'), *(p.get('gallery') or []), video.get('poster')]) if b]

    def merkmal(self, name):
        return self.specs.get(name, '')

    def stueck(self):
        m = re.match(r'(\d+) Stück$', self.merkmal('Set'))
        return int(m.group(1)) if m else None

    def empfohlen(self):
        return self.sterne is not None and self.sterne >= SCHWELLE

    def ausloeser(self):
        """Auslöser an einem Set, aus dem Merkmal, das die Zahl trägt. Controller haben keins davon."""
        for feld in ('Auslöser', 'Buttons', 'Trigger'):
            m = re.match(r'(\d+)\b', self.merkmal(feld))
            if m:
                return int(m.group(1))
        return None


def _bild(adresse):
    m = re.search(r'/images/I/([^._/]+)', adresse or '')
    return m.group(1) if m else (adresse or '')


def de(x, stellen):
    return 'keine' if x is None else f'{x:.{stellen}f}'.replace('.', ',')


# ------------------------------------------------------------------------------------------------ Vergleiche in Handtexten
def _spitze(teile, wert, slug, hoch=True):
    """`slug` steht allein ganz oben (oder unten). Ein Gleichstand zählt nicht als Spitze, ein Modell ohne Wert zählt nicht mit."""
    reihe = sorted((t for t in teile if wert(t) is not None), key=wert, reverse=hoch)
    return len(reihe) > 1 and reihe[0].slug == slug and wert(reihe[0]) != wert(reihe[1])


def vergleiche(d):
    """[(Datei, Satzteil, stimmt es?)]. Fehlt ein Satzteil auf der Seite, muss auch die Zeile hier weg."""
    alle = list(d.values())
    sl = [t for t in alle if t.gruppe == 'finger-sleeves']
    kue = [t for t in alle if t.gruppe == 'kuehler']
    tr = [t for t in alle if t.gruppe == 'trigger']
    vier = [t for t in tr if t.ausloeser() == 4 and 'tablet' not in t.geraete]
    klemmen = [t for t in tr if t.marke == 'Ozkak' and _dicke(t) and _dicke(t)[0] is not None]
    p = lambda slug: d[slug].preis                                                                # noqa: E731
    je = lambda t: t.preis / t.stueck()                                                           # noqa: E731
    seite = 'produkte/{}/index.html'.format
    gute_kuehler = [t for t in kue if t.empfohlen() and t.da]
    ein_kuehler = (len(gute_kuehler) == 1 and gute_kuehler[0].preis == 30
                   and gute_kuehler[0].merkmal('Montage').startswith('Magnet'))
    return [
        (seite('risoka-finger-sleeves'), 'mehr hat bei uns kein anderes Produkt',
         _spitze(alle, lambda t: t.anzahl, 'risoka-finger-sleeves')),
        (seite('risoka-finger-sleeves'), 'Die anderen Sets bei uns kosten nur halb so viel',
         all(2 * t.preis == p('risoka-finger-sleeves') for t in sl if t.slug != 'risoka-finger-sleeves')),
        (seite('risoka-finger-sleeves'), 'der beste Wert unter unseren Sleeves',
         _spitze(sl, lambda t: t.sterne, 'risoka-finger-sleeves')),
        (seite('risoka-finger-sleeves'), 'kein anderes Set bei uns besser bewertet ist',
         _spitze(sl, lambda t: t.sterne, 'risoka-finger-sleeves')),
        (seite('rxkfigx-sleeves'), 'der schwächste Wert unter unseren Finger Sleeves',
         _spitze(sl, lambda t: t.sterne, 'rxkfigx-sleeves', hoch=False)),
        (seite('rxkfigx-sleeves'), 'weniger kostet bei uns keine andere Hülse',
         _spitze(sl, je, 'rxkfigx-sleeves', hoch=False)),
        (seite('rxkfigx-sleeves'), 'Für dasselbe Geld bekommst du bei uns 30 Hülsen von Ouligay oder zehn von WLLHYF, '
         'beide mit 4,2 Sternen',
         p('rxkfigx-sleeves') == p('ouligay-sleeves') == p('wllhyf-sleeves') and d['ouligay-sleeves'].stueck() == 30
         and d['wllhyf-sleeves'].stueck() == 10
         and d['ouligay-sleeves'].sterne == d['wllhyf-sleeves'].sterne == 4.2),
        (seite('rxkfigx-sleeves'), 'rund 18 Cent', round(je(d['rxkfigx-sleeves']) * 100 + 1e-9) == 18),
        (seite('ouligay-sleeves'), 'rund 23 Cent', round(je(d['ouligay-sleeves']) * 100) == 23),
        (seite('wllhyf-sleeves'), 'also 70 Cent pro Hülse', je(d['wllhyf-sleeves']) == 0.7),
        (seite('magnet-peltier-cooler'), 'Der günstigste Kühler bei uns',
         _spitze(kue, lambda t: t.preis, 'magnet-peltier-cooler', hoch=False)),
        (seite('magnet-peltier-cooler'), 'mit 4,2 Sternen deutlich besser bewertet',
         d['black-shark-funcooler'].sterne == 4.2 and (d['magnet-peltier-cooler'].sterne or 5) <= 3.8),
        (seite('black-shark-funcooler'), 'der beste Wert unter unseren Kühlern',
         _spitze(kue, lambda t: t.sterne, 'black-shark-funcooler')),
        (seite('razer-phone-cooler'), 'der schwächste Wert unter unseren Kühlern',
         _spitze(kue, lambda t: t.sterne, 'razer-phone-cooler', hoch=False)),
        (seite('razer-phone-cooler'), 'mehr als doppelt so viel wie der Black Shark',
         p('razer-phone-cooler') > 2 * p('black-shark-funcooler')),
        (seite('razer-phone-cooler'), 'Ohne beides bleibt bei uns nur der Jremreo',
         [t.slug for t in kue if not t.merkmal('Montage').startswith('Magnet') and t.slug != 'razer-phone-cooler']
         == ['magnet-peltier-cooler']),
        (seite('ozkak-6finger'), 'genau auf unserer Empfehlungsschwelle', d['ozkak-6finger'].sterne == SCHWELLE),
        (seite('ozkak-trigger-set'), 'der beste Wert unter unseren Trigger-Sets',
         _spitze(tr, lambda t: t.sterne, 'ozkak-trigger-set')),
        (seite('ozkak-trigger-set'), 'Die drei Kühler bei uns haben zusätzlich ein Peltier-Element',
         len(kue) == 3 and all('Peltier' in t.merkmal('Typ') for t in kue)),
        (seite('ozkak-trigger-l1r1'), 'Unser meistbewertetes Trigger-Set',
         _spitze(tr, lambda t: t.anzahl, 'ozkak-trigger-l1r1')),
        (seite('ozkak-trigger-l1r1'), 'mehr als bei den beiden anderen Ozkak-Klemmen in unserem Sortiment',
         len(klemmen) == 3 and _spitze(klemmen, lambda t: _dicke(t)[1], 'ozkak-trigger-l1r1')),
        (seite('ozkak-trigger-l1r1'), 'das günstigere Set von Toaluea',
         p('toaluea-trigger-joystick') < p('ozkak-trigger-l1r1')),
        (seite('toaluea-trigger-joystick'), 'Unser günstigstes Set mit vier Auslösern',
         _spitze(vier, lambda t: t.preis, 'toaluea-trigger-joystick', hoch=False)),
        (seite('toaluea-trigger-joystick'), 'Der Toaluea kostet halb so viel',
         2 * p('toaluea-trigger-joystick') == p('ozkak-trigger-l1r1')),
        (seite('ozkak-trigger-gamepad'), 'Der einzige Trigger-Grip bei uns für Tablets',
         [t.slug for t in tr if 'tablet' in t.geraete] == ['ozkak-trigger-gamepad']),
        # Handtexte in Artikeln und Übersichten
        ('blog/mobile-gaming-setup/index.html', 'Von den Kühlern in unserem Vergleich empfehlen wir nur einen, den für '
         '30 €. Er hält per Magnet', ein_kuehler),
        ('blog/geschenke-fuer-mobile-gamer/index.html', 'Einen Handy-Kühler, den wir empfehlen, gibt es erst für 30 €',
         ein_kuehler),
        ('blog/geschenke-fuer-mobile-gamer/index.html', 'Den Backbone Pro führen wir derzeit als nicht verfügbar',
         not d['backbone-pro'].da),
        ('blog/gamesir-oder-backbone/index.html', 'Den Backbone Pro (190 €) führen wir derzeit als nicht verfügbar',
         not d['backbone-pro'].da and p('backbone-pro') == 190),
        ('blog/handy-kuehler-sinnvoll/index.html', 'Der einzige, den wir empfehlen', ein_kuehler),
        ('blog/finger-sleeves-sinnvoll/index.html', 'Am besten bewertet unter unseren Sets',
         _spitze(sl, lambda t: t.sterne, 'risoka-finger-sleeves')),
    ]


# ------------------------------------------------------------------------------------------------ Die einzelnen Regeln
def _dicke(t):
    """(von oder None, bis, Text) aus "Smartphone 5–13mm", "Smartphone bis 11mm", "Smartphone unter 12mm"."""
    m = re.fullmatch(r'Smartphone (?:(\d+)[–-](\d+)|(bis|unter) (\d+))mm', t.merkmal('Für'))
    if not m:
        return None
    if m.group(1):
        return int(m.group(1)), int(m.group(2)), f'{m.group(1)} bis {m.group(2)} mm'
    return None, int(m.group(4)), f'{m.group(3)} {m.group(4)} mm'


def _stil(knoten):
    return dict(re.findall(r'([\w-]+):\s*([^;]+)', knoten.attr.get('style') or '')) if knoten else {}


def _prozent(mm):
    return f'{mm / ACHSE_MM * 100:.1f}'.rstrip('0').rstrip('.') + '%'


def listing_fehler(teile):
    aus, da = [], {t.slug: t for t in teile.values() if t.art == 'zubehoer'}
    for slug in sorted(set(da) - set(LISTING)):
        aus.append(f'{slug} ist neu im Zubehör, LISTING kennt keinen Beleg dazu. Abzug auswerten, {BELEG} ergänzen '
                   f'und das Produkt dort eintragen')
    for slug, (asin, geraete, foto, specs) in LISTING.items():
        t = da.get(slug)
        if t is None:
            aus.append(f'products.json kennt „{slug}" nicht mehr, die Prüfung liefe für dieses Teil leer')
            continue
        if t.asin != asin:
            aus.append(f'{slug} trägt die ASIN {t.asin} statt {asin}. Foto und Merkmale gehören zu diesem Listing, für '
                       f'ein anderes braucht es einen neuen Beleg')
            continue
        if t.geraete != geraete:
            aus.append(f'{slug} steht für {t.geraete}, das Listing {asin} nennt {geraete} ({BELEG})')
        if t.haupt != foto:
            aus.append(f'{slug} zeigt das Bild {t.haupt}, zum Listing {asin} gehört {foto} ({BELEG})')
        ist = {k: v for k, v in t.specs.items() if k != 'Bew.'}
        for k in [*specs, *(k for k in ist if k not in specs)]:
            if ist.get(k) != specs.get(k):
                aus.append(f'{slug} führt {k} „{ist.get(k, "")}", belegt ist „{specs.get(k, "nichts")}" ({BELEG})')
    return aus


def bild_fehler(teile):
    wo = {}
    for t in teile.values():
        for b in t.bilder:
            wo.setdefault(b, set()).add(t.slug)
    return [f'Das Bild {b} steht bei {" und ".join(sorted(s))}. Ein Amazon-Bild gehört zu einem Produkt'
            for b, s in sorted(wo.items()) if len(s) > 1]


def karten_fehler(datei, seite, gruppe, nach_seite):
    aus = []
    raster = seite.erste('div', 'grid-auto')
    karten = list(raster.alle('article', 'pcard')) if raster else []
    ist = [k.attr.get('data-product') for k in karten]
    soll = sorted((t for t in nach_seite.values() if t.gruppe == gruppe),
                  key=lambda t: (not t.da, -(t.sterne or 0), -t.anzahl, t.slug))
    if ist != [t.slug for t in soll]:
        return [f'{datei} zeigt die Karten {ist}, nach Verfügbarkeit, Sternen und Anzahl wäre es '
                f'{[t.slug for t in soll]}']
    beste = next((t for t in soll if t.da and t.empfohlen()), None)
    tipp = min((t for t in soll if t.da and t.empfohlen() and t is not beste and t.stueck() and beste.stueck()
                and t.preis / t.stueck() < beste.preis / beste.stueck()),
               key=lambda t: (t.preis / t.stueck(), t.slug), default=None)
    for i, (karte, t) in enumerate(zip(karten, soll)):
        zeichen = [b.text() for b in karte.alle('span', 'pcard-badge')]
        richtig = (['#1 Empfehlung'] if t is beste else ['Preistipp'] if t is tipp else
                   [] if t.empfohlen() else ['Keine Empfehlung'])
        if zeichen != richtig:
            aus.append(f'{datei}: Karte {t.slug} trägt {zeichen or "kein Abzeichen"}, aus den Daten folgt '
                       f'{richtig or "keins"}')
        if ('featured' in karte.klassen()) != (i == 0):
            aus.append(f'{datei}: Hervorgehoben sein muss genau die erste Karte, {t.slug} ist es '
                       f'{"nicht" if i == 0 else "zu Unrecht"}')
        zeile = ' '.join(z.text() for z in karte.alle('p', 'pcard-sterne')).replace('( ', '(')
        if not zeile.startswith(t.merkmal('Bew.').rstrip(')') + ' Bewertung'):
            aus.append(f'{datei}: Karte {t.slug} zeigt keine Bewertung, nur {zeile!r}')
    return aus


# Schild -> (wer kommt infrage, was entscheidet). Dieselben Regeln wie in triggerwahl.py, hier noch einmal gerechnet.
WUNSCH = {
    'Lädt dein Handy beim Spielen': (lambda t: 'Akku' in t.merkmal('Extra'), lambda t: 0),
    'Für Handys mit Hülle': (lambda t: t.merkmal('Hülle').startswith('zählt zur Dicke mit'), lambda t: _dicke(t)[1]),
    'Nur Schießen und Zielen': (lambda t: t.ausloeser() == 2, lambda t: 0),
}
ANZAHL = {2: 'Zwei', 4: 'Vier', 6: 'Sechs'}
VORAB_HOECHSTENS = 200      # Wörter vor dem ersten Kaufknopf (P-28)


def _mass_text(t):
    von, bis, _ = _dicke(t)
    huelle = t.merkmal('Hülle')
    wie = 'samt Hülle' if huelle.startswith('zählt') else 'ohne Hülle' if huelle.startswith('muss ab') else 'Dicke'
    spanne = f'von {von} bis {bis} mm' if von else f'{re.search(r"(bis|unter) ", t.merkmal("Für")).group(1)} {bis} mm'
    return f'Handys {spanne} {wie}' + (f', {t.merkmal("Breite")} breit' if t.merkmal('Breite') else '')


def wahl_fehler(datei, seite, teile):
    """„Welcher passt zu dir?" (triggerwahl.py), an der fertigen Seite."""
    aus, feld = [], seite.erste('div', 'vorab')
    if feld is None:
        return [f'{datei}: Die Auswahl „Welcher passt zu dir?" fehlt']
    trigger = [t for t in teile.values() if t.gruppe == 'trigger']
    soll = {}
    for schild, (passt, rang) in WUNSCH.items():
        k = [t for t in trigger if t.da and t.empfohlen() and _dicke(t) and passt(t) and t not in soll.values()]
        if k:
            soll[schild] = max(k, key=lambda t: (rang(t), t.sterne, -t.preis))
    zeilen = list(feld.alle('li'))
    kopf = lambda z: z.erste('span', 'karten-schild').text().lstrip('✓ ') if z.erste('span', 'karten-schild') else ''
    ziel = lambda z: z.erste('a', 'vorab-knopf').attr.get('data-product') if z.erste('a', 'vorab-knopf') else None
    ist = [(kopf(z), ziel(z)) for z in zeilen]
    if ist != [(s, t.slug) for s, t in soll.items()]:
        return [f'{datei}: „Welcher passt zu dir?" zeigt {ist}, aus den Daten folgt {[(s, t.slug) for s, t in soll.items()]}']
    for z, t in zip(zeilen, soll.values()):
        knopf, name, bild = z.erste('a', 'vorab-knopf'), z.erste('a', 'vorab-name'), z.erste('img')
        erwartet = {
            'Angaben': [f'{ANZAHL.get(t.ausloeser(), "?")} Auslöser', _mass_text(t), f'★ {t.merkmal("Bew.")}'],
            'Preis': t.preis_text, 'ASIN': t.asin, 'Seite': t.seite, 'Foto': t.haupt}
        gefunden = {
            'Angaben': [s.text() for s in z.erste('small').alle('span')] if z.erste('small') else [],
            'Preis': z.erste('b').text() if z.erste('b') else '', 'ASIN': knopf.attr.get('data-asin'),
            'Seite': name.attr.get('href') if name else '', 'Foto': _bild(bild.attr.get('src')) if bild else ''}
        aus += [f'{datei}: „Welcher passt zu dir?", {t.slug}: {was} ist {gefunden[was]!r}, die Daten ergeben {erwartet[was]!r}'
                for was in erwartet if gefunden[was] != erwartet[was]]
        if not (name and name.text() and t.name.startswith(name.text())):
            aus.append(f'{datei}: „Welcher passt zu dir?" nennt {t.slug} „{name.text() if name else ""}"')
    absaetze = [(p.text(), {a.attr.get('href') for a in p.alle('a')}) for p in seite.alle('p', 'hub-regel')]
    fuer_tablet = [t for t in trigger if t.merkmal('Für').startswith('Tablet')]
    genannt = [(satz, t) for satz, wege in absaetze for t in fuer_tablet if t.seite in wege]
    if len(fuer_tablet) == 1 and [t for _, t in genannt] != fuer_tablet:
        aus.append(f'{datei}: Wer am Tablet spielt, erfährt oben nichts von {fuer_tablet[0].slug}')
    for satz, t in genannt:
        abgelehnt = 'empfehlen wir ihn nicht' in satz
        if abgelehnt == t.empfohlen() or abgelehnt and f'Mit {de(t.sterne, 1)} Sternen' not in satz or t.merkmal('Displaygröße') not in satz:
            aus.append(f'{datei}: Der Satz zum Tablet passt nicht zu {t.slug} ({de(t.sterne, 1)} Sterne, {t.merkmal("Displaygröße")}): „{satz}"')
    if not any(k.attr.get('id') == 'dicke' for k in seite.alle('h3')) or '#dicke' not in {a.attr.get('href') for a in feld.alle('a')}:
        aus.append(f'{datei}: Der Sprung zur Grafik „Wie dick darf dein Handy sein?" geht ins Leere')
    davor = seite.erste('main').text().split('Kaufen →')[0] if seite.erste('main') else ''
    woerter = len(re.findall(r'[^\W\d_]{2,}', davor))
    if woerter > VORAB_HOECHSTENS:
        aus.append(f'{datei}: Vor dem ersten Kaufknopf stehen {woerter} Wörter, höchstens {VORAB_HOECHSTENS} sind erlaubt (P-28)')
    return aus


def dicken_fehler(datei, seite, teile):
    aus, feld = [], seite.erste('div', 'zub-dick')
    if feld is None:
        return [f'{datei}: Die Grafik zur Handy-Dicke fehlt']
    zeilen = [z for z in feld.alle('div', 'zub-dick-zeile') if z.attr.get('aria-hidden') != 'true']
    soll = {t.seite: t for t in teile.values() if t.gruppe == 'trigger' and _dicke(t)}
    ist = [z.erste('a').attr.get('href') if z.erste('a') else None for z in zeilen]
    if sorted(map(str, ist)) != sorted(soll):
        return [f'{datei}: Die Dicken-Grafik zeigt {ist}, ein Maß fürs Handy haben {sorted(soll)}']
    bis = [_dicke(soll[a])[1] for a in ist]
    if bis != sorted(bis, reverse=True):
        aus.append(f'{datei}: Die Dicken-Grafik ist nicht nach Obergrenze sortiert: {bis}')
    for zeile, ziel in zip(zeilen, ist):
        t = soll[ziel]
        von, oben, text = _dicke(t)
        balken = zeile.erste('span', 'zub-dick-balken')
        stil = _stil(balken)
        huelle = {'zählt zur Dicke mit': 'Hülle zählt mit', '': 'zur Hülle keine Angabe'}.get(
            t.merkmal('Hülle'), 'Hülle muss ab' if t.merkmal('Hülle').startswith('muss ab') else '?')
        erwartet = {
            'Text': text, 'Hinweis': huelle + ('' if t.da else ' · derzeit nicht kaufbar'),
            'links': _prozent(von or 0), 'Breite': _prozent(oben - (von or 0)), 'offen': von is None, 'Name': t.name}
        gefunden = {
            'Text': zeile.erste('div', 'zub-dick-wert').text(),
            'Hinweis': zeile.erste('small').text() if zeile.erste('small') else '',
            'links': stil.get('left'), 'Breite': stil.get('width'),
            'offen': bool(balken) and 'is-offen' in balken.klassen(), 'Name': zeile.erste('a').text()}
        for was in erwartet:
            if gefunden[was] != erwartet[was]:
                aus.append(f'{datei}: Dicken-Grafik, {t.slug}: {was} ist „{gefunden[was]}", die Daten ergeben '
                           f'„{erwartet[was]}"')
    achse = feld.erste('div', 'zub-dick-achse')
    striche = [(s.text(), _stil(s).get('left')) for s in achse.alle('span')] if achse else []
    if striche != [('0', '0%'), ('5 mm', _prozent(5)), ('10 mm', _prozent(10))]:
        aus.append(f'{datei}: Die Achse der Dicken-Grafik steht auf {striche}, gerechnet wären es 0, 5 und 10 von '
                   f'{ACHSE_MM} mm')
    return aus


def halter_fehler(datei, seite, teile):
    aus, feld = [], seite.erste('div', 'zub-passt')
    karten = list(feld.alle('div', 'zub-passt-karte')) if feld else []
    soll = {t.seite: t for t in teile.values() if t.gruppe == 'kuehler'}
    ist = [k.erste('a').attr.get('href') if k.erste('a') else None for k in karten]
    if sorted(map(str, ist)) != sorted(soll):
        return [f'{datei}: Die Übersicht zur Halterung zeigt {ist}, Kühler sind {sorted(soll)}']
    for karte, ziel in zip(karten, ist):
        t = soll[ziel]
        zeilen = {}
        for li in karte.alle('li'):
            kopf = li.erste('small').text() if li.erste('small') else ''
            zeilen[kopf] = li.text()[len(kopf):].strip()
        erwartet = {'Hält per': t.merkmal('Montage'), 'Kabel': t.merkmal('Kabel'), 'Strom': t.merkmal('Anschluss'),
                    'Passt an': t.merkmal('Für')}
        if t.merkmal('Nicht für'):
            erwartet['Passt nicht an'] = t.merkmal('Nicht für')
        if zeilen != erwartet:
            anders = {k for k in {*zeilen, *erwartet} if zeilen.get(k) != erwartet.get(k)}
            aus.append(f'{datei}: Halterungs-Karte {t.slug}: ' + '; '.join(
                f'{k} „{zeilen.get(k, "fehlt")}" statt „{erwartet.get(k, "nichts")}"' for k in sorted(anders)))
        preis = karte.erste('b').text() if karte.erste('b') else ''
        if preis != f'{t.preis} €' or karte.erste('a').text() != t.name:
            aus.append(f'{datei}: Halterungs-Karte {t.slug} nennt „{karte.erste("a").text()}" für „{preis}"')
    return aus


def stueck_fehler(datei, seite, teile):
    aus, tafel = [], seite.erste('table', 'zub-stueck')
    zeilen = [z for z in tafel.alle('tr') if z.erste('td')] if tafel else []
    soll = {t.seite: t for t in teile.values() if t.stueck()}
    ist = [z.erste('a').attr.get('href') if z.erste('a') else None for z in zeilen]
    if sorted(map(str, ist)) != sorted(soll):
        return [f'{datei}: Die Tabelle „Preis pro Hülse" zeigt {ist}, eine Stückzahl haben {sorted(soll)}']
    preise = [soll[a].preis / soll[a].stueck() for a in ist]
    if preise != sorted(preise, reverse=True):
        aus.append(f'{datei}: Die Tabelle „Preis pro Hülse" ist nicht sortiert')
    for zeile, ziel, je in zip(zeilen, ist, preise):
        t = soll[ziel]
        klein = f'{t.stueck()} Stück für {t.preis} € · {de(t.sterne, 1)} Sterne'
        # Kaufmännisch gerundet, in Cent: 17,5 wird 18.
        zahl = f'{int(je * 100 + 0.5 + 1e-9) // 100},{int(je * 100 + 0.5 + 1e-9) % 100:02d} €'
        if zeile.erste('small').text() != klein or zeile.erste('span', 'zub-stueck-zahl').text() != zahl:
            aus.append(f'{datei}: Preis pro Hülse, {t.slug}: „{zeile.erste("small").text()}" und '
                       f'„{zeile.erste("span", "zub-stueck-zahl").text()}", die Daten ergeben „{klein}" und „{zahl}"')
        breite = _stil(zeile.erste('span', 'zub-stueck-balken')).get('--g')
        if breite is None or abs(float(breite) - je / max(preise)) > 0.002:
            aus.append(f'{datei}: Preis pro Hülse, {t.slug}: Balken {breite}, richtig wäre {je / max(preise):.3f}')
    return aus


def ersatz_fehler(datei, seite, t, nach_seite):
    """Der Warnkasten: Ersatz nur, wenn er ans selbe Gerät passt, kaufbar und besser ist."""
    kasten = seite.erste('div', 'note-warn')
    if kasten is None:
        return [] if t.empfohlen() else [f'{datei}: {t.slug} hat {de(t.sterne, 1)} Sterne und keinen Warnkasten']
    if t.empfohlen():
        return [f'{datei}: {t.slug} hat {de(t.sterne, 1)} Sterne und trotzdem einen Warnkasten']
    aus = []
    for a in kasten.alle('a'):
        e = nach_seite.get(a.attr.get('href'))
        if e is None:
            continue
        gemeinsam = set(e.geraete) & set(t.geraete) or ('universal' in e.geraete and {'android', 'ios'} & set(t.geraete))
        if not gemeinsam:
            aus.append(f'{datei} empfiehlt statt {t.slug} ({t.geraete}) das Modell {e.slug}, das ist für {e.geraete}')
        if not e.da or (e.sterne or 0) < ERSATZ_AB:
            aus.append(f'{datei} empfiehlt statt {t.slug} das Modell {e.slug}: nicht kaufbar oder unter '
                       f'{de(ERSATZ_AB, 1)} Sternen')
        if e.merkmal('Nicht für') and e.merkmal('Nicht für') not in kasten.text():
            aus.append(f'{datei} empfiehlt {e.slug} und verschweigt: passt nicht an „{e.merkmal("Nicht für")}"')
    return aus


_FUNK = re.compile(r'(?i)\b(?:bluetooth|bt)\b')


def _weg(t):
    """Womit das Modell am Handy hängt, grob: Kabel-Gamepad, USB-C, Lightning, Bluetooth."""
    v = t.merkmal('Verb.')
    wege = {'USB-C'} if 'USB-C' in v else set()
    return wege | ({'Lightning'} if 'Lightning' in v else set()) | ({'Bluetooth'} if _FUNK.search(v) else set())


def guenstiger_fehler(datei, seite, t, nach_seite):
    """Steht „Günstiger und besser bewertet" da, muss der Unterschied dastehen, an dem das Modell scheitern kann."""
    aus = []
    for kasten in seite.alle('div', 'note-info'):
        text = kasten.text()
        if not text.startswith('Günstiger und besser bewertet'):
            continue
        ziel = kasten.erste('a')
        g = nach_seite.get(ziel.attr.get('href')) if ziel else None
        if g is None:
            aus.append(f'{datei}: „Günstiger und besser bewertet" verlinkt kein Produkt aus products.json')
            continue
        gruende = []
        if t.art == 'controller' and _weg(t) != _weg(g):
            gruende.append(f'Verbindung {t.merkmal("Verb.")} gegen {g.merkmal("Verb.")}')
        if g.merkmal('Hülle').startswith('muss ab') and not t.merkmal('Hülle').startswith('muss ab'):
            gruende.append('nur ohne Hülle')
            if 'Hülle' not in text:
                aus.append(f'{datei}: Der Kasten empfiehlt {g.slug} und sagt nicht, dass die Hülle ab muss')
        if t.ausloeser() and g.ausloeser() and g.ausloeser() < t.ausloeser():
            gruende.append(f'{g.ausloeser()} statt {t.ausloeser()} Auslöser')
            if f'{g.ausloeser()} statt {t.ausloeser()} Auslöser' not in text:
                aus.append(f'{datei}: Der Kasten verschweigt, dass {g.slug} {g.ausloeser()} statt {t.ausloeser()} '
                           f'Auslöser hat')
        if gruende and 'Das günstigere Modell' not in text:
            aus.append(f'{datei}: Der Kasten empfiehlt {g.slug} ohne den Unterschied zu nennen ({"; ".join(gruende)})')
    return aus


_LAUF = {'p', 'li', 'blockquote'}


def bedingung_fehler(datei, seite, nach_seite):
    """Wer eins der beiden Modelle in einem Satz verlinkt oder als Karte zeigt, nennt dort die Bedingung."""
    aus = []
    for a in seite.alle('a'):
        t = nach_seite.get(a.attr.get('href') or '')
        wort = BEDINGUNG.get(t.slug) if t else None
        if not wort:
            continue
        if 'related-card' in a.klassen():        # Auch die kleine Karte ist ein Vorschlag (§A6).
            if wort not in a.text():
                aus.append(f'{datei}: Die Karte zu {t.slug} nennt die Bedingung nicht (Wort „{wort}" fehlt)')
            continue
        ort = a.eltern
        while ort and ort.tag not in _LAUF and not (
                (ort.tag == 'article' and 'pcard' in ort.klassen()) or (ort.tag == 'div' and {'note', 'faq-a'} & set(
                    ort.klassen()))):
            ort = ort.eltern
        if ort is not None and wort not in ort.text():
            aus.append(f'{datei} verlinkt {t.slug} und nennt die Bedingung nicht (Wort „{wort}" fehlt): '
                       f'„{ort.text()[:120]}"')
    return aus


def symbol_fehler(datei, seite, nach_seite):
    aus = []
    for a in seite.alle('a', 'related-card'):
        t, zeichen = nach_seite.get(a.attr.get('href') or ''), a.erste('span', 'rc-icon')
        if t and zeichen and (zeichen.text() == '🎮') != (t.art == 'controller'):
            aus.append(f'{datei}: Neben {t.slug} steht das Zeichen {zeichen.text()}')
    return aus


def ab_preise(quelle):
    """[(Gruppe, Preis, Fundstelle)] in Text, Metas und JSON-LD einer Seite."""
    kopf = ' . '.join(re.findall(r'<meta\b[^>]*\bcontent="([^"]*)"', quelle)
                      + re.findall(r'<title>([^<]*)</title>', quelle)
                      + re.findall(r'"text":\s*"((?:[^"\\]|\\.)*)"', quelle))
    text = baum(quelle).text() + ' . ' + re.sub(r'[\s\xa0]+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(kopf)))
    aus = []
    for gruppe, wort in AB_PREIS:
        for m in re.finditer(rf'(?<![\w-])(?:{wort})(?![\w-])(?P<mitte>[^.!?€]{{0,24}}?)\bab (?P<preis>\d+) ?(?:€|Euro)', text):
            # "Finger Sleeves und Trigger ab 10 €": Der Preis gehört zum zweiten Wort.
            if not any(re.search(rf'(?<![\w-])(?:{w})(?![\w-])', m.group('mitte')) for g, w in AB_PREIS if g != gruppe):
                aus.append((gruppe, int(m.group('preis')), m.group(0)))
    return aus


def ab_fehler(datei, quelle, teile):
    aus = []
    for gruppe, preis, stelle in ab_preise(quelle):
        gute = [t.preis for t in teile.values() if t.gruppe == gruppe and t.da and t.empfohlen()]
        if not gute or preis != min(gute):
            aus.append(f'{datei}: „{stelle}": Das günstigste kaufbare Modell ab {de(SCHWELLE, 1)} Sternen kostet '
                       f'{min(gute) if gute else "?"} €')
    return aus


# Regel 6 und 7 hängen an regulären Ausdrücken. Diese Fälle laufen bei jedem Aufruf mit, damit eine Änderung
# daran auffällt: links ein Stück Seite, rechts, was die Regel darin finden muss.
FAELLE_AB = (
    ('Trigger ab 9 €', [('trigger', 9)]), ('Handy-Kühler ab 16&nbsp;€', [('kuehler', 16)]),
    ('Einfache Sets gibt es ab 7 €', [('finger-sleeves', 7)]),
    ('Finger Sleeves und Trigger ab 10 €', [('trigger', 10)]), ('Controller ab 23 €', []),
    ('Trigger kosten 18 €. Controller gibt es ab 23 €', []))
FAELLE_BEDINGUNG = (
    ('<p>Unser Tipp: <a href="/produkte/black-shark-funcooler/">FunCooler 6</a>.</p>', 1),
    ('<p>Per Magnet hält der <a href="/produkte/black-shark-funcooler/">FunCooler 6</a>.</p>', 0),
    ('<article class="pcard"><a href="/produkte/ozkak-mini-portable/">Mini</a></article><p>Ohne Hülle</p>', 1),
    ('<a class="related-card" href="/produkte/black-shark-funcooler/">FunCooler 6</a>', 1),
    ('<a class="related-card" href="/produkte/ozkak-mini-portable/">Mini, passt nicht mit Hülle</a>', 0),
    ('<p><a href="/produkte/razer-phone-cooler/">Razer</a></p>', 0))


def falltabelle(nach_seite):
    aus = [f'Falltabelle: „{text}" ergibt {ist} statt {soll}. Regel 7 liest Preise nicht mehr richtig'
           for text, soll in FAELLE_AB for ist in [[(g, n) for g, n, _s in ab_preise(f'<p>{text}</p>')]] if ist != soll]
    return aus + [f'Falltabelle: „{text}" ergibt {ist} statt {soll} Befunde. Regel 6 prüft nicht mehr richtig'
                  for text, soll in FAELLE_BEDINGUNG
                  for ist in [len(bedingung_fehler('Fall', baum(text), nach_seite))] if ist != soll]


def vergleich_fehler(teile, wurzel):
    aus, texte = [], {}
    try:
        zeilen = vergleiche(teile)
    except KeyError as fehlt:
        return [f'products.json kennt {fehlt} nicht mehr, die Vergleiche in scripts/zubehoer_pruefung.py nennen es. '
                f'Bis das geklärt ist, prüft Regel 8 nichts']
    for datei, satz, stimmt in zeilen:
        if datei not in texte:
            pfad = os.path.join(wurzel, datei)
            texte[datei] = baum(open(pfad, encoding='utf-8').read()).text() if os.path.exists(pfad) else ''
        if satz not in texte[datei]:
            aus.append(f'{datei} enthält „{satz}" nicht mehr. Dann muss auch die Zeile in '
                       f'scripts/zubehoer_pruefung.py weg, sonst prüft sie nichts')
        elif not stimmt:
            aus.append(f'{datei} sagt „{satz}", nach products.json stimmt das nicht mehr')
    return aus


def befunde(wurzel='.'):
    with open(os.path.join(wurzel, 'assets/data/products.json'), encoding='utf-8') as f:
        teile = {p['slug']: Teil(p) for p in json.load(f)}
    nach_seite = {t.seite: t for t in teile.values()}
    aus = listing_fehler(teile) + bild_fehler(teile) + falltabelle(nach_seite)
    seiten = sorted(p for p in glob.glob('**/*.html', root_dir=wurzel, recursive=True)
                    if not p.startswith(('brain/', 'SPC-Gaming-Visuals/')))
    for datei in seiten:
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            quelle = f.read()
        aus += ab_fehler(datei, quelle, teile)
        seite = baum(quelle)
        aus += bedingung_fehler(datei, seite, nach_seite) + symbol_fehler(datei, seite, nach_seite)
        t = nach_seite.get('/' + datei[:-len('index.html')])
        if t is not None:
            aus += guenstiger_fehler(datei, seite, t, nach_seite)
            if datei.startswith('produkte/'):
                aus += ersatz_fehler(datei, seite, t, nach_seite)
        if datei in KATEGORIE:
            aus += karten_fehler(datei, seite, KATEGORIE[datei], nach_seite)
    for datei, pruefe in (('zubehoer/trigger/index.html', dicken_fehler), ('zubehoer/trigger/index.html', wahl_fehler),
                          ('zubehoer/handy-kuehler/index.html', halter_fehler),
                          ('zubehoer/finger-sleeves/index.html', stueck_fehler)):
        pfad = os.path.join(wurzel, datei)
        if not os.path.exists(pfad):
            aus.append(f'{datei} fehlt')
            continue
        with open(pfad, encoding='utf-8') as f:
            aus += pruefe(datei, baum(f.read()), teile)
    return aus + vergleich_fehler(teile, wurzel)


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else 'Zubehör: LISTING, Grafiken, Karten und Vergleiche stimmen')
    sys.exit(1 if gefunden else 0)

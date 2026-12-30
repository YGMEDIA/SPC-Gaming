#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prueft /gaming-phones/ („Gaming-Handy kaufen oder nachruesten?") gegen Datenkern und Belege.

Die Seite stellt ein Gaming-Handy, das wir nicht fuehren, neben Zubehoer, das wir fuehren. Bis zum 29.12.2026 stand dort
eine einzelne Karte zum ROG Phone 9 Pro mit einem Preis ohne Quelle und einem Knopf, der auf dieselbe Seite zeigte.

  1. Jede Zahl im Text, in Titel, Suchtext und Schema haengt an ihrem Satz (ZAHLEN), auch als Zahlwort. Eine Zahl ohne
     Regel ist ein Fehler. Was nicht im Datenkern steht, steht in BELEG und mit derselben Stelle in der Belegdatei.
  2. Jedes Datum haengt an seiner Stelle (DATEN): Tests, Meldungen, Lesetag, Preisstand. Fehlt eins davon oder steht
     irgendwo ein weiterer Monat, ist das ein Fehler.
  3. Das RedMagic passt mit seiner Laenge wirklich in den Controller, den die Seite nennt.
  4. Dass AK77 und Controller nicht zusammen gehen, steht unter der Tafel, in der Zeile „Sticks" und bei den Haeufigen
     Fragen (PFLICHT). Ohne das liest sich die Tafel wie ein Paket. Ebenso Pflicht: Nicht jedes Spiel nimmt einen
     Controller an, wir haben kein Gaming-Handy getestet, und GameStar hatte seins vom Hersteller.

Was das nicht sieht: Aussagen ohne Zahl („deutlich hoerbar", „keine eSIM"), Woerter wie „zum halben Preis" oder „anderthalb
Tage", ein vertauschtes Linkziel und ob ein Test richtig abgeschrieben ist.
Preise und Sterne in den Karten und die Fragen im Schema pruefen artikelkarten.py und verify.py.

Belege: brain/03-research/raw/messwerte/2026-12-29-gaming-handys.md
"""
import html
import json
import os
import re

from datenstand import MONAT as DATENSTAND
from messwerte import ARTIKEL as KUEHLER, TESTS
from produktdaten import preis_zahl, spec

SEITE = 'gaming-phones/index.html'
BELEGE = 'brain/03-research/raw/messwerte/2026-12-29-gaming-handys.md'
TURNIER = 'blog/trigger-erlaubt-pubg/index.html'
AK77, CONTROLLER = 'ozkak-trigger-set', 'gamesir-g8-galileo'
# Name -> (Werte wie auf der Seite, Stelle in der Belegdatei)
BELEG = {
    'RedMagic, Preis': (('799',), 'ab 799 € (12/256 GB)'),
    'RedMagic, Akku': (('7.500',), '7.500 mAh'),
    'RedMagic, Display': (('144',), '144 Hz'),
    'RedMagic, Laenge': (('163,8',), '163,8 × 76,5 × 8,9 mm'),
    'RedMagic, Updates': (('fünf', 'zwei'), '5 Jahre Sicherheit, nur zwei große Android-Updates'),
    'ROG Phone 9': (('2024',), 'ROG Phone 9, vorgestellt 2024'),
    'Asus': (('2026',), '2026 keine neuen Smartphones zu planen'),
}
_WORT = ('null', 'eins', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf')
_MONAT = ('Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember')
_Z, _W = r'(\d+(?:[.,]\d+)*)', '(' + '|'.join(_WORT[2:]) + ')'
_M = '(?:' + '|'.join(_MONAT) + ')'
# Zahlwoerter, zu denen keine Regel gehoert: fuenfzehn, zwanzig, hundert, doppelt, dreimal, halb so
_MEHR = (r'(?:drei|vier|fünf|sech|sieb|acht|neun)zehn|(?:zwan|vier|fünf|sech|sieb|acht|neun)zig|dreißig|hundert|tausend|dutzend|doppelt|'
         r'\b(?:zwei|drei|vier|fünf|zehn)(?:mal|fach)|\bhalb so\b|\bHälfte\b')
_NAMEN = r'\bAK77\b|\bG8 Galileo\b|\bFunCooler 6\b|\bRedMagic 11S Pro\b|\bROG Phone 9\b'


class _Lage:
    """Was die Regeln brauchen: der Datenkern, die Belege und die Seite."""
    def __init__(self, seite, produkte, wurzel):
        self.seite, self.wurzel, self.by = seite, wurzel, {p.get('slug'): p for p in produkte}
        self.belege = self.lies(BELEGE)

    def lies(self, datei):
        with open(os.path.join(self.wurzel, datei), encoding='utf-8') as f:
            return f.read()

    def preis(self, slug): return str(preis_zahl(self.by[slug]))

    def zahlen(self, slug, name): return tuple(re.findall(r'\d+', spec(self.by[slug], name) or ''))

    def karten(self): return [s for s, p in self.by.items() if re.search(rf'<a\b[^>]*\bdata-asin="{re.escape(p["asin"])}"', self.seite)]

    def akku(self): return f"{int(re.search(r'(\d+)-mAh', self.by[AK77]['claim']).group(1)):,}".replace(',', '.')

    def ausloeser(self): return _WORT[int(self.zahlen(AK77, 'Trigger')[0])]

    def gelobt(self): return len(re.findall(r'\| gelobt', re.search(r'(?m)^\| Tempo \|.*$', self.belege).group(0)))

    def tag(self, name, tag, monat, jahr):
        """Steht dieses Datum in der Belegdatei hinter dem Namen? Ohne Tag reicht der Monat."""
        tag = f'{int(tag):02d}' if tag else r'\d\d'
        return re.search(rf'{name},? {tag}\.{_MONAT.index(monat) + 1:02d}\.{jahr}', self.belege)


def _wert(name): return lambda l: BELEG[name][0]


def _aus(datei, muster): return lambda l: re.search(muster, _text(l.lies(datei))).groups()


# Satz auf der Seite, „#" fuer eine Zahl, „@" fuer ein Zahlwort -> was dort stehen muss
ZAHLEN = (
    (r'Ozkak AK77 \(# €\) klemmt @ Auslöser', lambda l: (l.preis(AK77), l.ausloeser())),
    (r'GameSir G8 Galileo \(# €\)', lambda l: (l.preis(CONTROLLER),)),
    (r'kostet ab # €', _wert('RedMagic, Preis')),
    (r'Preis ab # € laut · ab # €', lambda l: (*BELEG['RedMagic, Preis'][0], min((l.preis(s) for s in l.karten()), key=int))),
    (r'AK77 bleibt ein Kompromiss für # €', lambda l: (l.preis(AK77),)),
    (r'Er wiegt # (?:Gramm|g)\b', lambda l: l.zahlen(AK77, 'Gew.')),
    (r'zum Anklemmen @ am AK77', lambda l: (l.ausloeser(),)),
    (r'Die @ Auslöser klappst du hoch', lambda l: (l.ausloeser(),)),
    (r'Akku # mAh # mAh dazu', lambda l: (*BELEG['RedMagic, Akku'][0], l.akku())),
    (r'ein #-mAh-Akku', lambda l: (l.akku(),)),
    (r'Display # Hz', _wert('RedMagic, Display')),
    (r'Handys von # bis # mm Breite, (?:die )?samt Hülle unter # mm dick', lambda l: (*l.zahlen(AK77, 'Breite'), *l.zahlen(AK77, 'Für'))),
    (r'iPhone ab #', lambda l: l.zahlen(CONTROLLER, 'iPhone')),
    (r'RedMagic 11S Pro ist # mm lang und passt damit der Länge nach in den GameSir G8 Galileo', _wert('RedMagic, Laenge')),
    (r'@ Jahre Sicherheitsupdates, aber nur @ große Android-Updates', _wert('RedMagic, Updates')),
    (r'Die jüngste Reihe ist das ROG Phone 9 von #', _wert('ROG Phone 9')),
    (r'Für # hatte Asus', _wert('Asus')),
    # „Alle drei gibt es auch zum Anstecken": so viele Zeilen der Tafel haben auf beiden Seiten einen Haken
    (r'Alle @ gibt es auch zum Anstecken', lambda l: (_WORT[sum(z.count('class="ja"') == 2 for z in re.findall(r'<tr>.*?</tr>', l.seite, re.S))],)),
    (r'zeigen @ Tests', lambda l: (_WORT[len(TESTS)],)),
    (r'loben alle @ Tests', lambda l: (_WORT[l.gelobt()],)),
    (r'Alle @ loben das Tempo des RedMagic 11S Pro', lambda l: (_WORT[l.gelobt()],)),
    (r'RedMagic 11S Pro loben @ Tests für sein Tempo', lambda l: (_WORT[l.gelobt()],)),
    (r'Spiel # Minuten am Stück', _aus(KUEHLER, r'(\d+) Minuten am Stück')),
    (r'EFC Series #', _aus(TURNIER, r'EFC Series (\d{4})')),
    (r'PUBG-Mobile-Meisterschaft in Katar #', _aus(TURNIER, r'Meisterschaft in Katar (\d{4})')),
    (r'ein Gaming-Handy von #', lambda l: (re.search(r'GameStar, \d\d\.\d\d\.(\d{4})', l.belege).group(1),)),
)


_DATUM = rf'(?:(\d+)\. )?({_M}) (\d{{4}})'


def _lesetage(l, erster, monat_davor, letzter, monat, jahr):
    tage = [(erster, monat_davor or monat)] * bool(erster) + [(letzter, monat)]
    return letzter and len(set(tage)) == len(tage) and all(l.tag('gelesen am', t, m, jahr) for t, m in tage)


# Datum auf der Seite, was es sagt und ob es stimmt. Ein Test darf mehrmals genannt sein, aber jedes Mal richtig
DATEN = (
    *((rf'\b({n}) ?[,(] ?{_DATUM}', f'das Datum von {n}', lambda l, m: l.tag(*m.groups())) for n in ('GameStar', 'Smartzone', 'Deskmodder', 'heise', 'TechRadar')),
    (rf'der Asus-Chef sagte im {_DATUM},', 'der Monat der Aussage von Asus', lambda l, m: l.tag('TechRadar', *m.groups())),
    # „Gelesen am 5. Juni 2027", „am 29. und 30. Dezember 2026" oder „am 31. Mai und 1. Juni 2027"
    (rf'Gelesen am (?:(\d+)\. (?:({_M}) )?und )?{_DATUM}', 'der Lesetag', lambda l, m: _lesetage(l, *m.groups())),
    (rf'Texte und Rezensionen vom {_DATUM}', 'der Monat der Rezensionen', lambda l, m: l.tag('Abzug vom', *m.groups())),
    (r'Preise und Bewertungen vom (\w+ \d{4})', 'der Monat der Preise', lambda l, m: m.group(1) == DATENSTAND),
    (rf'Von Yannick Gerber · {_DATUM}', 'der Tag unter der Ueberschrift',
     lambda l, m: m.group(1) and re.search(f'"dateModified": ?"{m.group(3)}-{_MONAT.index(m.group(2)) + 1:02d}-{int(m.group(1)):02d}"', l.seite)),
)
_BEIDES = 'dass AK77 und Controller nicht zusammen ans Handy passen'
PFLICHT = ((r'Alles auf einmal geht nicht: Der AK77 und ein Controller bringen beide eigene Griffe mit, du kannst nur einen davon benutzen\.', _BEIDES),
           (r'zum Beispiel dem G8 Galileo, statt AK77', _BEIDES), (r'AK77 und einen Controller zusammen benutzen\? (?:¶ )?Nein,', _BEIDES),
           (r'nimm stattdessen einen Controller wie den [^.]*, sofern dein Spiel Controller unterstützt\.', 'dass nicht jedes Spiel einen Controller annimmt'),
           (r'GameStar ?, \d+\. \w+ \d{4} \(Gerät vom Hersteller gestellt\)', 'woher GameStar das Handy hatte'),
           (r'Selbst getestet haben wir keins dieser Handys\.', 'dass wir kein Gaming-Handy getestet haben'))


def _text(markup):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', markup)).replace('\u00a0', ' ')).strip()


def _lesbar(seite, produkte):
    """Titel, Suchtexte, Schema und Hauptteil als Text. Preis und Sterne der Karten kommen aus dem Datenkern und fehlen hier."""
    haupt = re.search(r'<main\b.*</main>', seite, re.S)
    haupt = re.sub(r'<!--.*?-->|<(script|style|svg)\b.*?</\1>', ' ', haupt.group(0) if haupt else '', flags=re.S)
    haupt = re.sub(r'<div class="(?:kauf-fuss|vorab-kauf)">.*?</div>|<span class="kauf-wertung">.*?</span>|<span>★ [^<]*</span>', ' ', haupt, flags=re.S)
    schema = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', seite, re.S):
        schema += [json.loads(f'"{t}"') for t in re.findall(r'"(?:text|name|headline|description)": ?"((?:[^"\\]|\\.)*)"', block)]
    kopf = re.findall(r'<title>(.*?)</title>', seite, re.S) + re.findall(r'(?:name|property)="[^"]*(?:title|description)" content="([^"]*)"|\b(?:alt|title|aria-label)="([^"]*)"', seite.split('<body')[0] + haupt)
    text = _text(' ¶ '.join([*(k if isinstance(k, str) else ''.join(k) for k in kopf), *schema, haupt]))
    for p in sorted(produkte, key=lambda p: -len(p.get('name', ''))):      # „AK77 Controller-Grip (Lüfter + 4 Trigger)"
        text = text.replace(f"{p.get('brand')} {p.get('name')}", f"{p.get('brand')} {re.split(r' [A-Z][a-z]+-', p.get('name', ''))[0]}")
    return text


def befunde(seite, produkte, wurzel='.'):
    """seite: Quelltext von SEITE, produkte: Liste aus products.json. Liefert Saetze, eine leere Liste heisst: in Ordnung."""
    l, aus = _Lage(seite, produkte, wurzel), []
    fehlt = {AK77, CONTROLLER} - set(l.karten())
    if fehlt:
        return [f'{SEITE}: ohne Kaufknopf fuer {", ".join(sorted(fehlt))}. Der Rat der Seite haengt daran']
    aus += [f'{BELEGE}: „{stelle}" steht dort nicht, {SEITE} stuetzt sich darauf ({name})' for name, (_w, stelle) in BELEG.items() if stelle not in l.belege]
    text = _lesbar(seite, produkte)
    aus += [f'{SEITE}: Der Hinweis fehlt, {was} („{satz}")' for satz, was in PFLICHT if not re.search(satz, text)]
    aus += [f'{SEITE}: Dort steht „{m.group(0)}", getestet haben wir keins dieser Handys' for m in re.finditer(r'(?i)\b(?:haben wir|wir haben) (?!keins?\b|(?:noch )?nicht\b)[^.?!]{0,40}?getestet', text)]
    spanne, laenge = l.zahlen(CONTROLLER, 'Handylänge'), float(BELEG['RedMagic, Laenge'][0][0].replace(',', '.'))
    if len(spanne) != 2 or not int(spanne[0]) <= laenge <= int(spanne[1]):
        aus.append(f'{SEITE}: Das RedMagic ({laenge} mm) passt laut Datenkern nicht in den G8 Galileo ({spec(l.by[CONTROLLER], "Handylänge")})')
    # Jedes Datum an seiner Stelle. Was stimmt oder schon gemeldet ist, wird gestrichen
    for muster, was, stimmt in DATEN:
        treffer = list(re.finditer(muster, text))
        aus += [f'{SEITE}: „{m.group(0)}" stimmt nicht mit den Belegen ueberein ({was})' for m in treffer if not stimmt(l, m)]
        if not treffer:
            aus.append(f'{SEITE}: Es fehlt {was}')
        text = re.sub(muster, '·', text)
    # Jede Zahl an ihrem Satz. Was gepruefte Saetze enthalten, wird gestrichen, der Rest hat keine Regel
    for satz, soll in ZAHLEN:
        muster = satz.replace('#', _Z).replace('@', _W)
        treffer = list(re.finditer(muster, text))
        if not treffer:
            aus.append(f'{SEITE}: Der Satz „{satz}" steht nicht mehr da. Weg damit aus ZAHLEN (scripts/gaminghandy.py), oder er heisst jetzt anders')
            continue
        try:
            richtig = tuple(str(x) for x in soll(l))
        except (AttributeError, LookupError, TypeError, ValueError) as e:      # Feld fehlt oder ist anders geschrieben
            aus.append(f'{SEITE}: Zu „{treffer[0].group(0)}" fehlt der Wert im Datenkern oder auf der Bezugsseite ({type(e).__name__})')
            continue
        aus += [f'{SEITE}: Dort steht „{m.group(0)}", richtig ist {" und ".join(richtig)}' for m in treffer if m.groups() != richtig]
        text = re.sub(muster, '·', text)
    text = re.sub(_NAMEN, '·', text)
    aus += [f'{SEITE}: Zu „…{text[max(0, m.start() - 40):m.end() + 25]}…" gibt es keine Regel in ZAHLEN oder DATEN (scripts/gaminghandy.py)'
            for m in re.finditer(rf'(?i:\d+(?:[.,]\d+)*|\b{_W}\b|{_MEHR})|\b{_M}\b', text)]
    return list(dict.fromkeys(aus))


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    with open(SEITE, encoding='utf-8') as f, open('assets/data/products.json', encoding='utf-8') as g:
        liste = befunde(f.read(), json.load(g))
    print('\n'.join(liste) or f'{SEITE}: in Ordnung')
    raise SystemExit(bool(liste))

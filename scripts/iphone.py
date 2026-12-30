#!/usr/bin/env python3
"""iPhones mit USB-C in Millimetern, für /blog/controller-iphone-15-16-usb-c/ und /blog/controller-iphone-duo/.

Maße von Apple, Klemmweiten aus products.json. sync_iphone.py setzt daraus die Bausteine in beide Artikel: Umrisse, Balken und Tabellen
in den ersten, die Zeichnungen zu Anschluss und Seitentaste und die Klemmen mit Bluetooth in den zweiten.
Beleg: brain/03-research/raw/messwerte/2026-12-29-iphone.md. Wer hier ein Maß ändert, trägt dort zuerst die Fundstelle ein.
Wie eine Zahl vor mm aus einem Text gelesen wird, steht in galaxy.py.

Geprüft wird (befunde(), aufgerufen von verify.py):
  0. Jedes Maß aus MODELLE und DUO steht in der Belegdatei in der Zeile seines Modells, zusammen mit derselben Adresse bei Apple. Der
     iPhone-Artikel verlinkt alle Adressen, der Duo-Artikel die zum Duo.
  1. Die Bausteine stehen so in den Artikeln, wie dieses Skript sie baut. Umrisse, Balken, Tabellen und Zeichnungen werden dazu ohne die
     Funktionen unten aus der fertigen Seite gelesen und mit MODELLE, DUO und products.json verglichen.
  2. Was die Artikel aus den Maßen schließen: Jedes iPhone passt der Länge nach in jeden Controller mit Klemmweite, 18 Pro und 18 Pro Max
     sind so groß wie 17 Pro und 17 Pro Max, das Duo passt aufgeklappt in jede Klemme ohne Stecker, ist zugeklappt dicker und offen dünner als
     jedes andere iPhone. Dazu die Aufzählungen in AUSSAGEN.
  3. Jede Zahl vor mm, cm oder „Spielen" im Fließtext beider Artikel hat in ZAHLEN ihren Satz und den einen Wert, der dort stehen muss: aus Maßen
     oder Datenkern gerechnet oder aus BELEGT. Gehört die Zahl zu einem Gerät, steht dessen Name in der Regel. Eine Zahl ohne Regel ist ein Fehler. Ein Preis ist der des Produkts daneben oder steht in ZAHLEN.
  4. Auf allen Seiten und in llms.txt: Nennt ein Satz ein iPhone ab 15 und dazu ein Maß ab 100 mm, gehört die Zahl zu einem genannten Modell
     oder ist eine Klemmweite. „18 Pro" zählt auch ohne „iPhone" davor, solange kein anderes Handy im Satz steht.
  5. „N iPhones vom 15 bis", „N regulär lieferbare Controller fürs iPhone, zu denen", „… 18 Pro Max und N Controllern" und „N regulär lieferbare
     Klemmen ohne Stecker fürs iPhone, zu denen" stimmen, auf allen Seiten und in llms.txt. Ohne „regulär lieferbar" zählt mit, was es gerade nicht
     gibt. „N Klemmen mit Bluetooth" oder „ohne Stecker" allein ist ein Fehler: Der EasySMX M15 kann beides, beim Trust fehlt das Maß, und der
     8BitDo Ultimate Mobile läuft nur unter Android.
  6. Auf allen Seiten und in llms.txt: Wer schreibt, dass der Anschluss aufgeklappt nicht passt, sagt „quer" dazu. Hochkant liegt er am Rand.
Die Falltabelle läuft auf PROBE, sonst würde sie rot, sobald ein Controller nicht mehr lieferbar ist.

Was das nicht sieht:
  * ob die Belegdatei Apple richtig wiedergibt, und ob ein Controller an einem iPhone wirklich sitzt: Hülle und Kamera misst niemand mit
  * ob der Anschluss am Duo dort sitzt, wo ANSCHLUSS es sagt. Das ist an Apples Zeichnung abgelesen, nicht gemessen
  * bei 4 einen zweiten Satz ohne Modellnamen („Das 15 Plus passt. Es ist 163,4 mm lang."), „das 15" ohne „iPhone" im Satz, zwei vertauschte
    Maße im selben Satz und Zahlen unter 100 mm, das sind meist Hüllen
  * bei 3 einen vertauschten Namen auf einer Kaufkarte. Dort hängt der Satz in artikelkarten.py am Produkt
Rot wird auch Richtiges: ein iPhone und ein Galaxy mit Maßen im selben Satz (dann meldet sich galaxy.py). Zwei Sätze daraus machen."""
import glob
import html
import os
import re

from galaxy import KURZ, LINKS, PROBE, RECHTS, RUFNAME, _KEIN_ENDE, _N, _ZAHLWORT, _anteil, _text, _zahlen, ganz, klemmen, komma, produkte, zahl_fehler
from galaxy import masse as galaxy_masse
from produktdaten import anschluss, preis_zahl, spec

ARTIKEL = 'blog/controller-iphone-15-16-usb-c/index.html'
DUO_ARTIKEL = 'blog/controller-iphone-duo/index.html'
BELEG = 'brain/03-research/raw/messwerte/2026-12-29-iphone.md'
_HILFE = 'https://support.apple.com/de-de/'
# (Reihe, Modell, lange Seite, kurze Seite, Dicke, Adresse), alles in Millimetern
MODELLE = (
    ('neu', '18 Pro Max', 163.4, 78.0, 8.75, 'https://www.apple.com/de/iphone-18-pro/specs/'), ('neu', '18 Pro', 150.0, 71.9, 8.75, _HILFE + '148590'),
    ('neu', 'Air', 156.2, 74.7, 5.64, _HILFE + '125092'), ('neu', '17 Pro Max', 163.4, 78.0, 8.75, _HILFE + '125091'),
    ('neu', '17 Pro', 150.0, 71.9, 8.75, _HILFE + '125090'), ('neu', '17', 149.6, 71.5, 7.95, _HILFE + '125089'),
    ('neu', '17e', 146.7, 71.5, 7.80, 'https://www.apple.com/de/iphone-17e/specs/'),
    ('16', '16 Pro Max', 163.0, 77.6, 8.25, _HILFE + '121032'), ('16', '16 Pro', 149.6, 71.5, 8.25, _HILFE + '121031'),
    ('16', '16 Plus', 160.9, 77.8, 7.80, _HILFE + '121030'), ('16', '16', 147.6, 71.6, 7.80, _HILFE + '121029'), ('16', '16e', 146.7, 71.5, 7.80, _HILFE + '122208'),
    ('15', '15 Pro Max', 159.9, 76.7, 8.25, _HILFE + '111828'), ('15', '15 Pro', 146.6, 70.6, 8.25, _HILFE + '111829'),
    ('15', '15 Plus', 160.9, 77.8, 7.80, _HILFE + '111830'), ('15', '15', 147.6, 71.6, 7.80, _HILFE + '111831'),
)
GRUPPEN = (('neu', 'iPhone 17, 18 und Air'), ('16', 'iPhone 16'), ('15', 'iPhone 15'))
DUO = {'zu': (117.8, 84.1, 11.3), 'offen': (164.6, 117.8, 5.2)}
DUO_SEITE = 'https://www.apple.com/de/iphone-duo/specs/'
# Abgelesen an Apples Zeichnung auf DUO_SEITE. offen: so weit von links an der langen Unterkante. zu: Anteil der Dicke, von der Rückseite aus gerechnet
ANSCHLUSS = {'offen': 0.25, 'zu': 0.75}
UMRISSE = ('17e', '16', '18 Pro', 'Air', '16 Plus', '18 Pro Max', 'Duo')
KNAPP = 5                       # bleiben neben dem längsten iPhone weniger Millimeter, nennt der Artikel den Controller knapp
# Zahlen, die niemand ausrechnen kann. Jede steht mit ihrer Fundstelle in der Belegdatei, Tabelle „Einzelne Zahlen"
BELEGT = {'G8 Galileo, Hülle in mm': ('2', '3'), 'X2s, Hülle in mm': ('1',), 'Kishi V3 Pro, Dicke in mm': ('13,5',), 'G8 Plus mit Bluetooth, Länge in mm': ('120', '215'),
          'Duo offen, Tasten rechts, von oben in mm': ('34', '52', '68'),
          'Duo Folio, Preis in €': ('149',), 'iPhone Duo, Preis in €': ('2.299',), 'Spiele am Duo: alle, volles Display, kleines Fenster': ('323', '141', '174')}


def masse(name):
    return next(m[2:5] for m in MODELLE if m[1] == name)


def masse_seite(name):
    return next(m[5] for m in MODELLE if m[1] == name)


def laengste():
    return max(m[2] for m in MODELLE)


def funk(wurzel='.', alle=False):
    """Klemmen fürs iPhone ohne Stecker, am Handy also nur mit Bluetooth. Regulär lieferbar, mit alle=True jede im Sortiment."""
    ohne = {p['detail'] for p in produkte(wurzel) if anschluss(p) == 'bluetooth'}
    return [k for k in klemmen(wurzel, 'ios', alle) if k[0] in ohne]


def stecker(wurzel='.'):
    ohne = funk(wurzel)
    return [k for k in klemmen(wurzel, 'ios') if k not in ohne]


def reicht(name, wurzel='.'):
    """Wie weit ein Controller laut Angebot aufgeht: (von, bis). Auch wenn es ihn gerade nicht gibt, das Maß ändert sich dadurch nicht."""
    for _a, wer, von, bis in klemmen(wurzel, 'ios', alle=True):
        if wer == name:
            return von, bis
    raise LookupError(f'{name} steht nicht mehr mit einer Handylänge im Datenkern')


def beides(wurzel='.'):
    """Klemmen mit Stecker, die auch per Bluetooth koppeln."""
    beide = {p['detail'] for p in produkte(wurzel) if anschluss(p) == 'beides'}
    return [k for k in klemmen(wurzel, 'ios') if k[0] in beide]


def _dicke(mm):
    return f'{mm:.2f}'.replace('.', ',')


# ------------------------------------------------------------------------------------------------ Bausteine
def umrisse(_wurzel='.'):
    """Jedes iPhone hochkant, alle im selben Maßstab. Der Maßstab steht im CSS."""
    zeilen = ''
    for name in UMRISSE:
        duo = name == 'Duo'
        lang, kurz = (DUO['offen'] if duo else masse(name))[:2]
        zeilen += (f'<li><i{" class=" + chr(34) + "gx-knick" + chr(34) if duo else ""} style="--l:{lang};--b:{kurz}" aria-hidden="true"></i><b>{name}</b>'
                   f'{"<small>aufgeklappt</small>" if duo else ""}<span>{ganz(lang)}&nbsp;mm</span></li>\n')
    return ('<figure class="gx-umriss"><figcaption><strong>So groß sind sie im Vergleich</strong><span>Alle im selben Maßstab. Die Zahl ist die '
            f'lange Seite, die zwischen die Griffe muss</span></figcaption>\n<ul>\n{zeilen}</ul></figure>\n')


def tabellen(_wurzel='.'):
    aus = '<div class="gx-tabellen">\n'
    for kennung, titel in GRUPPEN:
        zeilen = [m for m in MODELLE if m[0] == kennung]
        aus += (f'<details{" open" if kennung == "neu" else ""}><summary><strong>{titel}</strong> <span>{len(zeilen)} Modelle</span></summary>\n'
                '<table><thead><tr><th scope="col">Modell</th><th scope="col">Länge</th><th scope="col">Breite</th><th scope="col">Dicke</th></tr></thead>\n<tbody>\n'
                + ''.join(f'<tr><th scope="row">{name}</th><td>{komma(lang)}</td><td>{komma(kurz)}</td><td>{_dicke(dick)}</td></tr>\n'
                          for _r, name, lang, kurz, dick, _q in zeilen)
                + '</tbody></table></details>\n')
    return aus + '</div>\n'


def _zeile(adresse, name, von, bis, klein):
    return (f'<li><a href="{adresse}">{name}</a><span class="gx-bahn"><i style="--a:{_anteil(von or LINKS)};--e:{_anteil(bis)}" aria-hidden="true"></i></span>'
            f'<b>{f"{von} " if von else ""}bis {bis}&nbsp;mm</b><small>{klein}</small></li>\n')


def weiten(wurzel='.'):
    """Je Controller ein Balken von der kleinsten bis zur größten Handylänge."""
    kurz, lang = min(m[2] for m in MODELLE), laengste()
    zeilen = ''.join(_zeile(*k, f'{ganz(k[3] - lang)}&nbsp;mm Luft') for k in klemmen(wurzel, 'ios'))
    return (f'<figure class="gx-weite" style="--von:{_anteil(kurz)};--bis:{_anteil(lang)}"><figcaption><strong>So lang darf dein iPhone sein</strong>'
            f'<span>Klemmweite laut Angebot. <em class="gx-gruen">Grüner Streifen</em>: Hier liegen alle {len(MODELLE)} iPhones vom 15 bis zum 18 Pro Max, '
            f'{ganz(kurz)} bis {ganz(lang)}&nbsp;mm</span></figcaption>\n<ul>\n{zeilen}</ul>\n<p>„Luft“ ist der Platz, der beim längsten Modell '
            f'({ganz(lang)}&nbsp;mm) in der Länge übrig bleibt. Ob eine Hülle dranbleiben darf, sagt die Zahl nicht.</p></figure>\n')


ZEICHEN = {'gut': '✓ passt', 'offen': '? je nach Modell', 'schlecht': '✗ passt nicht'}
LAGEN = (
    ('18pro', 'gut', 'iPhone 18 Pro', 'Der Anschluss sitzt am Ende, genau vor dem Stecker.'),
    ('zu', 'offen', 'Duo zugeklappt', 'Auch am Ende. Er liegt aber näher am Display als bei anderen iPhones.'),
    ('quer', 'schlecht', 'Duo aufgeklappt, quer', 'Der Anschluss sitzt unten. Vor dem Stecker ist keiner.'),
    ('hochkant', 'offen', 'Duo aufgeklappt, hochkant', 'Jetzt liegt er seitlich, aber weit weg von der Mitte. Das Duo steht oben über.'),
)


def _lage(kennung):
    """(Breite zwischen den Griffen, Höhe, Anschluss von links, Anschluss von oben) in Millimetern."""
    if kennung == '18pro':
        lang, kurz, _d = masse('18 Pro')
        return lang, kurz, lang, kurz / 2
    lang, kurz, _d = DUO['zu' if kennung == 'zu' else 'offen']
    return {'zu': (lang, kurz, lang, kurz / 2), 'quer': (lang, kurz, lang * ANSCHLUSS['offen'], kurz),
            'hochkant': (kurz, lang, kurz, lang * (1 - ANSCHLUSS['offen']))}[kennung]


def _griffe(x0, x1, mitte, mit_stecker=True):
    """Zwei Griffe links und rechts vom Gerät, im rechten der Stecker. Die Backen am Gerät reichen von mitte - 40 bis mitte + 26."""
    griff = 'M0 9Q0 0 9 0H36V66H30C25 66 25 94 11 94C1 94-2 84 0 66Z'
    tasten = ''.join(f'<circle class="taste" cx="{x}" cy="{y}" r="2.6"/>' for x, y in ((15, 15), (15, 27), (9, 21), (21, 21)))
    return (f'<g class="griff" transform="translate({x0 - 33:.1f} {mitte - 40:.1f})"><path d="{griff}"/><circle cx="15" cy="21" r="7.5"/>'
            '<path class="kreuz" d="M12.5 40h5v5h5v5h-5v5h-5v-5h-5v-5h5z"/></g>'
            f'<g class="griff" transform="translate({x1 + 33:.1f} {mitte - 40:.1f}) scale(-1 1)"><path d="{griff}"/><circle cx="15" cy="49" r="7.5"/>{tasten}</g>'
            + (f'<rect class="stecker" x="{x1 + 1:.1f}" y="{mitte - 5:.1f}" width="9" height="10" rx="2"/>' if mit_stecker else ''))


def lagen(_wurzel='.'):
    """Vier Geräte zwischen zwei Griffen, alle im selben Maßstab: blau der Anschluss am iPhone, orange der Stecker im Griff."""
    zellen = ''
    for kennung, urteil, titel, wort in LAGEN:
        breit, hoch, px, py = _lage(kennung)
        x0, y0 = 125 - breit / 2, 4
        mitte = y0 + (hoch / 2 if kennung == 'quer' else py)
        port = ((x0 + px - 7, y0 + hoch - 3.5, 14, 5) if kennung == 'quer' else (x0 + breit - 4, y0 + py - 7, 5, 14))
        falz = {'quer': f'M125 {y0 + 1}V{y0 + hoch - 1:.1f}', 'hochkant': f'M{x0 + 1:.1f} {y0 + hoch / 2:.1f}H{x0 + breit - 1:.1f}'}.get(kennung)
        zellen += (f'<li><svg viewBox="0 0 250 {max(mitte + 56, y0 + hoch + 5):.0f}" aria-hidden="true"><rect class="geraet" data-lage="{kennung}" x="{x0:.1f}" y="{y0}" '
                   f'width="{breit}" height="{hoch}" rx="9"/>{f"<path class=" + chr(34) + "falz" + chr(34) + f" d=" + chr(34) + falz + chr(34) + "/>" if falz else ""}'
                   f'{_griffe(x0, x0 + breit, mitte)}<rect class="port" x="{port[0]:.1f}" y="{port[1]:.1f}" width="{port[2]}" height="{port[3]}" rx="2"/></svg>\n'
                   f'<span class="karten-schild {urteil}">{ZEICHEN[urteil]}</span> <b>{titel}</b> <small>{wort}</small></li>\n')
    return ('<figure class="duo-lagen"><figcaption><strong>Trifft der Stecker den Anschluss?</strong><span>Alle im selben Maßstab. '
            '<em class="duo-blau">Blau</em>: USB-C-Anschluss am iPhone. <em class="duo-orange">Orange</em>: Stecker im rechten Griff</span></figcaption>\n'
            f'<ul>\n{zellen}</ul></figure>\n')


TASTEN = (
    ('mittig', 'schlecht', '✗ drückt', 'Duo in der Mitte', 'Der rechte Griff liegt auf der Seitentaste und auf der Kamerasteuerung.'),
    ('oben', 'gut', '✓ Seitentaste frei', 'Duo nach oben geschoben', 'So machen es Tester. Das Duo ragt oben heraus und wird kopflastig, die Kamerasteuerung bleibt unter dem Griff.'),
)


def tasten(_wurzel='.'):
    """Die rechte Hälfte des offenen Duo, quer im Griff ohne Stecker. Liegt die Seitentaste darunter? Der Griff bleibt stehen, das Duo rutscht."""
    breit, hoch, _d = DUO['offen']
    von, bis, kamera = map(int, BELEGT['Duo offen, Tasten rechts, von oben in mm'])
    zellen, x0 = '', 125 - breit / 2
    mitte = 4 + bis + 2 + 40      # Backen beginnen bei mitte - 40, nach oben geschoben also 2 mm unter der Seitentaste
    for kennung, urteil, schild, titel, wort in TASTEN:
        y0 = 4 if kennung == 'oben' else mitte - hoch / 2
        zellen += (f'<li><svg viewBox="108 0 142 {mitte + hoch / 2 + 4:.0f}" aria-hidden="true"><rect class="geraet" data-lage="{kennung}" x="{x0:.1f}" y="{y0:.1f}" width="{breit}" height="{hoch}" rx="9"/>'
                   f'<path class="falz" d="M125 {y0 + 1:.1f}V{y0 + hoch - 1:.1f}"/>{_griffe(x0, x0 + breit, mitte, False)}'
                   f'<rect class="knopf" x="{x0 + breit - 2:.1f}" y="{y0 + von:.1f}" width="5" height="{bis - von}" rx="2"/>'
                   f'<circle class="knopf" cx="{x0 + breit + .5:.1f}" cy="{y0 + kamera:.1f}" r="3.2"/></svg>\n'
                   f'<span class="karten-schild {urteil}">{schild}</span> <b>{titel}</b> <small>{wort}</small></li>\n')
    return ('<figure class="duo-lagen duo-tasten"><figcaption><strong>Hier drückt der rechte Griff</strong><span>Die rechte Hälfte des offenen Duo, quer gehalten. <em class="duo-orange">Orange</em>: '
            'oben die Seitentaste, darunter die Kamerasteuerung, nach Apples Zeichnung. Der Griff ist nur ein Beispiel</span></figcaption>\n'
            f'<ul>\n{zellen}</ul></figure>\n')


def dicken(_wurzel='.'):
    """Blick auf die Seite mit dem Anschluss: iPhone 18 Pro und Duo zugeklappt liegen auf dem Rücken, beide im selben Maßstab."""
    (_l, b1, d1), (_m, b2, d2) = masse('18 Pro'), DUO['zu']
    x2, boden = 88, 16
    hoch1, hoch2 = boden - d1 / 2, boden - d2 * ANSCHLUSS['zu']
    return ('<figure class="duo-dicken"><figcaption><strong>Zugeklappt liegt der Anschluss höher</strong><span>Blick auf die Seite mit dem Anschluss, beide liegen auf dem Rücken. '
            '<em class="duo-linie">Gestrichelt</em>: so hoch sitzt er am iPhone 18 Pro</span></figcaption>\n'
            f'<svg viewBox="0 0 174 18" aria-hidden="true"><rect class="geraet" data-lage="18pro" x="1" y="{boden - d1:.2f}" width="{b1}" height="{d1}" rx="3"/>'
            f'<rect class="geraet" data-lage="zu" x="{x2}" y="{boden - d2:.2f}" width="{b2}" height="{d2}" rx="3"/><path class="falz" d="M{x2 + 1} {boden - d2 / 2:.2f}H{x2 + b2 - 1:.1f}"/>'
            f'<path class="hoehe" d="M1 {hoch1:.2f}H{x2 + b2:.1f}"/>'
            f'<rect class="port" x="{1 + b1 / 2 - 4.5:.2f}" y="{hoch1 - 1.3:.2f}" width="9" height="2.6" rx="1.3"/>'
            f'<rect class="port" x="{x2 + b2 / 2 - 4.5:.2f}" y="{hoch2 - 1.3:.2f}" width="9" height="2.6" rx="1.3"/></svg>\n'
            f'<p><span><b>iPhone 18 Pro</b> {_dicke(d1)}&nbsp;mm dick</span> <span><b>Duo zugeklappt</b> {komma(d2)}&nbsp;mm dick</span></p></figure>\n')


def _duo_wort(von, bis):
    """Was unter der Klemmweite steht: passt das Duo der Länge nach, offen und zu?"""
    auf, zu = DUO['offen'][0], DUO['zu'][0]
    return (f'offen: {"passt" if (von or 0) <= auf <= bis else "zu lang"}', f'zu: {"ohne Angabe" if von is None else "passt" if von <= zu <= bis else "zu kurz"}')


def funkweiten(wurzel='.'):
    zu, auf = DUO['zu'][0], DUO['offen'][0]
    zeilen = ''.join(_zeile(*k, '<br>'.join(_duo_wort(*k[2:]))) for k in funk(wurzel))
    return (f'<figure class="gx-weite gx-duo" style="--fold:{_anteil(zu)};--auf:{_anteil(auf)}"><figcaption><strong>So weit gehen sie auf</strong>'
            f'<span>Klemmweite laut Angebot, nur Controller ohne Stecker. <em class="gx-strich">Gestrichelt</em>: Duo zugeklappt, {ganz(zu)}&nbsp;mm. '
            f'<em class="gx-linie">Durchgezogen</em>: Duo aufgeklappt und quer, {ganz(auf)}&nbsp;mm</span></figcaption>\n<ul>\n{zeilen}</ul>\n'
            f'<p>Das ist nur die Länge. Zugeklappt ist das Duo mit {komma(DUO["zu"][2])}&nbsp;mm auch dicker als jedes andere iPhone mit USB-C, offen mit '
            f'{komma(DUO["offen"][2])}&nbsp;mm dünner als jedes andere.</p></figure>\n')


BAUSTEINE = {ARTIKEL: {'umrisse': umrisse, 'tabellen': tabellen, 'weiten': weiten}, DUO_ARTIKEL: {'lagen': lagen, 'dicken': dicken, 'tasten': tasten, 'funkweiten': funkweiten}}


def _rahmen(name):
    return f'<!-- IPHONE:{name}:START (scripts/iphone.py) -->\n', f'<!-- IPHONE:{name}:ENDE -->\n'


def setze(artikel, seite, wurzel='.'):
    """Die Bausteine eines Artikels neu setzen. Fehlt ein Platzhalter oder steht er doppelt, bricht das ab."""
    for name, bau in BAUSTEINE[artikel].items():
        anfang, ende = _rahmen(name)
        if seite.count(anfang) != 1 or seite.count(ende) != 1 or seite.index(anfang) > seite.index(ende):
            raise ValueError(f'{artikel}: Platzhalter IPHONE:{name} fehlt oder steht nicht genau einmal da')
        i, j = seite.index(anfang) + len(anfang), seite.index(ende)
        seite = seite[:i] + bau(wurzel) + seite[j:]
    return seite


# ------------------------------------------------------------------------------------------------ Prüfung
def beleg_fehler(text):
    zeilen = {z.strip() for z in text.splitlines()}
    soll = [m[1:] for m in MODELLE] + [(f'Duo, {zustand}', *werte, DUO_SEITE) for zustand, werte in DUO.items()]
    kopf = [f'| {n} | {komma(lang)} × {komma(kurz)} × {_dicke(dick)} | {adresse} |' for n, lang, kurz, dick, adresse in soll]
    aus = [f'{BELEG}: Die Zeile „{z}" fehlt' for z in kopf if z not in zeilen]
    kopf = [f'| {was} | {" / ".join(werte)} | ' for was, werte in BELEGT.items()]
    return aus + [f'{BELEG}: In der Tabelle „Einzelne Zahlen" fehlt die Zeile „{z}…"' for z in kopf if not any(x.startswith(z) for x in zeilen)]


def _balken_fehler(artikel, seite, wurzel, anzahl, klein):
    """Die Balken aus der fertigen Seite, gegen products.json. klein(von, bis) ist der Text unter der Klemmweite."""
    roh = {p['detail']: spec(p, 'Handylänge') for p in produkte(wurzel)}
    gelesen = re.findall(r'<li><a href="([^"]+)">[^<]*</a><span class="gx-bahn"><i style="--a:([\d.]+);--e:([\d.]+)"[^>]*></i></span><b>(.*?)</b><small>(.*?)</small></li>', seite)
    aus = [] if len(gelesen) == anzahl else [f'{artikel}: {len(gelesen)} Balken lesbar, es müssten {anzahl} sein']
    for adresse, a, e, wort, unten in gelesen:
        zahlen = [int(z) for z in re.findall(r'\d+', wort)]
        links, rechts = (LINKS + float(x) * (RECHTS - LINKS) for x in (a, e))
        von = zahlen[0] if len(zahlen) == 2 else None
        if wort.replace('&nbsp;', ' ') != roh.get(adresse) or abs(rechts - zahlen[-1]) > 0.1 or abs(links - (von or LINKS)) > 0.1 or _text(unten) != klein(von, zahlen[-1]):
            aus.append(f'{artikel}: Balken zu {adresse} geht von {links:.0f} bis {rechts:.0f} mm, daneben steht „{_text(wort)}" und „{_text(unten)}", im Datenkern „{roh.get(adresse)}"')
    return aus


def _gelesen_iphone(seite, wurzel):
    """Umrisse, Tabellen und Balken aus der fertigen Seite, ohne die Funktionen oben."""
    soll = {m[1]: m[2:5] for m in MODELLE} | {'Duo': DUO['offen']}
    bild = re.search(r'<figure class="gx-umriss">.*?</figure>', seite, re.S)
    kaesten = re.findall(r'<li><i(?: class="gx-knick")? style="--l:([\d.]+);--b:([\d.]+)"[^>]*></i><b>(.*?)</b>(?:<small>.*?</small>)?<span>(\d+)&nbsp;mm</span></li>', bild.group(0) if bild else '')
    aus = [] if len(kaesten) == len(UMRISSE) else [f'{ARTIKEL}: {len(kaesten)} Umrisse lesbar, es müssten {len(UMRISSE)} sein']
    for lang, breit, name, zahl in kaesten:
        if (float(lang), float(breit)) != soll.get(name, ())[:2] or abs(int(zahl) - soll[name][0]) > 0.5:
            aus.append(f'{ARTIKEL}: Umriss „{name}": {lang} × {breit}, beschriftet mit {zahl} mm, das passt nicht zu MODELLE ({soll.get(name)})')
    zeilen = re.findall(r'<tr><th scope="row">([^<]*)</th><td>([\d,]+)</td><td>([\d,]+)</td><td>([\d,]+)</td></tr>', seite)
    if len(zeilen) != len(MODELLE):
        aus.append(f'{ARTIKEL}: Die Tabellen haben {len(zeilen)} Zeilen, MODELLE hat {len(MODELLE)}')
    for name, *werte in zeilen:
        if tuple(float(w.replace(',', '.')) for w in werte) != soll.get(name):
            aus.append(f'{ARTIKEL}: In der Tabelle steht „{name}" mit {" × ".join(werte)}, das passt nicht zu MODELLE')
    return aus + _balken_fehler(ARTIKEL, seite, wurzel, len(klemmen(wurzel, 'ios')), lambda _von, bis: f'{int(bis - max(m[2] for m in MODELLE) + 0.5)} mm Luft')


_RECHTECK = r'<rect class="(geraet|port|stecker)"(?: data-lage="(\w+)")? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"'


def _gelesen_duo(seite, wurzel):
    """Zeichnungen und Balken aus der fertigen Seite: Stimmen die Größen, und sitzt der Anschluss da, wo die Beschriftung es sagt?"""
    aus = []
    pro = next(m for m in MODELLE if m[1] == '18 Pro')
    zu, auf = DUO['zu'], DUO['offen']
    soll = {'18pro': (pro[2], pro[3]), 'zu': zu[:2], 'quer': auf[:2], 'hochkant': (auf[1], auf[0])}
    bild = re.search(r'<figure class="duo-lagen">.*?</figure>', seite, re.S)
    zellen = re.findall(r'<li><svg.*?</li>', bild.group(0) if bild else '', re.S)
    if len(zellen) != 4:
        aus.append(f'{DUO_ARTIKEL}: {len(zellen)} Zeichnungen lesbar, es müssten 4 sein')
    for zelle in zellen:
        teile = {art: (lage, *map(float, werte)) for art, lage, *werte in re.findall(_RECHTECK, zelle)}
        if set(teile) != {'geraet', 'port', 'stecker'}:
            aus.append(f'{DUO_ARTIKEL}: In einer Zeichnung fehlen Gerät, Anschluss oder Stecker')
            continue
        (lage, x, y, b, h), (_a, px, py, pb, ph), (_c, sx, sy, sb, sh) = teile['geraet'], teile['port'], teile['stecker']
        am_ende, mitte = px + pb >= x + b - 0.2, abs(py + ph / 2 - y - h / 2) < 0.2
        trifft = am_ende and abs(py + ph / 2 - sy - sh / 2) < 0.2 and sx >= x + b
        wo = {'18pro': am_ende and mitte and trifft, 'zu': am_ende and mitte and trifft, 'quer': not am_ende and py + ph >= y + h - 0.2 and px + pb < x + b / 2,
              'hochkant': trifft and not mitte}
        wort = {'18pro': '✓', 'zu': '?', 'quer': '✗', 'hochkant': '?'}
        if (b, h) != soll.get(lage) or not wo[lage] or f'>{wort[lage]} ' not in zelle:
            aus.append(f'{DUO_ARTIKEL}: Die Zeichnung „{lage}" ist {b} × {h} mm groß, der Anschluss liegt bei {px - x:.0f} / {py - y:.0f} mm. Das passt nicht zu DUO, ANSCHLUSS oder dem Schild')
    # Liegt die Seitentaste unter der Backe des rechten Griffs, und sagt das Schild dasselbe? Tasten: Maße aus der Belegdatei
    bild = re.search(r'<figure class="duo-lagen duo-tasten">.*?</figure>', seite, re.S)
    griffe = {}
    for zelle in re.findall(r'<li><svg.*?</li>', bild.group(0) if bild else '', re.S):
        m = re.search(r'data-lage="(\w+)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*? ([\d.]+)\) scale\(-1 1\).*?<rect class="knopf" x="([\d.]+)" y="([\d.]+)" '
                      r'width="([\d.]+)" height="([\d.]+)" rx="2"/><circle class="knopf" cx="([\d.]+)" cy="([\d.]+)"', zelle, re.S)
        if not m:
            aus.append(f'{DUO_ARTIKEL}: In der Zeichnung zur Seitentaste fehlen Gerät, rechter Griff oder Tasten')
            continue
        lage, (x, y, b, h, backe, tx, ty, tb, th, cx, cy) = m.group(1), map(float, m.groups()[1:])
        am_rand = tx < x + b < tx + tb and abs(cx - x - b) < 1
        drueckt = backe < ty + th and ty < backe + 66
        maße = tuple(f'{round(z, 1):g}' for z in (ty - y, ty - y + th, cy - y))
        griffe[lage] = drueckt
        if (backe < cy < backe + 66) != ('Kamerasteuerung' in zelle):
            aus.append(f'{DUO_ARTIKEL}: Die Zeichnung zur Seitentaste, „{lage}", sagt zur Kamerasteuerung etwas anderes, als sie zeigt')
        if (b, h) != auf[:2] or abs(x + b / 2 - 125) > .1 or not am_rand or maße != BELEGT['Duo offen, Tasten rechts, von oben in mm'] or ('>✗ drückt<' in zelle) != drueckt or ('>✓ Seitentaste frei<' in zelle) == drueckt:
            aus.append(f'{DUO_ARTIKEL}: Die Zeichnung zur Seitentaste, „{lage}", passt nicht zu den Maßen in {BELEG} oder zu ihrem Schild')
    if griffe != {'mittig': True, 'oben': False}:
        aus.append(f'{DUO_ARTIKEL}: Die Zeichnung zur Seitentaste zeigt {griffe}, sie soll einmal gedrückt und einmal frei zeigen')
    seitlich = re.search(r'<figure class="duo-dicken">.*?</figure>', seite, re.S)
    werte = {lage or art: (float(b), float(h)) for art, lage, _x, _y, b, h in re.findall(_RECHTECK, seitlich.group(0) if seitlich else '')}
    if (werte.get('18pro'), werte.get('zu')) != ((pro[3], pro[4]), zu[1:]):
        aus.append(f'{DUO_ARTIKEL}: Die Ansicht von der Seite zeigt {werte}, nicht die Maße aus MODELLE und DUO')
    return aus + _balken_fehler(DUO_ARTIKEL, seite, wurzel, len(funk(wurzel)), lambda von, bis: (
        f'offen: {"passt" if (von or 0) <= auf[0] <= bis else "zu lang"} zu: {"ohne Angabe" if von is None else "zu kurz" if von > zu[0] else "passt"}'))


# Aufzählungen: Artikel -> (woran man den Satz erkennt, aus welcher Liste, welche Controller er nennen muss, was das heißt)
AUSSAGEN = {
    ARTIKEL: (
        (r'\bKnapp wird es\b', lambda w: klemmen(w, 'ios'), lambda _von, bis: bis - laengste() < KNAPP, f'bei denen keine {KNAPP} mm für die Hülle bleiben'),
        (r'\bIn der Grafik oben stehen\b', funk, lambda _von, _bis: True, 'ohne Stecker, die regulär lieferbar sind')),
    DUO_ARTIKEL: (
        (r'\bzugeklappte Duo zu kurz\b', lambda w: klemmen(w, 'ios'), lambda von, _bis: (von or 0) > DUO['zu'][0], 'für die das zugeklappte Duo zu kurz ist'),
        (r'\bk(?:ann|önnen) auch Bluetooth\b', beides, lambda _von, _bis: True, 'mit Stecker, die auch Bluetooth können'),
        (r'\bkeine Untergrenze\b', funk, lambda von, _bis: von is None, 'ohne Stecker, zu denen das Angebot keine Untergrenze nennt'),
        (r'\bpasst es so nur in\b', funk, lambda von, bis: von is not None and von <= DUO['offen'][1] <= bis, 'ohne Stecker, in die das gedrehte Duo laut Angebot passt'),
        (r'\bDer Länge nach passt es zugeklappt\b', stecker, lambda von, bis: von is not None and von <= DUO['zu'][0] <= bis, 'mit Stecker, in die das zugeklappte Duo der Länge nach passt')),
}


def aussagen_fehler(artikel, text, wurzel='.'):
    aus = []
    saetze = _saetze(text)
    alle = klemmen(wurzel, 'ios', alle=True)
    for muster, liste, trifft, wort in AUSSAGEN[artikel]:
        soll = {name for _a, name, von, bis in liste(wurzel) if trifft(von, bis)}
        gefunden = [s for s in saetze if re.search(muster, s)]
        if soll and not gefunden:
            aus.append(f'{artikel}: Der Satz mit „{muster.replace(chr(92) + "b", "")}" ist weg, AUSSAGEN in scripts/iphone.py prüft nichts mehr')
        for s in gefunden:
            ist = {name for _a, name, *_ in alle if re.search(RUFNAME.get(name) or re.escape(name) + r'(?![\w])(?! Pro)', s)}
            if ist != soll:
                aus.append(f'{artikel}: Controller, {wort}, sind {", ".join(sorted(soll)) or "keine"}. Der Satz nennt {", ".join(sorted(ist)) or "keinen"}: „{s[:160]}"')
    return aus


# Artikel -> (Satzstück, was an den mit # markierten Stellen stehen muss). Jede Zahl vor mm, cm, € und „Spielen" braucht hier eine Zeile, außer
# Preise, die neben ihrem Produkt stehen. Eine Zeile, deren Satz es nicht mehr gibt, darf weg.
ZAHLEN = {
    ARTIKEL: (
        ('messen dort # bis # mm', lambda w: (komma(min(m[2] for m in MODELLE)), komma(laengste()))),
        (r'beim GameSir X2s\. Er geht bis # mm, und Hüllen dürfen laut Angebot höchstens # mm dick sein', lambda w: (str(reicht('GameSir X2s', w)[1]), *BELEGT['X2s, Hülle in mm'])),
        ('taugt der X2s nicht, das Angebot erlaubt höchstens # mm', lambda w: BELEGT['X2s, Hülle in mm']),
        (r'Beim EasySMX M15 soll die Hülle ab\. Das rät das Angebot, obwohl der Länge nach # mm frei bleiben', lambda w: (ganz(reicht('EasySMX M15', w)[1] - laengste()),)),
        (r'GameSir G8 Galileo passte laut einer \w+ schon mit # bis # mm dicker Hülle nicht mehr', lambda w: BELEGT['G8 Galileo, Hülle in mm']),
        ('Beim Razer Kishi V3 Pro nennt das Angebot eine Grenze: # mm dick', lambda w: BELEGT['Kishi V3 Pro, Dicke in mm']),
        ('iPhone Air\\b.{0,90}?Es ist nur # mm dünn', lambda w: (_dicke(masse('Air')[2]),)),
        ('Das 18 Pro ist # mm lang wie das 17 Pro, das 18 Pro Max # mm wie das 17 Pro Max', lambda w: (komma(masse('18 Pro')[0]), komma(masse('18 Pro Max')[0])))),
    DUO_ARTIKEL: (
        ('rund # cm neben (?:die|der) Mitte', lambda w: (ganz(DUO['offen'][0] * (.5 - ANSCHLUSS['offen']) / 10),)),
        ('rund # mm (?:Unterschied|höher als beim iPhone 18 Pro)', lambda w: (ganz(DUO['zu'][2] * ANSCHLUSS['zu'] - masse('18 Pro')[2] / 2),)),
        ('koppelt der X2s, fürs offene Duo bleiben ihm aber nur # mm Luft', lambda w: (ganz(reicht('GameSir X2s', w)[1] - DUO['offen'][0]),)),
        ('abxylute S8 Bluetooth Controller[^€]{0,140}?Geht bis # mm auf, das offene Duo braucht #', lambda w: (str(reicht('abxylute S8', w)[1]), ganz(DUO['offen'][0]))),
        ('nur # mm breit', lambda w: (ganz(DUO['offen'][1]),)),
        ('ShanWan beginn(?:en|t) bei # mm', lambda w: tuple({str(k[2]) for k in funk(w) if k[1].startswith('ShanWan')})),
        ('Galaxy Z Fold7, das offen sogar nur # mm dünn ist', lambda w: (komma(galaxy_masse('Z Fold7', 'offen')[2]),)),
        ('Die andere koppelt per Bluetooth und nimmt laut Anleitung Handys von # bis # mm', lambda w: BELEGT['G8 Plus mit Bluetooth, Länge in mm']),
        ('der G8 Plus in der Fassung mit Bluetooth, laut Anleitung bis # mm', lambda w: BELEGT['G8 Plus mit Bluetooth, Länge in mm'][1:]),
        ('das Folio kostet # €', lambda w: BELEGT['Duo Folio, Preis in €']),
        ('es kostet ab # €', lambda w: BELEGT['iPhone Duo, Preis in €']),
        ('Liste mit # beliebten Spielen', lambda w: _spiele()[:1]),
        ('# Spiele füllen das Display, # laufen im kleinen Fenster, bei den übrigen (\\w+) geht', lambda w: _spiele()[1:])),
}
# So heißen Geräte im Text, wenn der volle Name schon gefallen ist. Fehlt einer hier, gehört sein Preis zum Produkt davor
SPITZNAME = {'S8': 'abxylute-s8', 'X2s': 'gamesir-x2s', 'M15': 'easysmx-m15', 'Trust GXT 735G': 'trust-gxt-rgb', 'GXT 735G': 'trust-gxt-rgb', 'Trust': 'trust-gxt-rgb',
             'Backbone One (2. Generation)': 'backbone-one-2', 'Backbone One': 'backbone-one-2'}
# „Genauso groß wie das 17 Pro", „lang wie das 17 Pro": Beide Modelle müssen gleich groß sein
_GLEICH = re.compile(r'\b(1[5-9]e?(?: Pro Max| Pro| Plus)?)\b[^.¶!]{0,30}\bwie das (1[5-9]e?(?: Pro Max| Pro| Plus)?)\b')
_PREIS = re.compile(r'(?<![\d.,])(\d{1,3}(?:\.\d{3})*(?:,\d\d)?)\s?(?:€|Euro\b)')


def _spiele():
    alle, voll, klein = BELEGT['Spiele am Duo: alle, volles Display, kleines Fenster']
    return alle, voll, klein, _ZAHLWORT[int(alle) - int(voll) - int(klein)]


def _saetze(text):
    return [s for s in re.split(r'(?<=[.!?])["\s]+|["¶]', _KEIN_ENDE.sub(r'\1', text)) if s]


def zahlen_fehler(artikel, text, wurzel='.'):
    """Jede Zahl an ihrem Satz geprüft und dann gestrichen. Was übrig bleibt, hat keine Regel oder ist der Preis eines Produkts."""
    aus = []
    for satz, rechnung in ZAHLEN[artikel]:
        muster = satz.replace('#', r'(\d+(?:[.,]\d+)*)')
        treffer = list(re.finditer(muster, text))
        try:
            soll = rechnung(wurzel) if treffer else None
            aus += [f'{artikel}: Dort steht „{m.group(0)}", richtig ist {" und ".join(soll) or "keine Zahl"}' for m in treffer if m.groups() != soll]
        except LookupError as e:
            aus.append(f'{artikel}: {e.args[0]}. Dort steht noch „{treffer[0].group(0)}"')
        text = re.sub(muster, '·', text)
    fremd = sorted(_zahlen(text)) + sorted(set(re.findall(r'\d+ (?:\w+ )?Spielen?\b', text)))
    if fremd:
        aus.append(f'{artikel}: Zu {", ".join(fremd)} gibt es keine Regel in ZAHLEN (scripts/iphone.py)')
    # Preise: „36 Euro (GameSir X5 Lite)" gehört zur Klammer dahinter, sonst zum letzten Produkt davor im selben Satz
    namen = {n: p for p in produkte(wurzel) for n in (KURZ.get(p['slug']), p['name'], f"{p['brand']} {p['name']}", *(n for n, s in SPITZNAME.items() if s == p['slug'])) if n}
    liste = sorted(namen, key=len, reverse=True)
    for s in _saetze(re.sub(r'(?<!\w)(?:' + '|'.join(map(re.escape, liste)) + r')(?!\w)', lambda m: f'«{liste.index(m.group(0))}»', text)):
        for m in _PREIS.finditer(s):
            dahinter, davor = re.match(r'\s?\(«(\d+)»', s[m.end():]), re.findall(r'«(\d+)»', s[:m.start()])
            p = namen[liste[int(dahinter.group(1) if dahinter else davor[-1])]] if dahinter or davor else None
            if p is None:
                aus.append(f'{artikel}: Zu {m.group(1)} € steht im Satz kein Produkt und in ZAHLEN keine Regel (scripts/iphone.py)')
            elif m.group(1) != str(preis_zahl(p)):
                aus.append(f'{artikel}: {p["brand"]} {p["name"]} steht mit {m.group(1)} € im Text, im Datenkern mit {preis_zahl(p)} €')
    return list(dict.fromkeys(aus))      # Seite und Schema sagen dasselbe


def schluss_fehler(wurzel='.'):
    """Stimmt noch, was die Artikel aus den Maßen schließen?"""
    aus = [f'{ARTIKEL} sagt, jedes iPhone passe der Länge nach in jeden Controller mit Klemmweite. Das iPhone {m[1]} ({komma(m[2])} mm) passt nicht in den {name} ({von or 0} bis {bis} mm)'
           for m in MODELLE for _a, name, von, bis in klemmen(wurzel, 'ios') if not (von or 0) <= m[2] <= bis]
    aus += [f'{ARTIKEL} sagt, das iPhone {neu} sei so groß wie das {alt}. Das stimmt nicht mehr' for neu, alt in (('18 Pro', '17 Pro'), ('18 Pro Max', '17 Pro Max')) if masse(neu) != masse(alt)]
    aus += [f'{DUO_ARTIKEL} sagt, aufgeklappt passe das Duo der Länge nach in jede Klemme ohne Stecker. In den {name} ({von or 0} bis {bis} mm) passt es nicht'
            for _a, name, von, bis in funk(wurzel) if not (von or 0) <= DUO['offen'][0] <= bis]
    aus += [f'{DUO_ARTIKEL} sagt, zugeklappt sei das Duo dicker und offen dünner als jedes andere iPhone. Das iPhone {m[1]} ist {_dicke(m[4])} mm dick'
            for m in MODELLE if not DUO['offen'][2] < m[4] < DUO['zu'][2]]
    if not funk(wurzel) or not stecker(wurzel):
        aus.append(f'scripts/iphone.py liest {len(funk(wurzel))} Klemmen ohne und {len(stecker(wurzel))} mit Stecker aus products.json')
    return aus


def _haupt(seite, namen=()):
    """Hauptteil ohne die genannten Bausteine, dazu Titel, Suchtext und Schema."""
    text = seite[seite.find('<main'):seite.rfind('</main>')] if '<main' in seite else seite
    for name in namen:
        anfang, ende = _rahmen(name)
        if anfang in text and ende in text:
            text = text[:text.index(anfang)] + ' ' + text[text.index(ende):]
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', seite, re.S)
    meta = re.findall(r'<title>(.*?)</title>', seite, re.S) + re.findall(r'\b(?:content|alt|title|aria-label)="([^"]*)"', seite)
    return text, '\n'.join(_text(x) for x in schema + meta)


def artikel_fehler(artikel, seite, wurzel='.'):
    aus = []
    try:
        if setze(artikel, seite, wurzel) != seite:
            aus.append(f'{artikel}: Die Bausteine weichen von scripts/iphone.py ab. Neu setzen: sync_iphone.py')
    except ValueError as e:
        aus.append(str(e))
    aus += (_gelesen_duo if artikel == DUO_ARTIKEL else _gelesen_iphone)(seite, wurzel)
    text, dazu = _haupt(seite, BAUSTEINE[artikel])
    # In den Kaufkarten steht der Preis weit vom Namen weg, er kommt aus dem Datenkern. Die Sätze der Karten werden mitgelesen
    text = re.sub(r'<div class="(?:kauf-fuss|vorab-kauf)">.*?</div>', ' ', text, flags=re.S)
    # „¶": Mit dem Absatz endet der Satz auch ohne Punkt, sonst gehörte ein Preis zum Namen aus der Karte davor
    text = _text(re.sub(r'</(?:p|li|div|dt|dd|td|th|h[1-6]|summary|figcaption)>', ' ¶ ', text)) + ' ¶ ' + dazu
    aus += aussagen_fehler(artikel, text, wurzel) + zahlen_fehler(artikel, text, wurzel)
    if artikel == ARTIKEL:
        groessen = {m[1]: m[2:5] for m in MODELLE}
        aus += [f'{artikel}: „{m.group(0)}" stimmt nicht, die Maße in MODELLE sind verschieden' for m in _GLEICH.finditer(text) if groessen.get(m.group(1)) != groessen.get(m.group(2))]
        aus += zahl_fehler(artikel, re.compile(_N + r'Controllern? aus unserer Grafik\b'), len(klemmen(wurzel, 'ios')), 'Controller in der Grafik', text)
        aus += zahl_fehler(artikel, re.compile(r'(?i)In der Grafik oben stehen ' + _N[4:] + r'Klemmen ohne Stecker\b'), len(funk(wurzel)), 'Klemmen ohne Stecker in der Grafik', text)
    for adresse in ([DUO_SEITE] if artikel == DUO_ARTIKEL else [m[5] for m in MODELLE]):
        if f'href="{adresse}"' not in seite:
            aus.append(f'{artikel} verlinkt die Seite von Apple mit den Maßen nicht ({adresse})')
    return aus


# „iPhone 17 Pro Max", „iPhone-17-Pro", „iPhone Air" und, sobald ein iPhone im Satz steht, auch „18 Pro" und „das Duo" allein
_NAME = re.compile(r'(?i)(?<![\w,.])(?:iPhone[\s-]?)?(1[5-9])(?:[\s-]?(Pro[\s-]?Max|Pro|Plus|e))?(?![\w,.]*\d|\s?(?:mm|cm|%|€|Euro|Zoll|Watt|W|Stunden|Minuten|Uhr)\b)(?!\w)|\biPhone[\s-]?(Air|Duo)\b|\bdas (?:\w+ )?(Air|Duo)\b')
_FREMD = re.compile(r'(?i)\b(?:Galaxy|Samsung|Pixel|Xiaomi|Redmi|Poco|OnePlus|Oppo|Vivo|Realme|Honor|Huawei|Motorola|Nothing|Xperia|Red ?Magic|ROG|iPad|MacBook)')


def _namen(text):
    """Die iPhones ab 15 in einem Satz, geschrieben wie in MODELLE. Ohne „iPhone" im Satz zählen „18 Pro" und „das Duo", „das 15" nicht."""
    ohne = not re.search(r'(?i)\biPhones?\b', text)
    if ohne and _FREMD.search(text):
        return set()
    aus = set()
    for m in _NAME.finditer(text):
        zahl, zusatz, wort, allein = m.groups()
        if zahl and ohne and not zusatz:
            continue
        if zahl:
            zusatz = re.sub(r'[\s-]+', ' ', zusatz or '').title().replace('Promax', 'Pro Max')
            aus.add(zahl + 'e' if zusatz == 'E' else f'{zahl} {zusatz}'.strip())
        else:
            aus.add((wort or allein).title())
    return aus


_REGULAER, _OHNE = 'regulär lieferbaren? ', 'Klemmen ohne Stecker fürs iPhone, zu denen'
_ANZAHL = ((re.compile(_N + r'iPhones vom 15 bis'), lambda w: len(MODELLE), 'iPhones vom 15 bis zum 18 Pro Max'),
           (re.compile(_N + _REGULAER + r'Controllern? fürs iPhone, zu denen'), lambda w: len(klemmen(w, 'ios')), 'regulär lieferbare Controller fürs iPhone mit Klemmweite'),
           (re.compile(_N + r'Controllern? fürs iPhone, zu denen'), lambda w: len(klemmen(w, 'ios', alle=True)), 'Controller fürs iPhone mit Klemmweite. Ohne „regulär lieferbar" zählt auch mit, was es gerade nicht gibt'),
           (re.compile(r'(?i)iPhones vom 15 bis zum 18 Pro Max und ' + _N[4:] + r'Controllern\b'), lambda w: len(klemmen(w, 'ios')), 'regulär lieferbare Controller mit Klemmweite'),
           (re.compile(_N + _REGULAER + _OHNE), lambda w: len(funk(w)), 'regulär lieferbare Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge in Millimetern nennt'),
           (re.compile(_N + _OHNE), lambda w: len(funk(w, alle=True)), 'Klemmen ohne Stecker fürs iPhone mit Maß. Ohne „regulär lieferbar" zählt auch mit, was es gerade nicht gibt'))
_UNKLAR = re.compile(r'(?<!In der Grafik oben stehen )' + _N[4:] + r'(?:' + _REGULAER + r')?Klemmen (?:mit Bluetooth|ohne Stecker(?! fürs iPhone, zu denen))\b(?![^.!?]*\b(?:Galaxy|Samsung|Android)\b)', re.I)


def seiten_fehler(datei, seite, wurzel='.'):
    aus = []
    haupt, dazu = _haupt(seite)
    # Eine Tabellenzeile und ein Paar aus dt und dd bleiben zusammen, sonst stünde das Modell ohne seine Zahl da
    haupt = re.sub(r'<tr\b.*?</tr>', lambda m: re.sub(r'(?<=[.!?])\s+|</(?:p|li|div|dd|small)>', '·', m.group(0)), haupt, flags=re.S)
    stuecke = (re.split(r'</(?:p|li|tr|div|dd|h[1-6]|summary|figcaption|small)>|(?<=[.!?])\s+', _KEIN_ENDE.sub(r'\1', haupt))
               + re.split(r'(?<=[.!?])\s+|"|\n', _KEIN_ENDE.sub(r'\1', dazu)))
    werte = {m[1]: m[2:5] for m in MODELLE}
    weite = {z for p in produkte(wurzel) for z in re.findall(r'\d+', spec(p, 'Handylänge'))}
    for s in stuecke:
        t = _text(s)
        if re.search(r'\b[Aa]ufgeklappt', t) and re.search(r'\bAnschluss|\bStecker\b.*\btriff|\btriff.*\bStecker\b', t) and not re.search(r'(?i)\bquer|hochkant|gedreht|drehst', t) and not _FREMD.search(t):
            aus.append(f'{datei}: Aufgeklappt liegt der Anschluss am Duo nur quer an der falschen Kante, im Satz fehlt „quer" (scripts/iphone.py): „{t[:140]}"')
        namen = _namen(t)
        if not namen:
            continue
        masze = [x for n in namen for x in (werte.get(n) or (DUO['zu'] + DUO['offen'] if n == 'Duo' else ()))]
        if re.search(r'\biPhones\b|\bjedes iPhone\b', t):      # „Die iPhones vom 15 bis zum 18 Pro Max messen 146,6 bis 163,4 mm"
            masze += [min(m[2] for m in MODELLE), laengste()]
        fremd = {z for z in _zahlen(t) - {f(x) for x in masze for f in (komma, ganz)} - weite if float(z.replace(',', '.')) >= 100}
        if fremd:
            aus.append(f'{datei}: {", ".join(sorted(fremd))} mm gehört nicht zu dem iPhone, bei dem es steht (scripts/iphone.py): „{t[:140]}"')
    text = _text(haupt) + ' ' + dazu
    for muster, soll, wort in _ANZAHL:
        aus += zahl_fehler(datei, muster, soll(wurzel), wort, text)
    if _UNKLAR.search(text):
        aus.append(f'{datei}: „{_UNKLAR.search(text).group(0)}" zählt falsch: Der EasySMX M15 kann beides, beim Trust fehlt das Maß, bei zwei Klemmen von Mars Gaming stehen nur Zoll, der 8BitDo Ultimate Mobile läuft nur unter Android. Schreib „regulär lieferbare Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge in Millimetern nennt"')
    return list(dict.fromkeys(aus))


FAELLE = (('<p>Das iPhone 18 Pro ist 150,0 mm lang.</p>', 0), ('<p>Das iPhone 18 Pro ist 163,4 mm lang.</p>', 1), ('<p>Das iPhone 18 Pro Max ist 163,4 mm lang.</p>', 0),
          ('<p>Das iPhone 17 Pro Max ist 163 mm lang.</p>', 0), ('<p>Das iPhone 17 Pro Max ist 165 mm lang.</p>', 1), ('<p>Das iPhone 15 misst 14,76 cm.</p>', 0), ('<p>Das iPhone 15 misst 15,99 cm.</p>', 1),
          ('<p>Ein iPhone-16-Plus ist 160,9 mm lang.</p>', 0), ('<p>Ein iPhone-16-Plus ist 147,6 mm lang.</p>', 1), ('<p>Das iPhone 16e ist 146,7 mm lang.</p>', 0), ('<p>Das iPhone 16e ist 147,6 mm lang.</p>', 1),
          ('<p>Das iPhone Air ist 156,2 mm lang.</p>', 0), ('<p>Das iPhone Air ist 158,2 mm lang.</p>', 1), ('<p>Das iPhone Duo ist zugeklappt 117,8 mm lang.</p>', 0), ('<p>Das iPhone Duo ist aufgeklappt 167,6 mm lang.</p>', 1),
          ('<p>Von den iPhones ist das 15 Pro mit 146,6 mm das kürzeste.</p>', 0), ('<p>Ein iPhone 17 misst 149,6 mm, das 17 Pro 150,0 mm.</p>', 0), ('<p>Ein iPhone 17 misst 149,6 mm, das 17 Pro 156,0 mm.</p>', 1),
          ('<p>Der G8 Galileo nimmt ein iPhone ab 15 und reicht bis 185 mm.</p>', 0), ('<p>Der G8 Galileo nimmt ein iPhone ab 15 und reicht bis 186 mm.</p>', 1), ('<p>Am iPhone 15 Pro passte eine Hülle mit 3 mm nicht.</p>', 0),
          ('<tr><td>iPhone 15 Plus. Mit USB-C.</td><td>163,4 mm</td></tr>', 1), ('<tr><td>iPhone 15 Plus. Mit USB-C.</td><td>160,9 mm</td></tr>', 0), ('<img alt="iPhone 17, 146,9 mm lang">', 1),
          (f'<p>Die iPhones vom 15 bis zum 18 Pro Max messen 146,6 bis {komma(laengste())} mm.</p>', 0), (f'<p>Die iPhones vom 15 bis zum 18 Pro Max messen 146,6 bis {komma(laengste() + 1)} mm.</p>', 1),
          ('<p>Das iPhone 17 ist ca. 163,4 mm lang.</p>', 1), ('<p>Das iPhone 14 Pro Max ist 160,7 mm lang.</p>', 0), ('<p>Das iPhone 15 kostet 949 Euro und wiegt 171 g.</p>', 0),
          ('<p>Das 18 Pro ist 150,0 mm lang.</p>', 0), ('<p>Das 18 Pro ist 156,2 mm lang.</p>', 1), ('<p>Das Xiaomi 15 Pro ist 161,3 mm lang.</p>', 0), ('<p>Das offene Duo ist 167,6 mm lang.</p>', 1),
          (f'<p>Alle {len(MODELLE)} iPhones vom 15 bis zum 18 Pro Max passen.</p>', 0), (f'<p>Alle {len(MODELLE) - 1} iPhones vom 15 bis zum 18 Pro Max passen.</p>', 1),
          ('<p>Das sind die vier regulär lieferbaren Controller fürs iPhone, zu denen das Angebot eine Länge nennt.</p>', 0), ('<p>Alle fünf regulär lieferbaren Controller fürs iPhone, zu denen wir ein Maß haben.</p>', 1),
          ('<p>Alle fünf Controller fürs iPhone, zu denen wir ein Maß haben.</p>', 0), ('<p>Alle vier Controller fürs iPhone, zu denen wir ein Maß haben.</p>', 1),
          ('<p>Das sind die zwei regulär lieferbaren Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge nennt.</p>', 0),
          ('<p>Das sind die drei regulär lieferbaren Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge nennt.</p>', 1),
          ('<p>Drei Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge nennt.</p>', 0), ('<p>Zwei Klemmen ohne Stecker fürs iPhone, zu denen das Angebot eine Handylänge nennt.</p>', 1),
          ('<p>Zwei Klemmen mit Bluetooth reichen.</p>', 1), ('<p>Zwei Klemmen ohne Stecker reichen.</p>', 1), ('<p>Zwei Klemmen ohne Stecker, zu denen das Angebot eine Handylänge nennt.</p>', 1), ('<p>Aufgeklappt trifft der Stecker den Anschluss nicht.</p>', 1),
          ('<p>Aufgeklappt und quer trifft der Stecker den Anschluss nicht.</p>', 0), ('<p>Zugeklappt sitzt der Anschluss am Ende.</p>', 0),
          ('<p>Fünf Klemmen mit Bluetooth passen ans Galaxy S25.</p>', 0), ('<p>Am Galaxy Z Fold7 trifft der Stecker aufgeklappt den Anschluss.</p>', 0), ('<p>Das Red Magic 15 Pro ist 163,8 mm lang.</p>', 0),
          ('<p>Warum der Stecker aufgeklappt nicht trifft</p>', 1), ('<p>Aufgeklappt passt das Duo der Länge nach in jede Klemme ohne Stecker.</p>', 0))


def befunde(wurzel='.'):
    aus = [f'Falltabelle: „{f}" ergibt {len(seiten_fehler("x", f, PROBE))} statt {n}. Die Regeln in iphone.py lesen nicht mehr richtig'
           for f, n in FAELLE if len(seiten_fehler('x', f, PROBE)) != n]
    if not os.path.exists(os.path.join(wurzel, BELEG)):
        aus.append(f'{BELEG} fehlt, die Maße haben keinen Beleg')
    else:
        with open(os.path.join(wurzel, BELEG), encoding='utf-8') as f:
            aus += beleg_fehler(f.read())
    aus += schluss_fehler(wurzel)
    aus += [f'{a} fehlt' for a in BAUSTEINE if not os.path.exists(os.path.join(wurzel, a))]
    for datei in sorted(glob.glob('**/*.html', root_dir=wurzel, recursive=True)):
        if datei.startswith(('brain/', 'SPC-Gaming-Visuals/')):
            continue
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            seite = f.read()
        aus += seiten_fehler(datei, seite, wurzel)
        if datei in BAUSTEINE:
            aus += artikel_fehler(datei, seite, wurzel)
    if os.path.exists(os.path.join(wurzel, 'llms.txt')):
        with open(os.path.join(wurzel, 'llms.txt'), encoding='utf-8') as f:
            aus += seiten_fehler('llms.txt', ''.join(f'<p>{html.escape(z)}</p>' for z in f.read().splitlines()), wurzel)
    return aus


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else f'iPhone: {len(MODELLE)} Modelle und das Duo, {len(klemmen(".", "ios"))} Klemmweiten, davon {len(funk())} ohne Stecker, alles stimmt')
    raise SystemExit(1 if gefunden else 0)

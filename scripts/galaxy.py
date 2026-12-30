#!/usr/bin/env python3
"""Galaxy-Handys in Millimetern für /blog/controller-samsung-galaxy/: Maße von Samsung, Klemmweiten aus products.json.

Daraus entstehen drei Bausteine, sync_galaxy.py setzt sie in den Artikel: Umrisse im Maßstab, Klemmweiten als Balken, Tabellen.
Beleg: brain/03-research/raw/messwerte/2026-12-23-samsung-galaxy.md. Wer hier ein Maß ändert, trägt dort zuerst die Fundstelle ein.

Geprüft wird (befunde(), aufgerufen von verify.py):
  0. Jedes Maß aus MODELLE steht in der Belegdatei in der Zeile seines Modells, zusammen mit derselben Adresse bei Samsung.
  1. Die Bausteine stehen so im Artikel, wie dieses Skript sie baut. Umrisse, Balken und Tabellen werden dazu ohne die Funktionen
     oben aus der fertigen Seite gelesen und mit MODELLE und products.json verglichen.
  2. Der Artikel sagt, dass jedes Galaxy der S- und A-Reihe der Länge nach in jeden Controller mit Klemmweite passt. Stimmt das
     nicht mehr, ist das ein Fehler. Ebenso die Aufzählungen in AUSSAGEN: für welche Controller das zugeklappte Z Fold8 zu kurz ist,
     bei welchen es knapp wird, welche an ein Tab A9 reichen und zu welchen das Angebot keine Untergrenze nennt.
  3. Jede Zahl vor mm, Millimeter, cm oder Zentimeter im Fließtext des Artikels hat in ZAHLEN ihren Satz und den einen Wert, der dort stehen
     muss, aus MODELLE und products.json gerechnet. Eine Zahl ohne Regel ist ein Fehler. Zahlwörter bis zwanzig zählen mit.
  4. Auf allen Seiten und in llms.txt: Nennt ein Satz oder eine Tabellenzeile ein Galaxy und dazu ein Maß, gehört die Zahl zu einem
     genannten Modell. Trennt ein Komma zwei Modelle, gilt das für jeden Teil. „Z Fold 7", „Fold7" und „S25 Plus" zählen mit. Ein Galaxy,
     das nicht in MODELLE steht, hat kein Maß, bis es mit Beleg dazukommt, auch ohne „Galaxy" davor („S21 FE", „A15", „XCover7").
     Ganze Zahlen dürfen auch eine Klemmweite sein. Nicht gelesen werden dort ganze Zahlen unter 100 mm und Kommazahlen unter 4 mm,
     das sind Hüllen.
  5. „N Galaxy-Handys", „N regulär lieferbare Controller für Android, zu denen …" und „N Modelle der S- und A-Reihe" stimmen, auch in Titel,
     Suchtext, Bildtext, Schema und llms.txt. Ohne „regulär lieferbar" zählt auch mit, was es gerade nicht oder nur bei Drittanbietern gibt. Im
     Artikel selbst stimmt „N Controller aus der Grafik". Zahlwörter bis zwölf zählen mit.
  6. Schließt ein Angebot ein Galaxy aus (Feld „Nicht für" in products.json), sagt das jeder Absatz, der den Controller und dieses Handy nennt: „laut Angebot
     nicht", „schließt … aus" oder „Unvereinbar", im selben Satz wie das Handy oder mit „dieses Handy" danach. Im Artikel selbst gilt das auch für Absätze, in
     denen das Handy „in alle elf Controller" passt.
Die Falltabelle läuft auf PROBE, sonst würde sie rot, sobald ein Controller nicht mehr lieferbar ist.

Was das nicht sieht:
  * ob die Belegdatei Samsung richtig wiedergibt, und ob ein Controller an einem Handy wirklich sitzt: Hülle und Kamera misst niemand mit
  * bei 4 eine Zahl, die zufällig auch eine Klemmweite ist („Das S25 ist 168 mm lang"), und überall Zahlen ohne Einheit dahinter
  * einen zweiten Satz ohne Modellnamen („Das S25 Ultra passt. Es ist 165,1 mm lang.")
  * welches Maß gemeint ist („Das Z Fold8 ist zugeklappt 161,4 mm lang"), zwei vertauschte Klemmweiten und zwei vertauschte Maße ohne
    Komma dazwischen („Das S26+ misst 163,6 mm und das S26 Ultra 158,4 mm")
  * alte Modelle, wenn „Galaxy" fehlt („Ein S9 ist 147,7 mm lang", „Das Note 20"). S8 und M15 allein sind bei uns Controller
Rot wird auch Richtiges: ein iPhone mit seinem Maß im selben Satz, ein Unterschied mit Komma („15,9 mm länger") und eine Reihe mit Leerzeichen
davor („Die Galaxy S25-Serie misst 146,9 bis 162,8 mm"). Zwei Sätze daraus machen."""
import glob
import html
import json
import os
import re

from produktdaten import spec

ARTIKEL = 'blog/controller-samsung-galaxy/index.html'
BELEG = 'brain/03-research/raw/messwerte/2026-12-23-samsung-galaxy.md'
_DE = 'https://www.samsung.com/de/support/mobile-devices/'
# Kürzel: (Adresse, wie die Quelle im Artikel heißt)
QUELLEN = {
    's26': (_DE + 'vergleich-galaxy-s26-ultra-vs-galaxy-s26plus-vs-galaxy-s26', 'S26, S26+ und S26 Ultra'),
    's26fe': (_DE + 'vergleich-galaxy-s26-fe-vs-galaxy-s26/', 'S26 FE'),
    's25': (_DE + 'what-are-the-differences-between-the-galaxy-s25-ultra-s25-plus-and-s25/', 'S25, S25+ und S25 Ultra'),
    's25edge': ('https://www.samsung.com/at/business/smartphones/galaxy-s/galaxy-s25-edge-titanium-silver-512gb-sm-s937bzsgeue/', 'S25 Edge'),
    's25fe': ('https://www.samsung.com/de/business/smartphones/galaxy-s/galaxy-s25-fe-white-256gb-sm-s731bzwgeub/', 'S25 FE'),
    's24': (_DE + 'vergleich-galaxy-s24-ultra-galaxy-s24-plus-galaxy-s24/', 'S24, S24+ und S24 Ultra'),
    's24fe': (_DE + 'vergleich-galaxy-s24-galaxy-s24-fe/', 'S24 FE'),
    's23': ('https://www.samsung.com/ch/support/mobile-devices/vergleich-galaxy-s23-ultra-galaxy-s23-plus-galaxy-s23/', 'S23, S23+ und S23 Ultra'),
    's23fe': (_DE + 'vergleich-galaxy-s23-fe-galaxy-s23/', 'S23 FE'),
    's22': (_DE + 'vergleich-galaxy-s23-galaxy-s22/', 'S22'),
    'a57': (_DE + 'vergleich-galaxy-a57-5g-vs-galaxy-a37-5g/', 'A57 und A37'),
    'a56': (_DE + 'vergleich-galaxy-a36-galaxy-a56-5g', 'A56 und A36'),
    'a55': (_DE + 'vergleich-galaxy-a55-a35/', 'A55 und A35'),
    'a54': (_DE + 'vergleich-der-smartphone-modelle-der-galaxy-a-serie/', 'A54, A34 und A14 5G'),
    'a26': ('https://www.samsung.com/at/business/smartphones/galaxy-a/galaxy-a26-5g-black-256gb-sm-a266bzkceue/', 'A26'),
    'a25': (_DE + 'vergleich-galaxy-a05s-a15-5g-a25-5g/', 'A25 5G und A05s'),
    'a17': ('https://www.samsung.com/de/smartphones/galaxy-a/galaxy-a17-black-128gb-sm-a175fzkbeub/', 'A17'),
    'a16': (_DE + 'vergleich-galaxy-a16-5g-a36-5g/', 'A16 5G'),
    'falt8': ('https://news.samsung.com/de/samsung-galaxy-z-fold8-ultra-fold8-und-flip8-fur-jeden-lifestyle-ein-faltbares-gerat',
              'Z Fold8, Z Fold8 Ultra und Z Flip8'),
    'fold7': (_DE + 'was-ist-der-unterschied-zwischen-den-galaxy-z-fold-modellen/', 'Z Fold7 und Z Fold6'),
    'flip7': (_DE + 'was-ist-der-unterschied-zwischen-den-galaxy-z-flip-modellen/', 'Z Flip7 und Z Flip6'),
    'tab': (_DE + 'vergleich-galaxy-tab-a11-vs-tab-a9-plus-vs-tab-a9/', 'Tab A11, Tab A9 und Tab A9+'),
}
# (Reihe, Modell, Zustand, lange Seite, kurze Seite, Dicke, Quelle), alles in Millimetern
MODELLE = (
    ('S', 'S26 Ultra', '', 163.6, 78.1, 7.9, 's26'), ('S', 'S26+', '', 158.4, 75.8, 7.3, 's26'), ('S', 'S26', '', 149.6, 71.7, 7.2, 's26'),
    ('S', 'S26 FE', '', 161.6, 76.9, 7.4, 's26fe'), ('S', 'S25 Ultra', '', 162.8, 77.6, 8.2, 's25'), ('S', 'S25+', '', 158.4, 75.8, 7.3, 's25'),
    ('S', 'S25', '', 146.9, 70.5, 7.2, 's25'), ('S', 'S25 Edge', '', 158.2, 75.6, 5.8, 's25edge'), ('S', 'S25 FE', '', 161.3, 76.6, 7.4, 's25fe'),
    ('S', 'S24 Ultra', '', 162.3, 79.0, 8.6, 's24'), ('S', 'S24+', '', 158.5, 75.9, 7.7, 's24'), ('S', 'S24', '', 147.0, 70.6, 7.6, 's24'),
    ('S', 'S24 FE', '', 162.0, 77.3, 8.0, 's24fe'), ('S', 'S23 Ultra', '', 163.4, 78.1, 8.9, 's23'), ('S', 'S23+', '', 157.8, 76.2, 7.6, 's23'),
    ('S', 'S23', '', 146.3, 70.9, 7.6, 's23'), ('S', 'S23 FE', '', 158.0, 76.5, 8.2, 's23fe'), ('S', 'S22', '', 146.0, 70.6, 7.6, 's22'),
    ('A', 'A57', '', 161.5, 76.8, 6.9, 'a57'), ('A', 'A56', '', 162.2, 77.5, 7.4, 'a56'), ('A', 'A55', '', 161.1, 77.4, 8.2, 'a55'),
    ('A', 'A54', '', 158.2, 76.7, 8.2, 'a54'), ('A', 'A37', '', 162.9, 78.2, 7.4, 'a57'), ('A', 'A36', '', 162.9, 78.2, 7.4, 'a56'),
    ('A', 'A35', '', 161.7, 78.0, 8.2, 'a55'), ('A', 'A34', '', 161.3, 78.1, 8.2, 'a54'), ('A', 'A26', '', 164.0, 77.5, 7.7, 'a26'),
    ('A', 'A25 5G', '', 161.0, 76.5, 8.3, 'a25'), ('A', 'A17', '', 164.4, 77.9, 7.5, 'a17'), ('A', 'A16 5G', '', 164.4, 77.9, 7.9, 'a16'),
    ('A', 'A14 5G', '', 167.7, 78.0, 9.1, 'a54'), ('A', 'A05s', '', 168.0, 77.8, 8.8, 'a25'),
    ('Z', 'Z Fold8 Ultra', 'zu', 158.4, 72.8, 8.9, 'falt8'), ('Z', 'Z Fold8 Ultra', 'offen', 158.4, 143.2, 4.1, 'falt8'),
    ('Z', 'Z Fold8', 'zu', 123.9, 81.9, 9.7, 'falt8'), ('Z', 'Z Fold8', 'offen', 161.4, 123.9, 4.5, 'falt8'),
    ('Z', 'Z Fold7', 'zu', 158.4, 72.8, 8.9, 'fold7'), ('Z', 'Z Fold7', 'offen', 158.4, 143.2, 4.2, 'fold7'),
    ('Z', 'Z Fold6', 'zu', 153.5, 68.1, 12.1, 'fold7'), ('Z', 'Z Fold6', 'offen', 153.5, 132.6, 5.6, 'fold7'),
    ('Z', 'Z Flip8', 'zu', 85.7, 75.4, 13.1, 'falt8'), ('Z', 'Z Flip8', 'offen', 166.9, 75.4, 6.1, 'falt8'),
    ('Z', 'Z Flip7', 'zu', 85.5, 75.2, 13.7, 'flip7'), ('Z', 'Z Flip7', 'offen', 166.7, 75.2, 6.5, 'flip7'),
    ('Z', 'Z Flip6', 'zu', 85.1, 71.9, 14.9, 'flip7'), ('Z', 'Z Flip6', 'offen', 165.1, 71.9, 6.9, 'flip7'),
    ('Tab', 'Tab A11', '', 211.0, 124.7, 8.0, 'tab'), ('Tab', 'Tab A9', '', 211.0, 124.7, 8.0, 'tab'), ('Tab', 'Tab A9+', '', 257.1, 168.7, 6.9, 'tab'),
)
UMRISSE = (('Z Flip8', 'zu'), ('Z Fold8', 'zu'), ('S26', ''), ('A56', ''), ('S26 Ultra', ''), ('A05s', ''), ('Z Fold8 Ultra', 'offen'), ('Tab A11', ''))
GRUPPEN = (('S', 'Galaxy S'), ('A', 'Galaxy A'), ('Z', 'Z Fold und Z Flip'), ('Tab', 'Galaxy Tab'))
KURZ = {'abxylute-s8': 'abxylute S8', 'gamesir-g8-plus': 'GameSir G8 Plus', 'gamesir-x5-lite': 'GameSir X5 Lite', 'gamesir-g8-galileo': 'GameSir G8 Galileo',
        'shanwan-teleskop-black': 'ShanWan (schwarz)', 'shanwan-bt-white': 'ShanWan (weiß)', 'easysmx-m15': 'EasySMX M15',
        '8bitdo-ultimate-mobile': '8BitDo Ultimate Mobile', 'viture-8bitdo': 'VITURE × 8BitDo', 'gamesir-x2s': 'GameSir X2s'}
KNICK = ' class="gx-knick"'     # aufgeklappt: eine helle Linie in der Mitte
LINKS, RECHTS = 80, 230         # Anfang und Ende der Balken in Millimetern
EXTRA = {'13,5'}                # Kishi V3 Pro: so dick darf das Handy samt Hülle und Kamera laut Razer sein
SONDERFALL = ('Z Fold8', 'zu')  # als einziges zugeklapptes Fold kürzer als die übrigen Handys


def komma(x):
    return f'{x:.1f}'.replace('.', ',')


def ganz(x):
    return str(int(x + 0.5))


def reihe(*namen):
    return [m for m in MODELLE if m[0] in namen]


def handys():
    """Zahl der Handys, ein Faltgerät zählt einmal."""
    return len({m[1] for m in reihe('S', 'A', 'Z')})


def masse(name, zustand=''):
    return next(m[3:6] for m in MODELLE if m[1:3] == (name, zustand))


def produkte(wurzel='.'):
    """Der Datenkern. Statt eines Ordners geht auch eine Reihe von Produkten, die Falltabellen reichen PROBE herein."""
    if not isinstance(wurzel, str):
        return wurzel
    with open(os.path.join(wurzel, 'assets/data/products.json'), encoding='utf-8') as f:
        return json.load(f)


def klemmen(wurzel='.', handy='android', alle=False):
    """Controller für Android (oder 'ios'), zu denen das Angebot eine Handylänge nennt: (Produktseite, Name, von, bis). Ohne „von" steht dort None.
    Nur die regulär lieferbaren, mit alle=True jeder im Sortiment."""
    aus = []
    for p in produkte(wurzel):
        if p.get('type') != 'controller' or not (alle or p.get('stock') == 'ja') or handy not in (p.get('worksOn') or []):
            continue
        m = re.fullmatch(r'(?:(\d+) )?bis (\d+) mm', spec(p, 'Handylänge'))
        if m:
            aus.append((p['detail'], KURZ.get(p['slug']) or f"{p['brand']} {p['name']}", int(m.group(1)) if m.group(1) else None, int(m.group(2))))
    return sorted(aus, key=lambda k: (-k[3], k[1]))


def _anteil(mm):
    return f'{(max(mm, LINKS) - LINKS) / (RECHTS - LINKS):.4f}'


# ------------------------------------------------------------------------------------------------ Bausteine
def umrisse(_wurzel='.'):
    """Jedes Gerät hochkant, alle im selben Maßstab. Breite und Höhe kommen aus --b und --l, der Maßstab steht im CSS."""
    zeilen = ''
    for name, zustand in UMRISSE:
        lang, kurz, _dick = masse(name, zustand)
        wort = {'zu': 'zugeklappt', 'offen': 'aufgeklappt', '': ''}[zustand]
        zeilen += (f'<li><i{KNICK if zustand == "offen" else ""} style="--l:{lang};--b:{kurz}" aria-hidden="true"></i><b>{name}</b>'
                   + (f'<small>{wort}</small>' if wort else '') + f'<span>{ganz(lang)}&nbsp;mm</span></li>\n')
    return ('<figure class="gx-umriss"><figcaption><strong>So groß sind sie im Vergleich</strong><span>Alle im selben Maßstab. Die Zahl ist die '
            f'lange Seite, die zwischen die Griffe muss</span></figcaption>\n<ul>\n{zeilen}</ul></figure>\n')


def weiten(wurzel='.'):
    """Je Controller ein Balken von der kleinsten bis zur größten Handylänge."""
    alle = reihe('S', 'A')
    kurz, lang = min(m[3] for m in alle), max(alle, key=lambda m: m[3])
    zeilen = ''
    for adresse, name, von, bis in klemmen(wurzel):
        luft = bis - lang[3]
        zeilen += (f'<li><a href="{adresse}">{name}</a><span class="gx-bahn"><i style="--a:{_anteil(von or LINKS)};--e:{_anteil(bis)}" '
                   f'aria-hidden="true"></i></span><b>{f"{von} " if von else ""}bis {bis}&nbsp;mm</b>'
                   f'<small>{f"{ganz(luft)}&nbsp;mm Luft" if ganz(luft) != "0" else "keine Luft"}</small></li>\n')
    fold = masse(*SONDERFALL)[0]
    return (f'<figure class="gx-weite" style="--von:{_anteil(kurz)};--bis:{_anteil(lang[3])};--fold:{_anteil(fold)}"><figcaption><strong>So lang darf dein '
            f'Handy sein</strong><span>Klemmweite laut Angebot. <em class="gx-gruen">Grüner Streifen</em>: Hier liegen alle {len(alle)} Modelle der S- und A-Reihe, '
            f'{ganz(kurz)} bis {ganz(lang[3])}&nbsp;mm. <em class="gx-strich">Gestrichelt</em>: das Z&nbsp;Fold8 zugeklappt, {ganz(fold)}&nbsp;mm</span></figcaption>\n'
            f'<ul>\n{zeilen}</ul>\n<p>„Luft“ ist der Platz, der beim längsten Modell ({lang[1]}, {ganz(lang[3])}&nbsp;mm) in der Länge übrig bleibt. Ob eine Hülle dranbleiben darf, sagt die Zahl nicht.</p></figure>\n')


def tabellen(_wurzel='.'):
    aus = '<div class="gx-tabellen">\n'
    for kennung, titel in GRUPPEN:
        zeilen = reihe(kennung)
        namen = list(dict.fromkeys(m[1] for m in zeilen))
        aus += (f'<details{" open" if kennung == "S" else ""}><summary><strong>{titel}</strong> <span>{len(namen)} Modelle</span></summary>\n'
                '<table><thead><tr><th scope="col">Modell</th><th scope="col">Länge</th><th scope="col">Breite</th><th scope="col">Dicke</th></tr></thead>\n<tbody>\n'
                + ''.join(f'<tr><th scope="row">{name}{f", {zustand}" if zustand else ""}</th><td>{komma(lang)}</td><td>{komma(kurz)}</td><td>{komma(dick)}</td></tr>\n'
                          for _r, name, zustand, lang, kurz, dick, _q in zeilen)
                + '</tbody></table></details>\n')
    return aus + '</div>\n'


BAUSTEINE = {'umrisse': umrisse, 'weiten': weiten, 'tabellen': tabellen}


def _rahmen(name):
    return f'<!-- GALAXY:{name}:START (scripts/galaxy.py) -->\n', f'<!-- GALAXY:{name}:ENDE -->\n'


def setze(seite, wurzel='.'):
    """Die drei Bausteine neu setzen. Fehlt ein Platzhalter oder steht er doppelt, bricht das ab."""
    for name, bau in BAUSTEINE.items():
        anfang, ende = _rahmen(name)
        if seite.count(anfang) != 1 or seite.count(ende) != 1 or seite.index(anfang) > seite.index(ende):
            raise ValueError(f'{ARTIKEL}: Platzhalter GALAXY:{name} fehlt oder steht nicht genau einmal da')
        i, j = seite.index(anfang) + len(anfang), seite.index(ende)
        seite = seite[:i] + bau(wurzel) + seite[j:]
    return seite


# ------------------------------------------------------------------------------------------------ Prüfung
def beleg_fehler(text):
    aus = []
    zeilen = [z for z in text.splitlines() if z.startswith('| ')]
    for _r, name, zustand, lang, kurz, dick, quelle in MODELLE:
        kopf = f'| {name}{f", {zustand}" if zustand else ""} | {komma(lang)} × {komma(kurz)} × {komma(dick)} |'
        treffer = [z for z in zeilen if z.startswith(kopf)]
        if len(treffer) != 1 or f' {QUELLEN[quelle][0]} |' not in treffer[0]:
            aus.append(f'{BELEG}: Zum Galaxy {name}{f" ({zustand})" if zustand else ""} fehlt die Zeile „{kopf}" mit {QUELLEN[quelle][0]}')
    return aus


def _text(stueck):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', stueck))).replace('\xa0', ' ').strip()


def _gelesen(seite, wurzel):
    """Liest Umrisse, Balken und Tabellen aus der fertigen Seite, ohne die Funktionen oben."""
    aus = []
    soll = {(n, z): (l, k, d) for _r, n, z, l, k, d, _q in MODELLE}
    bild = re.search(r'<figure class="gx-umriss">.*?</figure>', seite, re.S)
    for l, b, name, zustand, zahl in re.findall(r'<li><i(?: class="gx-knick")? style="--l:([\d.]+);--b:([\d.]+)"[^>]*></i><b>(.*?)</b>(?:<small>(.*?)</small>)?<span>(\d+)&nbsp;mm</span></li>',
                                                bild.group(0) if bild else ''):
        ist = soll.get((name, {'zugeklappt': 'zu', 'aufgeklappt': 'offen'}.get(zustand, '')))
        if not ist or (float(l), float(b)) != ist[:2] or abs(int(zahl) - ist[0]) > 0.5:
            aus.append(f'{ARTIKEL}: Umriss „{name} {zustand}": {l} × {b}, beschriftet mit {zahl} mm, das passt nicht zu MODELLE ({ist})')
    zeilen = re.findall(r'<tr><th scope="row">([^<]*)</th><td>([\d,]+)</td><td>([\d,]+)</td><td>([\d,]+)</td></tr>', seite)
    if len(zeilen) != len(MODELLE):
        aus.append(f'{ARTIKEL}: Die Tabellen haben {len(zeilen)} Zeilen, MODELLE hat {len(MODELLE)}')
    for kopf, *werte in zeilen:
        name, _, zustand = kopf.partition(', ')
        if tuple(float(w.replace(',', '.')) for w in werte) != soll.get((name, zustand)):
            aus.append(f'{ARTIKEL}: In der Tabelle steht „{kopf}" mit {" × ".join(werte)}, das passt nicht zu MODELLE')
    roh = {p['detail']: spec(p, 'Handylänge') for p in produkte(wurzel)}
    for adresse, a, e, wort in re.findall(r'<li><a href="([^"]+)">[^<]*</a><span class="gx-bahn"><i style="--a:([\d.]+);--e:([\d.]+)"[^>]*></i></span><b>(.*?)</b>', seite):
        zahlen = [int(z) for z in re.findall(r'\d+', wort)]
        balken = [LINKS + float(x) * (RECHTS - LINKS) for x in (a, e)]
        if wort.replace('&nbsp;', ' ') != roh.get(adresse) or abs(balken[1] - zahlen[-1]) > 0.1 or (len(zahlen) == 2 and abs(balken[0] - zahlen[0]) > 0.1):
            aus.append(f'{ARTIKEL}: Balken zu {adresse} geht von {balken[0]:.0f} bis {balken[1]:.0f} mm, daneben steht „{_text(wort)}", im Datenkern „{roh.get(adresse)}"')
    return aus


_Z = r'\d+(?:[.,]\d+)?'
_MM = re.compile(r'(?i)(?<![\w,.])(' + _Z + r'(?:\s?(?:×|x|mal|-|–|bis|und|oder|/|,)\s?' + _Z + r'){0,3})[\s-]?(mm|Millimetern?|cm|Zentimetern?)\b')
_WORT = ('zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf', 'dreizehn', 'vierzehn', 'fünfzehn', 'sechzehn',
         'siebzehn', 'achtzehn', 'neunzehn', 'zwanzig')
_WORT_MM = re.compile(r'(?i)\b(' + '|'.join(_WORT) + r')(?=\s(?:mm|Millimetern?|cm|Zentimetern?)\b)')


def _zahlen(text):
    """Alle Maße im Text in Millimetern, geschrieben wie auf der Seite: mit Komma, wenn eine Nachkommastelle bleibt."""
    aus = set()
    text = _WORT_MM.sub(lambda m: str(_WORT.index(m.group(1).lower()) + 2), text)
    for m in _MM.finditer(text):
        faktor = 10 if m.group(2).lower().startswith(('cm', 'zenti')) else 1
        for z in re.findall(_Z, m.group(1)):
            mm = round(float(z.replace(',', '.')) * faktor, 2)
            aus.add(z.replace('.', ',') if faktor == 1 else str(int(mm)) if mm == int(mm) else f'{mm:g}'.replace('.', ','))
    return aus


def _haupt(seite):
    """Hauptteil ohne die drei Bausteine, dazu Titel, Suchtext und Schema."""
    text = seite[seite.find('<main'):seite.rfind('</main>')]
    for name in BAUSTEINE:
        anfang, ende = _rahmen(name)
        if anfang in text and ende in text:
            text = text[:text.index(anfang)] + ' ' + text[text.index(ende):]
    schema = re.findall(r'<script type="application/ld\+json">(.*?)</script>', seite, re.S)
    meta = re.findall(r'<title>(.*?)</title>', seite, re.S) + re.findall(r'\b(?:content|alt|title|aria-label)="([^"]*)"', seite)
    return text, '\n'.join(_text(x) for x in schema + meta)


# Aufzählungen im Artikel: (woran man den Satz erkennt, welche Controller er nennen muss). Gelesen wird jeder Satz, der passt, auch im Schema
AUSSAGEN = (
    (r'\bzu kurz\b', lambda von, bis: (von or 0) > masse(*SONDERFALL)[0], 'für die das zugeklappte Z Fold8 zu kurz ist'),
    (r'\bKnapp wird es\b', lambda von, bis: bis - max(m[3] for m in reihe('S', 'A')) < 5, 'bei denen keine 5 mm für die Hülle bleiben'),
    (r'\bpassen sie in den\b', lambda von, bis: bis >= masse('Tab A9')[0], 'die an ein Tab A9 und Tab A11 reichen'),
    (r'\bkeine Untergrenze\b', lambda von, bis: von is None, 'zu denen das Angebot keine Untergrenze nennt'),
)
RUFNAME = {'ShanWan (schwarz)': r'(?:beiden|schwarzen?) ShanWan|ShanWan-Modelle', 'ShanWan (weiß)': r'(?:beiden|weißen?) ShanWan|ShanWan-Modelle',
           'VITURE × 8BitDo': 'VITURE'}


def aussagen_fehler(text, kl):
    aus = []
    saetze = [s for s in re.split(r'(?<=[.!?])["\s]+|"', text) if s]
    for muster, trifft, wort in AUSSAGEN:
        soll = {name for _a, name, von, bis in kl if trifft(von, bis)}
        gefunden = [s for s in saetze if re.search(muster, s, re.I)]
        if not gefunden:
            aus.append(f'{ARTIKEL}: Der Satz mit „{muster.replace(chr(92) + "b", "")}" ist weg, AUSSAGEN in scripts/galaxy.py prüft nichts mehr')
        for s in gefunden:
            ist = {name for _a, name, *_ in kl if re.search(RUFNAME.get(name) or re.escape(name) + r'(?![\w])', s)}
            if ist != soll:
                aus.append(f'{ARTIKEL}: Controller, {wort}, sind {", ".join(sorted(soll)) or "keine"}. Der Satz nennt {", ".join(sorted(ist)) or "keinen"}: „{s[:160]}"')
    return aus


def _reicht(name, wurzel):
    """(von, bis) eines regulär lieferbaren Controllers, None heißt: ohne Untergrenze."""
    treffer = [k[2:] for k in klemmen(wurzel) if k[1] == name]
    if not treffer:
        raise LookupError(f'{name} ist nicht mehr regulär lieferbar oder ohne Handylänge im Datenkern')
    return treffer[0]


def _gleich(*werte):
    """Der Satz nennt eine Zahl für mehrere Geräte. Sind die Werte nicht mehr gleich, passt keine."""
    return tuple(sorted(set(werte)))


# (Satzstück, was an den mit # markierten Stellen stehen muss). Jede Zahl vor mm und cm im Fließtext des Artikels braucht hier eine Zeile
ZAHLEN = (
    ('sich immer ähnlich, # bis # mm', lambda w: (ganz(min(m[3] for m in reihe('S', 'A'))), ganz(max(m[3] for m in reihe('S', 'A'))))),
    (r'Ein S26 Ultra \(# mm\) passt hinein', lambda w: (komma(masse('S26 Ultra')[0]),)),
    ('Das S25 Ultra misst # mm, das S26 Ultra # mm', lambda w: (komma(masse('S25 Ultra')[0]), komma(masse('S26 Ultra')[0]))),
    ('Für Android-Handys von # bis # mm Länge', lambda w: tuple(map(str, _reicht('8BitDo Ultimate Mobile', w)))),
    (r'Z Fold7 und Z Fold8 Ultra, zugeklappt: # mm lang, genau wie ein S26\+',
     lambda w: _gleich(komma(masse('Z Fold7', 'zu')[0]), komma(masse('Z Fold8 Ultra', 'zu')[0]), komma(masse('S26+')[0]))),
    (r'Das Z Fold6 \(# mm\) passt der Länge nach auch, es ist zugeklappt aber # mm dick', lambda w: (komma(masse('Z Fold6', 'zu')[0]), komma(masse('Z Fold6', 'zu')[2]))),
    ('Z Fold8 ohne Ultra, zugeklappt: nur # mm lang', lambda w: (komma(masse(*SONDERFALL)[0]),)),
    ('Das Z Fold8 ohne Ultra ist zugeklappt nur # mm lang', lambda w: (ganz(masse(*SONDERFALL)[0]),)),
    (r'GameSir G8 Plus \(ab # mm\)', lambda w: (str(_reicht('GameSir G8 Plus', w)[0]),)),
    (r'die beiden ShanWan \(ab # mm\)', lambda w: _gleich(*(str(k[2]) for k in klemmen(w) if k[1].startswith('ShanWan')))),
    ('beginnen frühestens bei # mm', lambda w: (str(min(k[2] for k in klemmen(w) if k[2])),)),
    ('Das Tab A9 und das Tab A11 sind # mm lang', lambda w: _gleich(ganz(masse('Tab A9')[0]), ganz(masse('Tab A11')[0]))),
    (r'abxylute S8 \(bis # mm\)', lambda w: (str(_reicht('abxylute S8', w)[1]),)),
    (r'GameSir G8 Plus \(bis # mm\)', lambda w: (str(_reicht('GameSir G8 Plus', w)[1]),)),
    (r'GameSir X5 Lite \(bis # mm\)', lambda w: (str(_reicht('GameSir X5 Lite', w)[1]),)),
    (r'Razer Kishi V3 Pro \(bis # mm\) sind beide etwas zu lang', lambda w: (str(_reicht('Razer Kishi V3 Pro', w)[1]),) if _reicht('Razer Kishi V3 Pro', w)[1] < masse('Tab A9')[0] else ()),
    (r'Das Tab A9\+ ist mit # mm für alle zu lang', lambda w: (ganz(masse('Tab A9+')[0]),) if masse('Tab A9+')[0] > max(k[3] for k in klemmen(w)) else ()),
)


def bindung(datei, regeln, text, wurzel='.'):
    """Jede Zahl an ihrem Satz geprüft und dann gestrichen: (Fehler, was vom Text übrig bleibt). Eine Zahl im Rest hat keine Regel."""
    aus = []
    for satz, rechnung in regeln:
        muster = satz.replace('#', r'(\d+(?:[.,]\d+)*)')
        treffer = list(re.finditer(muster, text))
        try:
            soll = rechnung(wurzel) if treffer else None
            aus += [f'{datei}: Dort steht „{m.group(0)}", richtig ist {" und ".join(soll) or "keine Zahl"}' for m in treffer if m.groups() != soll]
        except LookupError as e:
            aus.append(f'{datei}: {e.args[0]}. Dort steht noch „{treffer[0].group(0)}"')
        text = re.sub(muster, '·', text)
    return aus, text


def artikel_fehler(seite, wurzel='.'):
    aus = []
    try:
        if setze(seite, wurzel) != seite:
            aus.append(f'{ARTIKEL}: Umrisse, Klemmweiten oder Tabellen weichen von scripts/galaxy.py ab. Neu setzen: sync_galaxy.py')
    except ValueError as e:
        aus.append(str(e))
    aus += _gelesen(seite, wurzel)
    kl = klemmen(wurzel)
    if len(kl) < 5:
        aus.append(f'scripts/galaxy.py liest nur noch {len(kl)} Klemmweiten aus products.json')
    for _r, name, _z, lang, *_ in reihe('S', 'A'):
        for _slug, wer, von, bis in kl:
            if not (von or 0) <= lang <= bis:
                aus.append(f'{ARTIKEL} sagt, jedes Galaxy der S- und A-Reihe passe der Länge nach in jeden Controller mit Klemmweite. Das {name} ({komma(lang)} mm) '
                           f'passt nicht in den {wer} ({von or 0} bis {bis} mm)')
    haupt, dazu = _haupt(seite)
    text = _text(haupt)
    aus += aussagen_fehler(text + ' ' + dazu, kl) + zahl_fehler(ARTIKEL, _GRAFIK, len(kl), 'Controller aus der Grafik', text + ' ' + dazu)
    falsch, rest = bindung(ARTIKEL, ZAHLEN, text + ' ' + dazu, wurzel)
    aus += list(dict.fromkeys(falsch))      # Seite und Schema sagen dasselbe
    if _zahlen(rest):
        aus.append(f'{ARTIKEL}: Zu {", ".join(sorted(_zahlen(rest)))} mm gibt es keine Regel in ZAHLEN (scripts/galaxy.py)')
    for _k, (adresse, name) in QUELLEN.items():
        if f'href="{adresse}"' not in seite:
            aus.append(f'{ARTIKEL} verlinkt die Samsung-Seite zu {name} nicht ({adresse})')
    return aus


def _kurz(name):
    """Ein Handy, viele Schreibweisen: „Z Fold 7", „Z-Fold7" und „Fold7" ergeben dasselbe, ebenso „S25 Plus" und „S25+", „A16" und „A16 5G"."""
    return re.sub(r'^z(?=f)|5g$', '', re.sub(r'[\s-]', '', name.lower()).replace('plus', '+'))


def _muster(name):
    teile = [t for t in re.findall(r'\d+|[A-Za-z]+|\+', name.replace(' 5G', '')) if t != 'Z']
    return r'[\s-]?'.join({'+': r'(?:\+|Plus\b)'}.get(t, t) for t in teile)


_NAMEN = sorted({m[1] for m in MODELLE}, key=len, reverse=True)
_MODELL = re.compile(r'(?i)(?:(?<![\w-])|(?<=Galaxy-))(?<!iPad\s\()(?:Z[\s-]?)?(?:' + '|'.join(_muster(n) for n in _NAMEN) + r')(?:[\s-]?5G)?(?![\w+-])(?!\s(?:Pro|Bionic|Chip)\b)')
# Ein Galaxy, das nicht in MODELLE steht, auch ohne „Galaxy" davor. A17 Pro und iPad (A16) sind Chips von Apple
_FREMD = re.compile(r'(?i)\b(?:Samsung|Galaxy)\s(?:[A-Z][\s-]?\d|Note|Tab)|\bXCover|\bTri-?Fold\b|(?<!Mix\s)\b(?:Fold|Flip)[\s-]?\d|\bTab[\s-]?(?:[AS]\d|Active)'
                    r'|(?:(?<![\w-])|(?<=Galaxy-))(?<!iPad\s\()[AS]\d\d(?:[es]|[\s-]?(?:Ultra|Plus|Edge|FE|5G))?(?![\w-])(?!\s(?:Pro|Bionic|Chip)\b)')
# Punkte, nach denen kein Satz endet: Abkürzungen und der Tag vor einem Monat. „ca. 165,1 mm" stand sonst ohne sein Modell da
_KEIN_ENDE = re.compile(r'(?i)\b(ca|rd|lt|max|min|mind|bzw|inkl|exkl|evtl|ggf|vgl|sog|bspw|nr|gen|vs|[a-z]|Jan|Feb|Mär|Apr|Jun|Jul|Aug|Sept?|Okt|Nov|Dez|\d{1,2}(?=\.\s(?:Jan|Feb|Mär|Apr|Mai|Jun|Jul|Aug|Sep|Okt|Nov|Dez)))\.(?=\s)')


def _namen(text):
    """Die Modelle in einem Satz. „?" steht für ein Galaxy, zu dem MODELLE kein Maß hat."""
    return {_kurz(m.group(0)) for m in _MODELL.finditer(text)} | ({'?'} if _FREMD.search(_MODELL.sub('#', text)) else set())


_ZAHLWORT = ('null', 'ein', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf')
_N = r'(?i)\b(\d+|' + '|'.join(_ZAHLWORT[2:]) + r'|sechzehn) '
_ANZAHL = ((re.compile(_N + r'Galaxy-Handys\b'), lambda w: handys(), 'Galaxy-Handys'),
           (re.compile(_N + r'regulär lieferbaren? Controllern? für Android, zu denen\b'), lambda w: len(klemmen(w)), 'regulär lieferbare Controller für Android mit Klemmweite'),
           (re.compile(_N + r'Controllern?(?: mit Klemmweite|, zu denen (?:wir eine Klemmweite|das Angebot)| für Android, zu denen)\b'), lambda w: len(klemmen(w, alle=True)),
            'Controller mit Klemmweite. Ohne „regulär lieferbar" zählt auch mit, was es gerade nicht gibt'),
           (re.compile(_N + r'Modellen? der S- und A-Reihe\b'), lambda w: len(reihe('S', 'A')), 'Modelle der S- und A-Reihe'))
_GRAFIK = re.compile(_N + r'Controllern? aus (?:der|unserer) Grafik\b')      # nur im eigenen Artikel, der iPhone-Artikel hat eine eigene Grafik


def als_zahl(wort):
    return int(wort) if wort.isdigit() else 16 if wort.lower() == 'sechzehn' else _ZAHLWORT.index(wort.lower())


def zahl_fehler(datei, muster, soll, wort, text):
    return [f'{datei}: Dort steht „{z}", es sind {soll} {wort}' for z in sorted(set(muster.findall(text))) if als_zahl(z) != soll]


def _probe(slug, weite, *verbindung, stock='ja'):
    return {'slug': slug, 'brand': 'Probe', 'name': slug.upper(), 'type': 'controller', 'stock': stock, 'worksOn': ['android', 'ios'], 'detail': f'/{slug}/', 'price': '50 €',
            'specs': [*verbindung, ['Handylänge', weite]]}


# Ein kleines Sortiment nur für die Falltabellen hier und in iphone.py: fünf Controller mit Klemmweite, vier davon regulär lieferbar. Drei sind Klemmen
# ohne Stecker, zwei davon regulär lieferbar. Bei „e" steht USB-C in Verb., am Handy koppelt er trotzdem nur
PROBE = (_probe('a', '110 bis 185 mm', ['Verb.', 'USB-C']), _probe('b', 'bis 216 mm', ['Verb.', 'Bluetooth 5.3'], ['Nicht für', 'Galaxy S25 Ultra, Android vor Version 10']), _probe('c', '102 bis 176 mm', ['Verb.', 'BT/USB-C']),
         _probe('d', '100 bis 175 mm', ['Verb.', 'Bluetooth'], stock='nein'), _probe('e', '100 bis 170 mm', ['Verb.', 'BT 5.0 / USB-C'], ['Am Handy', 'Bluetooth']))


def seiten_fehler(datei, seite, wurzel='.'):
    aus = []
    if '<main' in seite:
        haupt, dazu = _haupt(seite)
    else:
        haupt, dazu = seite, '\n'.join(re.findall(r'\b(?:content|alt)="([^"]*)"', seite))
    # Eine Tabellenzeile und ein Paar aus dt und dd bleiben zusammen, sonst stünde das Modell ohne seine Zahl da
    haupt = re.sub(r'<tr\b.*?</tr>', lambda m: re.sub(r'(?<=[.!?])\s+|</(?:p|li|div|dd|small)>', '·', m.group(0)), haupt, flags=re.S)
    stuecke = (re.split(r'</(?:p|li|tr|div|dd|h[1-6]|summary|figcaption|small)>|(?<=[.!?])\s+', _KEIN_ENDE.sub(r'\1', haupt))
               + re.split(r'(?<=[.!?])\s+|"|\n', _KEIN_ENDE.sub(r'\1', dazu)))
    weite = {z for p in produkte(wurzel) for z in re.findall(r'\d+', spec(p, 'Handylänge'))}
    for s in stuecke:
        t = _text(s)
        if not _namen(t):
            continue
        fremd = set()
        for teil in [t] + [x for x in re.split(r'[,;]\s+', t) if len(_namen(x)) == 1]:
            namen = _namen(teil)
            dabei = {f(x) for m in MODELLE if _kurz(m[1]) in namen for x in m[3:6] for f in (komma, ganz)} | EXTRA | weite
            fremd |= {z for z in _zahlen(teil) - dabei if float(z.replace(',', '.')) >= (4 if ',' in z else 100)}
        if fremd:
            aus.append(f'{datei}: {", ".join(sorted(fremd))} mm gehört nicht zu dem Galaxy, bei dem es steht (scripts/galaxy.py): „{t[:140]}"')
    for muster, soll, wort in _ANZAHL:
        aus += zahl_fehler(datei, muster, soll(wurzel), wort, _text(haupt) + ' ' + dazu)
    return aus + ausschluss_fehler(datei, haupt, dazu, wurzel)


# Was ein Angebot ausschließt (Feld „Nicht für"). Gelesen wird je Absatz, denn „Er" im nächsten Satz meint denselben Controller
_AUSSCHLUSS = re.compile(r'(?i)\bunvereinbar|\bschließt\b[^.]*\baus\b|\blaut Angebot nicht\b|\blaut Angebot passt (?:\w+ ){0,4}nicht\b|\bAngebot sagt nein\b|\bnicht für:')
_DIESES = re.compile(r'(?i)\bdieses (?:Handy|Modell|Gerät)\b')
_NUR = re.compile(r'(?i)\b(?:nur|lediglich|einzig|allein) (?:ans?|am|fürs?|beim?|das|den|die)\b')
_ALLE = re.compile(r'(?i)\ballen? (?:\d+|' + '|'.join(_ZAHLWORT[2:]) + r')\b')


def ausschluesse(wurzel='.'):
    """{Rufname: (Handys aus MODELLE, die das Angebot dieses Controllers ausschließt, erste Wörter aller Einträge)}"""
    aus = {}
    for p in produkte(wurzel):
        feld = spec(p, 'Nicht für') if p.get('type') == 'controller' else ''
        raus = _namen(feld) - {'?'} if feld else set()
        if raus:
            aus[(KURZ.get(p['slug']) or p['name']).split()[-1]] = raus, {x.split()[0] for x in feld.split(',') if x.strip()[:1].isalpha()}
    return aus


def ausschluss_fehler(datei, haupt, dazu, wurzel='.'):
    aus = []
    absaetze = [_text(x) for x in re.split(r'</(?:p|li|tr|dd|h[1-6]|summary|figcaption)>|</div>\s*</(?:div|details)>', haupt) + re.split(r'"|\n', dazu)]
    for wer, (raus, marken) in ausschluesse(wurzel).items():
        for t in absaetze:
            gemeint = _namen(t) & raus
            genannt = re.search(r'(?<![\w-])' + re.escape(wer) + r'(?![\w-])', t)
            if not gemeint or not (genannt or datei == ARTIKEL and _ALLE.search(t)):
                continue
            gesagt, davor = set(), set()
            for s in re.split(r'(?<=[.!?])\s+', t):
                davor |= _namen(s)
                if genannt and _AUSSCHLUSS.search(s):
                    gesagt |= davor if _DIESES.search(s) else _namen(s)
                    fehlt = sorted(m for m in marken if m not in s)
                    if fehlt and _NUR.search(s):
                        aus.append(f'{datei}: „Nur" zum {wer} stimmt nicht, sein Angebot schließt auch {" und ".join(fehlt)} aus (scripts/galaxy.py): „{s[:140]}"')
            if gemeint - gesagt:
                aus.append(f'{datei}: Das Angebot zum {wer} schließt {", ".join(sorted(gemeint - gesagt))} aus, der Absatz sagt es nicht (scripts/galaxy.py): „{t[:140]}"')
    return aus


FAELLE = (('<p>Am Galaxy S25 Ultra sitzt der Probe B gut.</p>', 1), ('<p>Der B passt laut Angebot nicht ans S25 Ultra.</p>', 0), ('<p>Der B sitzt gut am S24 Ultra.</p>', 0),
          ('<p>Der B ist beliebt. Am S25 Ultra läuft er auch.</p>', 1), ('<p>Der B ist beliebt.</p><p>Das S25 Ultra ist groß.</p>', 0), ('<p>Das S25 Ultra schließt das Angebot zum B aus.</p>', 0),
          ('<p>Nur ans Galaxy S25 Ultra passt der B laut Angebot nicht.</p>', 1), ('<p>Nur ans Galaxy S25 Ultra und an Android 9 passt der B laut Angebot nicht.</p>', 0),
          ('<li>Probe B, iPhone, Android Nicht für: Galaxy S25 Ultra</li>', 0), ('<p>Der B lädt nicht am Kabel. Am S25 Ultra läuft er gut.</p>', 1), ('<p>Der B passt laut Angebot nicht ans Z Fold7. Am S25 Ultra sitzt er gut.</p>', 1),
          ('<p>Am S25 Ultra sitzt der B fest. Das Angebot führt dieses Handy unter „Unvereinbar“.</p>', 0), ('<p>Ans S25 Ultra passt der B laut Angebot nicht.</p>', 0),
          ('<p>Das Galaxy S25 Ultra ist 162,8 mm lang.</p>', 0), ('<p>Das Galaxy S25 ist 162,8 mm lang.</p>', 1), ('<p>Das Galaxy S25+ misst 158,4 mm, das S25 146,9 mm.</p>', 0),
          ('<p>Ein Galaxy Z&nbsp;Fold8 misst zugeklappt 123,9 Millimeter.</p>', 0), ('<p>Der X2s nimmt Hüllen bis 1,5 mm.</p>', 0), ('<p>Alle 12 Galaxy-Handys passen.</p>', 1),
          ('<li>Das Galaxy A05s ist 168,0 × 77,8 mm groß.</li>', 0), ('<li>Das Galaxy A05s ist 168,0 × 78,1 mm groß.</li>', 1),
          ('<p>Ein Samsung S25 Ultra ist 165,1 mm lang.</p>', 1), ('<p>Das S25 Ultra ist 165.1 mm lang.</p>', 1), ('<p>Das S25 Ultra ist 16,5 cm lang.</p>', 1),
          ('<p>Das S25 Ultra ist 16,28 cm lang.</p>', 0), ('<p>Das S25 Ultra ist gut 16,3 cm lang.</p>', 0), ('<p>Das Galaxy S25 ist 164 mm lang.</p>', 1),
          ('<p>Das Galaxy S25 ist 147 mm lang, der G8 Galileo reicht bis 185 mm.</p>', 0), ('<tr><td>S25 Ultra</td><td>165,1 mm</td></tr>', 1),
          ('<dt>Galaxy S24</dt><dd>149 mm</dd>', 1), ('<img alt="Galaxy S25 Ultra, 165,1 mm lang">', 1), ('<p>An das S25 Ultra passen Hüllen bis 1,5 mm Dicke.</p>', 0),
          ('<p>Das Galaxy S25 Ultra ist ca. 165,1 mm lang.</p>', 1), ('<p>Das S25 Ultra kam am 22. Januar 2025 und misst 165,1 mm.</p>', 1),
          ('<p>Ein Z Fold 7 ist zugeklappt 149,1 mm lang.</p>', 1), ('<p>Das Fold7 und das Z-Fold 7 messen 158,4 mm.</p>', 0), ('<p>Das galaxy s25-ultra ist 165,1 mm lang.</p>', 1),
          ('<p>Das Galaxy S25 Plus ist 158,4 mm lang.</p>', 0), ('<p>Das Galaxy S25 Plus ist 146,9 mm lang.</p>', 1), ('<p>Das S25 Ultra 5G ist 162,8 mm lang.</p>', 0), ('<p>Das A16 ist 164,4 mm lang.</p>', 0),
          ('<p>Das S25 Ultra misst 162,8 mm, das S26 Ultra 163,6 mm.</p>', 0), ('<p>Das S25 Ultra misst 163,6 mm, das S26 Ultra 162,8 mm.</p>', 1),
          ('<p>S25 und S25 Ultra messen 146,9 und 162,8 mm.</p>', 0), ('<p>Ein Galaxy A15 ist 160,1 mm lang.</p>', 1), ('<p>Das Tab S9 ist 254,3 mm lang.</p>', 1), ('<p>Das iPad mini (A17 Pro) ist 195,4 mm lang.</p>', 0),
          ('<p>Das iPad (A16) ist 248,6 mm lang.</p>', 0), ('<p>In den HELLCOOL (100 bis 175 mm) passt ein S26 Ultra.</p>', 0),
          ('<p>Das S21 FE ist 155,7 mm lang.</p>', 1), ('<p>Ein Samsung A15 ist 160,1 mm lang.</p>', 1), ('<p>Das S27 Ultra ist 163,9 mm lang.</p>', 1), ('<p>Das A03s ist 164,2 mm lang.</p>', 1), ('<p>Das Galaxy XCover7 ist 169,2 mm lang.</p>', 1),
          ('<p>Das Galaxy Z TriFold ist 159,2 mm lang.</p>', 1), ('<p>Ein Fold5 ist 154,9 mm lang.</p>', 1), ('<p>Ein Galaxy S9 ist 147,7 mm lang.</p>', 1), ('<p>Das iPhone 15 Pro mit A17 Pro ist 146,6 mm lang.</p>', 0),
          ('<p>Der A18-Chip steckt im iPhone, das 147,6 mm lang ist.</p>', 0), ('<p>Der abxylute S8 nimmt 216 mm, der EasySMX M15 176 mm.</p>', 0),
          ('<p>Das S25 Ultra ist ein 165,3-mm-Handy.</p>', 1), ('<p>Das S25 Ultra misst rd. 165,3 mm.</p>', 1), ('<tr><td>S24 Ultra <small>mit S Pen</small></td><td>164,3 mm</td></tr>', 1),
          ('<tr><td>S24 Ultra. Mit Stift.</td><td>164,3 mm</td></tr>', 1), ('<tr><td>S24 Ultra. Mit Stift.</td><td>162,3 mm</td></tr>', 0),
          ('<p>Das Galaxy-S25 ist 165,1 mm lang.</p>', 1), ('<p>Das Galaxy-S25 ist 146,9 mm lang.</p>', 0), ('<p>Das Galaxy-S21 ist 151,7 mm lang.</p>', 1),
          ('<p>Die Galaxy-S25-Serie misst 146,9 bis 162,8 mm.</p>', 0),
          ('<p>Das sind die vier regulär lieferbaren Controller für Android, zu denen das Angebot eine Handylänge nennt.</p>', 0),
          ('<p>Das sind die fünf regulär lieferbaren Controller für Android, zu denen das Angebot eine Handylänge nennt.</p>', 1),
          ('<p>Alle fünf Controller, zu denen wir eine Klemmweite kennen, reichen.</p>', 0), ('<p>Alle vier Controller mit Klemmweite reichen.</p>', 1),
          ('<p>Alle vier Controller, zu denen wir eine Klemmweite kennen, reichen.</p>', 1), ('<p>In alle neun Controller aus unserer Grafik passt es.</p>', 0))


def befunde(wurzel='.'):
    aus = [f'Falltabelle: „{f}" ergibt {len(seiten_fehler("x", f, PROBE))} statt {n}. Die Regeln in galaxy.py lesen nicht mehr richtig'
           for f, n in FAELLE if len(seiten_fehler('x', f, PROBE)) != n]
    if not os.path.exists(os.path.join(wurzel, BELEG)):
        aus.append(f'{BELEG} fehlt, die Maße haben keinen Beleg')
    else:
        with open(os.path.join(wurzel, BELEG), encoding='utf-8') as f:
            aus += beleg_fehler(f.read())
    if not os.path.exists(os.path.join(wurzel, ARTIKEL)):
        return aus + [f'{ARTIKEL} fehlt']
    for datei in sorted(glob.glob('**/*.html', root_dir=wurzel, recursive=True)):
        if datei.startswith(('brain/', 'SPC-Gaming-Visuals/')):
            continue
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            seite = f.read()
        aus += seiten_fehler(datei, seite, wurzel)
        if datei == ARTIKEL:
            aus += artikel_fehler(seite, wurzel)
    if os.path.exists(os.path.join(wurzel, 'llms.txt')):
        with open(os.path.join(wurzel, 'llms.txt'), encoding='utf-8') as f:
            aus += seiten_fehler('llms.txt', ''.join(f'<p>{html.escape(z)}</p>' for z in f.read().splitlines()), wurzel)
    return aus


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else f'Galaxy: {handys()} Handys, {len(klemmen())} Klemmweiten, alles stimmt')
    raise SystemExit(1 if gefunden else 0)

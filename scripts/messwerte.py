#!/usr/bin/env python3
"""Fremde Messwerte zu Handy-Kühlern: die Zahlen, die Grafiken daraus und die Prüfung der Seiten.

Beleg: brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md. Wer hier eine Zahl ändert, trägt dort zuerst
die Fundstelle ein.

Geprüft wird (befunde(), aufgerufen von verify.py), immer an der fertigen Seite:
  1. Kurve, Tabelle und Balken im Ratgeber stehen Zeichen für Zeichen so da, wie dieses Skript sie baut. Bei den Kacheln
     der Kühler-Übersicht stimmen Überschrift, Werte, Satz und Quelle.
  2. Der Ratgeber verlinkt jede Quelle, auf die er sich stützt, und zählt seine Tests richtig.
  3. Steht irgendwo eine Zahl in Ziffern zur Wirkung eines Kühlers (Grad, Prozent, Bilder pro Sekunde, Dezibel), nennt
     derselbe Absatz einen Test oder spricht von Käufer, Rezension, Händler, Listing oder Hersteller.
  4. Nennt ein Absatz über Kühlung einen der Tests beim Namen, gehört jede Zahl in Ziffern darin zu einem der dort
     genannten Tests (WERTE).

Was das nicht sieht:
  * ob WERTE richtig aus dem Test abgeschrieben ist, und ob eine Zahl im Satz das Richtige bedeutet (30 Grad und 30
    Minuten sehen gleich aus) oder beim richtigen von zwei genannten Tests steht
  * ob der Name im Absatz wirklich zu der Zahl gehört („Viele Käufer mögen das Licht" genügt)
  * Zahlwörter („zehn Grad"), andere Einheiten (Minuten, Punkte, Frames, Kelvin) und Behauptungen ohne Zahl
  * Zahlen außerhalb von Absatz, Liste, Überschrift, Antwort und Tabellenzelle, und eine Zahl, deren Etikett in der
    Nachbarzelle oder im nächsten Listenpunkt steht
  * Titel, Suchtext und Schema, eine Testzahl in Ziffern („9 Tests") und einen Linktext, der zum Ziel nicht passt

Aufruf:
  python3 scripts/messwerte.py              druckt Befunde, Exit 1 bei Fehlern
  python3 scripts/messwerte.py --schreiben  setzt Kurve und Balken im Ratgeber neu. Die Kacheln der Übersicht schreibt
                                            gen_zubehoer_sections.py, den Text dazu ein Mensch."""
import glob
import html
import os
import re
import sys

ARTIKEL = 'blog/handy-kuehler-sinnvoll/index.html'
UEBERSICHT = 'zubehoer/handy-kuehler/index.html'
BELEG = 'brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md'
# Tests mit und ohne Kühler. Engadget misst nicht selbst und zählt deshalb nicht mit.
TESTS = {
    'digitaltrends': ('Digital Trends', 'https://digitaltrends.com/mobile/gamesir-x3-usb-type-c-controller-gamepad-review'),
    'notebookcheck': ('Notebookcheck', 'https://www.notebookcheck.net/Asus-ROG-Phone-8-Pro-review-From-gaming-smartphone-'
                                       'to-premium-smartphone.801753.0.html'),
    'garumax': ('Garumax', 'https://garumax.com/?p=260336'),
    'smartzone': ('Smartzone', 'https://www.smartzone.de/redmagic-cooler-6-pro-test/'),
    'gadgeteer': ('The Gadgeteer', 'https://the-gadgeteer.com/2022/06/30/gamesir-x3-type-c-mobile-gaming-controller-review/'),
    'macwelt': ('Macwelt', 'https://www.macwelt.de/article/2414210/black-shark-magcooler-3-pro-im-test-aktive-kuehlung-'
                           'fuer-heisse-iphones.html'),
}
QUELLEN = dict(TESTS, engadget=('Engadget', 'https://www.engadget.com/2275099/phone-coolers-worth-buying-explained/'))
ZAHLWORT = ('null', 'ein', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn')
# Digital Trends: Call of Duty: Mobile auf dem Realme GT 2 Pro, Temperatur des Prozessors in °C (App CPU Monitor)
MINUTEN = (0, 5, 10, 15, 20)
CODM = {'ohne': (28, 35, 35, 38, 40), 'mit': (33, 33, 31, 31, 30)}
CODM_FPS = 'fast 60'
# Notebookcheck: Asus ROG Phone 8 Pro, Stabilität im 3DMark-Dauertest in Prozent (ohne, mit Kühler)
STABIL = (('3DMark Wild Life', 77.0, 92.7), ('3DMark Wild Life Extreme', 79.2, 90.8))
UNTEN, OBEN = 25, 45        # Achse der Kurve in °C


def _de(x):
    return f'{x:g}'.replace('.', ',')


# Welche Zahlen einem Test gehören, auch die, die nur im Text stehen. Fundstellen in BELEG.
WERTE = {
    'Digital Trends': {str(g) for reihe in CODM.values() for g in reihe} | {str(m) for m in MINUTEN} | {'60', '63', '71'},
    'Notebookcheck': {_de(w) for _t, a, b in STABIL for w in (a, b)},
    'Garumax': {'30', '35', '45'},
    'Smartzone': {'2', '3', '6', '25'},
    'The Gadgeteer': {'4', '20', '915', '1.651'},
    'Macwelt': {'6', '20', '40', '45'},
    'Engadget': set(),
    '9to5Google': {'33', '37', '179'},
    'Pocket Tactics': {'18', '36'},
    'Pocket Gamer': set(),
}
# Zahlen, die zu einem Namen oder Datum gehören, sind keine Messwerte.
_NAME = re.compile(r'GT 2 Pro|Phone 8 Pro|Cooler 6(?: Pro)?|MagCooler 3 Pro|Neo 3 GT|Pixel 6 Pro|iPhone 1\d|Modell 1\d|'
                   r'(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember|von|hat) 20\d\d')
NAME = {'ohne': 'ohne Kühler', 'mit': 'mit Kühler'}


def _hoehe(grad):
    return f'{(grad - UNTEN) / (OBEN - UNTEN) * 100:g}'


def _links(minute):
    return f'{minute / MINUTEN[-1] * 100:g}'


def link(kurz, text=None):
    name, adresse = QUELLEN[kurz]
    return f'<a href="{adresse}" target="_blank" rel="noopener">{text or name}</a>'


def kurve():
    """Zwei Linien, direkt beschriftet, darunter dieselben Werte als Tabelle. Ohne JavaScript, ohne Bilddatei."""
    linien = ''.join(
        f'<polyline class="hk-l-{k}" points="'
        + ' '.join(f'{_links(m)},{100 - float(_hoehe(g)):g}' for m, g in zip(MINUTEN, CODM[k])) + '"/>'
        for k in ('ohne', 'mit'))
    raster = ''.join(f'<div class="hk-linie" style="bottom:{_hoehe(g)}%"><small>{g} °C</small></div>' for g in (30, 35, 40))
    punkte = ''.join(f'<span class="hk-punkt hk-{k}" style="left:{_links(m)}%;bottom:{_hoehe(g)}%"></span>'
                     for k in ('ohne', 'mit') for m, g in zip(MINUTEN, CODM[k]))
    enden = ''.join(f'<span class="hk-ende" style="bottom:{_hoehe(CODM[k][-1])}%"><b>{CODM[k][-1]} °C</b>'
                    f'<small>{NAME[k]}</small></span>' for k in ('ohne', 'mit'))
    zeit = ''.join(f'<span style="left:{_links(m)}%">{m}{" Min." if m == MINUTEN[-1] else ""}</span>' for m in MINUTEN)
    kopf = ''.join(f'<th scope="col">{m}</th>' for m in MINUTEN)
    reihen = ''.join(
        f'<tr><th scope="row"><span class="hk-marke hk-{k}" aria-hidden="true"></span>{NAME[k]}</th>'
        + ''.join(f'<td>{g}°</td>' for g in CODM[k]) + '</tr>' for k in ('ohne', 'mit'))
    return (
        '<figure class="hk-bild"><figcaption><strong>So warm wurde der Prozessor in Call of Duty: Mobile</strong>'
        '<span>Realme GT 2 Pro, rund 20 Minuten Battle Royale. Messung: Digital Trends, August 2022</span></figcaption>\n'
        f'<div class="hk-feld" aria-hidden="true">{raster}<svg viewBox="0 0 100 100" preserveAspectRatio="none">{linien}</svg>'
        f'{punkte}{enden}</div>\n<div class="hk-zeit" aria-hidden="true">{zeit}</div>\n'
        f'<table class="hk-tafel"><thead><tr><th scope="col">Minute</th>{kopf}</tr></thead><tbody>{reihen}</tbody></table>\n'
        f'<div class="hk-fps"><div><b>{CODM_FPS}</b><span>Bilder pro Sekunde ohne Kühler</span></div>'
        f'<div><b>{CODM_FPS}</b><span>Bilder pro Sekunde mit Kühler</span></div></div></figure>\n')


def balken():
    """Stabilität ohne und mit Kühler, zwei Balken je Test, die Zahl steht daneben."""
    teile = []
    for test, ohne, mit in STABIL:
        teile.append(
            f'<table class="hk-balken"><caption>{test}</caption><tbody>'
            + ''.join(f'<tr><th scope="row">{NAME[k]}</th><td><div><i class="hk-{k}" style="--g:{w / 100:g}" '
                      f'aria-hidden="true"></i><b>{_de(w)} %</b></div></td></tr>' for k, w in (('ohne', ohne), ('mit', mit)))
            + '</tbody></table>')
    return ('<figure class="hk-bild"><figcaption><strong>So gleichmäßig blieb die Leistung im Dauertest</strong>'
            '<span>Asus ROG Phone 8 Pro mit AeroActive Cooler X. Messung: Notebookcheck, Februar 2024</span></figcaption>\n'
            + '\n'.join(teile) + '</figure>\n')


def kacheln():
    """Die drei wichtigsten Werte für die Übersicht: (Überschrift, ohne, mit, was gemessen wurde, Quelle)."""
    return (
        ('Weniger heiß', f'{CODM["ohne"][-1]} °C', f'{CODM["mit"][-1]} °C',
         f'So warm war der Prozessor eines Realme GT 2 Pro nach {MINUTEN[-1]} Minuten Call of Duty: Mobile.', 'digitaltrends'),
        ('Gleichmäßiger', f'{_de(STABIL[0][1])} %', f'{_de(STABIL[0][2])} %',
         'So viel seiner Leistung hielt ein Asus ROG Phone 8 Pro im Dauertest.', 'notebookcheck'),
        ('Nicht immer schneller', CODM_FPS, CODM_FPS,
         'Bilder pro Sekunde in Call of Duty: Mobile, begrenzt auf 60. Es lief auch ohne Kühler flüssig.', 'digitaltrends'),
    )


def kacheln_html():
    teile = ''.join(
        f'<div class="zub-wert"><strong>{titel}</strong><div class="zub-wert-paar"><span class="zub-wert-ohne"><b>{ohne}</b>'
        f'<small>{NAME["ohne"]}</small></span><span class="zub-wert-mit"><b>{mit}</b><small>{NAME["mit"]}</small></span></div>'
        f'<p>{was}</p><small>Messung: {link(kurz)}</small></div>\n' for titel, ohne, mit, was, kurz in kacheln())
    return f'<figure class="zub-werte">\n{teile}</figure>\n'


# ------------------------------------------------------------------------------------------------ Prüfung
def _text(stueck):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', stueck))).strip()


def artikel_fehler(seite):
    aus = []
    feld = re.search(r'<div class="hk-feld".*?</svg>(.*?)</div>\n', seite, re.S)
    if not feld:
        return [f'{ARTIKEL}: Die Temperaturkurve fehlt']
    # Punkte zurückrechnen: aus Prozent wieder Minute und Grad.
    punkte = {'ohne': [], 'mit': []}
    for k, links, unten in re.findall(r'class="hk-punkt hk-(ohne|mit)" style="left:([\d.]+)%;bottom:([\d.]+)%"', feld.group(0)):
        punkte[k].append((float(links) / 100 * MINUTEN[-1], UNTEN + float(unten) / 100 * (OBEN - UNTEN)))
    linien = {k: [tuple(map(float, p.split(','))) for p in w.split()]
              for k, w in re.findall(r'<polyline class="hk-l-(ohne|mit)" points="([^"]+)"', feld.group(0))}
    tafel = re.search(r'<table class="hk-tafel">.*?</table>', seite, re.S)
    reihen = re.findall(r'<tr><th scope="row">(.*?)</th>(.*?)</tr>', tafel.group(0), re.S) if tafel else []
    werte = {_text(kopf): [int(x) for x in re.findall(r'<td>(\d+)°</td>', rest)] for kopf, rest in reihen}
    minuten = [int(x) for x in re.findall(r'<th scope="col">(\d+)</th>', tafel.group(0))] if tafel else []
    if minuten != list(MINUTEN):
        aus.append(f'{ARTIKEL}: Die Tabelle zur Kurve nennt die Minuten {minuten}, gemessen wurde bei {list(MINUTEN)}')
    for k, soll in CODM.items():
        if werte.get(NAME[k]) != list(soll):
            aus.append(f'{ARTIKEL}: Tabelle „{NAME[k]}" zeigt {werte.get(NAME[k])}, gemessen sind {list(soll)} ({BELEG})')
        ist = [(round(m, 2), round(g, 2)) for m, g in punkte[k]]
        if ist != [(m, g) for m, g in zip(MINUTEN, soll)]:
            aus.append(f'{ARTIKEL}: Punkte „{NAME[k]}" stehen bei {ist}, gemessen sind {list(zip(MINUTEN, soll))}')
        if [(round(x / 100 * MINUTEN[-1], 2), round(OBEN - y / 100 * (OBEN - UNTEN), 2)) for x, y in linien.get(k, [])] != [
                (m, g) for m, g in zip(MINUTEN, soll)]:
            aus.append(f'{ARTIKEL}: Die Linie „{NAME[k]}" läuft nicht durch die gemessenen Werte')
        ende = re.search(rf'<b>(\d+) °C</b><small>{NAME[k]}</small>', feld.group(0))
        if not ende or int(ende.group(1)) != soll[-1]:
            aus.append(f'{ARTIKEL}: Am Ende der Linie „{NAME[k]}" steht {ende.group(1) if ende else "nichts"}, gemessen '
                       f'sind {soll[-1]} °C')
    raster = [(float(u), int(g)) for u, g in re.findall(r'class="hk-linie" style="bottom:([\d.]+)%"><small>(\d+) °C', feld.group(0))]
    if not raster or any(round(UNTEN + u / 100 * (OBEN - UNTEN), 2) != g for u, g in raster):
        aus.append(f'{ARTIKEL}: Die Hilfslinien der Kurve stehen auf {raster}, das passt nicht zur Achse {UNTEN} bis {OBEN} °C')
    bilder = re.findall(r'<b>([^<]*)</b><span>Bilder pro Sekunde (ohne|mit) Kühler</span>', seite)
    if bilder != [(CODM_FPS, 'ohne'), (CODM_FPS, 'mit')]:
        aus.append(f'{ARTIKEL}: Zur Bildrate steht {bilder}, gemessen ist beide Male „{CODM_FPS}" ({BELEG})')
    ist = []
    for titel, rumpf in re.findall(r'<table class="hk-balken"><caption>(.*?)</caption>(.*?)</table>', seite, re.S):
        for kopf, g, zahl in re.findall(r'<th scope="row">(.*?)</th>.*?--g:([\d.]+)".*?<b>([\d,]+) %</b>', rumpf, re.S):
            ist.append((_text(titel), kopf, float(g), float(zahl.replace(',', '.'))))
    soll = [(t, NAME[k], w / 100, w) for t, ohne, mit in STABIL for k, w in (('ohne', ohne), ('mit', mit))]
    if [(a, b, round(c, 4), d) for a, b, c, d in ist] != [(a, b, round(c, 4), d) for a, b, c, d in soll]:
        aus.append(f'{ARTIKEL}: Die Balken zeigen {ist}, gemessen ist {soll} ({BELEG})')
    for name, adresse in QUELLEN.values():
        if f'href="{adresse}"' not in seite:
            aus.append(f'{ARTIKEL} verlinkt die Quelle {name} nicht ({adresse})')
    # „sechs Tests" muss zur Zahl der Quellen passen, „Vier weitere Tests" zur Zahl der Karten.
    karten = seite.count('<div class="hk-karte">')
    gezaehlt = re.findall(r'(?i)\b(' + '|'.join(ZAHLWORT) + r') (weitere )?tests\b', _text(seite))
    if not gezaehlt:
        aus.append(f'{ARTIKEL} sagt nirgends, wie viele Tests ausgewertet sind')
    for wort, weitere in gezaehlt:
        n = karten if weitere else len(TESTS)
        if ZAHLWORT.index(wort.lower()) != n:
            aus.append(f'{ARTIKEL}: „{wort} {weitere}Tests", es sind aber {n}')
    # Achse, Beschriftung, Farben und Bildunterschrift: alles, was oben nicht zurückgerechnet wird.
    for was, grafik in (('Kurve', kurve()), ('Balken', balken())):
        if grafik not in seite:
            aus.append(f'{ARTIKEL}: {was} weicht von scripts/messwerte.py ab. Neu setzen: messwerte.py --schreiben')
    return aus


def uebersicht_fehler(seite):
    block = re.search(r'<figure class="zub-werte">(.*?)</figure>', seite, re.S)
    if not block:
        return [f'{UEBERSICHT}: Die Messwerte-Kacheln fehlen']
    ist = [(_text(t), _text(o), _text(m), _text(w), a) for t, o, m, w, a in re.findall(
        r'<strong>(.*?)</strong>.*?class="zub-wert-ohne"><b>(.*?)</b>.*?class="zub-wert-mit"><b>(.*?)</b>.*?<p>(.*?)</p>'
        r'<small>Messung: <a href="([^"]+)"', block.group(1), re.S)]
    soll = [(t, o, m, w, QUELLEN[k][1]) for t, o, m, w, k in kacheln()]
    if ist != soll:
        return [f'{UEBERSICHT}: Die Kacheln zeigen {ist}, gemessen ist {soll} ({BELEG})']
    return []


# Eine Zahl zur Wirkung: Grad, Prozent, Bilder pro Sekunde, fps, Dezibel
_ZAHL = re.compile(r'(?i)(?<![\w,.])\d+(?:[,.]\d+)?(?:\s?(?:-|–|bis)\s?\d+)?\s?(?:°\s?C\b|°|grad\b|prozent\b|%|bilder[n]? pro sekunde|fps\b|'
                   r'dezibel\b|db\b)')
_KUEHLEN = re.compile(r'(?i)kühl|gekühlt|throttl|drossel|peltier')
_WER = re.compile(r'(?i)' + '|'.join(re.escape(n) for n, _ in QUELLEN.values()) +
                  r'|gamestar|9to5google|pocket tactics|käufer|rezension|händler|listing|hersteller')
_BLOCK = re.compile(r'<(p|li|dd|figure|summary|h[1-6]|small|td)\b[^>]*>(.*?)</\1>|<div class="(?:faq-a|vb-text|note[^"]*)"[^>]*>(.*?)</div>', re.S)


def _absaetze(seite):
    haupt = seite[seite.find('<main'):seite.rfind('</main>')] if '<main' in seite else seite
    # Eine Karte trägt den Namen des Tests in der Überschrift, sie wird deshalb als Ganzes gelesen.
    haupt = re.sub(r'<div class="hk-karte">(.*?)</div>', lambda m: f'<li>{html.escape(_text(m.group(1)))}</li>', haupt, flags=re.S)
    return [_text(m.group(2) or m.group(3) or '') for m in _BLOCK.finditer(haupt)]


def ohne_namen(seite):
    """Absätze mit einer Zahl zur Kühlwirkung, in denen niemand genannt wird, der sie gemessen hat."""
    return [t for t in _absaetze(seite) if _KUEHLEN.search(t) and _ZAHL.search(t) and not _WER.search(t)]


def fremde_zahlen(text):
    """Zahlen in einem Text, der einen Test nennt, die keinem der genannten Tests gehören."""
    tests = [n for n in WERTE if n in text]
    if not tests:
        return set()
    # „50-70" und „-18" sind Zahlen, „30-Minuten-Test" ist keine.
    zahlen = re.findall(r'(?<![\w,.])(?<![A-Za-zÄÖÜäöüß]-)(\d+(?:[.,]\d+)?)(?!\w|-\w*[A-Za-zÄÖÜäöüß])', _NAME.sub(' ', text))
    return set(zahlen) - set().union(*(WERTE[n] for n in tests))


def falsche_zahlen(seite):
    """Absätze über Kühlung, die einem Test eine Zahl zuschreiben, die er nicht gemessen hat."""
    aus = []
    for t in _absaetze(seite):
        if _KUEHLEN.search(t) or _ZAHL.search(t):
            fremd = fremde_zahlen(t)
            if fremd:
                aus.append((t, sorted(fremd)))
    return aus


def ohne_testsaetze(text):
    """Für das Zahlen-Gate in gen_zubehoer_sections.py: Sätze, die einen Test nennen, gehören hierher. Ihre Zahlen
    müssen aus diesem Test stammen (WERTE), der Rest des Textes bleibt beim Gate gegen products.json."""
    rest = []
    for satz in re.split(r'(?<=[.!?])[\s"]+', text):      # im Schema folgt auf den Punkt ein Anfuehrungszeichen
        if any(n in satz for n in WERTE):
            fremd = fremde_zahlen(satz)
            if fremd:
                raise SystemExit(f'MESSWERTE: {", ".join(sorted(fremd))} gehört laut scripts/messwerte.py nicht zu diesem '
                                 f'Test: „{satz[:160]}"')
            continue
        rest.append(satz)
    return ' '.join(rest)


FAELLE = (('<p>Ein Kühler senkt die Temperatur um 5 bis 10 °C.</p>', 1), ('<p>Der Kühler bringt 20 Prozent mehr Leistung.</p>', 1),
          ('<p>Smartzone maß mit Kühler 6 Prozent mehr Leistung.</p>', 0), ('<p>Der Kühler kostet 30 €.</p>', 0),
          ('<p>Ein Käufer berichtet von 33 statt 66 Grad mit dem Kühler.</p>', 0), ('<p>Der Akku hält 20 Prozent länger.</p>', 0),
          ('<div class="hk-karte"><h3>Smartzone</h3><p>Mit Kühler 6 Prozent mehr.</p></div>', 0),
          ('<div class="hk-karte"><h3>Ein Test</h3><p>Mit Kühler 6 Prozent mehr.</p></div>', 1),
          ('<p>Der Lüfter ist laut, kühlt das Handy aber um 15 Grad.</p>', 1),
          ('<p>Ein Kühler senkt laut Tests die Temperatur um 10 Grad.</p>', 1))
FAELLE_ZAHL = (('<p>Smartzone maß mit Kühler 6 Prozent mehr Leistung.</p>', []),
               ('<p>Smartzone maß mit Kühler 60 Prozent mehr Leistung.</p>', ['60']),
               ('<p>Digital Trends las am Realme GT 2 Pro 30 statt 40 Grad ab.</p>', []),
               ('<p>Digital Trends las 29 statt 40 Grad ab.</p>', ['29']),
               ('<p>Bei The Gadgeteer stieg der Wert mit Kühler von 915 auf 1.651 Punkte.</p>', []),
               ('<p>Bei The Gadgeteer stieg der Wert mit Kühler von 915 auf 1.561 Punkte.</p>', ['1.561']),
               ('<div class="hk-karte"><h3>Garumax</h3><p>Ohne Kühler ab 53 Grad.</p></div>', ['53']),
               ('<p>Macwelt maß am Kühler 50-70 Dezibel.</p>', ['50', '70']),
               ('<p>Smartzone maß im 30-Minuten-Test mit Kühler 6 Prozent mehr Leistung.</p>', []))


def befunde(wurzel='.'):
    aus = [f'Falltabelle: „{f}" ergibt {len(ohne_namen(f))} statt {n}. Regel 3 liest nicht mehr richtig'
           for f, n in FAELLE if len(ohne_namen(f)) != n]
    aus += [f'Falltabelle: „{f}" ergibt {[z for _t, z in falsche_zahlen(f)]} statt {soll}. Regel 4 liest nicht mehr richtig'
            for f, soll in FAELLE_ZAHL if [x for _t, z in falsche_zahlen(f) for x in z] != soll]
    for pfad, pruefer in ((ARTIKEL, artikel_fehler), (UEBERSICHT, uebersicht_fehler)):
        if not os.path.exists(os.path.join(wurzel, pfad)):
            aus.append(f'{pfad} fehlt')
            continue
        with open(os.path.join(wurzel, pfad), encoding='utf-8') as f:
            aus += pruefer(f.read())
    for datei in sorted(glob.glob('**/*.html', root_dir=wurzel, recursive=True)):
        if datei.startswith(('brain/', 'SPC-Gaming-Visuals/')):
            continue
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            seite = f.read()
        aus += [f'{datei} nennt eine Zahl zur Kühlung und nicht, wer sie gemessen hat: „{satz[:140]}"'
                for satz in ohne_namen(seite)]
        aus += [f'{datei}: {", ".join(fremd)} gehört zu keinem der genannten Tests ({BELEG}): „{satz[:140]}"'
                for satz, fremd in falsche_zahlen(seite)]
    return aus


def schreiben():
    """Die beiden Grafiken im Ratgeber durch frisch gebaute ersetzen, in der Reihenfolge Kurve, Balken."""
    with open(ARTIKEL, encoding='utf-8') as f:
        seite = f.read()
    alt = re.findall(r'<figure class="hk-bild">.*?</figure>\n', seite, re.S)
    neu = [kurve(), balken()]
    if len(alt) != len(neu):
        sys.exit(f'{ARTIKEL}: {len(alt)} Grafiken gefunden, erwartet sind {len(neu)}. Nichts geschrieben')
    ziel = seite
    for a, n in zip(alt, neu):
        ziel = ziel.replace(a, n, 1)
    if ziel != seite:
        with open(ARTIKEL, 'w', encoding='utf-8') as f:
            f.write(ziel)
    print(f'{ARTIKEL}: Grafiken {"neu gesetzt" if ziel != seite else "unverändert"}')


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if sys.argv[1:] not in ([], ['--schreiben']):
        sys.exit('Aufruf: messwerte.py [--schreiben]')
    if sys.argv[1:]:
        schreiben()
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else 'Messwerte zu Kühlern: Grafiken, Quellen und Zahlen stimmen')
    sys.exit(1 if gefunden else 0)

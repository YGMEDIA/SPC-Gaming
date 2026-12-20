#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Traegt den Favicon-Block in den <head> jeder Seite und in jede Seitenvorlage.

Bis zum 20.12.2026 hatte KEINE der 129 Seiten ein <link rel="icon">, und im
Wurzelverzeichnis lag keine favicon.ico. Browser-Tab, Lesezeichenleiste, Verlauf und
die Trefferliste bei Google zeigten das leere Standardsymbol -- bei Google steht das
Favicon direkt neben dem Treffer, die Marke war dort also nicht vorhanden.

Der <head> steht pro Datei im HTML, nicht in main.js. Ein Teil der Seiten entsteht aber
aus Generatoren (gen_pages.py, gen_longtail.py, gen_preisfrage.py, gen_vergleich.py).
Wer nur das HTML aendert, bekommt beim naechsten Generatorlauf den alten Kopf zurueck.
Deshalb schreibt dieses Script in BEIDE Richtungen, genau wie sync_header.py es fuer die
Navigation tut: in jede ausgelieferte Seite und in jede Vorlage.

Die Dateien selbst baut scripts/gen_favicon.py aus assets/img/brand/logo-mark.svg.
Hier steht nur, wie sie eingebunden werden.

WARUM DIESE FUENF ZEILEN:
  · favicon.ico mit sizes="48x48" -- der alte, von jedem Abholer verstandene Weg,
    darunter der von Google. Ohne Groessenangabe zieht Chrome sie der SVG-Fassung vor.
  · favicon.svg mit sizes="any" -- jeder aktuelle Browser nimmt diese und skaliert
    verlustfrei, auch auf dem Retina-Tab und in der Lesezeichenleiste.
  · apple-touch-icon -- iOS legt sonst einen Bildschirmausschnitt der Seite auf den
    Homescreen.
  · manifest -- Android zieht daraus die 192er- und 512er-Stufe.
  · theme-color -- faerbt die Adresszeile in Android-Chrome im Navy der Marke.

Auch die 16 Redirect-Stubs bekommen den Block. Sie sind ausgelieferte Seiten, sie
stehen einen Moment lang im Tab, und eine Ausnahmeliste waere eine Stelle mehr, an der
die Regel still auseinanderlaufen kann.

Aufruf:  python3 scripts/sync_favicon.py
         python3 scripts/sync_favicon.py --check
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# Die Generatoren tragen denselben Kopf als Literal; sonst schreibt der naechste Lauf
# die Seite ohne Favicon zurueck.
VORLAGEN = ['scripts/gen_pages.py', 'scripts/gen_longtail.py',
            'scripts/gen_preisfrage.py', 'scripts/gen_vergleich.py']

NAVY = '#0b2540'

BLOCK = (
    '  <link rel="icon" href="/favicon.ico" sizes="48x48">\n'
    '  <link rel="icon" href="/favicon.svg" type="image/svg+xml" sizes="any">\n'
    '  <link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
    '  <link rel="manifest" href="/site.webmanifest">\n'
    f'  <meta name="theme-color" content="{NAVY}">\n'
)

# Ankerzeilen: Der Block sitzt hinter dem viewport, wo es einen gibt, sonst hinter dem
# charset. Beide Zeilen stehen auf allen 129 Seiten und in allen vier Vorlagen
# zeichengleich (gemessen am 20.12.2026: 129x charset, 113x viewport, je eine Fassung).
VIEWPORT = '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
CHARSET = '  <meta charset="UTF-8">\n'

# Ein frueher geschriebener Block kann vom heutigen abweichen. Erkannt wird er an seinen
# Zeilenarten, nicht am Wortlaut -- sonst entstuende beim naechsten Umbau eine zweite,
# veraltete Einbindung unter der neuen, und genau diese Form ist in diesem Repo schon
# mehrfach vorgekommen.
ZEILE = re.compile(
    r'^[ \t]*(?:<link[^>]*\brel="(?:icon|shortcut icon|apple-touch-icon|manifest)"[^>]*>'
    r'|<meta[^>]*\bname="theme-color"[^>]*>)[ \t]*\n', re.M)


def _lauf(text):
    """Start und Ende des zusammenhaengenden Favicon-Blocks, oder None."""
    treffer = list(ZEILE.finditer(text))
    if not treffer:
        return None
    start, ende = treffer[0].start(), treffer[0].end()
    for m in treffer[1:]:
        if m.start() != ende:          # Luecke: nur der erste Lauf zaehlt
            break
        ende = m.end()
    return start, ende


def einsetzen(text, datei):
    """Den Block setzen, ersetzen oder unveraendert lassen. Gibt (neu, hinweis) zurueck."""
    lauf = _lauf(text)
    if lauf:
        if text[lauf[0]:lauf[1]] == BLOCK:
            return text, None
        return text[:lauf[0]] + BLOCK + text[lauf[1]:], 'ersetzt'

    anker = VIEWPORT if VIEWPORT in text else CHARSET
    if anker not in text:
        return text, f'FEHLER: {datei} hat weder viewport- noch charset-Zeile in der '\
                     f'erwarteten Schreibweise — Anker in scripts/sync_favicon.py pruefen'
    return text.replace(anker, anker + BLOCK, 1), 'gesetzt'


def dateien():
    """Dieselbe Seitenmenge wie verify.py, dazu die vier Vorlagen."""
    seiten = sorted(glob.glob('**/index.html', recursive=True))
    seiten = [p for p in seiten
              if not p.startswith(('brain/', 'scripts/', '.github/', 'node_modules/'))]
    if os.path.exists('404.html'):
        seiten.append('404.html')
    return seiten, [v for v in VORLAGEN if os.path.exists(v)]


def main():
    nur_pruefen = '--check' in sys.argv
    seiten, vorlagen = dateien()
    geaendert, fehler = [], []

    for f in seiten + vorlagen:
        alt = open(f, encoding='utf-8').read()
        neu, hinweis = einsetzen(alt, f)
        if hinweis and hinweis.startswith('FEHLER'):
            fehler.append(hinweis)
            continue
        if neu == alt:
            continue
        if nur_pruefen:
            fehler.append(f'{f}: Favicon-Block fehlt oder weicht ab ({hinweis}) — '
                          f'python3 scripts/sync_favicon.py laufen lassen')
        else:
            open(f, 'w', encoding='utf-8').write(neu)
            geaendert.append(f)

    for f in fehler:
        print(f'FEHLER: {f}' if not f.startswith('FEHLER') else f)
    if fehler:
        print(f'\n{len(fehler)} Datei(en) ohne gueltigen Favicon-Block')
        return 1

    if nur_pruefen:
        print(f'Favicon-Block zeichengleich auf {len(seiten)} Seiten und in '
              f'{len(vorlagen)} Vorlagen')
    else:
        print(f'{len(seiten)} Seiten, {len(vorlagen)} Vorlagen geprueft — '
              f'{len(geaendert)} Datei(en) geaendert')
        for f in geaendert[:6]:
            print(f'  {f}')
        if len(geaendert) > 6:
            print(f'  … und {len(geaendert) - 6} weitere')
    return 0


if __name__ == '__main__':
    sys.exit(main())

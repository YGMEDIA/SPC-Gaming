#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setzt die Duell-Karten in die Testseiten, die Marken-Hubs, die Startseite und die Uebersicht /vergleich/.

Dieselbe Aufteilung wie beim Rueckweg (sync_hublinks.py): Die generierten
/produkte/-Seiten bekommen den Block von gen_pages.py, alles andere von hier. Beide Wege
rufen `duelle.html_produkt()`: eine Quelle fuer die Regel und eine fuer die Zuordnung. Die
Begruendung steht im Docstring von duelle.py.

Aufruf:  python3 scripts/sync_duelle.py
         python3 scripts/sync_duelle.py --check    (nur melden, nichts schreiben)
         python3 scripts/sync_duelle.py --messen   (Soll-Verlinkung gegen den Stand zaehlen)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.chdir(ROOT)

from hublinks import _rumpf
import aehnliche
import duelle as du

# Testseiten: der Block steht direkt VOR "Aehnliche Modelle". Erst der direkte Vergleich mit
# einem bestimmten Geraet, danach die Auswahl im selben Preis.
TEST_ANKER = f'<!-- {aehnliche.MARKER}:START -->'
# Marken-Hubs: direkt VOR dem generierten Mittelteil, also nach den Produktkarten.
# Nicht dahinter: gen_brand_sections.py nimmt seinen Block heraus und setzt ihn
# unmittelbar vor die haeufigen Fragen. Ein Duell-Block zwischen beiden wuerde bei jedem
# Lauf die Plaetze tauschen (so geschehen beim ersten Versuch: `gen_brand_sections.py
# --check` meldete drei abweichende Hubs).
HUB_ANKER = '<!-- BRAND-EXT:START'
# Uebersicht: der Block ist der ganze Inhalt unter dem Seitenkopf.
ENDE_ANKER = '</main>'
# Startseite: hinter die Kategorien, vor den Abschnitt ueber die Touch-Steuerung.
START_ANKER = '<!-- Emotions- & Problem→Lösung-Abschnitt -->'


def _setze(s, inhalt, anker):
    """(neuer Text, Fehlertext oder None). Leerer Inhalt entfernt einen alten Block."""
    ohne = du.entferne(s)
    if not inhalt:
        return ohne, None
    n = ohne.count(anker)
    if n != 1:
        return s, f'„{anker}" kommt {n}x vor, erwartet genau 1'
    stelle = ohne.index(anker)
    return ohne[:stelle] + du.block(inhalt) + '\n' + ohne[stelle:], None


def ziele(d):
    """[(datei, inhalt, anker)] fuer alles, was dieses Skript pflegt."""
    aus = []
    for p in d['produkte']:
        detail = str(p.get('detail') or '').strip('/')
        # /produkte/ baut gen_pages.py, mit demselben duelle.html_produkt().
        if not detail or detail.startswith('produkte/'):
            continue
        f = detail + '/index.html'
        if os.path.exists(f):
            aus.append((f, du.html_produkt(p, d['duelle'], d['by']), TEST_ANKER))
    for hub in du.marken_hubs(d['karte']):
        f = hub.strip('/') + '/index.html'
        if os.path.exists(f):
            aus.append((f, du.html_hub(hub, d['duelle'], d['produkte'], d['by'], d['karte']),
                        HUB_ANKER))
    aus.append(('index.html', du.html_start(d['duelle'], d['listen'], d['by']), START_ANKER))
    aus.append((du.UEBERSICHT, du.html_uebersicht(d['duelle'], d['listen'], d['by']),
                ENDE_ANKER))
    return aus


def messen(d):
    """Zaehlt, wie viele der verlangten Verlinkungen am Stand vorhanden sind."""
    je_art = {}
    for datei, url, art in du.soll_links(d['duelle'], d['produkte'], d['karte']):
        vorhanden = False
        if os.path.exists(datei):
            rumpf = _rumpf(open(datei, encoding='utf-8').read())
            vorhanden = bool(re.search(r'href="' + re.escape(url.rstrip('/')) + r'/?["#?]',
                                       rumpf))
        soll, ist = je_art.get(art, (0, 0))
        je_art[art] = (soll + 1, ist + (1 if vorhanden else 0))
        if not vorhanden:
            print(f'  fehlt: {datei} -> {url}')
    for art, (soll, ist) in sorted(je_art.items()):
        print(f'{art}: {ist} von {soll} verlangten Duell-Links vorhanden')
    print(f"{len(d['duelle'])} Duelle")
    return 0


def main():
    nur_pruefen = '--check' in sys.argv
    d = du.lade()
    if '--messen' in sys.argv:
        return messen(d)
    befunde = list(d['befunde'])
    geaendert = mit_block = 0
    alle = ziele(d)
    for f, inhalt, anker in alle:
        if not os.path.exists(f):
            befunde.append(f'{f} fehlt')
            continue
        s = open(f, encoding='utf-8').read()
        neu, fehler = _setze(s, inhalt, anker)
        if fehler:
            befunde.append(f'{f}: {fehler}')
            continue
        if inhalt:
            mit_block += 1
        if neu != s:
            geaendert += 1
            if not nur_pruefen:
                open(f, 'w', encoding='utf-8').write(neu)
            print(f'  {"wuerde geaendert" if nur_pruefen else "gesetzt"}: {f}')
    for b in befunde:
        print(f'  FEHLER: {b}')
    print(f"\n{len(d['duelle'])} Duelle, {len(d['listen'])} Bestenlisten, {len(alle)} gepflegte "
          f'Seiten, {mit_block} mit Duell-Block, {geaendert} '
          f'{"abweichend" if nur_pruefen else "gesetzt"}, {len(befunde)} Befund(e)')
    if befunde:
        return 1
    if nur_pruefen and geaendert:
        print('  Fix: python3 scripts/sync_duelle.py')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

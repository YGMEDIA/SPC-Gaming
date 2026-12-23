#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setzt die Produktkarten in die Artikel. Regel, Tabelle und Begruendung: artikelkarten.py.

Aufruf:  python3 scripts/sync_artikelkarten.py            schreibt
         python3 scripts/sync_artikelkarten.py --check    prueft nur, Exit 1 bei Befund

Neuer Artikel mit Karten: Eintrag in artikelkarten.KARTEN, im Artikel an die gewuenschte Stelle
  <!-- ARTIKELKARTEN:kaufen:START (scripts/artikelkarten.py) -->
  <!-- ARTIKELKARTEN:kaufen:ENDE -->
und dieses Skript laufen lassen. Dasselbe mit dem Namen `vorab` direkt unter der Direkt-Antwort, dazu ein Eintrag in
artikelkarten.VORAB. Die Ueberschrift ueber der ersten Kaufkarte braucht eine id.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.chdir(ROOT)

import artikelkarten as ak


def main():
    by = ak.lade()
    if '--check' not in sys.argv:
        for seite, bloecke in ak.KARTEN.items():
            if not os.path.exists(seite):
                continue                      # meldet befunde() unten
            with open(seite, encoding='utf-8') as f:
                s = f.read()
            neu, _ = ak.setze(s, bloecke, by)
            neu, _ = ak.setze_vorab(seite, neu, by)
            if neu != s:
                with open(seite, 'w', encoding='utf-8') as f:
                    f.write(neu)
                print(f'  gesetzt: {seite}')
    befunde = ak.befunde(by)
    for b in befunde:
        print(f'  FEHLER: {b}')
    n = sum(len(k) for b in ak.KARTEN.values() for k in b.values())
    print(f'{len(ak.KARTEN)} Artikel mit Karten, {n} Karten, {len(ak.VORAB)} mit Empfehlung vorab, {len(befunde)} Befund(e)')
    return 1 if befunde else 0


if __name__ == '__main__':
    sys.exit(main())

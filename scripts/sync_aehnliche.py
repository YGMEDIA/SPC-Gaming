#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setzt "Aehnliche Modelle" in die 13 handgepflegten Testseiten.

Die 29 Seiten unter /produkte/ bekommen denselben Block von gen_pages.py. Auswahl, Satz und
Karte stehen in aehnliche.py, dort steht auch die Regel.

Der Block sitzt auf jeder Testseite zwischen seinen zwei Markern. Fehlen sie, ist das ein
Befund: Wohin er gehoert, entscheidet ein Mensch, nicht dieses Skript.

Aufruf:  python3 scripts/sync_aehnliche.py
         python3 scripts/sync_aehnliche.py --check    (nur melden, nichts schreiben)
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.chdir(ROOT)

import aehnliche


def main():
    nur_pruefen = '--check' in sys.argv
    produkte = json.load(open('assets/data/products.json', encoding='utf-8'))
    befunde, seiten, geaendert = [], 0, 0
    for p in produkte:
        detail = str(p.get('detail') or '').strip('/')
        if not detail or detail.startswith('produkte/'):
            continue
        f = detail + '/index.html'
        if not os.path.exists(f):
            befunde.append(f'{f} fehlt')
            continue
        s = open(f, encoding='utf-8').read()
        n = len(aehnliche.BLOCK.findall(s))
        if n != 1:
            befunde.append(f'{f}: {n} Bloecke {aehnliche.MARKER} gefunden, erwartet genau 1')
            continue
        inhalt = aehnliche.html_block(p, produkte)
        if not inhalt:
            befunde.append(f'{f}: kein Modell erfuellt die Regel, der Abschnitt waere leer')
            continue
        seiten += 1
        neu = aehnliche.BLOCK.sub(lambda _m: aehnliche.block(inhalt), s)
        if neu != s:
            geaendert += 1
            if not nur_pruefen:
                open(f, 'w', encoding='utf-8').write(neu)
            print(f'  {"wuerde geaendert" if nur_pruefen else "gesetzt"}: {f}')
    for b in befunde:
        print(f'  FEHLER: {b}')
    print(f'\n{seiten} Testseiten mit Block, {geaendert} '
          f'{"abweichend" if nur_pruefen else "gesetzt"}, {len(befunde)} Befund(e)')
    if befunde:
        return 1
    if nur_pruefen and geaendert:
        print('  Fix: python3 scripts/sync_aehnliche.py')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

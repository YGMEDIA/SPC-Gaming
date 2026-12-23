#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setzt die Spieleliste in /blog/welche-spiele-controller/. Tabelle, Regel und Grenzen: spiele.py.

Aufruf:  python3 scripts/sync_spiele.py            schreibt
         python3 scripts/sync_spiele.py --check    prueft nur, Exit 1 bei Befund
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.chdir(ROOT)

import spiele


def main():
    if '--check' not in sys.argv:
        with open(spiele.SEITE, encoding='utf-8') as f:
            s = f.read()
        neu = spiele.setze(s)
        if neu != s:
            with open(spiele.SEITE, 'w', encoding='utf-8') as f:
                f.write(neu)
            print(f'  gesetzt: {spiele.SEITE}')
    befunde = spiele.befunde()
    for b in befunde:
        print(f'  FEHLER: {b}')
    print(f'{len(spiele.SPIELE)} Spiele, {len(befunde)} Befund(e)')
    return 1 if befunde else 0


if __name__ == '__main__':
    sys.exit(main())

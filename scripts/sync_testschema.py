#!/usr/bin/env python3
"""Setzt das Product-Schema der 13 Testseiten neu, aus products.json und aus der Seite selbst (scripts/testschema.py).

  python3 scripts/sync_testschema.py            schreibt
  python3 scripts/sync_testschema.py --check    Exit 1, wenn eine Seite veraltet ist"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import testschema


def main():
    if sys.argv[1:] not in ([], ['--check']):
        sys.exit('Aufruf: sync_testschema.py [--check]')
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    neu, fehler = {}, []
    seiten = testschema.testseiten()
    for datei, p in seiten.items():
        with open(datei, encoding='utf-8') as f:
            alt = f.read()
        try:
            soll = testschema.setze(alt, p)
        except ValueError as e:
            fehler.append(f'FEHLER: {datei}: {e}')
            continue
        if soll != alt:
            neu[datei] = soll
    if sys.argv[1:]:
        fehler += [f'FEHLER: {datei} ist veraltet. python3 scripts/sync_testschema.py setzt es neu' for datei in neu]
    else:
        for datei, text in neu.items():
            with open(datei, 'w', encoding='utf-8') as f:
                f.write(text)
    if fehler:
        sys.exit('\n'.join(fehler))
    print(f'Schema der Testseiten: {len(seiten)} geprüft, {len(neu)} neu gesetzt')


if __name__ == '__main__':
    main()

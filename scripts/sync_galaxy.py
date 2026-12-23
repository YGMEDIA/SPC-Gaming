#!/usr/bin/env python3
"""Setzt Umrisse, Klemmweiten und Tabellen im Samsung-Artikel neu (scripts/galaxy.py).

Aufruf:
  python3 scripts/sync_galaxy.py           schreibt
  python3 scripts/sync_galaxy.py --check   schreibt nichts, Exit 1 bei Abweichung"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import galaxy


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if sys.argv[1:] not in ([], ['--check']):
        raise SystemExit('Aufruf: sync_galaxy.py [--check]')
    with open(galaxy.ARTIKEL, encoding='utf-8') as f:
        alt = f.read()
    neu = galaxy.setze(alt)
    if sys.argv[1:]:
        print(f'{galaxy.ARTIKEL}: {"weicht ab" if neu != alt else "aktuell"}')
        return 1 if neu != alt else 0
    if neu != alt:
        with open(galaxy.ARTIKEL, 'w', encoding='utf-8') as f:
            f.write(neu)
    print(f'{galaxy.ARTIKEL}: {"neu gesetzt" if neu != alt else "unverändert"}')
    return 0


if __name__ == '__main__':
    sys.exit(main())

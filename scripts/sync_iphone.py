#!/usr/bin/env python3
"""Setzt die Bausteine mit den Maßen in den beiden iPhone-Artikeln neu (scripts/iphone.py).

Aufruf:
  python3 scripts/sync_iphone.py           schreibt
  python3 scripts/sync_iphone.py --check   schreibt nichts, Exit 1 bei Abweichung"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import iphone


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if sys.argv[1:] not in ([], ['--check']):
        raise SystemExit('Aufruf: sync_iphone.py [--check]')
    anders = 0
    for artikel in iphone.BAUSTEINE:
        with open(artikel, encoding='utf-8') as f:
            alt = f.read()
        neu = iphone.setze(artikel, alt)
        anders += neu != alt
        if sys.argv[1:]:
            print(f'{artikel}: {"weicht ab" if neu != alt else "aktuell"}')
            continue
        if neu != alt:
            with open(artikel, 'w', encoding='utf-8') as f:
                f.write(neu)
        print(f'{artikel}: {"neu gesetzt" if neu != alt else "unverändert"}')
    return 1 if anders and sys.argv[1:] else 0


if __name__ == '__main__':
    sys.exit(main())

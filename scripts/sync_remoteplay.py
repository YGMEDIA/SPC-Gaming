#!/usr/bin/env python3
"""Setzt Übersicht, Balken und Preiszeile in /blog/ps5-auf-dem-handy-spielen/ neu (scripts/remoteplay.py).

  python3 scripts/sync_remoteplay.py            schreibt
  python3 scripts/sync_remoteplay.py --check    Exit 1, wenn etwas veraltet ist"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import remoteplay


def main():
    if sys.argv[1:] not in ([], ['--check']):
        sys.exit('Aufruf: sync_remoteplay.py [--check]')
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    with open(remoteplay.ARTIKEL, encoding='utf-8') as f:
        alt = f.read()
    try:
        neu = remoteplay.setze(alt)
    except ValueError as e:
        sys.exit(str(e))
    if neu == alt:
        print('PS Remote Play: Artikel ist aktuell')
        return
    if sys.argv[1:]:
        sys.exit(f'{remoteplay.ARTIKEL} ist veraltet. python3 scripts/sync_remoteplay.py setzt ihn neu')
    with open(remoteplay.ARTIKEL, 'w', encoding='utf-8') as f:
        f.write(neu)
    print('PS Remote Play: Übersicht, Balken und Preis im Artikel gesetzt')


if __name__ == '__main__':
    main()

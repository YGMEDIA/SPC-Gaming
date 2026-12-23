#!/usr/bin/env python3
"""Kaufbox und Kaufleiste der 13 Testseiten aus dem Datenkern: Foto, Knöpfe und die Leiste fürs Handy.

Die Testseiten sind von Hand geschrieben. Foto, Knopf und Leiste hängen aber an products.json: Ist ein Modell nicht mehr lieferbar oder fällt
es unter 3,8 Sterne, führt der Knopf ohne Handarbeit zu den Alternativen. Preis und Verfügbarkeit in der Box setzt sync_product_values.py.
Die Seiten unter /produkte/ bauen gen_pages.py und gen_longtail.py mit denselben Bausteinen (kaufbox.py).

Aufruf: python3 scripts/sync_kaufbox.py [--check]"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kaufbox as kb                                          # noqa: E402
from produktdaten import text                                 # noqa: E402

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ENDE = '</main>'


def setze(html, p, datei):
    """Die Seite mit frischem Foto, frischen Knöpfen und frischer Leiste."""
    foto = kb.FOTO.search(html)
    if not foto or len(kb.TEIL.findall(html)) != 1:
        raise SystemExit(f'{datei}: Kaufbox ohne Foto oder ohne den Bereich KAUFTEIL')
    alt = re.search(r'\balt="([^"]*)"', foto.group(0))
    neu = html.replace(foto.group(0), kb.foto(p, kb._html.unescape(alt.group(1) if alt else '')), 1)
    andere = f'id="{kb.ZU_DEN_ANDEREN[1:]}"' in neu
    eigene_note = 'Redaktions-Score' in neu
    neu = kb.TEIL.sub(lambda _: kb.unterteil(p, andere, mit_wertung=not eigene_note), neu)
    neu = kb.BLOCK.sub('', neu)
    if neu.count(_ENDE) != 1:
        raise SystemExit(f'{datei}: </main> steht {neu.count(_ENDE)}-mal auf der Seite, die Leiste hat keinen Platz')
    return neu.replace(_ENDE, kb.leiste(p, andere) + '\n' + _ENDE)


def main():
    pruefen = '--check' in sys.argv[1:]
    with open(os.path.join(WURZEL, 'assets/data/products.json'), encoding='utf-8') as offen:
        produkte = json.load(offen)
    seiten = [(text(p, 'detail').strip('/') + '/index.html', p) for p in produkte if text(p, 'detail').startswith('/controller/')]
    anders = []
    for datei, p in seiten:
        pfad = os.path.join(WURZEL, datei)
        with open(pfad, encoding='utf-8') as offen:
            alt = offen.read()
        neu = setze(alt, p, datei)
        if neu != alt:
            anders.append(datei)
            if not pruefen:
                with open(pfad, 'w', encoding='utf-8') as offen:
                    offen.write(neu)
    print(f'{"wuerde aendern" if pruefen else "geaendert"}: {len(anders)} von {len(seiten)} Testseiten' + ''.join(f'\n  {d}' for d in anders))
    return 1 if pruefen and anders else 0


if __name__ == '__main__':
    sys.exit(main())

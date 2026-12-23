#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aehnliche Modelle: welche drei Geraete am Ende einer Produktseite stehen, und wie.

WAS GEMESSEN WURDE (22.12.2026, alle 42 Produktseiten)
  · Die 29 Seiten unter /produkte/ nahmen die ersten drei Produkte derselben Rubrik in der
    Reihenfolge von products.json. 7 ihrer 87 Karten zeigten ein Modell unter unserer
    Empfehlungsschwelle von 3,8, weitere 12 eines, das nicht regulaer lieferbar war. Ein
    Hinweis stand auf keiner.
  · Die 13 Testseiten trugen zwei bis drei von Hand gesetzte Karten in zwei Bauarten. Eine
    davon zeigte den Backbone Pro ohne ein Wort dazu, dass Amazon ihn nicht liefert.
  · Ein Foto gab es nirgends, nur ein Zeichen.

DIE REGEL, eine fuer alle 42 Seiten
  1. Gleiche Art: Controller zu Controller, Zubehoer zu Zubehoer.
  2. Gleiche Geraete: Wer auf der Seite eines iPhone-Controllers steht, bekommt nur Modelle,
     die an dieselben iPhones passen. Lightning passt bis zum iPhone 14, USB-C ab dem iPhone
     15, Bluetooth an beide (kompat.py). `ios` in worksOn unterscheidet das nicht. Fuer
     Zubehoer, das ausdruecklich ans Tablet gehoert, gibt es kein zweites; dort stehen
     Controller, die auch ein kleines Tablet halten.
  3. Bei Amazon regulaer lieferbar (`stock` = ja) und mindestens 3,8 Sterne (§A6: Eine Karte
     auf unserer Seite ist ein Vorschlag).
  4. Davon die drei, die im Preis am naechsten liegen. Bei Zubehoer steht dieselbe Rubrik
     vorn. Bei gleichem Abstand entscheidet die hoehere Bewertung, danach die Anzahl der
     Bewertungen, danach die Reihenfolge in products.json.

  Der Satz ueber den Karten nennt dem Leser diese Regel. Er wird aus derselben Auswahl
  gebaut, damit Satz und Karten nicht auseinanderlaufen.

WARUM NICHT MEHR VON HAND
  Eine Auswahl von Hand ist am Tag ihrer Entstehung richtig. Danach verschwindet ein Modell
  aus dem Handel oder faellt unter die Schwelle, und niemand geht 42 Seiten durch.

WAS DIE REGEL NICHT KANN
  · Sie kennt nur Preis, Geraet, Bewertung und Verfuegbarkeit. Ob zwei Controller sich in der
    Hand aehnlich anfuehlen, weiss sie nicht.
  · Ein Modell mit 16 Bewertungen steht neben einem mit 800. Die Anzahl steht deshalb auf der
    Karte.
"""
import re

from datenstand import MONAT
from fotokarte import esc, foto, preis, sterne, voller_name, ziel
from kompat import kompat
from produktdaten import (A6_SCHWELLE, bewertung, liste, preis_zahl, sterne_text, stock,
                          text)

MARKER = 'AEHNLICHE'
ANZAHL = 3

# (worksOn-Eintrag, Name im Satz), in der Reihenfolge, in der sie im Satz stehen.
GERAETE = (('ios', 'iPhone'), ('android', 'Android'))
# Passt das Geraet der Seite nur an einen Teil der iPhones, sagt der Satz an welchen (§A6).
IPHONE_IM_SATZ = {('alt',): 'iPhone bis 14', ('neu',): 'iPhone ab 15'}


def geraete(p):
    """Die Handysysteme, die das Produkt laut Datenkern bedient."""
    return [k for k, _ in GERAETE if k in liste(p, 'worksOn')]


def iphones(p):
    """Welche iPhones hineinpassen: 'alt' = bis 14 (Lightning), 'neu' = ab 15 (USB-C)."""
    if 'ios' not in liste(p, 'worksOn'):
        return set()
    ja = ' '.join((kompat(p) or ([], [], None))[0])
    if 'iPhone bis 14' in ja:
        return {'alt'}
    if 'iPhone ab 15' in ja:
        return {'neu'}
    return {'alt', 'neu'}


def _nur_tablet(p):
    return text(p, 'type') == 'zubehoer' and liste(p, 'worksOn') == ['tablet']


def empfehlbar(p):
    """Regel 3: lieferbar und nicht unter der Empfehlungsschwelle."""
    wert, _ = bewertung(p)
    return stock(p) == 'ja' and wert is not None and wert >= A6_SCHWELLE


def passt(prod, x):
    """Regeln 1 und 2: gleiche Art, gleiche Geraete."""
    if text(x, 'slug') == text(prod, 'slug'):
        return False
    if _nur_tablet(prod):
        return 'tablet' in liste(x, 'worksOn')
    if text(x, 'type') != text(prod, 'type'):
        return False
    if text(prod, 'type') == 'controller':
        return set(geraete(prod)) <= set(geraete(x)) and iphones(prod) <= iphones(x)
    return 'universal' in liste(x, 'worksOn')


def auswahl(prod, items, anzahl=ANZAHL):
    """Die Produkte fuer die Karten, das naechste im Preis zuerst."""
    p0 = preis_zahl(prod)

    def rang(paar):
        i, x = paar
        wert, stimmen = bewertung(x)
        px = preis_zahl(x)
        abstand = abs(px - p0) if px is not None and p0 is not None else 10 ** 6
        fremd = text(prod, 'type') != 'controller' and text(x, 'platform') != text(prod, 'platform')
        return (fremd, abstand, -(wert or 0), -(stimmen or 0), i)

    kandidaten = [(i, x) for i, x in enumerate(items) if passt(prod, x) and empfehlbar(x)]
    return [x for _, x in sorted(kandidaten, key=rang)[:anzahl]]


def ueberschrift(prod, karten):
    """"Ähnliche Modelle" nur, wenn alle Karten aus derselben Rubrik stammen."""
    gleich = (text(prod, 'type') == 'controller'
              or all(text(x, 'platform') == text(prod, 'platform') for x in karten))
    return 'Ähnliche Modelle' if gleich else 'Das könnte dich auch interessieren'


def regelsatz(prod, karten):
    """Der Satz, der dem Leser sagt, wonach ausgesucht wurde."""
    schluss = (f'bei Amazon verfügbar (Stand {MONAT}), '
               f'Bewertung ab {sterne_text(A6_SCHWELLE)}.')
    if _nur_tablet(prod):
        return f'Controller, die auch ein kleines Tablet halten: im Preis am nächsten, {schluss}'
    if text(prod, 'type') == 'controller':
        iphone = IPHONE_IM_SATZ.get(tuple(sorted(iphones(prod))), 'iPhone')
        systeme = ' und '.join(iphone if k == 'ios' else name
                               for k, name in GERAETE if k in geraete(prod))
        return f'Im Preis am nächsten, ebenfalls für {systeme}, {schluss}'
    if ueberschrift(prod, karten) == 'Ähnliche Modelle':
        return f'Im Preis am nächsten, {schluss}'
    vorn = 'Dieselbe Art zuerst, danach anderes Zubehör: ' if any(
        text(x, 'platform') == text(prod, 'platform') for x in karten) else ''
    return f'{vorn}{"im" if vorn else "Im"} Preis am nächsten, {schluss}'


def bedingung(p):
    """§A6: Was jemand vor dem Klick wissen muss, naemlich woran das Zubehoer nicht passt."""
    nein = (kompat(p) or ([], [], None))[1] if text(p, 'type') == 'zubehoer' else []
    return f'Passt nicht an: {" · ".join(nein)}' if nein else ''


def karte(p):
    """Eine Karte: Foto, Name, Preis, Bewertung, bei Zubehoer die Bedingung.

    Die Klassennamen `related-card`, `rc-icon`, `rc-name` und `rc-price` bleiben, weil
    sync_product_values.py, audit_prosa.py, zubehoer_pruefung.py und verify.py sie lesen.
    """
    wertung, passt_nicht = sterne(p), bedingung(p)
    return (f'<a href="{esc(ziel(p))}" class="related-card">'
            f'<span class="rc-icon" aria-hidden="true">{foto(p)}</span>'
            f'<div><div class="rc-name">{esc(voller_name(p))}</div>'
            f'<div class="rc-price">{esc(preis(p))}</div>'
            + (f'<div class="rc-stern">{esc(wertung)}</div>' if wertung else '')
            + (f'<div class="rc-stern rc-passt">{esc(passt_nicht)}</div>' if passt_nicht else '')
            + '</div><span class="rc-arrow" aria-hidden="true">›</span></a>')


def karten_liste(produkte):
    """Das Raster mit den Karten. Auch gen_longtail.py nimmt es, mit eigener Auswahl."""
    return ('<div class="aehnlich-liste">\n' + '\n'.join(karte(p) for p in produkte)
            + '\n</div>')


def html_block(prod, items):
    """Ueberschrift, Regelsatz und Karten, oder '' ohne passendes Modell."""
    karten = auswahl(prod, items)
    if not karten:
        return ''
    return (f'<h2 id="aehnliche">{esc(ueberschrift(prod, karten))}</h2>\n'
            f'<p class="aehnlich-regel">{esc(regelsatz(prod, karten))}</p>\n'
            + karten_liste(karten))


def block(inhalt):
    """Leerer Inhalt ergibt KEINEN Block (siehe hublinks.block)."""
    if not inhalt:
        return ''
    return f'<!-- {MARKER}:START -->\n{inhalt}\n<!-- {MARKER}:END -->'


BLOCK = re.compile(rf'<!-- {MARKER}:START -->.*?<!-- {MARKER}:END -->', re.S)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Foto, Preis und Bewertung eines Produkts fuer alle kleinen Karten.

Drei Stellen zeigen Produkte klein: die Duell-Karten (duelle.py), der Kopf der Duell-Seiten
(gen_vergleich.py) und "Aehnliche Modelle" (aehnliche.py). Alle drei nehmen Foto und Werte
von hier.

WARUM DAS FOTO FEST IM HTML STEHT
  Die grossen Produktkarten setzen ihr Foto erst per JavaScript ein (main.js, `data-img`).
  Ohne JavaScript steht dort ein Zeichen. Die kleinen Karten tragen das Foto von Anfang an im
  HTML (§A2): Es ist da, wenn kein Skript laeuft, und eine Suchmaschine liest es mit der Seite.

WARUM DAS ZEICHEN DAHINTER STEHT
  `<img>` zuerst, das Zeichen danach. style.css versteckt das Zeichen, solange ein Foto davor
  steht (`.karten-foto + .karten-zeichen`). Laedt das Foto nicht, nimmt `onerror` es heraus,
  und das Zeichen kommt von allein zum Vorschein. Laeuft ausserdem kein Skript, bleibt die
  Flaeche leer; Name, Preis und Bewertung stehen trotzdem da.

WARUM alt=""
  Das Foto ist hier Schmuck: Der Name des Produkts steht in derselben Karte als Text. Ein
  Alternativtext wuerde ihn beim Vorlesen verdoppeln.

GRENZE
  `loading="lazy"` und die kleine Fassung (`produktdaten.kartenbild`) sparen Daten. Ob der
  Bildserver das Foto wirklich ausliefert, prueft hier niemand.
"""
from html import escape

from produktdaten import (anzahl_text, bewertung, kartenbild, sterne_text, stock,
                          stock_label, symbol, text)


def satz(wert):
    """Text fuer das HTML, in dem "68 €" nicht am Zeilenende auseinanderbricht."""
    return esc(wert).replace(' €', '&nbsp;€')


def _hinweis(p):
    """Der Lieferstatus im Satz ("nicht verfügbar"), oder '' wenn regulaer lieferbar.

    Nur der erste Buchstabe wird klein: "Nur Drittanbieter" enthaelt ein Hauptwort.
    """
    if stock(p) == 'ja':
        return ''
    wort = stock_label(p) or 'Verfügbarkeit nicht belegt'
    return wort[0].lower() + wort[1:]


def esc(s):
    return escape(str(s), quote=True)


def voller_name(p):
    """Marke plus Name, ohne die Marke zu doppeln ("Backbone Backbone One")."""
    marke, name = text(p, 'brand').strip(), text(p, 'name').strip()
    if marke and marke.lower() in name.lower():
        return name
    return f'{marke} {name}'.strip()


def ziel(p):
    """Die Seite des Produkts bei uns."""
    return text(p, 'detail') or f"/produkte/{text(p, 'slug')}/"


def foto(p, sofort=False):
    """Das kleine Produktfoto mit dem Zeichen als Rueckfall.

    `sofort` fuer Fotos im ersten Bildschirm: Dort kostet `loading="lazy"` nur Zeit.
    """
    bild = kartenbild(p)
    zeichen = f'<span class="karten-zeichen">{symbol(p)}</span>'
    if not bild:
        return zeichen
    laden = '' if sofort else ' loading="lazy"'
    return (f'<img class="karten-foto" src="{esc(bild)}" alt=""{laden} '
            f'decoding="async" onerror="this.remove()">{zeichen}')


def preis(p):
    """Preis wie im Datenkern; ist das Geraet nicht regulaer lieferbar, steht das dabei."""
    wert = text(p, 'price') or 'Preis auf Amazon'
    hinweis = _hinweis(p)
    return f'{wert} · {hinweis}' if hinweis else wert


def sterne(p, kurz=False):
    """"★ 4,2 · 705 Bewertungen", kurz "★ 4,2 (705)", ohne Bewertung ''.

    Die Anzahl steht immer dabei: 4,3 aus 16 Bewertungen ist etwas anderes als 4,3 aus 571.
    """
    wert, anzahl = bewertung(p)
    if wert is None:
        return ''
    if kurz:
        return f'★ {sterne_text(wert)} ({anzahl_text(anzahl)})'
    return (f'★ {sterne_text(wert)} · {anzahl_text(anzahl)} '
            f'{"Bewertung" if anzahl == 1 else "Bewertungen"}')


def krone(sieger):
    """Das Schild ueber dem Foto des Siegers."""
    return '<span class="duell-krone">🏆 Sieger</span>' if sieger else ''


def lieferstatus(p):
    """Eigene Zeile fuer ein Geraet, das es gerade nicht regulaer gibt, sonst ''."""
    hinweis = _hinweis(p)
    return f'<span class="duell-weg">{esc(hinweis)}</span>' if hinweis else ''

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kompatibilitaets-Antwort je Produkt: "Passt an / Passt nicht an" (Massnahme B1).

Warum: Die Buecher-Synthese vom 30.09. nennt als gemeinsame Aussage von Jaeckel und
Sheridan, dass der Wert einer Affiliate-Seite in der Information liegt, die der Shop
nicht gibt. Amazon zeigt Sterne und Specs; es zeigt nicht, ob dieser Controller an das
Telefon in der Hand des Lesers passt. Diese Antwort stand bei uns bisher verstreut im
Fliesstext oder gar nicht.

Warum abgeleitet statt getextet: 42 handgepflegte Kompatibilitaetsbloecke wuerden genauso
altern wie alles andere, was diese Session an veralteten Handtexten gefunden hat. Der
Block entsteht deshalb ausschliesslich aus vier Feldern von products.json:

  worksOn      welche Plattformen das Produkt bedient
  Verb.        die Anschlussart (Spec-Feld)
  iPhone       "15+", wenn das Listing nur iPhones mit USB-C nennt (Spec-Feld, seit 22.12.2026
               auch fuer Modelle mit Bluetooth: beim EasySMX M15 sitzt der Stecker im Rahmen)
  Handylänge   die Klemmweite aus dem Listing in Millimetern (Spec-Feld, 22.12.2026). Fehlt sie,
               fehlt die Zeile: Aus einer Bildschirmdiagonale in
               Zoll rechnen wir sie nicht, und wir schaetzen nicht.

Nichts davon ist erfunden (§A5). Die sechs Controller, denen `Verb.` fehlte, haben den
Wert am 01.10. aus ihrer EIGENEN Review-Seite bekommen, wo er laengst stand.

Die eine Schlussfolgerung, die der Code zieht, ist Geraetegeschichte und keine
Produktbehauptung: Das iPhone 15 ist das erste mit USB-C. Ein kabelgebundener
USB-C-Controller passt daher nicht an iPhone 14 und aelter, ein Lightning-Controller
nicht an iPhone 15 und neuer. Dieselbe Herleitung steht seit Juli in den FAQ mehrerer
Review-Seiten.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Derselbe Leser wie in verify.py. Die eigene Fassung hier hat verify.py am 02.10. mit
# ValueError abbrechen lassen, sobald `specs` ein Objekt statt einer Liste war: Dieses
# Modul ist Teil des Gates, weil verify.py es importiert.
from produktdaten import spec as _spec, liste as _liste   # noqa: E402


def kompat(p):
    """(passt_an, passt_nicht_an, hinweis) oder None, wenn die Daten nichts hergeben.

    None ist ausdruecklich ein gueltiges Ergebnis: Neun Zubehoerteile fuehren keine
    Massangabe, und "passt an alle Smartphones" waere eine Behauptung, die wir nicht
    belegen koennen. Lieber kein Block als ein beliebiger.
    """
    verb = _spec(p, 'Verb.') or ''
    # str(): Ein Nicht-String-Wert (Zahl, None, Liste) liess `in` hier mit TypeError
    # statt einer Meldung abbrechen.
    verb = str(verb or '')
    hat_bt = 'BT' in verb or 'Bluetooth' in verb
    lightning = 'Lightning' in verb
    usb_nur = ('USB' in verb) and not hat_bt
    # Bluetooth UND ein Stecker, der fest im Rahmen sitzt: Dann entscheidet der Stecker, welches
    # iPhone hineinpasst. Nur der Datenkern kann das sagen ("BT/USB-C" steht auch beim Backbone
    # Pro, den man lose neben das Handy legen darf), deshalb haengt es am Feld `iPhone`.
    stecker_fest = hat_bt and str(_spec(p, 'iPhone') or '').strip() == '15+'

    if p.get('type') == 'zubehoer':
        mass = _spec(p, 'Für') or _spec(p, 'Kompatibel')
        if not mass:
            return None
        return ([mass], [],
                'Die Angabe ist die Gehäusedicke, gemessen mit aufgesetzter Hülle.')

    # _liste(): worksOn als Zahl oder bool liess den `in`-Test hier mit TypeError
    # abbrechen, und weil verify.py dieses Modul AUFRUFT, starb der ganze Lauf.
    # Die letzte der 13 Abbruchstellen aus den Runden 17 und 18.
    w = _liste(p, 'worksOn')
    ja, nein, hinweis = [], [], None

    if 'android' in w:
        ja.append('Android-Smartphones' + (' mit USB-C' if usb_nur or stecker_fest else ''))
    else:
        nein.append('Android-Smartphones')

    if 'ios' in w:
        if lightning:
            ja.append('iPhone bis 14 (Lightning)')
            nein.append('iPhone 15 und neuer (USB-C)')
        elif usb_nur or stecker_fest:
            ja.append('iPhone ab 15 (USB-C)')
            nein.append('iPhone 14 und älter (Lightning)')
        else:
            ja.append('iPhone')
    else:
        # Bei einem Funk-Controller ist "passt nicht" zu hart: Ein Kaeufer des 8BitDo Ultimate
        # Mobile berichtet, er laufe an seinem iPhone 16. Vorgesehen ist es nicht.
        nein.append('iPhone' + (' (vom Hersteller nicht vorgesehen)' if hat_bt else ''))

    # Alle Controller mit 'tablet' sind heute Klammern bis zur iPad-mini-Klasse (22.12.2026:
    # fuenf Modelle, hoechstens 216 mm oder 8,8 Zoll). "Tablets" ohne Zusatz haette ein
    # 10-Zoll-Geraet mit versprochen. Kommt ein eigenstaendiges Gamepad mit Tablet-Angabe
    # dazu, braucht diese Zeile einen zweiten Fall.
    if 'tablet' in w:
        ja.append('kleine Tablets (iPad-mini-Klasse)')

    if stecker_fest:
        hinweis = ('Bluetooth kann er auch, der USB-C-Stecker sitzt aber fest im Rahmen. Ein '
                   'iPhone mit Lightning passt deshalb nicht hinein.')
    elif not nein and hat_bt:
        hinweis = ('Der Controller koppelt per Bluetooth und ist damit an keine '
                   'Anschlussart gebunden.')
    return (ja, nein, hinweis)


MASS_HINWEIS = ('Miss die lange Seite deines Geräts, und zwar mit Hülle, falls sie beim Spielen '
                'dranbleiben soll.')


def handylaenge(p):
    """Die Klemmweite aus dem Listing ("110 bis 185 mm") oder ''.

    Eigene Funktion statt eines vierten Elements im Ergebnis von kompat(): verify.py und
    positionierung.py entpacken dort drei.
    """
    if p.get('type') != 'controller':
        return ''
    return str(_spec(p, 'Handylänge') or '').strip()


def kompat_html(p, esc):
    """Der fertige Block, oder '' wenn die Daten nichts hergeben.

    `esc` wird hereingereicht, damit Generator und Sync dieselbe Escaping-Regel benutzen —
    zwei Kopien derselben Regel sind am 30.09./01.10. dreimal auseinandergelaufen.
    """
    r = kompat(p)
    if not r:
        return ''
    ja, nein, hinweis = r
    zeilen = [f'<div class="kompat-zeile kompat-ja"><span class="kompat-label">Passt an</span>'
              f'<span class="kompat-werte">{esc(" · ".join(ja))}</span></div>']
    if nein:
        zeilen.append(f'<div class="kompat-zeile kompat-nein">'
                      f'<span class="kompat-label">Passt nicht an</span>'
                      f'<span class="kompat-werte">{esc(" · ".join(nein))}</span></div>')
    mass = handylaenge(p)
    if mass:
        zeilen.append(f'<div class="kompat-zeile kompat-mass">'
                      f'<span class="kompat-label">Handylänge</span>'
                      f'<span class="kompat-werte">{esc(mass)}</span></div>')
    text = ' '.join(t for t in (hinweis, MASS_HINWEIS if mass else None) if t)
    if text:
        zeilen.append(f'<p class="kompat-hinweis">{esc(text)}</p>')
    return ('<div class="kompat-box" aria-label="Kompatibilität">\n  '
            + '\n  '.join(zeilen) + '\n</div>')

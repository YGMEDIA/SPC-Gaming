#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""„Welcher passt zu dir?" oben auf /zubehoer/trigger/: je Wunsch eine Zeile mit Foto, Preis und Kaufknopf (29.12.2026).

Wer über ChatGPT zu den Triggern kommt, will wissen, welcher zu seinem Handy passt. Die Antwort stand am Handy 4.168 Pixel tief, hinter sieben
Karten, und der erste Kaufknopf 1.093 Pixel tief.

Welches Gerät in einer Zeile steht, sagt eine Regel über den Datenkern, kein fester Name. Ist eins nicht mehr lieferbar oder fällt es unter
3,8 Sterne, rückt das nächste nach. Findet sich keins, fehlt die Zeile. Von Hand stehen hier nur die Schilder und der Satz zum Turnier.
Eingebaut wird es von gen_zubehoer_sections.py, geprüft in zubehoer_pruefung.wahl_fehler(), das die Regeln noch einmal selbst rechnet.

WAS DIE PRÜFUNG NICHT KANN: sagen, ob ein Käufer mit dem Gerät zufrieden ist. Die Zeilen folgen Maßen, Preis und Sternen, einen eigenen Test
haben wir für keinen Trigger.
"""
import re

from artikelkarten import NOTIZ, zeile_vorab
from fotokarte import esc, voller_name, ziel
from kompat import kompat
from produktdaten import bewertung, preis_zahl, spec, sterne_text
from produktkarte import empfehlbar, kaufbar
from seitenbau import gross, zw

START = '<!-- TRIGGERWAHL:START (scripts/triggerwahl.py, nicht von Hand editieren) -->'
ENDE = '<!-- TRIGGERWAHL:ENDE -->'
DICKE = 'dicke'            # Anker der Grafik „Wie dick darf dein Handy sein?"


def _bis(p):
    """Bis zu welcher Dicke in Millimetern, sonst 0."""
    m = re.search(r'(\d+)\s*mm$', spec(p, 'Für'))
    return int(m.group(1)) if m else 0


def _ausloeser(p):
    m = re.search(r'\d+', next((spec(p, k) for k in ('Auslöser', 'Buttons', 'Trigger') if spec(p, k)), ''))
    return int(m.group(0)) if m else 0


def _huelle_zaehlt(p):
    return spec(p, 'Hülle').startswith('zählt zur Dicke mit')


# (Schild, wer kommt infrage, wer davon gewinnt). Bei Gleichstand entscheiden Sterne, dann der Preis.
WUENSCHE = (
    ('Lädt dein Handy beim Spielen', lambda p: 'Akku' in spec(p, 'Extra'), lambda p: 0),
    ('Für Handys mit Hülle', _huelle_zaehlt, _bis),
    ('Nur Schießen und Zielen', lambda p: _ausloeser(p) == 2, lambda p: 0),
)


def masse(p):
    """„Handys von 5 bis 13 mm samt Hülle", aus denselben Angaben wie der Kasten „Passt an" auf der Produktseite."""
    dicke, *rest = kompat(p)[0]
    wie = ' samt Hülle' if _huelle_zaehlt(p) else ' ohne Hülle' if spec(p, 'Hülle').startswith('muss ab') else ' Dicke'
    return re.sub(r'(?<=\d) (?=mm)', '\u00a0', ', '.join([dicke.removesuffix(' Dicke') + wie, *rest]))


def _kurz(p):
    """Der Name ohne die Klammer am Ende, die Zeile ist am Handy schmal."""
    return re.sub(r'\s*\([^)]*\)$', '', voller_name(p))


def auswahl(produkte):
    """[(Schild, Produkt)], jedes Gerät höchstens einmal."""
    aus = []
    for schild, passt, rang in WUENSCHE:
        kandidaten = [p for p in produkte if kaufbar(p) and spec(p, 'Für').startswith('Smartphone') and passt(p) and p not in [q for _, q in aus]]
        if kandidaten:
            p = max(kandidaten, key=lambda q: (rang(q), bewertung(q)[0] or 0, -(preis_zahl(q) or 0)))
            aus.append((schild, p))
    return aus


def _tablet(produkte):
    """Ein Satz für alle, die am Tablet spielen, oder ''."""
    fuer_tablet = [p for p in produkte if spec(p, 'Für').startswith('Tablet')]
    if len(fuer_tablet) != 1:
        return ''
    p = fuer_tablet[0]
    wer = f'Am Tablet? Dafür haben wir nur den <a href="{esc(ziel(p))}">{esc(_kurz(p))}</a>, für {esc(spec(p, "Displaygröße"))}.'
    return wer if empfehlbar(p) else f'{wer} Mit {sterne_text(bewertung(p)[0])} Sternen empfehlen wir ihn nicht.'


def block(produkte):
    zeilen = [zeile_vorab(p, 'gut', schild, f'{gross(zw(_ausloeser(p)))} Auslöser', masse(p), name=_kurz(p)) for schild, p in auswahl(produkte)]
    if not zeilen:
        raise SystemExit('FEHLER: Kein Trigger ist lieferbar und empfohlen, /zubehoer/trigger/ braucht einen anderen Anfang')
    tablet = _tablet(produkte)
    return ('<div class="vorab">\n<div class="vorab-kopf"><h2>Welcher passt zu dir?</h2> '
            f'<a href="#{DICKE}">Nach Maß ↓</a></div>\n<ul>\n' + '\n'.join(zeilen) + '\n</ul>\n'
            f'<p class="kauf-notiz">{NOTIZ}</p>\n</div>\n'
            + (f'<p class="hub-regel">{tablet}</p>\n' if tablet else '')
            + '<p class="hub-regel"><strong>Trigger fürs Turnier?</strong> In offiziellen Turnieren von PUBG Mobile brauchen Zusatzgeräte eine '
              'Genehmigung. Für normale Matches haben wir keine Regel gefunden, die Trigger nennt. '
              '<a href="/blog/trigger-erlaubt-pubg/">Was die Regeln sagen</a></p>')


def setze(html, produkte, wo):
    if html.count(START) != 1 or html.count(ENDE) != 1 or html.index(START) > html.index(ENDE):
        raise SystemExit(f'FEHLER: {wo}: Die Platzhalter für „Welcher passt zu dir?" stehen nicht genau einmal in der richtigen Reihenfolge')
    return html[:html.index(START) + len(START)] + '\n' + block(produkte) + '\n' + html[html.index(ENDE):]

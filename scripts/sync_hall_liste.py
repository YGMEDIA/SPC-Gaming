#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alle Controller mit Hall- oder TMR-Sticks auf /blog/hall-effect-erklaert/, sortiert nach dem Handy.

Aufruf:  python3 scripts/sync_hall_liste.py            schreibt
         python3 scripts/sync_hall_liste.py --check    prueft nur, Exit 1 bei Befund

WARUM (23.12.2026)
  Der Artikel zaehlte dreizehn Modelle in einem Satz auf, ohne Foto, Preis und Handy. Wer einen
  Hall-Controller sucht, will aber zuerst wissen, welcher an sein Handy passt.

DIE REGEL
  In der Liste steht jeder Controller, dessen Spec `Sticks` Hall oder TMR nennt. Hall nur in den
  Triggern zaehlt nicht. Die Gruppe folgt aus `worksOn` und aus kompat.py (welche iPhones passen).
  In jeder Gruppe steht das guenstigste zuerst, was es gerade nicht regulaer gibt, steht hinten.
  Es ist eine Uebersicht, keine Empfehlung: Kaufknoepfe hat nur der Block darueber
  (artikelkarten.py). Ein Modell unter der Schwelle aus §A6 traegt hier "Keine Empfehlung".
  Beide Artikel ueber Sticks nennen dazu, wie viele Modelle es gibt und ab welchem Preis. Diese
  Zahlen stehen von Hand im Text, zahlen_fehler() rechnet sie nach.

GRENZE
  Ob ein Haendler die Sticks richtig beschreibt, weiss der Datenkern nicht. Nachgerechnet wird ein
  Einstiegspreis nur in der Form "ab 28 €", eine Anzahl nur an den Stellen in zahlen_fehler().
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

from aehnliche import iphones                                       # noqa: E402
from datenstand import MONAT                                        # noqa: E402
from fotokarte import esc, foto, satz, sterne, voller_name, ziel    # noqa: E402
from produktdaten import (A6_SCHWELLE, bewertung, liste, preis_zahl, spec, stock,   # noqa: E402
                          stock_label, text)

SEITE = 'blog/hall-effect-erklaert/index.html'
TMR_SEITE = 'blog/hall-effect-vs-tmr/index.html'
START = '<!-- HALL-LISTE:START (scripts/sync_hall_liste.py) -->'
ENDE = '<!-- HALL-LISTE:ENDE -->'
MUSTER = re.compile(r'<!-- HALL-LISTE:START.*?<!-- HALL-LISTE:ENDE -->', re.S)
KARTE = re.compile(r'<a\b[^>]*class="hall-karte"[^>]*>.*?</a>', re.S)

GRUPPEN = (
    ('stecker', 'Android und iPhone ab 15', 'zum Einstecken, USB-C'),
    ('funk', 'Android und iPhone, auch mit Lightning', 'koppeln per Bluetooth'),
    ('android', 'Nur Android', ''),
    ('ios', 'Nur iPhone', ''),
)
# Was man vor dem Klick wissen muss und was aus keinem Spec folgt. Belegt auf der Produktseite.
HINWEIS = {'8bitdo-ultimate-2c': 'Gamepad mit Kabel, hält kein Handy'}


def technik(p):
    """'Hall', 'TMR' oder ''. Gezaehlt werden nur die Sticks, nicht die Trigger."""
    s = spec(p, 'Sticks') or ''
    return 'TMR' if 'TMR' in s else 'Hall' if 'Hall' in s else ''


def gruppe(p):
    android, ios = 'android' in liste(p, 'worksOn'), 'ios' in liste(p, 'worksOn')
    if not ios:
        return 'android'
    if not android:
        return 'ios'
    return 'stecker' if iphones(p) == {'neu'} else 'funk'


def modelle(items):
    """[(Gruppe, [Produkte])] in der Reihenfolge der Liste."""
    alle = [p for p in items if text(p, 'type') == 'controller' and technik(p)]
    rang = lambda p: (stock(p) != 'ja', preis_zahl(p) or 10 ** 6, text(p, 'slug'))
    return [(g, sorted((p for p in alle if gruppe(p) == g), key=rang)) for g, *_ in GRUPPEN]


def karte(p):
    wert, _ = bewertung(p)
    dazu = [sterne(p, kurz=True)]
    if technik(p) == 'TMR':
        dazu.append('mit TMR-Sticks')
    if text(p, 'slug') in HINWEIS:
        dazu.append(HINWEIS[text(p, 'slug')])
    if wert is not None and wert < A6_SCHWELLE:
        dazu.append('Keine Empfehlung')
    weg = '' if stock(p) == 'ja' else f'<small class="hall-weg">{esc(stock_label(p) or "Verfügbarkeit nicht belegt")}</small>'
    return (f'<a class="hall-karte" href="{esc(ziel(p))}"><span class="hall-foto" aria-hidden="true">{foto(p)}</span>'
            f'<span class="hall-text"><strong>{esc(voller_name(p))}</strong>'
            + ''.join(f'<small>{esc(x)}</small>' for x in dazu if x)
            + f'<b>{satz(text(p, "price"))}</b>{weg}</span></a>\n')


def block(items):
    namen = {g: (name, dazu) for g, name, dazu in GRUPPEN}
    aus = [START + '\n']
    for g, produkte in modelle(items):
        if not produkte:
            continue
        name, dazu = namen[g]
        aus.append(f'<h3 class="hall-handy">{name}{f"<small>{dazu}</small>" if dazu else ""}</h3>\n'
                   '<div class="hall-reihe">\n' + ''.join(map(karte, produkte)) + '</div>\n')
    aus.append(f'<p class="hall-stand">Preise und Bewertungen von Amazon, Stand {MONAT}. Das Günstigste steht vorn, was es gerade nicht gibt, hinten.</p>\n')
    return ''.join(aus) + ENDE


def lade():
    with open('assets/data/products.json', encoding='utf-8') as f:
        return [p for p in json.load(f) if isinstance(p, dict)]


def befunde(items=None):
    """Was verify.py melden soll. Erst der Abgleich mit dem Generator, dann die fertige Seite, gelesen
    ohne ihn: Zeigt er selbst das Falsche, stimmt der Abgleich trotzdem."""
    items = lade() if items is None else items
    if not os.path.exists(SEITE):
        return [f'{SEITE} fehlt']
    with open(SEITE, encoding='utf-8') as f:
        s = f.read()
    m = MUSTER.findall(s)
    if len(m) != 1:
        return [f'{SEITE}: {len(m)} Bloecke HALL-LISTE statt einem']
    aus = []
    if m[0] != block(items):
        aus.append(f'{SEITE}: Die Liste der Hall-Controller passt nicht zu products.json. Fix: python3 scripts/sync_hall_liste.py')
    by = {ziel(p): p for p in items}
    soll = {text(p, 'slug') for p in items if text(p, 'type') == 'controller'
            and re.search('Hall|TMR', ' '.join(str(x[1]) for x in p.get('specs') or [] if isinstance(x, list) and len(x) == 2
                                              and x[0] == 'Sticks'))}
    da = set()
    for teil in re.split(r'<h3 class="hall-handy">', m[0])[1:]:
        kopf = html.unescape(re.sub(r'<[^>]+>', ' ', teil.split('</h3>')[0]))
        for k in KARTE.findall(teil):
            p = by.get(re.search(r'href="([^"]*)"', k).group(1))
            if p is None:
                aus.append(f'{SEITE}: Eine Karte der Hall-Liste fuehrt zu keinem Produkt')
                continue
            slug, lesbar = text(p, 'slug'), html.unescape(re.sub(r'<[^>]+>', ' ', k)).replace('\xa0', ' ')
            da.add(slug)
            for wort, wo in (('iPhone', 'ios'), ('Android', 'android')):
                if (wort in kopf) != (wo in liste(p, 'worksOn')):
                    aus.append(f'{SEITE}: {slug} steht unter „{" ".join(kopf.split())}", worksOn sagt {liste(p, "worksOn")}')
            if text(p, 'price') not in lesbar:
                aus.append(f'{SEITE}: In der Hall-Liste fehlt bei {slug} der Preis {text(p, "price")}')
            if ('TMR' in lesbar) != ('TMR' in (spec(p, 'Sticks') or '')):
                aus.append(f'{SEITE}: Die Hall-Liste nennt bei {slug} die falsche Stick-Technik')
            if stock(p) != 'ja' and stock_label(p).lower() not in lesbar.lower():
                aus.append(f'{SEITE}: {slug} ist nicht regulaer lieferbar, die Hall-Liste sagt es nicht')
            wert, _ = bewertung(p)
            if wert is not None and wert < A6_SCHWELLE and 'Keine Empfehlung' not in lesbar:
                aus.append(f'{SEITE}: {slug} hat {wert} Sterne, die Hall-Liste sagt nicht, dass wir es nicht empfehlen (§A6)')
    if da != soll:
        aus.append(f'{SEITE}: In der Hall-Liste fehlen {sorted(soll - da)}, zu viel sind {sorted(da - soll)}')
    return aus + zahlen_fehler(items)


def zahlen(items):
    """{'Hall': (Anzahl, guenstigster Preis), 'TMR': …}, der Preis nur aus Modellen, die es regulaer gibt."""
    aus = {}
    for art in ('Hall', 'TMR'):
        alle = [p for p in items if text(p, 'type') == 'controller' and technik(p) == art]
        preise = [preis_zahl(p) for p in alle if stock(p) == 'ja' and preis_zahl(p)]
        aus[art] = (len(alle), int(min(preise)) if preise else None)
    return aus


def zahlen_fehler(items):
    """Anzahl und Einstiegspreis in den beiden Artikeln, gelesen ohne die Liste und ohne die Kaufkarten."""
    soll, aus = zahlen(items), []
    for seite in (SEITE, TMR_SEITE):
        if not os.path.exists(seite):
            aus.append(f'{seite} fehlt, Anzahl und Preise der Hall- und TMR-Modelle sind ungeprueft')
            continue
        with open(seite, encoding='utf-8') as f:
            s = f.read()
        s = re.sub(r'<!-- (HALL-LISTE|ARTIKELKARTEN:\w+):START.*?<!-- \1:ENDE -->|<(style|svg)\b.*?</\2>', ' ', s, flags=re.S)
        lesbar = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
        ab = set(re.findall(r'\bab (\d+) €', lesbar))
        erlaubt = {str(preis) for _, preis in soll.values()}
        if not ab:
            aus.append(f'{seite} nennt keinen Einstiegspreis mehr in der Form „ab 28 €", die Pruefung liefe leer')
        for x in sorted(ab - erlaubt):
            aus.append(f'{seite}: „ab {x} €" stimmt nicht, Hall gibt es ab {soll["Hall"][1]} €, TMR ab {soll["TMR"][1]} €')
        if seite == TMR_SEITE:
            for name, hall, tmr in (('Auswahl bei uns', f'{soll["Hall"][0]} Controller', f'{soll["TMR"][0]} Controller'),
                                    ('Preis', f'ab {soll["Hall"][1]} €', f'ab {soll["TMR"][1]} €')):
                z = re.search(r'<tr><th scope="row">' + name + r'</th><td[^>]*>(.*?)</td><td[^>]*>(.*?)</td></tr>', s)
                ist = tuple(html.unescape(x).replace('\xa0', ' ') for x in z.groups()) if z else None
                if ist != (hall, tmr):
                    aus.append(f'{seite}: In der Zeile „{name}" steht {ist}, erwartet ist {(hall, tmr)}')
    return aus


def main():
    os.chdir(ROOT)
    items = lade()
    if '--check' not in sys.argv and os.path.exists(SEITE):
        with open(SEITE, encoding='utf-8') as f:
            s = f.read()
        neu = MUSTER.sub(lambda _: block(items), s, count=1)
        if neu != s:
            with open(SEITE, 'w', encoding='utf-8') as f:
                f.write(neu)
            print(f'  gesetzt: {SEITE}')
    fehler = befunde(items)
    for x in fehler:
        print(f'  FEHLER: {x}')
    print(f'Hall-Liste: {sum(len(p) for _, p in modelle(items))} Controller, {len(fehler)} Befund(e)')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())

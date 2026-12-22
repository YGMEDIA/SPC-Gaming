#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produktkarten mitten im Artikel: Foto, Bewertung, Preis und Kaufknopf.

WAS GEMESSEN WURDE (22.12.2026)
  19 Artikel, kein einziger Kaufknopf. Wer von Google auf einem Ratgeber landete und ein
  Geraet daraus kaufen wollte, musste erst auf die Produktseite und von dort zu Amazon. Ein
  Foto aus einem Angebot zeigte nur einer der 19.

ZWEI BLOECKE
  "kaufen"   Was wir empfehlen, mit Kaufknopf. Nur ab 3,8 Sternen und nur, was regulaer
             lieferbar ist (§A6). Der Satz nennt die Bedingung: fuer wen es passt und was
             das Geraet nicht kann.
  "stimmen"  Was einzelne Kaeufer mit einem Geraet erleben, ohne Kaufknopf. Hier duerfen
             auch Geraete stehen, von denen wir abraten. Unter 3,8 Sternen steht das dann
             dabei, von allein.

WOHER WAS KOMMT
  Foto, Name, Preis, Bewertung und Lieferstatus kommen aus products.json (fotokarte.py).
  Welche Produkte wo stehen, das Schild und der Satz stehen in KARTEN. Im Artikel selbst
  stehen nur zwei Kommentare als Platzhalter, alles dazwischen setzt sync_artikelkarten.py.

WAS DAS NICHT KANN
  · Ob ein Satz stimmt, prueft hier niemand. Der Beleg gehoert nach brain/03-research/raw/.
  · Ob ein besseres Geraet in den Artikel gehoert, merkt es nicht. Es meldet nur, wenn ein
    gezeigtes nicht mehr lieferbar ist oder unter 3,8 Sterne faellt.
"""
import glob
import html
import json
import os
import re

from fotokarte import esc, foto, preis, satz, sterne, voller_name, ziel
from produktdaten import A6_SCHWELLE, bewertung, stock, stock_label, text

# Schild -> Zeichen davor. Die Farbe allein traegt die Aussage nie.
ZEICHEN = {'gut': '✓', 'offen': '?', 'geteilt': '±', 'schlecht': '✗'}
NOTIZ = 'Affiliate-Links · keine Zusatzkosten für dich'

# Seite -> Block -> [(slug, Art des Schilds, Schild, Satz)]
KARTEN = {
    'blog/controller-fuer-call-of-duty-mobile/index.html': {
        'kaufen': [
            ('backbone-one-2', 'gut', 'Auf der offiziellen Liste',
             'Unsere erste Wahl für Call of Duty: Mobile. Passt an iPhone ab 15 und an Android mit USB-C. '
             'Bluetooth hat er nicht, und Hall-Sticks nennt das Angebot nicht.'),
            ('backbone-one-ps', 'gut', 'Auf der offiziellen Liste',
             'Für ältere iPhones mit Lightning, bis zum iPhone 14. An Android und an neuere iPhones passt '
             'er nicht.'),
            ('gamesir-g8-galileo', 'offen', 'Händler nennt CoD Mobile',
             'Wenn dir driftfreie Hall-Sticks und belegbare Rücktasten wichtiger sind als die Liste. Passt an '
             'iPhone ab 15 und Android mit USB-C. Eine dicke Hülle muss ab.'),
            ('abxylute-s8', 'offen', 'Händler nennt CoD Mobile',
             'Koppelt per Bluetooth und passt deshalb an Android und ans iPhone, auch an ältere mit Lightning. '
             'Dein Handy lädt er beim Spielen nicht.'),
        ],
        'stimmen': [
            ('razer-kishi-v3', 'gut', 'Läuft bei einem Käufer',
             'Am Galaxy S25 Ultra, gespielt wird darauf unter anderem Call of Duty.'),
            ('backbone-pro', 'gut', 'Läuft bei zwei Käufern',
             'Einer spielt damit am iPhone 17 Pro Max vor allem CoD Mobile.'),
            ('shanwan-bt-white', 'geteilt', 'Mal ja, mal nein',
             'Ein Käufer spielt mit dem weißen CoD, ein anderer mit dem schwarzen CoD Mobile. Bei einem dritten lief '
             'der weiße weder in CoD noch in PUBG.'),
            ('asus-rog-tessen', 'schlecht', 'Lief bei einem Käufer nicht',
             'In einer Rezension aus Spanien lief gar kein Spiel, auch Call of Duty nicht. Laut einer zweiten musst du '
             'manche Android-Spiele erst in den Einstellungen auf Controller umstellen.'),
            ('turtle-beach-atom', 'schlecht', 'Lief bei einem Käufer kaum',
             'CoD Mobile und PUBG Mobile gingen gar nicht oder sehr schlecht, Minecraft dagegen gut.'),
        ],
    },
}


def marken(name):
    return (f'<!-- ARTIKELKARTEN:{name}:START (scripts/artikelkarten.py) -->',
            f'<!-- ARTIKELKARTEN:{name}:ENDE -->')


def _schild(art, wort):
    return f'<span class="karten-schild {art}">{ZEICHEN[art]} {esc(wort)}</span>'


def karte_kaufen(p, art, wort, warum):
    """Eine Empfehlung: Schild, Foto, Name, Bewertung, Satz, Preis, Kaufknopf."""
    return (f'<div class="kauf-karte">{_schild(art, wort)}\n'
            f'<a class="kauf-geraet" href="{esc(ziel(p))}">'
            f'<span class="duell-bild" aria-hidden="true">{foto(p)}</span>'
            f'<span class="kauf-name">{esc(voller_name(p))}</span></a>\n'
            f'<span class="kauf-wertung">{esc(sterne(p))}</span>\n'
            f'<p class="kauf-satz">{satz(warum)}</p>\n'
            f'<div class="kauf-fuss"><b>{satz(text(p, "price"))}</b>'
            f'<a class="btn btn-primary" data-asin="{esc(text(p, "asin"))}" '
            f'data-product="{esc(text(p, "slug"))}" href="#">Kaufen →</a></div></div>')


def karte_stimme(p, art, wort, was):
    """Eine Kaeuferstimme: ohne Kaufknopf, der Name fuehrt auf unsere Seite."""
    werte = [w for w in (preis(p), sterne(p, kurz=True)) if w]
    wert, _ = bewertung(p)
    if wert is not None and wert < A6_SCHWELLE:
        werte.append('keine Empfehlung von uns')
    return (f'<li class="stimme"><span class="duell-bild" aria-hidden="true">{foto(p)}</span>\n'
            f'<div><div class="stimme-kopf"><a href="{esc(ziel(p))}">{esc(voller_name(p))}</a>{_schild(art, wort)}</div>\n'
            f'<p class="stimme-satz">{satz(was)}</p>\n<small>{satz(" · ".join(werte))}</small></div></li>')


def inhalt(name, karten, by):
    """Das HTML eines Blocks. KeyError, wenn ein Slug nicht (mehr) existiert."""
    if name == 'stimmen':
        return ('<ul class="stimmen-liste">\n'
                + '\n'.join(karte_stimme(by[slug], *rest) for slug, *rest in karten) + '\n</ul>')
    return ('<div class="kauf-liste">\n'
            + '\n'.join(karte_kaufen(by[slug], *rest) for slug, *rest in karten)
            + f'\n</div>\n<p class="kauf-notiz">{NOTIZ}</p>')


def setze(s, bloecke, by):
    """(neuer Text, [Befunde]) fuer eine Seite."""
    befunde = []
    for name, karten in bloecke.items():
        start, ende = marken(name)
        if s.count(start) != 1 or s.count(ende) != 1 or s.index(start) > s.index(ende):
            befunde.append(f'die Platzhalter fuer "{name}" stehen nicht genau einmal und in der '
                           f'richtigen Reihenfolge im Artikel')
            continue
        fehlend = [slug for slug, *_ in karten if slug not in by]
        if fehlend:
            befunde.append(f'"{name}" nennt {", ".join(fehlend)}, das Produkt gibt es nicht')
            continue
        if any(art not in ZEICHEN for _, art, *_ in karten):       # regelbruch() nennt, welche
            continue
        i, j = s.index(start) + len(start), s.index(ende)
        s = s[:i] + '\n' + inhalt(name, karten, by) + '\n' + s[j:]
    return s, befunde


def regelbruch(name, karten, by):
    """§A6: Was wir zum Kauf empfehlen, hat 3,8 Sterne und ist lieferbar."""
    aus = []
    for slug, art, *_ in karten:
        if art not in ZEICHEN:
            aus.append(f'{slug}: die Schildart "{art}" gibt es nicht')
        p = by.get(slug)
        if p is None or name != 'kaufen':
            continue
        wert, _ = bewertung(p)
        if wert is None or wert < A6_SCHWELLE:
            aus.append(f'{slug} hat {wert} Sterne und steht mit Kaufknopf im Artikel. Unter '
                       f'{A6_SCHWELLE} empfehlen wir nichts')
        if stock(p) != 'ja':
            aus.append(f'{slug} ist nicht regulaer lieferbar und steht mit Kaufknopf im Artikel. '
                       f'Ein anderes Geraet eintragen')
    return aus


def lade():
    with open('assets/data/products.json', encoding='utf-8') as f:
        return {text(p, 'slug'): p for p in json.load(f) if isinstance(p, dict)}


def ohne_bloecke(s):
    return re.sub(r'<!-- ARTIKELKARTEN:\w+:START.*?<!-- ARTIKELKARTEN:\w+:ENDE -->', ' ', s, flags=re.S)


KAUFKARTE = re.compile(r'<div class="kauf-karte">.*?</div></div>', re.S)
STIMME = re.compile(r'<li class="stimme">.*?</li>', re.S)
KARTE_VON_HAND = re.compile(r'''class\s*=\s*(["'])(?:(?!\1).)*(?<![\w-])(?:kauf-karte|stimme)(?![\w-])''', re.S)


def eigenschaften(seite, s, by):
    """Die fertige Seite, gelesen ohne die Funktionen oben: Zeigt der Generator selbst das
    Falsche, stimmt die Seite mit ihm ueberein und waere trotzdem falsch."""
    aus = []
    nach_ziel = {ziel(p): p for p in by.values()}
    for art, muster in (('Kaufkarte', KAUFKARTE), ('Kaeuferstimme', STIMME)):
        for m in muster.finditer(s):
            k = html.unescape(m.group(0))
            wohin = re.search(r'<a\b[^>]*href="(/[^"]*)"', k)
            p = nach_ziel.get(wohin.group(1)) if wohin else None
            if p is None:
                aus.append(f'eine {art} fuehrt nach {wohin.group(1) if wohin else "nirgendwo"}, dort steht '
                           f'kein Produkt')
                continue
            slug, lesbar = text(p, 'slug'), re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', k)).replace('\xa0', ' ')
            datei = re.search(r'/images/I/([^./]+)\.', text(p, 'img'))
            if not datei or not re.search(r'<img [^>]*src="[^"]*/images/I/' + re.escape(datei.group(1)) + r'\.', k):
                aus.append(f'die {art} zu {slug} zeigt nicht dessen Produktfoto')
            wert, anzahl = bewertung(p)
            soll = [voller_name(p), text(p, 'price')]
            if wert is not None:
                soll += [f'{wert:.1f}'.replace('.', ','), f'{anzahl:,}'.replace(',', '.')]
            for teil in soll:
                if not re.search(r'(?<![\d.,])' + re.escape(teil) + r'(?!\d)', lesbar):
                    aus.append(f'auf der {art} zu {slug} fehlt „{teil}"')
            knoepfe = re.findall(r'<a\b[^>]*data-asin="([^"]*)"', k)
            if art == 'Kaufkarte':
                if knoepfe != [text(p, 'asin')]:
                    aus.append(f'der Kaufknopf auf der Karte zu {slug} fuehrt zu {knoepfe or "nichts"}, das Produkt '
                               f'hat die ASIN {text(p, "asin")}')
                if stock(p) != 'ja' or wert is None or wert < A6_SCHWELLE:
                    aus.append(f'{slug} steht mit Kaufknopf im Artikel (Bestand „{stock(p)}", {wert} Sterne)')
                continue
            if knoepfe:
                aus.append(f'die Kaeuferstimme zu {slug} traegt einen Kaufknopf')
            if wert is not None and wert < A6_SCHWELLE and 'keine Empfehlung' not in lesbar:
                aus.append(f'{slug} hat {wert} Sterne, die Kaeuferstimme sagt nicht, dass wir es nicht empfehlen')
            if stock(p) != 'ja' and stock_label(p).lower() not in lesbar.lower():
                aus.append(f'{slug} ist nicht regulaer lieferbar, die Kaeuferstimme sagt es nicht')
    if KAUFKARTE.search(s) and not re.search(r'<p class="kauf-notiz">[^<]*Affiliate', s):
        aus.append('unter den Kaufkarten fehlt der Hinweis auf die Affiliate-Links (§C2)')
    return aus


def befunde(by=None):
    """Alles, was verify.py melden soll. Leer heisst: Artikel, Tabelle und Datenkern passen."""
    by = by if by is not None else lade()
    aus = []
    for seite, bloecke in KARTEN.items():
        if not os.path.exists(seite):
            aus.append(f'{seite} steht in artikelkarten.KARTEN, die Seite gibt es nicht')
            continue
        with open(seite, encoding='utf-8') as f:
            s = f.read()
        neu, fehler = setze(s, bloecke, by)
        aus += [f'{seite}: {x}' for x in fehler]
        if neu != s:
            aus.append(f'{seite}: Die Produktkarten passen nicht zu products.json oder zu KARTEN. '
                       f'Fix: python3 scripts/sync_artikelkarten.py')
        for name, karten in bloecke.items():
            aus += [f'{seite}: {x}' for x in regelbruch(name, karten, by)]
        aus += [f'{seite}: {x}' for x in eigenschaften(seite, s, by)]
    for seite in sorted(glob.glob('blog/**/index.html', recursive=True)):
        seite = seite.replace(os.sep, '/')
        with open(seite, encoding='utf-8') as f:
            s = f.read()
        for name in sorted(set(re.findall(r'<!-- ARTIKELKARTEN:(\w+):', s))):
            if name not in KARTEN.get(seite, {}):
                aus.append(f'{seite}: Der Kartenblock "{name}" steht nicht in artikelkarten.KARTEN, '
                           f'seine Preise altern also')
        if KARTE_VON_HAND.search(ohne_bloecke(s)):
            aus.append(f'{seite}: Eine Produktkarte steht von Hand im Artikel. Sie gehoert in artikelkarten.KARTEN')
        if re.search(r'<a\b[^>]*\bdata-asin=', ohne_bloecke(s)):
            aus.append(f'{seite}: Ein Kaufknopf steht von Hand im Artikel. Er gehoert in '
                       f'artikelkarten.KARTEN, sonst bemerkt niemand, wenn das Geraet weg ist')
    return aus

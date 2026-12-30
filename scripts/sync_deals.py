#!/usr/bin/env python3
"""/black-friday/: ab welchem Preis ein Angebot gut ist, mit Foto und dem Weg zum aktuellen Preis (§A5, P-24).

Bis zum 30.12.2026 stand dort eine Texttabelle mit sieben Modellen, ohne Foto und ohne Knopf. Wer die Schwelle kannte, musste das Gerät bei Amazon selbst suchen. Die
Regulärpreise zog der Preis-Sync nach, die Schwellen daneben tippte jemand: Am 06.10.2026 waren sechs von sieben falsch.

  python3 scripts/sync_deals.py           schreibt die Liste
  python3 scripts/sync_deals.py --check   prüft nur, Exit 1 bei Befund

WER DRINSTEHT: die Bestenliste (gen_bestenliste) in ihrer Reihenfolge, dazu das ZUBEHOER unten. Ist eines nicht lieferbar, bleibt die Schwelle stehen, der Knopf fällt
weg. Steht im Datenkern nur ein ungefährer Preis („ca. 42 €"), fehlt das Gerät: Aus ihm lässt sich keine Schwelle rechnen. DIE REGEL steht im Text der Seite („rund 20 Prozent unter dem Regulärpreis"). Der Block rechnet mit RABATT, die Prüfung liest den Satz: Steht dort etwas anderes,
wird es rot.

WAS DIE PRÜFUNG NICHT SIEHT: ob 20 Prozent die richtige Zahl ist, und was das Gerät bei Amazon gerade kostet."""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

from aehnliche import empfehlbar  # noqa: E402
from artikelkarten import KURZ, _handys_vorab  # noqa: E402
from fotokarte import esc, foto, lieferstatus, satz, sterne, voller_name, ziel  # noqa: E402
from kompat import ausschluss_kurz, laeuft_mit  # noqa: E402
from produktdaten import kartenbild, preis_zahl, text  # noqa: E402
from seitenbau import gross, mz  # noqa: E402

SEITE = 'black-friday/index.html'
START, ENDE = '<!-- DEALS:START (scripts/sync_deals.py) -->', '<!-- DEALS:ENDE -->'
RABATT = 20
ZUBEHOER = ('risoka-finger-sleeves', 'ozkak-trigger-set', 'black-shark-funcooler')      # was /zubehoer/ aus jeder Gruppe zuerst zeigt


def schwelle(preis):
    """54 bei 68 €: gerundet auf ganze Euro, nie mehr als 50 Cent neben der Regel."""
    return int(preis * (100 - RABATT) / 100 + .5)


def gruppen(by):
    """[(Überschrift, [Slugs])], ohne Geräte, deren Preis wir nur ungefähr kennen."""
    from gen_bestenliste import LISTEN
    beste = next(li for li in LISTEN if li['datei'] == 'controller/beste/index.html')
    slugs, teile = ([s for s in x if re.fullmatch(r'\d+ €', text(by[s], 'price'))] for x in ([e[0] for e in beste['ordnung']], ZUBEHOER))
    return [(titel, x) for titel, x in ((f'{gross(mz(len(slugs), "Controller", "Controller"))} aus unserer Bestenliste', slugs), ('Zubehör', teile)) if x]


def zeile(p):
    slug, regulaer = text(p, 'slug'), text(p, 'price')
    passt = [x for x in (KURZ.get(slug) or laeuft_mit(p), ausschluss_kurz(p)) if x]
    if not passt:
        raise ValueError(f'{slug} braucht einen Eintrag in artikelkarten.KURZ, der sagt, wozu es passt')
    knopf = (f'<a class="btn btn-primary" data-asin="{esc(text(p, "asin"))}" data-product="{esc(slug)}" href="#" aria-label="Preis prüfen: {esc(voller_name(p))}">Preis prüfen →</a><small>Affiliate-Link</small>' if empfehlbar(p)
             else lieferstatus(p) or '<span class="duell-weg">keine Empfehlung</span>')
    return (f'<li><a class="vorab-bild" href="{esc(ziel(p))}" tabindex="-1" aria-hidden="true"><span class="duell-bild">{foto(p)}</span></a>\n'
            f'<a class="vorab-name" href="{esc(ziel(p))}">{esc(voller_name(p))}</a>\n'
            f'<small>{" ".join(f"<span>{satz(x)}</span>" for x in passt)} <span>{esc(sterne(p, kurz=True))}</span></small>\n'
            f'<div class="deal-preis"><span>regulär {satz(regulaer)}, Deal:</span> <b>unter {schwelle(preis_zahl(p))}&nbsp;€</b></div>\n'
            f'<div class="deal-knopf">{knopf}</div></li>')


def block(by):
    teile = []
    for titel, slugs in gruppen(by):
        teile.append(f'<h3>{esc(titel)}</h3>\n<ul class="deal-liste">\n' + '\n'.join(zeile(by[s]) for s in slugs) + '\n</ul>')
    return '\n'.join(teile) + '\n<p class="kauf-notiz">Affiliate-Links · keine Zusatzkosten für dich</p>'


def lade():
    with open(os.path.join(ROOT, 'assets/data/products.json'), encoding='utf-8') as f:
        return {text(p, 'slug'): p for p in json.load(f)}


def _seite():
    with open(os.path.join(ROOT, SEITE), encoding='utf-8') as f:
        return f.read()


def setze(s, by):
    if s.count(START) != 1 or s.count(ENDE) != 1 or s.index(START) > s.index(ENDE):
        raise ValueError('die Platzhalter DEALS:START und DEALS:ENDE stehen nicht genau einmal und in dieser Reihenfolge')
    return s[:s.index(START) + len(START)] + '\n' + block(by) + '\n' + s[s.index(ENDE):]


ZEILE = re.compile(r'<li>(?:(?!</li>).)*?\bclass="[^"]*\bdeal-preis\b.*?</li>', re.S)


def seitenbefunde(s, by):
    """Gelesen wird die fertige Seite, gerechnet wird hier noch einmal und nicht mit den Funktionen oben."""
    aus = []
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    lesbar = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
    regeln = {int(x) for x in re.findall(r'rund (\d+) Prozent unter dem Regulärpreis', lesbar)}
    if len(regeln) != 1:
        return [f'die Seite nennt ihre Regel „rund N Prozent unter dem Regulärpreis" {len(regeln)}-mal verschieden. Ohne sie sind die Schwellen nicht nachzurechnen']
    regel = regeln.pop()
    nach_ziel = {(text(p, 'detail') or f"/produkte/{text(p, 'slug')}/"): p for p in by.values()}
    if 'bf-table' in s:
        aus.append('die alte Texttabelle (bf-table) steht wieder da, ihre Schwellen rechnet niemand nach')
    zeilen = ZEILE.findall(s)
    if not zeilen or len(zeilen) != len(re.findall(r'<li\b[^>]*>', ''.join(re.findall(r'<ul class="deal-liste">.*?</ul>', s, re.S)))):
        aus.append(f'{len(zeilen)} Zeilen der Deal-Liste sind lesbar, der Rest läuft ungeprüft durch')
    gesehen = []
    for z in zeilen:
        ziele = set(re.findall(r'<a\b[^>]*\bhref="(/[^"]*)"', z))
        p = nach_ziel.get(next(iter(ziele))) if len(ziele) == 1 else None
        if p is None:
            aus.append(f'eine Zeile der Deal-Liste führt nach {sorted(ziele)}, das ist nicht genau ein Produkt')
            continue
        slug, t = text(p, 'slug'), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', z))).replace('\xa0', ' ')
        gesehen.append(slug)
        regulaer, unter = re.findall(r'regulär (\d+) €', t), re.findall(r'unter (\d+) €', t)
        if [f'{x} €' for x in regulaer] != [text(p, 'price')]:
            aus.append(f'{slug}: die Zeile nennt als Regulärpreis {regulaer}, products.json sagt {text(p, "price")}')
        elif len(unter) != 1 or abs(int(unter[0]) - int(regulaer[0]) * (100 - regel) / 100) > .5:
            aus.append(f'{slug}: „unter {", ".join(unter) or "?"} €" passt nicht zur Regel, {regel} Prozent unter {regulaer[0]} € sind {int(regulaer[0]) * (100 - regel) / 100:.2f} €')
        asins = re.findall(r'data-asin="([^"]*)"', z)
        if asins != ([text(p, 'asin')] if empfehlbar(p) else []):
            aus.append(f'{slug}: Knöpfe mit ASIN {asins}, erwartet {"einer mit " + text(p, "asin") if empfehlbar(p) else "keiner, wir empfehlen es gerade nicht oder es ist nicht lieferbar"}')
        if not empfehlbar(p) and not re.search(r'erfügbar|Empfehlung|Drittanbieter|gebraucht', t):
            aus.append(f'{slug}: ohne Knopf, aber die Zeile sagt nicht, warum')
        if html.unescape(''.join(re.findall(r'<img class="karten-foto" src="([^"]*)"', z))) != kartenbild(p):
            aus.append(f'{slug}: die Zeile zeigt nicht das Produktfoto')
        aus += [f'{slug}: in der Zeile fehlt „{x}"' for x in (voller_name(p), sterne(p, kurz=True)) if x and not re.search(r'(?<![\d.,])' + re.escape(x) + r'(?!\d)', t)]
        if asins and re.findall(r'data-asin=[^>]*>([^<]*)</a>', z) != ['Preis prüfen →']:
            aus.append(f'{slug}: auf dem Knopf steht nicht „Preis prüfen →"')
        if text(p, 'type') == 'controller':
            aus += [f'{slug}: die Zeile {x} (P-24)' for x in _handys_vorab(p, z)]
    aus += [f'{x} steht zweimal in der Deal-Liste' for x in sorted(set(gesehen)) if gesehen.count(x) > 1]
    if len(zeilen) and not re.search(r'<p class="kauf-notiz">[^<]*Affiliate', s):
        aus.append('unter der Deal-Liste fehlt der Hinweis auf die Affiliate-Links (§C2)')
    return aus


def befunde(by=None):
    by = by if by is not None else lade()
    s = _seite()
    aus = [f'{SEITE}: {x}' for x in seitenbefunde(s, by)]
    try:
        if setze(s, by) != s:
            aus.append(f'{SEITE}: Die Liste passt nicht zu products.json. Fix: python3 scripts/sync_deals.py')
    except (KeyError, ValueError) as e:
        aus.append(f'{SEITE}: {e}')
    return aus


def main():
    if sys.argv[1:] not in ([], ['--check']):
        sys.exit('Aufruf: sync_deals.py [--check]')
    by = lade()
    if not sys.argv[1:]:
        s = _seite()
        try:
            neu = setze(s, by)
        except (KeyError, ValueError) as e:
            sys.exit(f'FEHLER: {SEITE}: {e}')
        if neu != s:
            with open(os.path.join(ROOT, SEITE), 'w', encoding='utf-8') as f:
                f.write(neu)
    fehler = befunde(by)
    print('\n'.join('FEHLER: ' + x for x in fehler) or f'{SEITE}: {sum(len(s) for _, s in gruppen(by))} Schwellen, alle {RABATT} Prozent unter dem Regulärpreis')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Der Weg zu den Direktvergleichen: von Produktseite und Marken-Hub, und die Uebersicht.

WAS GEMESSEN WURDE (22.12.2026, Inhaltslinks in <main> ohne Breadcrumb, Weiterleitungen
als Quelle aus; nachzaehlen mit `python3 scripts/sync_duelle.py --messen`):

  Sieben Duelle, jedes mit zwei Kontrahenten, also 14 Teilnahmen.
  · Von den 14 Teilnahmen waren 8 von der Produktseite aus verlinkt, 6 nicht. Backbone
    One und G8 Galileo nannten ihr gemeinsames Duell beide nicht, und das Duell Backbone
    Pro gegen Kishi V3 Pro hatte ueberhaupt nur EINE eingehende Quelle: die Liste unter
    /vergleich/.
  · Drei Marken-Hubs fuehren Produkte, die in Duellen antreten. Backbone nannte keines
    seiner zwei Duelle, GameSir zwei von fuenf, Razer drei von fuenf.
  · Search Console, Lauf 9 (21.12.2026): fuenf der sieben Duelle stehen nicht im Index.
  · Die Uebersicht /vergleich/ bestand aus zehn Textkarten mit Zeichen. Keine nannte den
    Sieger, obwohl die Seite im Kopf "klare Gewinner" versprach. Drei Untertitel trugen
    eine von Hand getippte Preisdifferenz.

Dasselbe Bild wie bei B7 (hublinks.py): Die Verlinkung gab es, aber punktuell. Wo jemand
beim Schreiben daran gedacht hat, steht ein Link, sonst nicht.

DIE REGEL
  "Jede Produktseite verlinkt jedes Duell, in dem ihr Produkt antritt. Jeder Marken-Hub
  verlinkt jedes Duell, in dem ein dort gefuehrtes Produkt antritt. Die Uebersicht zeigt
  jedes Duell mit Sieger und Urteil und jede Bestenliste mit ihren ersten drei Plaetzen."

WOHER DIE ZUORDNUNG KOMMT
  Wer antritt, wer gewinnt und warum, steht in `gen_vergleich.VERGLEICHE` (Felder a, b,
  sieger, urteil): der Liste, aus der die Duell-Seiten selbst gebaut werden. Die Plaetze
  der Bestenlisten stehen in `gen_bestenliste.LISTEN`. Welche Produkte ein Marken-Hub
  fuehrt, liest `hublinks.taxonomie_karte()` aus den Produktkarten des Hubs. Alles wird
  hier nur gelesen. Ein neues Duell oder ein neues Produkt auf einem Hub wirkt beim
  naechsten Lauf von allein, eine zweite Liste gibt es nicht.

  Die Zuordnung kommt bewusst NICHT aus den Links der Duell-Seite: Ein Duell nennt im
  Fliesstext auch Dritte ("wer weniger ausgeben will ..."), und ein solcher Satz macht
  das genannte Produkt nicht zum Kontrahenten. Denselben Fehler hat hublinks.py in seiner
  ersten Fassung gemacht und beschrieben.

  Die BESCHRIFTUNG kommt aus der <h1> der Zielseite ohne die Jahreszahl am Ende. Foto,
  Preis und Bewertung kommen aus products.json (fotokarte.py). Getippt wird nichts.

WARUM DER SIEGER NUR IN DER UEBERSICHT STEHT
  Auf Produktseite und Marken-Hub ist die Karte ein Wegweiser, dort stehen Fotos, Preise
  und Bewertungen. Die Uebersicht soll die Frage selbst beantworten koennen, also stehen
  dort Sieger und Urteil. Das Urteil steht vollstaendig da: Sein letzter Satz nennt oft die
  Bedingung, unter der der andere besser passt (§A6).

WAS DAS NICHT KANN
  · Der Blog-Vergleich "GameSir oder Backbone" ist kein Duell im Sinn dieser Regel. Er steht
    nicht in VERGLEICHE und bekommt keine Karte, nur einen Textlink auf der Uebersicht.
  · Ein Duell, dessen Seite eine Weiterleitung ist, faellt still aus den Bloecken. Das
    ist gewollt (ein Link auf eine Weiterleitung traegt nichts), wird aber nicht gemeldet.
"""
import html
import json
import os
import re

from aehnliche import empfehlbar
from datenstand import MONAT
from fotokarte import esc, foto, krone, lieferstatus, satz, sterne, voller_name
from hublinks import ist_stub, taxonomie_karte
from kompat import ausschluss_kurz, laeuft_mit
from produktdaten import text
from seitenbau import gross, mz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MARKER = 'DUELLE'
UEBERSICHT = 'vergleich/index.html'
# Das grosse Duell oben auf der Uebersicht: Platz 1 und Platz 3 unserer Gesamtliste, beide
# lieferbar. Gesetzt, nicht gerechnet. Steht hier ein Duell, das es nicht gibt, meldet
# `duelle()` das. Ist einer der beiden nicht mehr zu empfehlen, meldet es `lade()`.
AUFMACHER = '/vergleich/g8-galileo-vs-kishi-v3/'
# Startseite: von diesen Duellen die ersten drei, bei denen beide Geraete zu empfehlen und lieferbar sind, dazu eine Bestenliste. Die Reihenfolge ist gesetzt,
# eines der ersten drei kommt ohne den Testsieger aus: Auch die Karten sollen nicht dreimal dasselbe Foto zeigen. Ist ein Geraet ausverkauft, rueckt das
# naechste Duell nach.
AUF_DER_STARTSEITE = (AUFMACHER, '/vergleich/backbone-one-vs-gamesir-g8/', '/vergleich/kishi-v3-vs-kishi-v3-pro/', '/vergleich/g8-plus-vs-kishi-v3-pro/',
                      '/vergleich/g8-galileo-vs-g8-plus/', '/vergleich/kishi-ultra-vs-g8-plus/')
LISTE_DER_STARTSEITE = '/vergleich/beste-budget-controller/'


def _titel(rel):
    """(Titel aus der <h1>, Fehlertext oder None). None als Titel: Weiterleitung."""
    pfad = os.path.join(ROOT, rel)
    url = '/' + rel.rsplit('/', 1)[0] + '/'
    if not os.path.exists(pfad):
        return None, f'{url} steht in der Definition, die Seite fehlt'
    t = open(pfad, encoding='utf-8').read()
    if ist_stub(t):
        return None, None
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)
    if not h1:
        # Ohne <h1> gibt es keine Beschriftung, und auf die URL wird nicht ausgewichen
        # (siehe hublinks.py: dort stand deshalb einmal eine nackte URL im Satz).
        return None, f'{url} hat kein <h1>, die Karte haette keinen Titel'
    # html.unescape VOR dem spaeteren esc(): sonst wird aus "&amp;" ein "&amp;amp;".
    titel = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h1.group(1)))).strip()
    titel = re.sub(r'\s+20\d\d$', '', titel)
    return (titel, None) if titel else (None, f'{url} hat ein leeres <h1>')


def duelle():
    """([{'url', 'titel', 'a', 'b', 'sieger', 'urteil'}, ...], befunde), Reihenfolge VERGLEICHE."""
    from gen_vergleich import VERGLEICHE
    aus, befunde = [], []
    for v in VERGLEICHE:
        titel, fehler = _titel(v['datei'])
        if fehler:
            befunde.append(fehler)
        if not titel:
            continue
        if '<' in v['urteil']:
            # Das Urteil steht auf der Uebersicht IN einem Link. Ein Link im Link ist
            # ungueltiges HTML, der Browser zerlegt die Karte.
            befunde.append(f"{v['datei']}: das Urteil enthaelt Markup und passt so nicht in "
                           f"die Karte auf /vergleich/")
            continue
        aus.append({'url': '/' + v['datei'].rsplit('/', 1)[0] + '/', 'titel': titel,
                    'a': v['a'], 'b': v['b'], 'sieger': v['sieger'], 'urteil': v['urteil']})
    if AUFMACHER not in {d['url'] for d in aus}:
        befunde.append(f'{AUFMACHER} ist als grosses Duell der Uebersicht gesetzt, steht aber '
                       f'nicht in gen_vergleich.VERGLEICHE')
    return aus, befunde


def bestenlisten():
    """([{'url', 'titel', 'plaetze', 'anzahl'}, ...], befunde) aus gen_bestenliste.LISTEN."""
    from gen_bestenliste import LISTEN
    aus, befunde = [], []
    for l in LISTEN:
        titel, fehler = _titel(l['datei'])
        if fehler:
            befunde.append(fehler)
        if titel:
            aus.append({'url': '/' + l['datei'].rsplit('/', 1)[0] + '/', 'titel': titel,
                        'plaetze': [e[0] for e in l['ordnung']][:3],
                        'anzahl': len(l['ordnung'])})
    return aus, befunde


def fuer_produkt(slug, liste):
    """Die Duelle, in denen dieses Produkt antritt."""
    return [d for d in liste if slug in (d['a'], d['b'])]


def gefuehrte_produkte(hub_url, produkte, karte):
    """Slugs der Produkte, die dieser Hub in seinen Karten fuehrt."""
    aus = set()
    for p in produkte:
        detail = text(p, 'detail').rstrip('/')
        if detail and any(u == hub_url for u, _ in karte.get(detail, [])):
            aus.add(p.get('slug'))
    return aus


def fuer_hub(hub_url, liste, produkte, karte):
    """Die Duelle, in denen ein auf diesem Hub gefuehrtes Produkt antritt."""
    slugs = gefuehrte_produkte(hub_url, produkte, karte)
    return [d for d in liste if d['a'] in slugs or d['b'] in slugs]


def marken_hubs(karte):
    """Alle Marken-Hubs, die mindestens ein Produkt fuehren, sortiert."""
    return sorted({u for hubs in karte.values() for u, _ in hubs
                   if u.startswith('/marken/')})


def _seite(p, sieger=False, gross_=False):
    """EIN Kontrahent in der Karte: Foto, darunter Preis und Bewertung.

    Kein `data-product`: Mehrere Gates zaehlen dieses Attribut als Produktkarte, und eine
    Duell-Karte ist keine.
    """
    return ('<span class="duell-seite">'
            f'<span class="duell-bild" aria-hidden="true">{foto(p)}</span>'
            + krone(sieger)
            + (f'<span class="duell-ecke">{esc(voller_name(p))}</span>' if gross_ else '')
            + f'<b>{esc(text(p, "price"))}</b>'
            f'<small>{esc(sterne(p, kurz=True))}</small>{lieferstatus(p)}</span>')


def _karte(d, by, uebersicht=False, klasse=''):
    """Eine Duell-Karte, oder '' wenn ein Kontrahent im Datenkern fehlt."""
    a, b = by.get(d['a']), by.get(d['b'])
    if not a or not b:
        return ''
    gewinnt = lambda slug: uebersicht and d['sieger'] == slug
    return (f'<a class="duell-karte{klasse}" href="{esc(d["url"])}">'
            f'<span class="duell-bilder">{_seite(a, gewinnt(d["a"]), uebersicht)}'
            f'<span class="duell-vs">vs.</span>{_seite(b, gewinnt(d["b"]), uebersicht)}</span>'
            f'<span class="duell-name">{esc(d["titel"])}</span>'
            + (f'<span class="duell-urteil"><strong>{esc(voller_name(by[d["sieger"]]))} gewinnt.</strong> '
               f'{satz(d["urteil"])}</span>' if uebersicht else '')
            + '<span class="duell-mehr">Zum Direktvergleich →</span></a>')


def _kauf(p):
    """Unter der Karte auf der Uebersicht: an welche Handys der Sieger passt, und sein Kaufknopf (P-24). '' wenn wir ihn gerade nicht empfehlen (§A6).

    Er steht neben der Karte und nicht darin: Die Karte ist selbst ein Link, und ein Link im Link ist ungueltig.
    """
    if not empfehlbar(p):
        return ''
    raus = ausschluss_kurz(p)
    return (f'<div class="duell-kauf"><small>Läuft mit <b>{esc(laeuft_mit(p))}</b>{" · " + esc(raus) if raus else ""} <span>Affiliate-Link zu Amazon</span></small>'
            f'<a class="btn btn-primary" data-asin="{esc(text(p, "asin"))}" data-product="{esc(text(p, "slug"))}" href="#">'
            f'{satz(text(p, "name"))} für {satz(text(p, "price"))} kaufen</a></div>')


def _paar(d, by, vorn=False):
    """Eine Karte der Uebersicht mit dem Kaufknopf des Siegers darunter, oder ''."""
    karte = _karte(d, by, True, ' duell-vorn' if vorn else '')
    return f'<div class="duell-paar{" vorn" if vorn else ""}">{karte}{_kauf(by[d["sieger"]])}</div>' if karte else ''


def karten_html(eintraege, by, ueberschrift):
    """Ueberschrift plus eine Karte je Duell, oder '' ohne Duelle."""
    karten = [k for k in (_karte(d, by) for d in eintraege) if k]
    if not karten:
        return ''
    return (f'<h2>{esc(ueberschrift)}</h2>\n'
            '<div class="duell-liste">\n' + '\n'.join(karten) + '\n</div>')


def html_produkt(p, liste, by):
    """Der Block fuer EINE Produktseite (Inhaltsspalte), oder ''."""
    innen = karten_html(fuer_produkt(p.get('slug'), liste), by,
                        f'{voller_name(p)} im Direktvergleich')
    return f'<section class="duelle">\n{innen}\n</section>' if innen else ''


def html_hub(hub_url, liste, produkte, by, karte):
    """Der Block fuer EINEN Marken-Hub (eigene Sektion in voller Breite), oder ''.

    Die Marke in der Ueberschrift kommt aus den gefuehrten Produkten, und nur wenn sie
    eindeutig ist. Fuehrt ein Hub Produkte mehrerer Marken, bleibt die Ueberschrift
    neutral, statt eine davon zu raten.
    """
    slugs = gefuehrte_produkte(hub_url, produkte, karte)
    marken = {text(by[s], 'brand').strip() for s in slugs if s in by} - {''}
    titel = (f'{sorted(marken)[0]}-Controller im Direktvergleich' if len(marken) == 1
             else 'Controller im Direktvergleich')
    innen = karten_html(fuer_hub(hub_url, liste, produkte, karte), by, titel)
    if not innen:
        return ''
    return ('<section class="section duelle-hub"><div class="container">\n'
            f'<div class="duelle">\n{innen}\n</div>\n</div></section>')


def _podest(l, by):
    """Eine Bestenliste als Podest: die ersten drei Plaetze mit Foto."""
    produkte = [by[s] for s in l['plaetze'] if s in by]
    if not produkte:
        return ''
    stufen = ''.join(
        f'<span class="podest-platz platz-{n}"><span class="duell-bild" aria-hidden="true">'
        f'{foto(p)}</span><b>{n}</b></span>' for n, p in enumerate(produkte, 1))
    erster = produkte[0]
    return (f'<a class="duell-karte podest-karte" href="{esc(l["url"])}">'
            f'<span class="podest">{stufen}</span>'
            f'<span class="duell-name">{esc(l["titel"])}</span>'
            f'<span class="duell-urteil">Platz 1: {esc(voller_name(erster))}, '
            f'{satz(text(erster, "price"))}. {gross(mz(l["anzahl"], "Modell", "Modelle"))} '
            f'in der Liste.</span>'
            f'<span class="duell-mehr">Zur Bestenliste →</span></a>')


def html_uebersicht(liste, listen, by):
    """Der Inhalt von /vergleich/ unter dem Seitenkopf."""
    vorn = [d for d in liste if d['url'] == AUFMACHER]
    rest = [d for d in liste if d['url'] != AUFMACHER]
    return (
        '<section class="section"><div class="container">\n'
        f'<h2>{esc(gross(mz(len(liste), "Duell", "Duelle")))}, jedes mit einem Sieger</h2>\n'
        '<p class="duell-text">Jedes Duell stellt zwei Controller Zeile für Zeile nebeneinander, '
        'nennt einen Sieger und sagt auch, was gegen ihn spricht. '
        f'Preise und Bewertungen: Amazon, Stand {MONAT}.</p>\n'
        '<div class="duell-liste duell-uebersicht">\n'
        + '\n'.join([_paar(d, by, True) for d in vorn] + [_paar(d, by) for d in rest])
        + '\n</div>\n</div></section>\n'
        '<section class="section duell-listen"><div class="container">\n'
        '<h2>Noch keine zwei Favoriten? Die Bestenlisten</h2>\n'
        '<p class="duell-text">Hier ist schon vorsortiert: insgesamt, nach Handy oder nach '
        'Budget. Auf dem Podest stehen die ersten drei Plätze.</p>\n'
        '<div class="duell-liste podest-liste">\n'
        + '\n'.join(_podest(l, by) for l in listen)
        + '\n</div>\n'
        '<p class="duell-text">Dein Duell fehlt? Der <a href="/controller-finder/">'
        'Controller-Finder</a> schlägt dir in drei Fragen passende Modelle vor. Und wenn du '
        'zwischen zwei Marken schwankst: <a href="/blog/gamesir-oder-backbone/">GameSir oder '
        'Backbone</a>.</p>\n'
        '</div></section>')


def startduelle(liste, by):
    """Die drei Duelle fuer die Startseite: die ersten aus AUF_DER_STARTSEITE, deren beide Geraete zu empfehlen und lieferbar sind."""
    nach = {d['url']: d for d in liste}
    return [nach[u] for u in AUF_DER_STARTSEITE if u in nach and all(s in by and empfehlbar(by[s]) for s in (nach[u]['a'], nach[u]['b']))][:3]


def html_start(liste, listen, by):
    """Der Block fuer die Startseite: drei Duelle und eine Bestenliste als Karten, oder ''.

    Bis zum 23.12.2026 standen hier zwei Abschnitte: drei Produktfotos, zwei davon von Modellen, die weiter oben schon als grosse Karte stehen, und
    ganz unten drei Textlinks auf Vergleiche.
    """
    karten = [_karte(d, by) for d in startduelle(liste, by)]
    karten += [_podest(l, by) for l in listen if l['url'] == LISTE_DER_STARTSEITE]
    karten = [k for k in karten if k]
    if not karten:
        return ''
    return ('<section class="section" aria-labelledby="duelle-title">\n  <div class="container">\n'
            '<div class="sec-head">\n'
            '<h2 class="sec-title" id="duelle-title"><span class="bar" aria-hidden="true"></span> Zwei Favoriten, eine Entscheidung</h2>\n'
            '<p class="sec-sub">Zeile für Zeile verglichen: wer gewinnt, und was gegen den Sieger spricht.</p>\n</div>\n'
            '<div class="duell-liste">\n' + '\n'.join(karten) + '\n</div>\n'
            f'<div class="text-center mt-8"><a href="/{UEBERSICHT.rsplit("/", 1)[0]}/" class="btn btn-secondary">'
            f'Alle {esc(mz(len(liste), "Duell", "Duelle"))} ansehen →</a></div>\n  </div>\n</section>')


def start_befunde(liste, listen, by):
    """Was fuer die Startseite gesetzt ist, muss es geben, und es muessen drei Duelle uebrig bleiben."""
    da = {d['url'] for d in liste}
    aus = [f'{u} ist in duelle.AUF_DER_STARTSEITE gesetzt, steht aber nicht in gen_vergleich.VERGLEICHE' for u in AUF_DER_STARTSEITE if u not in da]
    n = len(startduelle(liste, by))
    if n < 3:
        aus.append(f'Fuer die Startseite bleiben {n} Duelle mit zwei lieferbaren Geraeten, gebraucht werden drei. Eines in duelle.AUF_DER_STARTSEITE ergaenzen')
    if LISTE_DER_STARTSEITE not in {l['url'] for l in listen}:
        aus.append(f'{LISTE_DER_STARTSEITE} ist in duelle.LISTE_DER_STARTSEITE gesetzt, steht aber nicht in gen_bestenliste.LISTEN')
    return aus


def soll_links(liste, produkte, karte):
    """[(datei, duell-url, art)]: jede Verlinkung, die die Regel verlangt."""
    aus = []
    for p in produkte:
        detail = text(p, 'detail').strip('/')
        if not detail:
            continue
        for d in fuer_produkt(p.get('slug'), liste):
            aus.append((detail + '/index.html', d['url'], 'Produktseite'))
    for hub in marken_hubs(karte):
        for d in fuer_hub(hub, liste, produkte, karte):
            aus.append((hub.strip('/') + '/index.html', d['url'], 'Marken-Hub'))
    aus += [(UEBERSICHT, d['url'], 'Übersicht') for d in liste]
    aus += [('index.html', d['url'], 'Startseite') for d in startduelle(liste, {p['slug']: p for p in produkte})]
    return aus


def block(inhalt):
    """Leerer Inhalt ergibt KEINEN Block (siehe hublinks.block)."""
    if not inhalt:
        return ''
    return f'<!-- {MARKER}:START -->\n{inhalt}\n<!-- {MARKER}:END -->'


def entferne(s):
    return re.sub(rf'<!-- {MARKER}:START -->.*?<!-- {MARKER}:END -->\n?', '', s, flags=re.S)


def lade():
    """Alles, was die Bloecke brauchen, in einem Durchgang."""
    produkte = json.load(open(os.path.join(ROOT, 'assets/data/products.json'),
                              encoding='utf-8'))
    liste, befunde = duelle()
    listen, befunde2 = bestenlisten()
    karte, _ = taxonomie_karte()
    by = {p['slug']: p for p in produkte}
    vorn = [by[s] for d in liste if d['url'] == AUFMACHER for s in (d['a'], d['b']) if s in by]
    befunde2 += [f'{AUFMACHER} steht gross auf /vergleich/, {text(p, "slug")} ist aber nicht '
                 f'regulaer lieferbar oder unter der Empfehlungsschwelle'
                 for p in vorn if not empfehlbar(p)] + start_befunde(liste, listen, by)
    return {'duelle': liste, 'listen': listen, 'befunde': befunde + befunde2,
            'produkte': produkte, 'by': by, 'karte': karte}

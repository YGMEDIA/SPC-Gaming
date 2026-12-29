#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Die Produktliste /produkte/: oben vier Bildkacheln, darunter alle Karten in vier Gruppen (29.12.2026).

Auf dieser Seite landet fast die Hälfte der Besucher von ChatGPT, 16 von 34 seit Juli. Zehn weitere kamen direkt auf einen Trigger. In der Liste
stand der erste Trigger am Handy 11.900 Pixel tief, hinter allen 28 Controllern, und kein Link führte dorthin.

Eine Kachel nennt Anzahl und Einstiegspreis und springt zu ihrer Gruppe. Dort steht vorn, was wir empfehlen. Zahlen, Folge und Schilder
kommen aus dem Datenkern. Von Hand stehen hier die Bilder, die Sätze und die Wege zu den Übersichten. Gebaut wird von gen_hubs.py, gefiltert
im Browser von produkte.js: Es blendet eine Überschrift aus, wenn aus ihrer Gruppe nichts übrig ist oder jemand nach Preis sortiert.

WAS DIE PRÜFUNG NICHT KANN: sagen, ob ein Satz stimmt oder ein Bild zur Kategorie passt, und wie tief etwas am Handy steht.
"""
import re
from html import unescape

import sync_bilder
from anschluss import falsch_sortiert, listenplaetze, modelle, schild, zeile
from fotokarte import esc
from produktdaten import stock, text
from produktkarte import empfehlbar, gruppe, karte, karten, kaufbar, reihenfolge
from seitenbau import zw

SEITE = 'produkte/index.html'
# Gruppe -> (Name, Bild unter /assets/img/, Satz). `{empfehlung}` und `{ende}` füllen die Funktionen darunter aus dem Datenkern.
GRUPPEN = {
    'controller': ('Controller', 'hub/handy-controller-wohnzimmer',
                   'Zuerst unsere <a href="/controller/beste/">Bestenliste</a>, dann nach Sternen.{ende}{empfehlung} Nach Gerät: '
                   '<a href="/controller/ios/">iPhone</a>, <a href="/controller/android/">Android</a>, <a href="/controller/tablet/">Tablet</a>.'),
    'trigger': ('Trigger', 'hub/trigger-am-handy',
                'Schultertasten zum Aufstecken. Sie tippen aufs Display, wo sonst dein Finger tippt, auch in Spielen ohne '
                'Controller-Unterstützung.{empfehlung} <a href="/zubehoer/trigger/">Welcher Trigger passt an dein Handy?</a>'),
    'finger-sleeves': ('Finger Sleeves', 'blog/finger-sleeves-sinnvoll',
                       'Dünne Stoffhülsen gegen schwitzige Daumen. Spielst du mit Controller, brauchst du keine.{empfehlung} '
                       '<a href="/zubehoer/finger-sleeves/">Was eine Hülse kostet</a>'),
    'kuehler': ('Handy-Kühler', 'blog/handy-kuehler-sinnvoll',
                'Ein Kühler lohnt sich, wenn dein Handy beim Spielen heiß wird und dann ruckelt.{empfehlung} '
                '<a href="/zubehoer/handy-kuehler/">Welcher Kühler hält an deinem Handy?</a>'),
}
ENDE = {'was es gerade nicht regulär gibt': lambda p: stock(p) != 'ja',
        'was wir nicht empfehlen': lambda p: stock(p) == 'ja' and not empfehlbar(p)}
KACHELN = re.compile(r'<nav class="sortiment"[^>]*>.*?</nav>', re.S)
HOECHSTENS = 200                # Wörter vor dem ersten Kaufknopf, wie auf der Startseite und /zubehoer/ (P-28)


# ---------------------------------------------------------------- Bauen
def gruppiert(produkte, bestenliste):
    """[(Gruppe, Produkte in Folge)]. Ein Produkt ohne Gruppe bricht ab, sonst fehlte es auf der Seite."""
    fremd = [text(p, 'slug') for p in produkte if gruppe(p) not in GRUPPEN]
    if fremd:
        raise SystemExit(f'FEHLER: {", ".join(fremd)} gehört auf /produkte/ in keine Gruppe (sortiment.GRUPPEN)')
    aus = [(art, reihenfolge([p for p in produkte if gruppe(p) == art], bestenliste if art == 'controller' else ())) for art in GRUPPEN]
    return [(art, g) for art, g in aus if g]


def _empfehlung(g):
    """Ist nur ein Modell empfehlenswert, sagt es der Satz, bevor jemand das billigere daneben kauft."""
    return f' Von den {zw(len(g))} Modellen empfehlen wir nur eins.' if len(g) > 1 and sum(map(empfehlbar, g)) == 1 else ''


def _ende(g):
    """Was reihenfolge() ganz nach unten stellt, auch einen Platz aus der Bestenliste. Ohne den Satz widerspricht die Liste dem davor."""
    unten = [was for was, da in ENDE.items() if any(map(da, g))]
    return f' Ganz unten steht, {" und ".join(unten)}.' if unten else ''


def _schilder(art, g, bestenliste):
    """{Slug: Schild}. Beim Zubehör dieselben Schilder wie auf der Kategorieseite."""
    if art == 'controller':
        return {text(p, 'slug'): schild(p, bestenliste[:1]) for p in g}
    from gen_zubehoer_sections import abzeichen, rows_of         # erst hier: Das Modul holt sich selbst etwas aus gen_hubs
    return abzeichen(rows_of(g, art))


def kacheln(produkte, bestenliste):
    """Die vier Bildkacheln im Seitenkopf samt KI-Hinweis (§A7). Den Rahmen `cat-bild` kennt sync_bilder.py, die Fassungen liest es aus dem
    Ordner."""
    aus = []
    for art, g in gruppiert(produkte, bestenliste):
        name, bild, _ = GRUPPEN[art]
        quelle = sync_bilder.quelle(bild, sync_bilder.RAHMEN['cat-bild'])
        if not quelle:
            raise SystemExit(f'FEHLER: Zu /assets/img/{bild}.jpg fehlt die kleine Fassung für die Kachel „{name}"')
        aus.append(f'<a href="#{art}" class="cat-card cat-foto"><span class="cat-bild"><picture>{quelle}<img src="/assets/img/{bild}.jpg" alt=""></picture></span>'
                   f'<div class="cat-zeile"><div><div class="cat-label">{esc(name)}</div><div class="cat-count">{zeile(g)}</div></div>'
                   '<span class="cat-arrow" aria-hidden="true">↓</span></div></a>')
    return ('<nav class="sortiment" aria-label="Zur Kategorie springen">\n<div class="cat-raster">\n' + '\n'.join(aus)
            + '\n</div>\n<p class="bild-hinweis">Symbolbilder, mit KI erzeugt.</p>\n</nav>')


def kopf(art, g):
    """Die Überschrift einer Gruppe. Sie steht als eigene Zeile im Kartenraster, damit der Filter sie mit ausblenden kann."""
    name, _, satz = GRUPPEN[art]
    return (f'<div class="pf-gruppe" data-gruppe="{art}">\n<h2 id="{art}">{esc(name)} <span class="hub-zahl">{modelle(len(g))}</span></h2>\n'
            f'<p>{satz.replace("{empfehlung}", _empfehlung(g)).replace("{ende}", _ende(g))}</p>\n</div>')


def liste(produkte, bestenliste):
    """Alle Karten, je Gruppe unter ihrer Überschrift."""
    teile = []
    for art, g in gruppiert(produkte, bestenliste):
        marken = _schilder(art, g, bestenliste)
        teile += [kopf(art, g)] + [karte(p, 'h3', schild=marken.get(text(p, 'slug'), '')) for p in g]
    return '\n'.join(teile)


def setze_kacheln(html, produkte, bestenliste):
    if len(KACHELN.findall(html)) != 1:
        raise SystemExit(f'FEHLER: {SEITE} hat {len(KACHELN.findall(html))} Kachelreihen statt genau einer')
    return KACHELN.sub(lambda _: kacheln(produkte, bestenliste), html)


# ---------------------------------------------------------------- Prüfen
_KOPF = re.compile(r'<div class="pf-gruppe" data-gruppe="([\w-]+)">\s*<h2 id="([\w-]+)">[^<]*<span class="hub-zahl">(\d+) Modelle?</span></h2>(.*?)</div>', re.S)
_KACHEL = re.compile(r'<a href="#([\w-]+)" class="cat-card cat-foto">.*?<div class="cat-count">(\d+) Modelle?(?: (?:ab|für) ([\d.,]+)&nbsp;€)?</div>', re.S)


def _preis(p):
    zahl = re.search(r'\d+(?:,\d+)?', text(p, 'price'))
    return float(zahl.group(0).replace(',', '.')) if zahl else None


def _weg_befunde(datei, art, satz, nach_slug):
    """Führen die Wege im Satz über einer Gruppe zu Seiten mit genau diesen Produkten? Die Controller brauchen dazu ihre Bestenliste, denn nach
    ihr richtet sich die Folge."""
    wege = re.findall(r'<a href="/([^"#?]+)', satz)
    if not wege or art == 'controller' and not listenplaetze(satz):
        yield f'{datei}: Von der Gruppe „{art}" führt kein Weg zu ihrer {"Bestenliste" if art == "controller" else "Übersicht"}'
    for weg in wege:
        try:
            with open(f'{weg.strip("/")}/index.html', encoding='utf-8') as f:
                da = {_art(nach_slug[s]) for s, *_ in karten(re.sub(r'<!--.*?-->', ' ', f.read(), flags=re.S)) if s in nach_slug}
        except OSError:
            da = set()
        if da != {art}:
            yield f'{datei}: Der Weg von der Gruppe „{art}" nach /{weg} endet bei {", ".join(sorted(map(str, da))) or "einer Seite ohne Karten"}'


def _folge_befunde(datei, satz, controller):
    """Stimmt der Satz über den Controllern? Dass alles Lieferbare und Empfohlene vorn steht, prüft befunde() bei jeder Gruppe."""
    paar = falsch_sortiert([p for p in controller if kaufbar(p)], listenplaetze(satz) or [])
    if paar:
        yield (f'{datei}: {text(paar[0], "slug")} steht vor {text(paar[1], "slug")}. Der Satz darüber sagt: zuerst die Plätze der Bestenliste, '
               'dann nach Sternen')
    for was, da in ENDE.items():
        betrifft = [text(p, 'slug') for p in controller if da(p)]
        if (was in satz) != bool(betrifft):
            yield f'{datei}: Ganz unten bei den Controllern stehen {betrifft or "keine"}, zu denen „{was}" passt. Der Satz darüber sagt es anders'


def _art(p):
    """Von Hand noch einmal und nicht über gruppe(): Sonst bestätigt der Generator sich selbst."""
    return 'controller' if p.get('type') == 'controller' else p.get('platform')


def befunde(datei, html, nach_slug):
    """Stimmen Kacheln, Gruppen, Folge und Empfehlung? Liest die fertige Seite und ordnet die Produkte selbst zu, ohne gruppiert() zu fragen."""
    if datei != SEITE:
        return
    koepfe = list(_KOPF.finditer(html))
    ueberschriften = html.count('class="pf-gruppe"')
    if not koepfe or len(koepfe) != ueberschriften:
        yield f'{datei}: {ueberschriften} Gruppen, davon {len(koepfe)} mit lesbarer Überschrift und Zahl'
        return
    if any(a < koepfe[0].start() for _s, a, *_ in karten(html)):
        yield f'{datei}: Vor der ersten Überschrift steht schon eine Karte'
    gezaehlt, guenstig = {}, {}
    for i, k in enumerate(koepfe):
        art, anker, zahl, rest = k.groups()
        if anker != art:
            yield f'{datei}: Die Gruppe „{art}" hat den Anker #{anker}, die Kachel springt ins Leere'
        teil = html[k.end():koepfe[i + 1].start() if i + 1 < len(koepfe) else len(html)]
        produkte = [(nach_slug[s], markup) for s, _a, _e, markup in karten(teil) if s in nach_slug]
        gezaehlt[art] = len(produkte)
        if int(zahl) != len(produkte):
            yield f'{datei}: Die Gruppe „{art}" nennt {zahl} Modelle und zeigt {len(produkte)}'
        for p, _ in produkte:
            if _art(p) != art:
                yield f'{datei}: {text(p, "slug")} steht unter „{art}", das Modell gehört unter „{_art(p)}"'
        oben = [j for j, (_p, markup) in enumerate(produkte) if 'badge-top' in markup]
        gut = [j for j, (p, _) in enumerate(produkte) if kaufbar(p)]
        if oben != gut[:1] or gut != list(range(len(gut))):
            yield (f'{datei}: In der Gruppe „{art}" steht unsere Empfehlung nicht vorn. Schild auf Platz {[j + 1 for j in oben] or "keinem"}, '
                   f'lieferbar und empfohlen sind die Plätze {[j + 1 for j in gut]}')
        einer = re.search(r'Von den (\w+) Modellen empfehlen wir nur eins', rest)
        empfohlen = sum(empfehlbar(p) for p, _ in produkte)
        if bool(einer) != (empfohlen == 1 and len(produkte) > 1) or einer and einer.group(1) != zw(len(produkte)):
            yield f'{datei}: In der Gruppe „{art}" sind {empfohlen} von {len(produkte)} empfehlenswert, der Satz darüber sagt etwas anderes'
        yield from _weg_befunde(datei, art, rest, nach_slug)
        if art == 'controller':
            yield from _folge_befunde(datei, rest, [p for p, _ in produkte])
        preise = [_preis(p) for p, _ in produkte if kaufbar(p) and _preis(p) is not None]
        guenstig[art] = f'{min(preise):g}' if preise else ''
    gefunden = _KACHEL.findall(html)
    if [(art, int(n)) for art, n, _ in gefunden] != list(gezaehlt.items()):
        yield f'{datei}: Die Kacheln nennen {[k[:2] for k in gefunden]}, die Gruppen darunter {gezaehlt}'
    for art, _, preis in gefunden:
        if preis != guenstig.get(art, ''):
            yield f'{datei}: Die Kachel „{art}" nennt {preis or "keinen Preis"}, das günstigste empfohlene Modell kostet {guenstig.get(art) or "nichts"}'
    knopf = re.search(r'<a class="btn-amazon"', html)
    davor = re.sub(r'<(script|style)\b.*?</\1>', ' ', html[html.find('<main'):knopf.start() if knopf else len(html)], flags=re.S)
    woerter = len(re.findall(r'[^\W\d_]{2,}', unescape(re.sub(r'<[^>]+>', ' ', davor))))
    if woerter > HOECHSTENS:
        yield f'{datei}: Vor dem ersten Kaufknopf stehen {woerter} Wörter, höchstens {HOECHSTENS} sind erlaubt (P-28)'


def skript_befunde(js, html):
    """Steht alles auf der Seite, wonach produkte.js fragt? Beim ersten fehlenden Element bricht es ab, dann filtert und sortiert nichts mehr.

    Eine Funktion wie buildChips('chipsBrand', …) reicht ihren ersten Wert an getElementById weiter. Dann zählt der Wert im Aufruf."""
    helfer = {name: rumpf.count(f'getElementById({erster})') for name, erster, rumpf in re.findall(r'function (\w+)\((\w+)[^)]*\)\s*\{([^}]*)', js)
              if f'getElementById({erster})' in rumpf}
    if len(re.findall(r'getElementById\((?![\'"])', js)) != sum(helfer.values()):
        yield (f'{SEITE}: produkte.js reicht einen Namen an getElementById weiter, den diese Prüfung nicht liest. Als „function name(id, …)" schreiben, '
               'dann zählt der Wert im Aufruf')
    for i in sorted({name for _, name in re.findall(rf"(?:{'|'.join(['getElementById', *helfer])})\(\s*(['\"])([\w-]+)\1", js)}):
        if len(re.findall(rf'\bid="{re.escape(i)}"', html)) != 1:
            yield f'{SEITE}: produkte.js braucht genau ein Element mit id="{i}"'
    fragt = {k for _, auswahl in re.findall(r"querySelector(?:All)?\(\s*(['\"])((?:(?!\1).)+)\1\s*\)", js) for k in re.findall(r'\.([\w-]+)', auswahl)}
    da = ({k for klassen in re.findall(r'\bclass="([^"]+)"', html) for k in klassen.split()}
          | {k for _, k in re.findall(r"className = (['\"])([\w-]+)\1", js)})
    for k in sorted(fragt - da):
        yield f'{SEITE}: produkte.js sucht nach der Klasse „{k}", die gibt es dort nicht'

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Die Controller einer Übersicht nach Anschluss: unsere erste Wahl, Kacheln zum Springen, darunter die Gruppen (23.12.2026).

Vorher standen auf /controller/android/ 26 Karten untereinander, in der Folge der Datei und ohne eine Zwischenüberschrift. Auf dem
Handy waren das 17.000 Pixel. Die Frage, die vor jeder anderen kommt (stecken oder koppeln, und am iPhone: welches Modell), musste
man sich aus den Karten selbst zusammensuchen.

Die Gruppe folgt aus den Merkmalen `Verb.` und `Am Handy` im Datenkern (produktdaten.anschluss()), die Folge aus produktkarte.reihenfolge(). Von Hand stehen hier nur die Texte
zu den Gruppen und die Zeichnungen. Gebaut wird von gen_hubs.py.
"""
import re
from html import unescape

from fotokarte import esc, foto, voller_name, ziel
from kompat import laeuft_mit
from produktdaten import anschluss, anzahl_text, bewertung, preis_zahl, spec, spec_paare, sterne_text, text
from produktkarte import KAUFEN, karte, karten, kaufbar, reihenfolge
from testlage import hinweis

FOLGE = ('usb-c', 'lightning', 'beides', 'bluetooth', 'kabel')


# ---------------------------------------------------------------- Texte
# Je Übersicht und Gruppe: (Kachel, Zeile unter der Kachel, Überschrift, Satz). `{n}` ist die Zahl der Modelle.
_STROM = 'Der Stecker sitzt im Griff: Handy einspannen, losspielen. Du musst nichts koppeln, und der Controller holt sich den Strom aus dem Handy.'
_FUNK = 'Kein Stecker am Handy, dafür koppelst du einmal, und der Controller braucht einen geladenen Akku.'
_BEIDES = 'Diese Modelle steckst du per USB-C an oder koppelst sie per Bluetooth.'
_KABEL = 'Eine Halterung hat dieses Gamepad nicht, das Handy steht daneben. Dafür läuft es auch am PC.'
TEXTE = {
    'android': {
        'usb-c': ('USB-C', 'einstecken, nichts koppeln', 'Einstecken und losspielen: USB-C', _STROM),
        'beides': ('Beides', 'Bluetooth und USB-C', 'Beides in einem: Bluetooth und USB-C', _BEIDES),
        'bluetooth': ('Bluetooth', 'koppeln, ohne Stecker', 'Ohne Stecker: Bluetooth', _FUNK),
        'kabel': ('Gamepad am Kabel', 'ohne Handy-Halterung', 'Klassisches Gamepad am Kabel', _KABEL),
    },
    'ios': {
        'usb-c': ('iPhone 15 und neuer', 'USB-C, einstecken', 'iPhone 15 und neuer: USB-C', _STROM),   # Ausnahme: AUSNAHME
        'lightning': ('iPhone 14 und älter', 'Lightning, einstecken', 'iPhone 14 und älter: Lightning',
                      'Mit Lightning-Stecker haben wir {n} im Sortiment. Für ältere iPhones passen auch die Bluetooth-Modelle weiter unten.'),
        'beides': ('Beides', 'Bluetooth und USB-C', 'Beides in einem: Bluetooth und USB-C', _BEIDES),
        'bluetooth': ('Jedes iPhone', 'Bluetooth, koppeln', 'Für alte und neue iPhones: Bluetooth',
                      _FUNK + ' Der Anschluss deines iPhones spielt keine Rolle.'),
    },
    'universal': {
        'usb-c': ('USB-C', 'Android und iPhone ab 15', 'Einstecken und losspielen: USB-C', _STROM + ' Am iPhone geht das ab dem Modell 15.'),
        'beides': ('Beides', 'Bluetooth und USB-C', 'Beides in einem: Bluetooth und USB-C', _BEIDES),
        'bluetooth': ('Bluetooth', 'auch für ältere iPhones', 'Ohne Stecker: Bluetooth', _FUNK),
        'kabel': ('Gamepad am Kabel', 'Android und PC', 'Klassisches Gamepad am Kabel', _KABEL),
    },
}


# Unter dem Satz einer Gruppe, mit Link. Das Duo hat USB-C, aber aufgeklappt an der langen Unterkante (scripts/iphone.py).
AUSNAHME = {('ios', 'usb-c'): '<p class="hub-ausnahme"><strong>iPhone Duo?</strong> Aufgeklappt und quer trifft der Stecker den Anschluss nicht. '
                              '<a href="/blog/controller-iphone-duo/">Was stattdessen geht</a></p>',
            ('ios', 'bluetooth'): '<p class="hub-ausnahme"><strong>iPhone Duo?</strong> Nicht jede Klemme taugt für ein faltbares Handy. '
                                  '<a href="/blog/controller-iphone-duo/#kaufen">Diese kommen infrage</a></p>'}


def _feste_stecker(gruppe):
    """Bluetooth-Modelle mit festem USB-C-Stecker im Rahmen: Da entscheidet doch das iPhone."""
    return [p for p in gruppe if str(spec(p, 'iPhone') or '').strip() == '15+']


def _satz(plattform, art, gruppe):
    satz = TEXTE[plattform][art][3].replace('{n}', 'ein Modell' if len(gruppe) == 1 else modelle(len(gruppe)))
    fest = _feste_stecker(gruppe) if art == 'beides' and plattform != 'android' else []
    if fest:
        namen = ' und '.join(f"{text(p, 'brand')} {text(p, 'name')}" for p in fest)
        satz += (f' Beim {namen} sitzt der Stecker fest im Rahmen, er passt deshalb erst ab dem iPhone 15.' if len(fest) == 1
                 else f' Bei {namen} sitzt der Stecker fest im Rahmen, sie passen deshalb erst ab dem iPhone 15.')
    return satz


# ---------------------------------------------------------------- Zeichnungen (eigene, 120 × 84)
_GRIFFE = ('<rect x="6" y="22" width="28" height="54" rx="12" fill="#0a6ed1"/><rect x="86" y="22" width="28" height="54" rx="12" fill="#0a6ed1"/>'
           '<circle cx="19" cy="39" r="6" fill="#0b2540"/><circle cx="19" cy="60" r="4" fill="#cfe3f7"/>'
           '<circle cx="101" cy="60" r="6" fill="#0b2540"/><circle cx="101" cy="39" r="4" fill="#cfe3f7"/>')
_HANDY = '<rect x="30" y="28" width="60" height="42" rx="6" fill="#0b2540"/><rect x="35" y="32" width="50" height="34" rx="3" fill="#cfe3f7"/>'
_STECKER = '<rect x="79" y="43" width="13" height="12" rx="3" fill="#f59e0b"/><path d="M72 49h7" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>'
_WELLEN = ('<g fill="none" stroke="#0a6ed1" stroke-width="4" stroke-linecap="round"><path d="M50 20a14 14 0 0 1 20 0"/>'
           '<path d="M42 11a26 26 0 0 1 36 0"/></g>')
_BILD = {
    'usb-c': _GRIFFE + _HANDY + _STECKER,
    'lightning': _GRIFFE + _HANDY + _STECKER + '<circle cx="42" cy="49" r="4" fill="none" stroke="#0b2540" stroke-width="2"/>',
    'beides': _GRIFFE + _HANDY + _STECKER + _WELLEN,
    'bluetooth': _GRIFFE + _HANDY + _WELLEN,
    'kabel': ('<rect x="80" y="10" width="30" height="54" rx="6" fill="#0b2540"/><rect x="84" y="16" width="22" height="42" rx="3" fill="#cfe3f7"/>'
              '<path d="M52 44c0-22 43-8 43 20" fill="none" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>'
              '<path d="M22 44h34c12 0 18 32 9 34-7 1-9-12-15-12H28c-6 0-8 13-15 12-9-2-3-34 9-34z" fill="#0a6ed1"/>'
              '<circle cx="27" cy="55" r="5" fill="#0b2540"/><circle cx="51" cy="55" r="5" fill="#0b2540"/>'),
}


def bild(art):
    return f'<svg viewBox="0 0 120 84" aria-hidden="true">{_BILD[art]}</svg>'


# ---------------------------------------------------------------- Bauen
def gruppen(produkte, bestenliste):
    """[(Art, Karten in Folge)] für alle Gruppen, in denen etwas steht."""
    ohne = [text(p, 'slug') for p in produkte if not anschluss(p)]
    if ohne:
        raise SystemExit(f'FEHLER: Ohne lesbares Merkmal „Verb." lässt sich {", ".join(ohne)} keiner Gruppe zuordnen')
    aus = [(art, reihenfolge([p for p in produkte if anschluss(p) == art], bestenliste)) for art in FOLGE]
    return [(art, g) for art, g in aus if g]


def schild(p, bestenliste):
    """Der Platz aus der Bestenliste. Platz 1 ist unsere erste Wahl."""
    slug = text(p, 'slug')
    if slug not in bestenliste:
        return ''
    platz = bestenliste.index(slug) + 1
    return ('<span class="pcard-badge badge-top">Unsere erste Wahl</span>' if platz == 1
            else f'<span class="pcard-badge">Platz {platz}</span>')


def erste_wahl(produkte, bestenliste):
    """Das oberste Modell der Bestenliste, das es gerade gibt."""
    nach = {text(p, 'slug'): p for p in produkte}
    return next((nach[slug] for slug in bestenliste if slug in nach and kaufbar(nach[slug])), None)


def wahl_streifen(p, bestenliste):
    """Eine Zeile mit Foto und Kaufknopf über den Kacheln. Am Handy liegt die erste Karte sonst 1.300 Pixel tief."""
    name = 'Unsere erste Wahl' if bestenliste[:1] == [text(p, 'slug')] else 'Unsere Empfehlung'
    wert, anzahl = bewertung(p)
    return (f'<aside class="hub-wahl" aria-label="{name}">\n<span class="duell-bild" aria-hidden="true">{foto(p, True)}</span>\n'
            f'<div><b>{name}</b><a href="{esc(ziel(p))}">{esc(voller_name(p))}</a>'
            f'<span>Läuft mit {esc(laeuft_mit(p))} · {sterne_text(wert)} Sterne ({anzahl_text(anzahl)})</span></div>\n'
            f'<div class="hub-wahl-kauf"><div class="price">{esc(text(p, "price"))}</div><a class="btn-amazon" data-asin="{esc(text(p, "asin"))}" '
            f'data-product="{esc(text(p, "slug"))}" href="#">{KAUFEN}</a><div class="hub-wahl-affi">Affiliate-Link</div></div>\n</aside>')


def modelle(n):
    return '1 Modell' if n == 1 else f'{n} Modelle'


def zeile(gruppe):
    """Die Zahl auf der Kachel: „10 Modelle ab 36 €". Der Preis gilt für das günstigste, das wir empfehlen und das lieferbar ist."""
    preise = [preis_zahl(p) for p in gruppe if kaufbar(p) and preis_zahl(p) is not None]
    if not preise:
        return modelle(len(gruppe))
    return f'{modelle(len(gruppe))}{" für" if len(gruppe) == 1 else " ab"} {min(preise):g}&nbsp;€'


def _namen(produkte):
    return ', '.join(voller_name(p) for p in produkte)


def _karten(gruppe, bestenliste):
    return '\n'.join(karte(p, 'h3', 'featured' if bestenliste[:1] == [text(p, 'slug')] else '', schild(p, bestenliste)) for p in gruppe)


def html(plattform, produkte, bestenliste, listenseite):
    """Kacheln, Sortierregel und Gruppen. `bestenliste` sind die Slugs in Folge, `listenseite` ihre Adresse."""
    alle = gruppen(produkte, bestenliste)
    texte = TEXTE[plattform]
    fehlt = [art for art, _ in alle if art not in texte]
    if fehlt:
        raise SystemExit(f'FEHLER: Für die Gruppe {", ".join(fehlt)} gibt es in anschluss.py keinen Text zu "{plattform}"')
    kacheln = '\n'.join(
        f'  <a href="#{art}">{bild(art)}<strong>{esc(texte[art][0])}</strong><span>{esc(texte[art][1])}</span><b>{zeile(g)}</b></a>'
        for art, g in alle)
    regel = (f'<strong id="hubCount">{modelle(len(produkte))}</strong>. Zuerst kommen die Plätze unserer '
             f'<a href="{esc(listenseite)}">Bestenliste</a>, dann geht es nach Sternen.')
    wahl = erste_wahl(produkte, bestenliste)
    teile = [wahl_streifen(wahl, bestenliste)] if wahl else []
    teile += [f'<nav class="wahl-kacheln klein" aria-label="Nach Anschluss springen">\n{kacheln}\n</nav>', f'<p class="hub-regel">{regel}</p>']
    for art, g in alle:
        vorn = [p for p in g if kaufbar(p)] or g
        hinten = [p for p in g if p not in vorn]
        rest = (f'\n<details class="hub-rest"><summary>Nicht regulär lieferbar oder keine Empfehlung: <strong>{esc(_namen(hinten))}'
                f'</strong></summary>\n<div class="grid-auto">\n{_karten(hinten, bestenliste)}\n</div>\n</details>' if hinten else '')
        teile.append(f'<section class="hub-gruppe" aria-labelledby="{art}">\n<h2 id="{art}">{esc(texte[art][2])} '
                     f'<span class="hub-zahl">{modelle(len(g))}</span></h2>\n<p>{esc(_satz(plattform, art, g))}</p>{AUSNAHME.get((plattform, art), "")}{hinweis(*vorn)}\n'
                     f'<div class="grid-auto">\n{_karten(vorn, bestenliste)}\n</div>{rest}\n</section>')
    return '\n'.join(teile)


# ---------------------------------------------------------------- Prüfen
SEITEN = ('controller/ios/index.html', 'controller/android/index.html', 'controller/universal/index.html')
# Das Kabel ist bei ihnen nur für PC und Konsole. Fällt das Feld `Am Handy` weg, stehen sie still wieder unter „Beides".
# Beleg: brain/03-research/raw/amazon/2026-12-22-controller-gegen-listing.md, Abschnitt „Kabel nur für PC und Konsole"
NUR_FUNK_AM_HANDY = ('marsgaming-mgp-bt2', 'marsgaming-mgpx')


def datenkern_befunde(produkte):
    """`Am Handy` sagt, welcher Teil von `Verb.` am Handy gilt. Es darf nichts nennen, was dort nicht steht."""
    for p in produkte:
        werte = dict(spec_paare(p))
        if text(p, 'slug') in NUR_FUNK_AM_HANDY and werte.get('Am Handy') != 'Bluetooth':
            yield f'{text(p, "slug")}: Das Merkmal „Am Handy: Bluetooth" fehlt. Per Kabel läuft das Modell laut Listing nur an PC und Konsole'
        if 'Am Handy' not in werte:
            continue
        am_handy = werte['Am Handy']
        kurz = {'Bluetooth': ('BT', 'Bluetooth'), 'USB-C': ('USB-C',)}.get(am_handy)
        verb = werte.get('Verb.', '')
        if not kurz:
            yield f'{text(p, "slug")}: „Am Handy" ist „Bluetooth" oder „USB-C", nicht „{am_handy}"'
        elif not any(k in verb for k in kurz):
            yield f'{text(p, "slug")}: „Am Handy: {am_handy}" passt nicht zu „Verb.: {verb}"'


def listenplaetze(satz):
    """Die Slugs der Bestenliste, auf die der Satz mit der Sortierregel verlinkt, in ihrer Folge. None: Die Liste ist nicht zu finden."""
    link = re.search(r'<a href="/([^"#?]+)">Bestenliste</a>', satz)
    try:
        with open(f'{link.group(1).strip("/")}/index.html', encoding='utf-8') as f:
            return [slug for slug, *_ in karten(f.read())]
    except (AttributeError, OSError):
        return None


def falsch_sortiert(offen, plaetze):
    """Das erste Paar Nachbarn, das der Regel über den Karten widerspricht: zuerst die Plätze der Liste, dann nach Sternen."""
    def rang(p):
        slug = text(p, 'slug')
        wert, anzahl = bewertung(p)
        return (0, plaetze.index(slug), 0) if slug in plaetze else (1, -(wert or 0), -(anzahl or 0))
    return next(((a, b) for a, b in zip(offen, offen[1:]) if rang(a) > rang(b)), None)


def _wahl_befunde(datei, html, plaetze):
    """Der Streifen oben zeigt das oberste Modell der Bestenliste, das es gibt, mit dessen Werten."""
    soll = next((p for p in plaetze if kaufbar(p)), None)
    streifen = re.findall(r'<aside class="hub-wahl"[^>]*>(.*?)</aside>', html, re.S)
    if len(streifen) != (1 if soll else 0):
        yield f'{datei}: Der Streifen mit unserer ersten Wahl steht {len(streifen)}-mal da, erwartet {1 if soll else 0}'
    for s in streifen if soll else []:
        wert, anzahl = bewertung(soll)
        lesbar = re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', s)))
        eigen = re.search(r'/images/I/([^"._]+)', text(soll, 'img'))
        slug = re.search(r'\bdata-product="([^"]*)"', s)
        if not slug or slug.group(1) != text(soll, 'slug'):
            yield f'{datei}: Der Streifen oben zeigt {slug.group(1) if slug else "kein Modell"}. Das oberste lieferbare der Bestenliste ist {text(soll, "slug")}'
            continue
        for was, da in (('der Name', voller_name(soll) in lesbar), ('der Preis', f' {text(soll, "price")} ' in lesbar.replace('\xa0', ' ')),
                        ('die Bewertung', re.search(rf'(?<![\d,]){re.escape(sterne_text(wert))} Sterne \({re.escape(anzahl_text(anzahl))}\)', lesbar)),
                        ('„Läuft mit"', f'Läuft mit {laeuft_mit(soll)} ·' in lesbar), ('das Foto', eigen and f'/images/I/{eigen.group(1)}.' in s),
                        ('der Weg zum Test', f'href="{text(soll, "detail")}"' in s), ('der Knopf', '>Kaufen →</a>' in s)):
            if not da:
                yield f'{datei}: Am Streifen mit unserer ersten Wahl stimmt {was} nicht ({text(soll, "slug")})'
        if ('erste Wahl' in lesbar) != (soll is plaetze[0]):
            yield f'{datei}: „Unsere erste Wahl" ist Platz 1 der Bestenliste, der Streifen sagt etwas anderes'


def _gruppe_der_karte(markup):
    """Die Gruppe nach dem Anschluss, der auf der fertigen Karte steht. Von Hand noch einmal und nicht über anschluss(): Sonst bestätigt
    die Prüfung deren Fehler, und ein Lightning-Modell steht unter „iPhone 15 und neuer", ohne dass es jemand merkt."""
    chips = {unescape(k).strip(): unescape(v).strip() for k, v in re.findall(r'<span class="k">([^<]*)</span>\s*([^<]*)</span>', markup)}
    an = chips.get('Am Handy per') or chips.get('Anschluss', '')
    if re.search(r'\bBT\b|Bluetooth', an):
        return 'beides' if 'USB-C' in an else 'bluetooth'
    return next((art for wort, art in (('Lightning', 'lightning'), ('kabelgebunden', 'kabel'), ('USB-C', 'usb-c')) if wort in an), '')


def befunde(datei, html, nach_slug):
    """Stimmen Gruppe, Zahl und Folge auf der fertigen Übersicht? Liest die Seite, nicht den Generator."""
    if datei not in SEITEN:
        return
    regel = re.search(r'<p class="hub-regel">.*?</p>', html, re.S)
    plaetze = listenplaetze(regel.group(0)) if regel else None
    if not plaetze:
        yield f'{datei}: Die Sortierregel über den Karten verlinkt keine Bestenliste mit Karten'
    yield from _wahl_befunde(datei, html, [nach_slug[s] for s in plaetze or [] if s in nach_slug])
    gezaehlt, guenstig = {}, {}
    for g in re.findall(r'<section class="hub-gruppe"[^>]*>(.*?)</section>', html, re.S):
        kopf = re.search(r'<h2 id="([^"]+)">[^<]*<span class="hub-zahl">(\d+) Modelle?</span>', g)
        if not kopf:
            yield f'{datei}: Eine Gruppe hat keine Überschrift mit Zahl'
            continue
        art, produkte = kopf.group(1), [nach_slug[slug] for slug, *_ in karten(g) if slug in nach_slug]
        gezaehlt[art] = len(produkte)
        if int(kopf.group(2)) != len(produkte):
            yield f'{datei}: Die Gruppe „{art}" nennt {kopf.group(2)} Modelle und zeigt {len(produkte)}'
        for slug, _a, _e, k in karten(g):
            if slug in nach_slug and _gruppe_der_karte(k) != art:
                yield f'{datei}: {slug} steht unter „{art}", nach dem Anschluss auf der Karte gehört das Modell unter „{_gruppe_der_karte(k)}"'
        offen, _, zu = g.partition('<details class="hub-rest">')
        offen, zu = ([nach_slug[slug] for slug, *_ in karten(teil) if slug in nach_slug] for teil in (offen, zu))
        for p in offen if any(map(kaufbar, produkte)) else []:
            if not kaufbar(p):
                yield f'{datei}: {text(p, "slug")} steht offen in der Gruppe „{art}", ist aber nicht regulär lieferbar oder keine Empfehlung'
        paar = falsch_sortiert(offen, plaetze or [])
        if paar and plaetze:
            yield (f'{datei}: In der Gruppe „{art}" steht {text(paar[0], "slug")} vor {text(paar[1], "slug")}. Die Seite sagt: '
                   'zuerst die Plätze der Bestenliste, dann nach Sternen')
        for p in zu:
            if kaufbar(p):
                yield f'{datei}: {text(p, "slug")} ist lieferbar und empfohlen, steht in der Gruppe „{art}" aber eingeklappt'
        preise = [preis_zahl(p) for p in produkte if kaufbar(p) and preis_zahl(p) is not None]
        guenstig[art] = f'{min(preise):g}' if preise else ''
    kacheln = re.findall(r'<a href="#([\w-]+)"><svg.*?<b>(\d+) Modelle?(?: (?:ab|für) ([\d.,]+)&nbsp;€)?</b></a>', html, re.S)
    if not gezaehlt or {art: int(n) for art, n, _ in kacheln} != gezaehlt:
        yield f'{datei}: Die Kacheln nennen {[k[:2] for k in kacheln]}, die Gruppen darunter {gezaehlt}'
    for art, _, preis in kacheln:
        if preis != guenstig.get(art, ''):
            yield f'{datei}: Die Kachel „{art}" nennt {preis or "keinen Preis"}, das günstigste lieferbare Modell kostet {guenstig.get(art) or "nichts"}'

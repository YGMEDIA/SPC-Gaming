#!/usr/bin/env python3
"""Preis und Knopf im ersten Bild jeder Produktseite: das Foto und die Knöpfe der Kaufbox, dazu die Leiste am Handy.

Warum es das gibt: Am 23.12.2026 lag der einzige Kaufknopf der 42 Produktseiten am Handy (375 px) im Median gut 5.300 Pixel tief,
das sind acht Bildschirme. Am Rechner (1280 × 800) stand er auf keiner Seite ganz im ersten Bild.

Der Aufbau, für alle Produktseiten und alle Altmodelle gleich (Stile in style.css, Pattern P-26):
  <main class="produkt">  Kopf, dann die Kaufbox (<aside class="sticky-cta">), dann der Inhalt, zuletzt die Leiste.
  Breit steht die Box rechts neben Kopf und Text und läuft mit, die Leiste gibt es dort nicht. Schmal steht die Box mit Foto und Preis
  unter der Überschrift, und die Leiste mit dem Knopf bleibt vom ersten Bild an am unteren Rand. Das macht allein CSS. Ohne Kaufempfehlung
  nennt die Leiste statt des Preises den Grund, der Preis folgt dann in der Box.

Wohin der Knopf führt (§A5, §A6):
  regulär lieferbar und ab 3,8 Sternen   zu Amazon, „Kaufen →"
  sonst                                  zu den ähnlichen Modellen weiter unten. Zu Amazon führt dann nur der zweite Knopf
  Altmodell ohne Angebot                 zur Seite der besten Alternative

Geprüft wird die fertige Seite (befunde(), aufgerufen von verify.py). Was das nicht sieht: ob die Box im Browser wirklich im ersten Bild
steht. Das misst nur ein Browser, gemessene Werte stehen im Protokoll vom 23.12.2026."""
import html as _html
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from css_kaskade import WEG, _trenne, gruppe, regeln          # noqa: E402
from fotokarte import esc, satz, sterne, voller_name, ziel          # noqa: E402
from produktdaten import (A6_SCHWELLE, anzahl_text, bewertung, bild_in, sterne_text, stock, stock_label, symbol, text)      # noqa: E402
from produktkarte import empfehlbar, kaufbar, knopf          # noqa: E402
from stil_pruefung import glieder          # noqa: E402

ZU_DEN_ANDEREN = '#aehnliche'
KANTE_BOX, KANTE_LEISTE = 800, 160
MARKER = 'KAUFLEISTE'
BLOCK = re.compile(rf'[ \t]*<!-- {MARKER}:START -->.*?<!-- {MARKER}:END -->\n?', re.S)
TEIL = re.compile(r'<!-- KAUFTEIL:START -->.*?<!-- KAUFTEIL:END -->', re.S)
FOTO = re.compile(r'<img\b[^>]*\bclass="cta-photo[^>]*>')
# Fotos, auf denen das Gerät quer liegt und oben und unten viel Weiß bleibt. Die Box zeigt sie im Format 16:10 über die volle Breite,
# alle anderen ganz. Angesehen am 23.12.2026. Schlüssel ist das Bild, nicht das Modell: Ein neues Foto wird wieder ganz gezeigt.
BREIT = {
    '51RjZhyb4OL', '51VzphsdqGL', '51iuRzRtbBL', '61FUXjnhfXL', '61WGrvXwEWL', '61YY8sb3-DL', '61apnh41faL', '61jeqWowRFL', '71JsC-tarML',
    '71Kzf8sbyEL', '71LVpM24TaL', '71j7Tl+PYhL', '71lMl0hSizL', '71oJVM3GuOL', '71yA+vwPpaL',
}


def bild_id(adresse):
    """„61FUXjnhfXL" aus der Adresse eines Amazon-Bilds, sonst ''."""
    m = re.search(r'/images/I/([^./]+)\.', str(adresse))
    return m.group(1) if m else ''


def foto(p, alt):
    """Das große Foto der Box. Ohne `loading="lazy"`: Es steht am Rechner und am hochkant gehaltenen Handy im ersten Bild."""
    bild = bild_in(p, KANTE_BOX)
    if not bild:
        return ''
    return (f'<img class="cta-photo{" breit" if bild_id(bild) in BREIT else ""}" src="{esc(bild)}" alt="{esc(alt)}" '
            f'decoding="async" fetchpriority="high" onerror="this.remove()">')


def _amazon(p, klasse):
    return (f'<a class="btn {klasse}" data-asin="{esc(text(p, "asin"))}" data-product="{esc(text(p, "slug"))}" href="#">'
            f'{knopf(p)}</a>')


def wertung(p):
    """Wert und Anzahl der Amazon-Bewertungen. Die Anzahl ist ein eigenes Signal und kein Kleingedrucktes (Maßnahme B8)."""
    wert, anzahl = bewertung(p)
    if wert is None:
        return ''
    voll = max(0, min(5, round(wert)))
    return (f'<div class="rating-badge"><div><div class="rb-num">{sterne_text(wert)}</div><div class="rb-label">von 5</div></div>'
            f'<div><div class="stars" aria-label="{sterne_text(wert)} von 5 Sternen">{"★" * voll}{"☆" * (5 - voll)}</div>'
            f'<div class="rb-count">{anzahl_text(anzahl)} {"Bewertung" if anzahl == 1 else "Bewertungen"} bei Amazon</div></div></div>')


def unterteil(p, andere=True, extra='', mit_wertung=True):
    """Alles unter dem Preis: Knöpfe, Hinweis, Bewertung. `andere`: Die Seite hat weiter unten einen Block mit ähnlichen Modellen.
    `extra`: ein weiterer Knopf. `mit_wertung`: Vier Testseiten zeigen stattdessen unsere eigene Note."""
    if kaufbar(p) or not andere:
        teile = [_amazon(p, 'btn-primary')]
    else:
        teile = [f'<a class="btn btn-primary" href="{ZU_DEN_ANDEREN}">Alternativen ansehen ↓</a>', _amazon(p, 'btn-secondary')]
    teile += [extra, '<p class="cta-note">Affiliate-Link · Preis auf Amazon.de prüfen · keine Zusatzkosten für dich</p>',
              wertung(p) if mit_wertung else '']
    innen = '\n'.join(t for t in teile if t)
    return f'<!-- KAUFTEIL:START -->\n{innen}\n<!-- KAUFTEIL:END -->'


def _leiste(zeilen, link, p=None):
    """`p`: Wen das kleine Foto zeigt. Ohne Kauf-Empfehlung steht keins da, der Platz gehört dann der Begründung."""
    foto_ = ''
    if p is not None:
        bild = bild_in(p, KANTE_LEISTE)
        zeichen = f'<span class="karten-zeichen">{symbol(p)}</span>'
        if bild:
            zeichen = f'<img class="karten-foto" src="{esc(bild)}" alt="" loading="lazy" decoding="async" onerror="this.remove()">{zeichen}'
        foto_ = f'<span class="kl-foto" aria-hidden="true">{zeichen}</span>\n'
    return f'<!-- {MARKER}:START -->\n<div class="kauf-leiste">{foto_}<p class="kl-text">{zeilen}</p>\n{link}</div>\n<!-- {MARKER}:END -->'


def leiste(p, andere=True):
    """Die Leiste einer Produktseite."""
    if kaufbar(p) or not andere:
        preis = satz(text(p, 'price') or 'Preis bei Amazon')
        return _leiste(f'<strong class="kl-preis">{preis}</strong> <span>{satz(sterne(p, kurz=True))}</span> <small>Affiliate-Link zu Amazon</small>',
                       _amazon(p, 'btn-primary kl-knopf'), p)
    if empfehlbar(p):
        zeilen = f'<strong>{esc(stock_label(p) or "Nicht verfügbar")}</strong> <small>Ähnliche Modelle sind lieferbar</small>'
    else:
        zeilen = f'<strong>Keine Empfehlung</strong> <small>{satz(sterne(p, kurz=True)) or "Noch keine Bewertung"} bei Amazon</small>'
    return _leiste(zeilen, f'<a class="btn btn-primary kl-knopf" href="{ZU_DEN_ANDEREN}">Alternativen ↓</a>')


def leiste_altmodell(alternative):
    """Die Leiste auf der Seite eines Altmodells: Sie zeigt, was es statt seiner gibt."""
    return _leiste(f'<small>Beste Alternative</small> <strong>{esc(voller_name(alternative))}</strong> <span>{satz(text(alternative, "price"))}</span>',
                   f'<a class="btn btn-primary kl-knopf" href="{esc(ziel(alternative))}" aria-label="{esc(voller_name(alternative))} ansehen">Ansehen →</a>',
                   alternative)


# ---------- Prüfung an der fertigen Seite ----------
_LEER = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'use', 'path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'stop'}


class _Gerippe(HTMLParser):
    """Die Kinder von <main> und jedes id-Attribut der Seite."""

    def __init__(self):
        super().__init__()
        self.stapel, self.kinder, self.ids, self.main = [], [], [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        klassen = (a.get('class') or '').split()
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'main':
            self.main, self.stapel = klassen, []
            return
        if self.main is None:
            return
        if not self.stapel:
            self.kinder.append(klassen[0] if klassen else tag)
        if tag not in _LEER:
            self.stapel.append(tag)

    def handle_endtag(self, tag):
        if tag == 'main':
            self.stapel = ['main']          # Was danach kommt, ist kein Kind von <main> mehr
        elif tag in self.stapel:
            while self.stapel.pop() != tag:
                pass


def _text(markup):
    return ' '.join(_html.unescape(re.sub(r'<[^>]+>', ' ', markup)).replace('\xa0', ' ').split())


def _element(tag, klassen=''):
    return {'tag': tag, 'c': klassen.split(), 'id': None, 'a': {'class': klassen}}


# Vom Knopf aufwärts bis <html>. Verschwindet eins davon, verschwindet der Knopf mit.
_OBEN = [_element('html'), _element('body'), _element('main', 'produkt')]
_KNOPF_BOX = _OBEN + [_element('aside', 'sticky-cta'), _element('div', 'cta-box'), _element('a', 'btn btn-primary')]
_KNOPF_LEISTE = _OBEN + [_element('div', 'kauf-leiste'), _element('a', 'btn btn-primary kl-knopf')]
# Der Aufbau: <html>, <body>, <main>, seine vier Kinder mit ihrem .container, die Box und beide Knöpfe. Was in Box und Leiste steckt, kennt
# die Prüfung am Klassennamen.
_AUFBAU = [*(_OBEN[:n] for n in (1, 2, 3)), *((_OBEN + [x, _element('div', 'container')])[:n]
           for x in (_element('section', 'page-hero'), _element('section', 'section')) for n in (4, 5)),
           *(_KNOPF_BOX[:n] for n in (4, 5, 6)), *(_KNOPF_LEISTE[:n] for n in (4, 5))]
_NAMEN = ('.produkt', '.page-hero', '.sticky-cta', '.review-grid', '.cta-', '.kauf-leiste', '.kl-', '.btn')
_MIT_LEISTE = re.compile(r':has\(\s*>\s*\.kauf-leiste\s*\)')
# Was nur die Seite weiß: der Platz unter den Geschwistern und wohin ein Knopf führt. Gilt als erfüllt und wiegt je eine Klasse.
_OFFEN = re.compile(r':(?:first|last|only|nth)-[\w-]+(?:\([^)]*\))?|\[\s*(?:href|data-asin|data-product|aria-label)\b[^\]]*\]')


def _trifft(selektor, kette):
    """(trifft das letzte Element der Kette?, Gewicht). Die Vorfahren zählen in ihrer Reihenfolge, `>` gilt wie ein Leerzeichen.
    Im Zweifel ja: Was vor `+` oder `~` steht, _OFFEN und ein unbekanntes `:has()` gelten als erfüllt."""
    gewicht, rest, neben = (0, 0, 0), list(kette), False
    gruppen = glieder(_MIT_LEISTE.sub('.produkt', selektor))      # gleich schwer, und jede Produktseite hat die Leiste
    for nr, (davor, g) in enumerate(reversed(gruppen)):
        offen, g = len(_OFFEN.findall(g)), _OFFEN.sub('', g) or '*'
        gewicht = tuple(x + y for x, y in zip(gewicht, (0, offen, 0)))
        gewicht = tuple(x + y for x, y in zip(gewicht, gruppe(g, kette[-1])[1]))
        while not neben and rest and gruppe(g, rest[-1])[0] is False:
            if nr == 0:
                return False, gewicht
            rest.pop()
        if not rest:
            return False, gewicht
        if not neben:
            rest.pop()
        neben = davor in ('+', '~')
    return bool(gruppen), gewicht


def _gilt(bedingung, breite, hoehe, sonst):
    """Gilt der @media-Block bei dieser Bildschirmgröße? Druck nie. `sonst` ist die Antwort auf alles, was nicht min- oder max-width oder
    -height in px heißt."""
    mass = r'\((min|max)-(width|height)\s*:\s*(\d+)px\s*\)'

    def eine(teil):
        if 'print' in teil or '@supports not' in teil:
            return False
        rest = re.sub(mass + r'|\b(?:and|all|only|screen)\b', ' ', teil).strip()
        if rest.startswith('not'):
            return sonst
        return (sonst or not rest) and all((ist >= int(px)) if art == 'min' else (ist <= int(px)) for art, was, px in re.findall(mass, teil)
                                           for ist in [breite if was == 'width' else hoehe])
    return all(any(eine(t) for t in block.split(',')) for block in bedingung.split('@media'))


def stil_befunde(css):
    """Auf jeder Bildschirmgröße zeigt die Kaufbox oder die Leiste den Hauptknopf, und wo die Box keinen hat, bleibt die Leiste stehen.

    Gerechnet wird mit der Kaskade aus css_kaskade.py an jeder Breite und Höhe, an der ein @media-Block beginnt oder endet, und einen Pixel
    davor und dahinter. Unbekannte Bedingungen wie `orientation` rechnet sie einmal als erfüllt und einmal als nicht erfüllt. Nicht gesehen: was
    ein Element auf anderem Weg verschiebt, überdeckt oder auf null schrumpft (etwa `transform`, `left`, `z-index`, `height`, `clip-path`),
    ineinander geschachtelte Regeln und was im <style> einer Seite steht, das prüft befunde()."""
    css = re.sub(r'/\*.*?\*/', ' ', css, flags=re.S)
    liste, elemente = [], {}
    for kette in (_KNOPF_BOX, _KNOPF_LEISTE):
        for n in range(1, len(kette) + 1):
            elemente[id(kette[n - 1])] = kette[:n]
    for lauf, (selektoren, angaben, _, bedingung) in enumerate(regeln(css, 'style.css')):
        werte = [(m[1].lower(), m[2].strip().lower(), bool(m[3])) for m in
                 (re.fullmatch(r'\s*(display|visibility|opacity|position|bottom|overflow(?:-[xy])?)\s*:\s*([^!]+?)\s*(!\s*important)?\s*', a, re.I)
                  for a in angaben.split(';')) if m]
        for s in _trenne(selektoren, ',') if werte else ():
            for wer, kette in elemente.items():
                ja, gewicht = _trifft(s, kette)
                if ja:
                    liste += [(wer, eig, (wichtig, gewicht, lauf, i), w, bedingung) for i, (eig, w, wichtig) in enumerate(werte)]
            if '.cta-box' in s and '.btn-primary' in s and ('display', 'none') in [w[:2] for w in werte] and not _MIT_LEISTE.search(s):
                yield 'style.css: Der Hauptknopf der Kaufbox verschwindet auch auf Seiten ohne Kaufleiste. Es fehlt :has(> .kauf-leiste)'
    rollt = {wer for wer, eig, _, w, b in liste if eig.startswith('overflow') and 'print' not in b and set(w.split()) - {'visible', 'clip'}}
    if id(_OBEN[2]) in rollt or {id(_OBEN[0]), id(_OBEN[1])} <= rollt:
        yield 'style.css: <main> oder <html> und <body> zusammen haben ein `overflow`. Darin bleibt die Kaufleiste nicht am unteren Rand stehen'
    alle = ' '.join({b for *_, b in liste})
    breiten, hoehen = ({n for px in [*re.findall(rf'-{was}\s*:\s*(\d+)px', alle), sonst] for n in (int(px) - 1, int(px), int(px) + 1)}
                       for was, sonst in (('width', 360), ('height', 660)))

    def zustand(*groesse):
        gilt = {}
        for wer, eig, rang, w, bedingung in liste:
            if _gilt(bedingung, *groesse) and rang >= gilt.get((wer, eig), (rang,))[0]:
                gilt[wer, eig] = (rang, w)
        da = [not any(ist_weg(gilt.get((id(e), eig), (0, ''))[1]) for e in kette for eig, ist_weg in WEG.items())
              for kette in (_KNOPF_BOX, _KNOPF_LEISTE)]
        steht = [gilt.get((id(_KNOPF_LEISTE[-2]), eig), (0, ''))[1] for eig in ('position', 'bottom')] in (['sticky', '0'], ['sticky', '0px'])
        return da[0], da[1], steht

    gemeldet = set()
    for groesse in sorted((b, h, sonst) for b in breiten for h in hoehen for sonst in (True, False)):
        box, leiste_, steht = zustand(*groesse)
        fehler = ('zeigt weder die Kaufbox noch die Kaufleiste einen Knopf' if not box and not leiste_ else
                  'hat die Kaufbox keinen Knopf, und die Kaufleiste bleibt nicht am unteren Rand stehen' if not box and not steht else
                  'zeigen Kaufbox und Kaufleiste denselben Hauptknopf gleichzeitig' if box and leiste_ and steht else '')
        if fehler and fehler not in gemeldet:
            gemeldet.add(fehler)
            yield f'style.css: Bei {groesse[0]} × {groesse[1]} px {fehler}'


def befunde(datei, html, p, produkte):
    """`p` ist das Produkt der Seite, None bei einem Altmodell."""
    ohne = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    g = _Gerippe()
    g.feed(ohne)
    if 'produkt' not in (g.main or []):
        yield f'{datei}: <main> trägt nicht die Klasse „produkt", Preis und Knopf rutschen ans Ende der Seite'
        return
    if g.kinder != ['page-hero', 'sticky-cta', 'section', 'kauf-leiste']:
        yield (f'{datei}: In <main> stehen {", ".join(g.kinder)} statt Kopf, Kaufbox, Inhalt und Kaufleiste. '
               f'Nur so stehen Preis und Knopf im ersten Bild ("python3 scripts/sync_kaufbox.py")')
        return
    for stil in re.findall(r'<style\b[^>]*>(.*?)</style>', html, re.S):
        for selektoren, *_ in regeln(re.sub(r'/\*.*?\*/', ' ', stil, flags=re.S), datei):
            for s in (x.strip() for x in _trenne(selektoren, ',')):         # auch `aside` oder `main > *`, nicht nur die Klassen
                if any(name in s for name in _NAMEN) or any(_trifft(s, kette)[0] for kette in _AUFBAU):
                    yield f'{datei}: Der <style> der Seite ändert „{s}". Der Aufbau der Produktseite steht nur in style.css'
    for klasse in re.findall(r'<\w+\b(?=[^>]*\s(?:style\s*=|hidden\b))[^>]*\bclass="(produkt|sticky-cta|cta-box|cta-photo|cta-price|kauf-leiste|kl-text|btn)\b', ohne):
        yield f'{datei}: Ein Element mit der Klasse „{klasse}" trägt style="" oder hidden. Der Aufbau der Produktseite steht nur in style.css'
    leiste_, box = (re.search(muster, ohne, re.S) for muster in
                    (r'<div class="kauf-leiste">(.*?</a>)', r'<aside\b[^>]*\bclass="sticky-cta"[^>]*>\s*<div class="cta-box"[^>]*>(.*?)</aside>'))
    if not leiste_ or not box:
        yield f'{datei}: Kaufbox oder Kaufleiste ist nicht lesbar'
        return
    leiste_, box = leiste_.group(1), box.group(1)
    knopf_l = re.search(r'<a\b([^>]*)>(.*?)</a>', leiste_, re.S)
    if not knopf_l:
        yield f'{datei}: Die Kaufleiste hat keinen Knopf'
        return
    ziel_l = (re.search(r'\bhref="([^"]*)"', knopf_l.group(1)) or ['', ''])[1]
    if ziel_l.startswith('#') and len(ziel_l) > 1 and g.ids.count(ziel_l[1:]) != 1:
        yield f'{datei}: Die Kaufleiste springt zu {ziel_l}, das gibt es auf der Seite {g.ids.count(ziel_l[1:])}-mal'
    if p is None:
        neu = next((q for q in produkte if ziel(q) == ziel_l), None)
        if neu is None or stock(neu) != 'ja' or (bewertung(neu)[0] or 0) < A6_SCHWELLE:
            yield f'{datei}: Die Kaufleiste schlägt {ziel_l} als Ersatz vor. Das ist kein Modell, das lieferbar ist und {sterne_text(A6_SCHWELLE)} Sterne hat'
        elif text(neu, 'price').replace('\xa0', ' ') not in _text(leiste_):
            yield f'{datei}: Die Kaufleiste nennt nicht den Preis von {text(neu, "slug")} aus products.json ({text(neu, "price")})'
        return
    preis, (wert, anzahl) = text(p, 'price').replace('\xa0', ' '), bewertung(p)
    zu_amazon = f'data-asin="{text(p, "asin")}"'
    if stock(p) == 'ja' and wert is not None and wert >= A6_SCHWELLE:
        if zu_amazon not in knopf_l.group(1):
            yield f'{datei}: {text(p, "slug")} ist lieferbar und empfohlen, der Knopf der Leiste führt aber nicht zu diesem Modell bei Amazon'
        if preis and not re.search(rf'(?<![\w,.]){re.escape(preis)}(?!\w)', _text(leiste_)):
            yield f'{datei}: Die Kaufleiste nennt nicht den Preis aus products.json ({preis})'
        if f'★ {sterne_text(wert)} ({anzahl_text(anzahl)})' not in _text(leiste_):
            yield f'{datei}: Die Kaufleiste nennt nicht die Bewertung aus products.json ({sterne_text(wert)} aus {anzahl_text(anzahl)})'
        if 'Affiliate-Link' not in _text(leiste_):
            yield f'{datei}: In der Kaufleiste fehlt der Hinweis „Affiliate-Link" (§C2)'
    else:
        haupt = [a for a in re.findall(r'<a\b([^>]*)>', box) if re.search(r'\bclass="[^"]*\bbtn-primary\b', a)]
        for wo, knoepfe_ in (('Die Kaufleiste', [knopf_l.group(1)]), ('Der Hauptknopf der Kaufbox', haupt)):
            if any('data-asin' in a for a in knoepfe_):
                yield (f'{datei}: {text(p, "slug")} gibt es nicht regulär, oder es liegt unter {sterne_text(A6_SCHWELLE)} Sternen. '
                       f'{wo} führt trotzdem zu Amazon statt zu den Alternativen (§A6)')
        grund = stock_label(p) if empfehlbar(p) else 'Keine Empfehlung'
        if grund not in _text(leiste_):
            yield f'{datei}: Die Kaufleiste sagt nicht, warum sie nicht zu Amazon führt („{grund}")'
        block = re.search(r'<!-- AEHNLICHE:START -->(.*?)<!-- AEHNLICHE:END -->', html, re.S)
        dort = set(re.findall(r'\bhref="([^"]+)"', block.group(1))) if block else set()
        if 'lieferbar' in _text(leiste_) and not any(ziel(q) in dort and stock(q) == 'ja' for q in produkte):
            yield f'{datei}: Die Kaufleiste verspricht lieferbare ähnliche Modelle, im Block darunter steht keins'
    for klasse, soll in (('cta-name', voller_name(p)), ('cta-price', preis)):
        ist = re.search(rf'<div class="{klasse}">(.*?)</div>', box, re.S)
        if soll and (not ist or _text(ist.group(1)) != soll):
            yield f'{datei}: In der Kaufbox steht bei .{klasse} „{_text(ist.group(1)) if ist else ""}" statt „{soll}" aus products.json'
    if zu_amazon not in box:
        yield f'{datei}: In der Kaufbox führt kein Knopf zu {text(p, "slug")} bei Amazon'
    bild = re.search(r'<img\b[^>]*\bclass="cta-photo[^"]*"[^>]*\bsrc="([^"]*)"[^>]*>', box)
    if text(p, 'img') and (not bild or bild_id(_html.unescape(bild.group(1))) != bild_id(text(p, 'img'))):
        yield f'{datei}: Die Kaufbox zeigt nicht das Hauptfoto von {text(p, "slug")}'
    elif bild and 'loading="lazy"' in bild.group(0):
        yield f'{datei}: Das Foto der Kaufbox steht im ersten Bild und lädt trotzdem verzögert (loading="lazy")'

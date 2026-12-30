#!/usr/bin/env python3
"""§C2: Steht an jedem Kaufknopf, dass es ein Affiliate-Link ist? Aufgerufen von verify.py.

Der Hinweis im Footer allein reicht nicht. Wer auf einen Kaufknopf tippt, soll am Knopf oder in seinem Block gelesen haben, dass es ein Affiliate-Link ist.
Bis zum 30.12.2026 stand er auf 20 von 96 Seiten mit Kaufknopf nur im Footer, sonst lag er bis zu 347 Wörter weg.

Ein Hinweis zählt für einen Knopf, wenn alles davon stimmt:
  1. Man sieht ihn: kein Kommentar, kein `hidden`, kein `display:none` am Element oder an einem darüber, nicht in einem zugeklappten <details>.
  2. Er gehört zu diesem Knopf: Der kleinste Block, in dem der Hinweis zusammen mit einem Kaufknopf steht, enthält auch diesen Knopf. Sonst gehört er zur Karte daneben.
  3. Er liegt höchstens WOERTER Wörter weg, davor oder dahinter. Am weitesten liegt er heute bei den zwei
     Knöpfen im Kopf einer Duellseite, die sich einen Hinweis teilen: 18 Wörter.
Baut JavaScript einen Kaufknopf, steht der Hinweis in derselben Vorlage. Das gilt für die Dateien unter assets/js/ und für Skripte in der Seite.

Was das nicht sieht: ob der Hinweis groß genug ist, ob das Stylesheet ihn versteckt, und einen Knopf, den ein Skript aus zusammengesetzten Texten baut.

Aufruf: python3 scripts/kaufknopf.py    druckt Befunde, Exit 1 bei Fehlern"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

WOERTER = 30
LEER = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
WEG = {'script', 'style', 'template', 'head', 'footer'}
_HINWEIS = re.compile(r'\W*Affiliate-Links?\b')
_VERSTECKT = re.compile(r'(?i)\bdisplay:\s*none|\bvisibility:\s*hidden')
_JS_KNOPF = re.compile(r'<a\b[^>`]*\bdata-asin=|\.dataset\.asin\s*=(?!=)|\bsetAttribute\(\s*[\'"`]data-asin\b')
_JS_VORLAGE = 600                           # so weit reicht der Blick hinter einen Knopf im Skript


class _Baum(HTMLParser):
    """Knöpfe und Hinweise einer Seite, jeder mit seinen Blöcken und seiner Stelle im Lesetext."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stapel, self.eltern, self.knoepfe, self.hinweise, self.wort = [], [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a, nr = dict(attrs), len(self.eltern)
        self.eltern.append(self.stapel[-1][0] if self.stapel else None)
        zu = (self.stapel[-1][2] if self.stapel else False) or tag in WEG or 'hidden' in a or bool(_VERSTECKT.search(a.get('style') or ''))
        klapp = self.stapel[-1][3] if self.stapel else ()
        if tag == 'details' and 'open' not in a:
            klapp += (nr,)
        if tag == 'a' and 'data-asin' in a and not zu:
            self.knoepfe.append((nr, self.getpos()[0], a.get('data-product') or a['data-asin'], self.wort))
        if tag not in LEER:
            self.stapel.append((nr, tag, zu, klapp))

    def handle_endtag(self, tag):
        for i in range(len(self.stapel) - 1, -1, -1):
            if self.stapel[i][1] == tag:
                del self.stapel[i:]
                return

    def handle_data(self, text):
        if self.stapel and self.stapel[-1][2]:
            return
        for i, wort in enumerate(text.split()):
            if self.stapel and _HINWEIS.match(wort):
                self.hinweise.append((self.stapel[-1][0], self.wort + i, self.stapel[-1][3]))
        self.wort += len(text.split())

    def kette(self, nr):
        while nr is not None:
            yield nr
            nr = self.eltern[nr]


def abstaende(seite):
    """[(Zeile, Gerät, Wörter bis zum Hinweis oder None)] für jeden sichtbaren Kaufknopf der Seite."""
    b = _Baum()
    b.feed(seite)
    mit_knopf = {x for nr, *_ in b.knoepfe for x in b.kette(nr)}
    hinweise = [(next((x for x in b.kette(nr) if x in mit_knopf), None), wort, klapp) for nr, wort, klapp in b.hinweise]
    aus = []
    for nr, zeile, geraet, wort in b.knoepfe:
        um = set(b.kette(nr))
        aus.append((zeile, geraet, min((abs(wort - w) for block, w, klapp in hinweise if block in um and um.issuperset(klapp)), default=None)))
    return aus


def skript_fehler(wo, js):
    for m in _JS_KNOPF.finditer(js):
        if 'Affiliate-Link' not in js[m.start():m.start() + _JS_VORLAGE]:
            yield f'{wo}, Zeile {js.count(chr(10), 0, m.start()) + 1}: baut einen Kaufknopf ohne den Hinweis „Affiliate-Link"'


def seiten_fehler(datei, seite):
    if 'data-asin' not in seite and '.asin' not in seite:
        return
    schlecht = [(z, g, w) for z, g, w in abstaende(seite) if w is None or w > WOERTER]
    if schlecht:
        zeile, geraet, weg = schlecht[0]
        yield (f'{datei}, Zeile {zeile}: Am Kaufknopf zu „{geraet}" steht nicht, dass es ein Affiliate-Link ist. In seinem Block '
               + ('fehlt ein sichtbarer Hinweis' if weg is None else f'liegt der nächste Hinweis {weg} Wörter weg, erlaubt sind {WOERTER}')
               + (f'. Dasselbe an {len(schlecht) - 1} weiteren Knöpfen der Seite' if len(schlecht) > 1 else ''))
    for m in re.finditer(r'<script\b(?![^>]*\bld\+json)[^>]*>(.*?)</script>', seite, re.S):
        yield from skript_fehler(f'{datei}, Skript ab Zeile {seite.count(chr(10), 0, m.start()) + 1}', m.group(1))


_K, _H = '<a data-asin="B0" href="#">Kaufen</a>', '<small>Affiliate-Link</small>'
FAELLE = (                                  # (Seite, Zahl der Befunde)
    (f'<main><div>{_K}{_H}</div></main>', 0), (f'<main><p>Affiliate-Links · keine Zusatzkosten</p><ul><li>{_K}</li><li>{_K}</li></ul></main>', 0),
    (f'<main><div>{_K}</div></main><footer>{_H}</footer>', 1), (f'<main><div>{_K}<!-- {_H} --></div></main>', 1),
    (f'<main><div>{_K}<small hidden>Affiliate-Link</small></div></main>', 1), (f'<main><div>{_K}<p style="display: none">{_H}</p></div></main>', 1),
    (f'<main><div class="karte">{_K}{_H}</div><div class="karte">{_K}</div></main>', 1), (f'<main><div>{_K}<details><summary>Mehr</summary>{_H}</details></div></main>', 1),
    (f'<main><details><summary>Mehr</summary>{_K}{_H}</details></main>', 0), (f'<main><div>{_K} {"wort " * 40}{_H}</div></main>', 1),
    (f"<main><div>{_K.replace(chr(34), chr(39))}</div></main>", 1), (f'<main><div hidden>{_K}</div></main>', 0),
    ('<main></main><script>k = `<a data-asin="${a}" href="#">Kaufen</a>`;</script>', 1), ('<main></main><script>k.dataset.asin = a;</script>', 1),
    ('<main></main><script>k = `<a data-asin="${a}" href="#">Kaufen</a><small>Affiliate-Link</small>`; if (k.dataset.asin === a) n();</script>', 0),
)


def befunde(seiten, wurzel='.'):
    for seite, soll in FAELLE:
        ist = len(list(seiten_fehler('', seite)))
        if ist != soll:
            yield f'scripts/kaufknopf.py: Falltabelle, „{seite[:110]}" ergibt {ist} statt {soll} Befunde'
    for datei in seiten:
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            yield from seiten_fehler(datei, f.read())
    for pfad in sorted(glob.glob(os.path.join(wurzel, 'assets', 'js', '*.js'))):
        with open(pfad, encoding='utf-8') as f:
            yield from skript_fehler(os.path.relpath(pfad, wurzel), f.read())


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    alle = [s for s in glob.glob('**/*.html', recursive=True) if s.split(os.sep)[0] not in ('brain', 'SPC-Gaming-Visuals', 'node_modules')]
    liste = list(befunde(alle))
    weit = [w for s in alle for *_, w in abstaende(open(s, encoding='utf-8').read())]
    print('\n'.join(liste) or f'Affiliate-Hinweis: {len(weit)} Kaufknöpfe, der weiteste Hinweis liegt {max(weit)} Wörter weg')
    sys.exit(1 if liste else 0)

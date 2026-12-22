#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Schreibt die statische Fusszeile in jede Seite (§A2/§C2), abgeleitet aus main.js.

Vorgeschichte: Bis zum 30.09.2026 wurde der Footer ausschliesslich per JavaScript
injiziert. Ohne JS gab es auf 109 Seiten weder Impressum noch Datenschutz noch den
Affiliate-Hinweis -- keine Stilfrage, sondern fehlende Pflichtangaben. Der statische
Footer kam damals als Literal in die Seiten und in die Generatoren.

Damit lag derselbe Text an vier Orten (gen_pages, gen_longtail, gen_preisfrage und 111
HTML-Dateien), und ein Gate pruefte nur seine ANWESENHEIT, nicht seine Identitaet. Genau
diese Lage hatte der Header vor sync_header.py, und genau so sind an einem einzigen Tag
dreimal zwei Kopien derselben Regel auseinandergelaufen.

Einzige Quelle ist deshalb main.js: Dieses Script liest buildFooter() im Quelltext und
leitet das statische Markup daraus ab. Ob dabei dasselbe herauskommt wie mit JavaScript,
misst verify.py: Es fuehrt main.js aus und vergleicht (Gate "Mit und ohne JavaScript
dasselbe").

ZWEITE LUECKE, GESCHLOSSEN AM 21.12.2026: Statisch standen bis dahin nur der
Transparenz-Hinweis und die Rechtszeile. Die Link-Spalten der Fusszeile (Controller,
Zubehoer, Marken, Ueber uns) baute weiter allein main.js. Fuer jeden Abruf ohne
JavaScript hiess das: /ueber-uns/ hatte null eingehende Links, /kontakt/ einen,
/controller/mini-gamepad/ und /zubehoer/handy-kuehler/ lagen drei Klicks tief, und die
Startseite verlinkte 27 andere echte Seiten (gezaehlt: verschiedene <a href>-Ziele,
ohne Weiterleitungen und noindex; seither 42). Gemessen am selben Tag in der Search
Console: von 111 indexierbaren Seiten standen 50 nicht im Index, 38 davon hatte Google
nie abgerufen. Bei null bis zwei eingehenden Links waren 71 Prozent der Seiten nicht im
Index, ab elf Links 13 Prozent.

Seither steht die GANZE Fusszeile statisch in jeder Seite, zeichengleich aus
buildFooter(). Drei Eingriffe, alle hier und nirgends sonst:
  1. ${LOGO_MARK} wird durch die Konstante aus main.js ersetzt.
  2. Der Link "Cookie-Einstellungen" faellt statisch weg. Er oeffnet den
     Einwilligungsdialog per Skript und waere ohne JavaScript ein Link, der nichts tut.
     Ohne JavaScript laedt auch kein Tag, es gibt dann nichts einzustellen.
  3. Ein allein stehendes & wird zu &amp;.
main.js ersetzt die Fusszeile beim Laden weiter durch die volle Fassung mit diesem Link.

Nicht betroffen sind die 16 Weiterleitungen: Sie tragen kein footer-Element, leiten sofort
weiter und brauchen keins. Fehlt das Element auf einer anderen Seite, ist das ein Fehler
(Exit 1): Dieses Script kann es nur fuellen, nicht setzen.

Aufruf:  python3 scripts/sync_footer.py
         python3 scripts/sync_footer.py --check   (nur melden, nichts schreiben)
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from hublinks import stub_art                  # noqa: E402

MAIN_JS = 'assets/js/main.js'

# Die Generatoren tragen den Footer als Literal; ohne sie schreibt der naechste
# Generatorlauf die alte Fassung zurueck.
GENERATOREN = ['scripts/gen_pages.py', 'scripts/gen_longtail.py', 'scripts/gen_preisfrage.py']

# Der Link, der nur mit JavaScript etwas tut. Als ganze Zeile, damit beim Entfernen keine
# Leerzeile stehen bleibt.
_NUR_MIT_JS = re.compile(r'\n[ \t]*<a href="#" id="consentReset">[^<]*</a>')

# Zeichen, die in den Generator-Literalen etwas bedeuten koennen (f-String, %-Format,
# Escape, Ende des Literals). Die Fusszeile landet zeichengleich in drei Python-Dateien;
# taucht eines davon auf, bricht der naechste Generatorlauf oder schreibt etwas anderes
# als hier steht. Dann lieber hier laut abbrechen.
_GEFAEHRLICH = ('{', '}', '%', '\\', "'''", '"""', '`')


def aus_mainjs():
    """Vorlage der Fusszeile und Bildmarke aus main.js. Einzige Quelle."""
    s = open(MAIN_JS, encoding='utf-8').read()

    f = re.search(r'function buildFooter\(\)\s*\{\s*return `(.*?)`;\s*\n  \}', s, re.S)
    if not f:
        raise SystemExit(f'FEHLER: buildFooter() in {MAIN_JS} nicht gefunden oder anders '
                         f'notiert (erwartet: ein einziges return mit Template-Literal)')
    marke = re.search(r'const LOGO_MARK = `(.*?)`;', s, re.S)
    if not marke:
        raise SystemExit(f'FEHLER: LOGO_MARK in {MAIN_JS} nicht gefunden')
    return f.group(1), marke.group(1)


def footer_html(vorlage, marke):
    """Statische Fassung: die Vorlage aus buildFooter() mit den drei Eingriffen von oben."""
    if vorlage.count('${LOGO_MARK}') != 1:
        raise SystemExit(f'FEHLER: buildFooter() setzt ${{LOGO_MARK}} '
                         f'{vorlage.count("${LOGO_MARK}")}x ein, erwartet genau 1')
    t = vorlage.replace('${LOGO_MARK}', marke)
    if '${' in t:
        rest = sorted(set(re.findall(r'\$\{[^}]*\}', t)))
        raise SystemExit(f'FEHLER: buildFooter() enthaelt Ausdruecke, die sich statisch nicht '
                         f'aufloesen lassen: {", ".join(rest)}. Die statische Fusszeile '
                         f'kennt nur ${{LOGO_MARK}}')

    t, n = _NUR_MIT_JS.subn('', t)
    if n != 1:
        raise SystemExit(f'FEHLER: der Link mit id="consentReset" steht {n}x in '
                         f'buildFooter(), erwartet genau 1 (als eigene Zeile)')

    # Im JS-Literal steht "Trigger & Auslöser", im Markup braucht das ein &amp;.
    t = re.sub(r'&(?![a-zA-Z][a-zA-Z0-9]*;|#[0-9]+;|#x[0-9a-fA-F]+;)', '&amp;', t)

    for z in _GEFAEHRLICH:
        if z in t:
            raise SystemExit(f'FEHLER: die Fusszeile enthaelt {z!r}. Sie wird zeichengleich in '
                             f'{len(GENERATOREN)} Generator-Literale geschrieben, und dort hat '
                             f'dieses Zeichen eine Bedeutung')
    for pflicht in ('href="/impressum/"', 'href="/datenschutz/"', 'Transparenz-Hinweis'):
        if pflicht not in t:
            raise SystemExit(f'FEHLER: die Fusszeile aus buildFooter() enthaelt {pflicht!r} '
                             f'nicht mehr (§C2, Pflichtangabe)')
    return '\n' + t.strip('\n') + '\n'


class _Links(HTMLParser):
    """Jedes <a> mit seinem href und sichtbarem Text, fuer die Zaehlung in der Ausgabe.

    Kein Gate. Die Ziele prueft verify.py mit einem eigenen Leser (_LinkLeser), und was
    der kann und nicht kann, steht dort. Von zwei href-Attributen gilt hier wie dort das
    erste.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self._offen = [], None

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self._offen = [next((v for k, v in attrs if k == 'href'), None), '']

    def handle_data(self, data):
        if self._offen is not None:
            self._offen[1] += data

    def handle_endtag(self, tag):
        if tag == 'a' and self._offen is not None:
            self.links.append((self._offen[0], ' '.join(self._offen[1].split())))
            self._offen = None


def links_der_fusszeile():
    """(href, Text) JEDES Links der statischen Fusszeile, fuer Messungen.

    Gelesen mit einem HTML-Parser. Die erste Fassung war ein Regex, der genau eine
    Schreibweise kannte (`<a href="/…">Text</a>`): Der Logo-Link mit seinem verschachtelten
    Markup fehlte in der Liste, die Ausgabe nannte 33 Links, wo 34 stehen. verify.py liest
    die Ziele deshalb NICHT ueber diese Funktion, sondern mit einem eigenen Parser aus dem
    ausgelieferten Markup.
    """
    p = _Links()
    p.feed(footer_html(*aus_mainjs()))
    return [(h, t) for h, t in p.links if h]


def ziele():
    z = sorted(glob.glob('**/index.html', recursive=True))
    z = [f for f in z if not f.startswith(('brain/', 'node_modules/'))]
    if os.path.exists('404.html'):
        z.append('404.html')
    return z + [g for g in GENERATOREN if os.path.exists(g)]


def main():
    nur_pruefen = '--check' in sys.argv
    inhalt = footer_html(*aus_mainjs())
    muster = re.compile(r'(<footer[^>]*id="site-footer"[^>]*>)(.*?)(</footer>)', re.S)

    geaendert, weiterleitungen, fehlt = 0, 0, []
    for f in ziele():
        t = open(f, encoding='utf-8').read()
        if not muster.search(t):
            if f.endswith('.html') and stub_art(t) == 'weiterleitung':
                weiterleitungen += 1
            else:
                fehlt.append(f)
            continue
        neu = muster.sub(lambda m: m.group(1) + inhalt + m.group(3), t)
        if neu != t:
            geaendert += 1
            if not nur_pruefen:
                open(f, 'w', encoding='utf-8').write(neu)
            print(f"  {'wuerde geaendert' if nur_pruefen else 'gesetzt'}: {f}")
    _links = links_der_fusszeile()
    print(f'Fusszeile aus {MAIN_JS}: {len(inhalt)} Zeichen, {len(_links)} Links auf '
          f'{len({h for h, _ in _links})} verschiedene Ziele')
    print(f"{geaendert} Datei(en) {'waeren geaendert' if nur_pruefen else 'geaendert'}, "
          f'{weiterleitungen} Weiterleitungen ohne footer-Element')
    for f in fehlt:
        print(f'FEHLER: {f} hat kein <footer id="site-footer"> und ist keine Weiterleitung')
    return 1 if (fehlt or (nur_pruefen and geaendert)) else 0


if __name__ == '__main__':
    sys.exit(main())

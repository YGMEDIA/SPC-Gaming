#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SPC Verify-Suite (P-7). Pflicht-Gate vor jedem "fertig". Exit 0 = grün, 1 = Befunde.
Prüft: Invarianten, products.json-Integrität, JSON-LD, interne Links, Sitemap, No-JS-Statik."""
import datetime
import html
import json, os, re, sys, glob
# subprocess stand bisher nur als lokaler Import INNERHALB des audit_prosa-Guards. Fehlt
# diese Datei, war der Name danach undefiniert und jede weitere Nutzung ein NameError.
import subprocess
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
# §A6-Schwelle: Produkte darunter bekommen eine Warnung statt einer Kaufempfehlung.
# Stand hier als Literal und war damit die dritte Kopie (dazu assets/js/finder.js und,
# beim Bau der Bestenlisten, fast eine vierte). Jetzt eine Quelle; die JS-Fassung wird
# weiter unten GEGEN diese geprueft, weil sie im Browser laeuft und nicht importieren kann.
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import gaminghandy as _gaminghandy                 # /gaming-phones/ nennt den Preis eines Handys, das wir nicht fuehren
from produktdaten import A6_SCHWELLE
ERRORS, WARN = [], []
def err(msg): ERRORS.append(msg)
def warn(msg): WARN.append(msg)


def _klartext(_roh):
    """Sichtbarer Text einer Datei: ohne Kommentare, ohne Tags, Entities aufgeloest.

    EINE Funktion fuer alle Gates, die Aussagen im Text pruefen. Die Lehre dahinter hat
    sechzehn Pruefrunden gekostet: Jedes Gate, das rohes Markup liest, scheitert in beide
    Richtungen. `<strong>27</strong> der 28` macht richtigen Text rot, und derselbe Satz
    mit falscher Zahl plus Markup bleibt gruen. Ich habe das fuer die Mengensaetze geloest
    und danach fuenf weitere Gates gebaut, die es nicht uebernommen haben -- Pool-Satz,
    Fragenzahl, Abschnittszahlen, und zweimal in derselben Datei zwei Bildschirmseiten
    entfernt.

    Block-Grenzen werden zu einem Pilcrow, damit Satzanfaenge erkennbar bleiben: Nach einer
    Ueberschrift steht im Text kein Satzzeichen, und ein Muster, das einen Satzanfang
    verlangt, findet den Satz sonst nicht.

    `<script>`- und `<style>`-Inhalt faellt heraus. Die erste Fassung liess ihn stehen,
    und das ist in BEIDE Richtungen falsch: Ein Fehlalarm, weil eine JS-Zeichenkette in
    suche/index.html (`„' + q + '"`) wie schiefe Typografie aussah -- und, schwerer, ein
    Loch, weil jeder Anwesenheits-Anker dieses Pakets sich von einer Zeichenkette in einem
    Skript erfuellen laesst, waehrend die Seite den Satz nicht zeigt. Genau die Klasse,
    die in Runde 16 eine Kopie in llms.txt gedeckt hat.
    """
    _t = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', ' \u00b6 ', _roh, flags=re.S | re.I)
    _t = re.sub(r'<!--.*?-->', ' ', _t, flags=re.S)
    _t = re.sub(r'</?(?:p|li|td|th|h[1-6]|div|section|main|article|blockquote|dd|dt)\b'
                r'[^>]*>|<br\s*/?>', ' \u00b6 ', _t, flags=re.I)
    _t = html.unescape(re.sub(r'<[^>]*>', ' ', _t))
    # U+00A0 mitnormalisieren: `&nbsp;` wird von html.unescape zu einem geschuetzten
    # Leerzeichen, und `[ \t]+` hat es stehen gelassen. Zwei richtige Saetze wurden
    # dadurch rot (`3,8&nbsp;Sternen`, `Frage 1&nbsp;von&nbsp;3`), waehrend Muster mit
    # `\s+` an derselben Stelle gruen blieben -- dasselbe Gate, zwei Verhalten.
    return re.sub(r'[ \t\u00a0\u202f\u2009]+', ' ', _t.replace('\n', ' \u00b6 '))


def _jsonld_texte(_roh):
    """Die Zeichenketten-Werte aller JSON-LD-Bloecke, als Text.

    Warum eigens: `_klartext` entfernt `<script>`-Inhalt, und das ist richtig -- eine
    Zeichenkette in einem JS-Programm ist kein Seitentext, und solange sie mitgelesen
    wurde, liess sich jeder Anwesenheits-Anker von ihr erfuellen. Dieselbe Entfernung hat
    aber ein Gate stillgelegt: Die Abschnittszahlen stehen auch in `headline` und
    `description` des Article-Schemas, also in einem script-Block, und waren danach
    ungeprueft -- Runde 19 hat 9 Ursachen und 7 Stoerungsbilder ins Schema geschrieben,
    sichtbar blieben 5 und 4, und der Lauf blieb gruen.

    Der Unterschied, auf den es ankommt: JSON-LD ist AUSGELIEFERTER INHALT (Google liest
    es, und §A4 verlangt fuer jeden Schema-Wert eine sichtbare Entsprechung), ein
    beliebiger JS-String ist Programmtext. Deshalb kommen hier nur die Werte aus
    `application/ld+json` dazu, nicht der uebrige Skriptinhalt.
    """
    _aus = []
    # Beide Anfuehrungszeichen-Formen, wie `_ist_datenskript` (Hinweis R29).
    for _sm in re.finditer(r'<script[^>]+type\s*=\s*[\'"]application/ld\+json[\'"]'
                           r'[^>]*>(.*?)</script>', _roh, re.S | re.I):
        try:
            _obj = json.loads(_sm.group(1))
        except Exception:
            # Kaputtes JSON-LD meldet das Schema-Gate; hier faellt es nur aus.
            continue

        def _sammle(_o):
            if isinstance(_o, str):
                _aus.append(_o)
            elif isinstance(_o, dict):
                for _v in _o.values():
                    _sammle(_v)
            elif isinstance(_o, list):
                for _v in _o:
                    _sammle(_v)
        _sammle(_obj)
    return ' \u00b6 '.join(_aus)


def _ohne_kommentare(_quelle, _ist_js):
    """Quelltext ohne Kommentare. Auch ANHAENGENDE `//`-Kommentare.

    Die erste Fassung entfernte nur `//` am Zeilenanfang. Ein anhaengender Kommentar, der
    die Regel dokumentiert ("... // NICHT gtag('event', ...) benutzen"), wurde damit als
    Verstoss gemeldet -- genau die Klasse, fuer die diese Funktion gebaut wurde, einen
    Schritt daneben (R25). Das `(?<!:)` haelt `https://` heraus; eine vollstaendige
    JS-Tokenisierung waere hier der Regress, und ein `//` in einem String-Literal ist
    der benannte Rest.
    """
    if _ist_js:
        _q = re.sub(r'/\*.*?\*/', ' ', _quelle, flags=re.S)
        return re.sub(r'(?m)(?<!:)//.*$', ' ', _q)
    return re.sub(r'<!--.*?-->', ' ', _quelle, flags=re.S)


_JSON_TYPEN = ('application/ld+json', 'application/json', 'importmap',
               'speculationrules', 'application/schema+json')


def _ist_datenskript(_attrtext):
    """Traegt dieses <script> einen Daten-Typ? Dann ist sein Inhalt kein Code.

    Entscheidend ist der geparste `type`, nicht ein Substring: `data-json="1"`,
    `id="jsonld-helper"` und `class="json"` sind ausfuehrbare Skripte und liefen durch
    (R28). `type="text/JSONP"` ist ebenfalls Code.
    """
    _tm = re.search(r'\btype\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', _attrtext,
                    re.I)
    if not _tm:
        return False      # ohne type ist es JavaScript
    _typ = (_tm.group(1) or _tm.group(2) or _tm.group(3) or '').strip().lower()
    return _typ in _JSON_TYPEN


def _metatexte(_roh):
    """Nur die DESCRIPTION-Metas: das ist der Ort, der Leser ueber Suchergebnisse erreicht.

    Gebraucht fuer Zusagen, die dort LEBEN (die Meta-Description der Finder-Seite). Fuer
    die gilt "sichtbar auf der Seite" nicht, aber auch nicht "irgendwo in der Datei": Sonst
    deckt ein JSON-LD-Wert sie, und genau das war Befund 6 aus Runde 20.

    Die erste Fassung nahm JEDEN content/alt/title/aria-label-Wert. R21 hat die Zusage aus
    description, og:description und twitter:description entfernt und in ein `title=` am
    Finder-Element gelegt: Der Anker blieb erfuellt, und die Zusage erreichte ueber
    Suchergebnisse niemanden mehr. Dasselbe Loch eine Ebene tiefer. Geprueft wird deshalb
    genau das Feld, um das es geht.
    """
    _aus = []
    for _m in re.finditer(r'<meta\b[^>]*>', _roh, re.I):
        _tag = _m.group(0)
        if not re.search(r'(?:name|property)\s*=\s*[\'"](?:description|og:description|'
                         r'twitter:description)[\'"]', _tag, re.I):
            continue
        # Einfache Anfuehrungszeichen mitlesen: im Repo sind 104 Attribute einfach gequotet, davon 101 class-Attribute,
        # und ein `content='...'` waere hier unsichtbar gewesen (R22, latent).
        _cm = re.search(r'content\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', _tag)
        if _cm:
            _aus.append(html.unescape(_cm.group(1) or _cm.group(2) or ''))
    return ' \u00b6 '.join(_aus)


def _text_und_metas(_roh):
    """Sichtbarer Text PLUS Attributwerte PLUS JSON-LD-Werte.

    Eine Zusage kann in der Meta-Description stehen (die Finder-Seite macht genau das).
    `_klartext` entfernt Tags samt Attributen, also waere sie dort unsichtbar: Beim
    Umstellen des Fragenzahl-Gates auf Klartext ist genau diese Stelle rot geworden.
    Die JSON-LD-Werte kommen dazu, weil `_klartext` script-Bloecke entfernt und damit das
    Abschnittszahlen-Gate stillgelegt hatte (Begruendung in `_jsonld_texte`).
    """
    _attr = ' \u00b6 '.join(
        html.unescape(m.group(1) or m.group(2) or '')
        for m in re.finditer(r'(?:content|alt|title|aria-label|placeholder)=(?:"([^"]*)"|' + r"'([^']*)')", _roh))
    return (_klartext(_roh) + ' \u00b6 ' + _attr + ' \u00b6 ' + _jsonld_texte(_roh))


sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from schema_util import typen_von as _typen_von   # eine Definition fuer beide Skripte
from lesezeit import minuten as _lesezeit_minuten  # dito: Generator, Sync und Gate
from lesezeit import BYLINE as _lz_BYLINE, KARTE as _lz_KARTE
from lesezeit import karten as _lz_karten
from produktdaten import spec as _spec            # eine Leseregel fuer products.json
from produktdaten import spec_wie as _spec_wie    # (Docstring dort: warum nicht hier)
from produktdaten import spec_paare as _spec_paare
from produktdaten import preis_zahl as _preis_zahl
from produktdaten import bewertung as _bewertung, sterne_text as _sterne_text
from produktdaten import formfehler as _formfehler
# Namen bewusst eindeutig: `_txt`/`_liste` kollidieren mit lokalen Variablen
# in diesem Lauf (Zeile 344, 471, 1906) und wurden dadurch ueberschrieben --
# derselbe Fehler, den `_klartext` eine Runde vorher gemacht hat.
from produktdaten import text as _pfeld, liste as _pliste
from produktdaten import (stock as _stock, STOCK_LABEL as _STOCK_LABEL,
                          STOCK_KLASSE as _STOCK_KLASSE,
                          STOCK_SCHEMA as _STOCK_SCHEMA,
                          STOCK_CTA as _STOCK_CTA)
from css_kaskade import wert as _css_wert, sichtbar as _css_sichtbar

def _gate(_skript, *_args, _grenze=180):
    """Ein Unter-Gate starten und NIE am Timeout sterben.

    Die Aufrufe standen mit `timeout=180` ohne `try` da: Ein `TimeoutExpired` haette
    verify.py mit Traceback beendet statt mit einem Befund -- und ein Gate, das abbricht,
    prueft alles dahinter nicht mehr. Genau diese Klasse hat die Robustheitsprobe fuer
    products.json schon zweimal gefunden.
    """
    try:
        return subprocess.run([sys.executable, 'scripts/' + _skript, *_args],
                              capture_output=True, text=True, timeout=_grenze)
    except subprocess.TimeoutExpired:
        err(f"{_skript} hat nach {_grenze} s nicht geantwortet — das Gate ist damit "
            f"ungeprueft, nicht gruen")
        class _R:
            returncode, stdout, stderr = 0, '', ''
        return _R()


# ---------- 1 · Invarianten ----------
for f in ['CNAME', '.nojekyll', 'llms.txt', 'robots.txt', 'sitemap.xml', 'assets/data/products.json']:
    if not os.path.exists(f): err(f"Invariante fehlt: {f}")
if os.path.exists('CNAME') and open('CNAME').read().strip() != 'smartphone-controller.com':
    err("CNAME-Inhalt falsch")
# `CLAUDE.md` liegt zweimal im Repo (Wurzel als Einstieg, `brain/` als Vault-Seite) und war
# bis zum 02.10.2026 bit-identisch. Dann habe ich die Pattern-Spanne nur in der Wurzel auf
# P-1…P-13 gezogen, und die Vault-Kopie behauptete weiter P-1…P-8 -- derselbe Fall, den
# `sync_footer.py` fuer den Pflicht-Footer loest ("bevor die fuenfte Kopie entsteht").
# Zwei Kopien ohne Gate divergieren; wer die eine pflegt, pflegt die andere mit.
if os.path.exists('brain/CLAUDE.md') and os.path.exists('CLAUDE.md'):
    _a = open('CLAUDE.md', encoding='utf-8').read()
    _b = open('brain/CLAUDE.md', encoding='utf-8').read()
    if _a != _b:
        import difflib as _dl
        _d = [x for x in _dl.unified_diff(_b.splitlines(), _a.splitlines(),
                                          'brain/CLAUDE.md', 'CLAUDE.md', lineterm='', n=0)
              if x[:1] in '+-' and x[:3] not in ('+++', '---')]
        err("CLAUDE.md und brain/CLAUDE.md sind auseinandergelaufen: "
            + ' | '.join(x[:110] for x in _d[:4]))
# §B2 präzisiert (07.08.): /ratgeber/ darf NUR noindex-Redirect-Stubs enthalten
# (meta refresh + noindex, kein Content). Voll-Content dort = Zombie-Rückkehr = ROT.
if os.path.isdir('ratgeber'):
    for stub in glob.glob('ratgeber/**/index.html', recursive=True):
        s_html = open(stub, encoding='utf-8').read()
        ok_stub = ('noindex' in s_html and 'http-equiv="refresh"' in s_html
                   and len(s_html) < 1200 and '<main' not in s_html)
        if not ok_stub:
            err(f"ZOMBIE: {stub} ist kein Redirect-Stub (§B2) — Voll-Content unter /ratgeber/ verboten")

# §B2 (26.08.2026): Auch die am 08.07.2026 ausgelisteten Marken-Seiten dürfen NUR Redirect-Stubs
# sein (Produkte nicht mehr verfügbar, die Longtail-Datenblätter sind der Ersatz).
for _z in ('marken/ipega', 'marken/mocute'):
    _f = f'{_z}/index.html'
    if os.path.exists(_f):
        _h = open(_f, encoding='utf-8').read()
        if not ('noindex' in _h and 'http-equiv="refresh"' in _h and len(_h) < 1200 and '<main' not in _h):
            err(f"ZOMBIE: {_f} ist kein Redirect-Stub (§B2) — Marken-Voll-Content bleibt gelöscht")

# Was der Deploy weglaesst, ist keine Seite dieser Site (22.12.2026): Es zaehlt nicht als
# Linkquelle, und ein Verweis darauf waere live ein 404. rsync --exclude mit einem einfachen
# Namen trifft diesen Namen in JEDER Tiefe. Steht am rsync etwas anderes als --exclude mit
# einfachen Namen, meldet das §B5-Gate zu Kopf- und Fusszeile einen Fehler.
try:
    # Ohne Kommentare: Ein --exclude, das nur dort steht, schliesst nichts aus.
    _deploy_yml = re.sub(r'(?m)(?:^|(?<=\s))#.*$', '',
                         open('.github/workflows/deploy.yml', encoding='utf-8').read())
except OSError:
    _deploy_yml = ''
_nicht_ausgeliefert = {_a or _b or _c for _a, _b, _c in re.findall(
    r"""--exclude[ =]+(?:'([^']+)'|"([^"]+)"|([^\s'"\\]+))""", _deploy_yml)}


def _ausgeliefert(_pfad):
    return not any(_teil in _nicht_ausgeliefert for _teil in _pfad.split('/'))


pages = sorted(glob.glob('**/index.html', recursive=True))
pages = [p for p in pages if not p.startswith(('brain/', 'scripts/', '.github/')) and _ausgeliefert(p)]
# 404.html gehoert dazu: GitHub Pages liefert sie unter jeder nicht existierenden URL, sie
# traegt also Kopf, Fuss, Pflichtangaben und Assets wie jede andere Seite. Ohne sie hier
# waere sie die einzige ausgelieferte HTML-Datei ohne Gate — und damit haette das
# Schliessen einer ungegateten Flaeche eine neue geoeffnet.
if os.path.exists('404.html') and _ausgeliefert('404.html'):
    pages.append('404.html')

# ---------- 2 · products.json ----------
try:
    items = json.load(open('assets/data/products.json', encoding='utf-8'))
    if len(items) < 40: warn(f"products.json: nur {len(items)} Produkte (erwartet ≥40)")
    slugs, asins, details = set(), set(), set()
    for i in items:
        for field in ['slug', 'asin', 'name', 'brand', 'type', 'platform', 'price', 'detail']:
            if not i.get(field): err(f"products.json {i.get('slug', i.get('asin','?'))}: Feld '{field}' leer (§A1)")
        if i['slug'] in slugs: err(f"Slug doppelt: {i['slug']}")
        if i['asin'] in asins: err(f"ASIN doppelt: {i['asin']}")
        # detail muss genauso eindeutig sein wie slug und asin: Es ist die EXTERNE
        # Identitaet, ueber die _externes_produkt() eine Seite ihrem Produkt zuordnet.
        # Ein doppelter detail-Pfad macht die Zuordnung mehrdeutig, und dann faellt
        # stillschweigend die komplette Bildpruefung der Seite aus (og:image,
        # twitter:image, cta-photo) samt der Pflicht, ein Product-Schema zu fuehren.
        # Der Lauf wurde zwar rot, aber ueber Kollateralschaden an Preisen — keine
        # einzige Meldung nannte die Ursache.
        if i['detail'] in details:
            err(f"detail doppelt: {i['detail']} (u.a. {i['slug']}) — die Zuordnung Seite "
                f"zu Produkt wird dadurch mehrdeutig und mehrere Gates fallen stumm aus")
        details.add(i['detail'])
        slugs.add(i['slug']); asins.add(i['asin'])
        if not re.match(r'^B0[A-Z0-9]{8}$', i['asin']): err(f"ASIN-Format ungültig: {i['asin']}")
        d = i['detail']
        if not os.path.exists(d.strip('/') + '/index.html'): err(f"detail-Ziel fehlt: {d} ({i['slug']})")
except Exception as e:
    err(f"products.json unlesbar: {e}"); items = []

# ---------- 2b · Formfehler in products.json ----------
# Die Leseregeln selbst stehen in produktdaten.py, geteilt mit kompat.py. Warum dort und
# nicht hier, steht im Docstring des Moduls: Beim Schliessen dieses Befundes habe ich hier
# erst eine eigene Fassung gebaut, obwohl kompat.py schon eine hatte -- die elfte Kopie,
# beim Aufraeumen der zehn. Der Pruefer hat genau diese Kopie gefunden.
for _m in _formfehler(items):
    err(_m)

# Eine Amazon-Produkt-URL, in allen Formen, die wirklich vorkommen. Gebraucht an zwei
# Stellen (statisches HTML und JS-Dateien), deshalb hier und nicht zweimal.
#   amazon.de/dp/B0...            die kurze Form
#   amazon.de/Produktname/dp/B0   die Form aus Adresszeile und SiteStripe "Full link"
#   amazon.de/-/en/dp/B0          die Sprachvariante
#   amazon.de/gp/product/B0       die alte Produktseite
#   amazon.de/gp/aw/d/B0          die mobile Form
#   amazon.de/exec/obidos/ASIN/   die sehr alte Form
#   amzn.to / amzn.eu             Kurzlinks, tragen ihr Tag unsichtbar
# NUR Produktpfade: Ein blosses `gp/` traf auch `gp/help/customer/display.html`, also den
# legitimen Link auf Amazons Datenschutzerklaerung in datenschutz/index.html -- der erste
# Lauf dieses Musters war genau dort rot. Das Gate soll Kauflinks finden, nicht jeden
# Amazon-Link.
_AMAZON_LINK = (r'amazon\.[a-z.]{2,6}/(?:[^"\'\s?]*/)*?'
                r'(?:dp|gp/product|gp/aw/d|exec/obidos)/'
                r'|amzn\.(?:to|eu)/')

# ---------- 3 · Seiten-Checks ----------
_LISTE = {}


def _liegt_da(_rel):
    """os.path.exists, aber gross- und kleinschreibungsgenau.

    macOS ist case-insensitiv, GitHub Pages ist es nicht: `os.path.exists('FAVICON.ICO')`
    ist auf diesem Rechner True, live waere der Link ein 404. Ein Gate, das genau auf
    dem Rechner blind ist, auf dem es laeuft, prueft die falsche Wirklichkeit. Deshalb
    Bestandteil fuer Bestandteil gegen das echte Verzeichnislisting.
    """
    _teil = ''
    for _name in _rel.split('/'):
        if not _name:
            return False
        if _teil not in _LISTE:
            try:
                _LISTE[_teil] = set(os.listdir(_teil or '.'))
            except (NotADirectoryError, FileNotFoundError, PermissionError):
                _LISTE[_teil] = set()
        if _name not in _LISTE[_teil]:
            return False
        _teil = f'{_teil}/{_name}' if _teil else _name
    return True


existing = {'/'} | {'/' + os.path.dirname(p) + '/' for p in pages}
# Bis zum 20.12.2026 standen hier zusaetzlich '/sitemap.xml', '/robots.txt' und
# '/llms.txt' als feste Namen. Diese Liste hatte beide Fehler auf einmal, und zwar aus
# derselben Zeile:
#   FEHLALARM: Jede andere Datei im Wurzelverzeichnis galt als kaputter Link, obwohl sie
#   dort liegt. Beim Favicon-Satz waren das auf einen Schlag 516 Meldungen fuer vier
#   Dateien, die alle existieren.
#   LOCH: Die drei Namen wurden NIE gegen die Platte geprueft. Waere robots.txt
#   geloescht worden, haette das Gate den Link darauf weiter als heil gemeldet.
# Nach P-13 Mechanismus 16 hat ein Gate mit Loch UND Fehlalarm die falsche Regel, nicht
# die zu enge. Die richtige Regel steht unten: ein Link auf eine DATEI wird gegen die
# Platte geprueft, ein Link auf ein VERZEICHNIS gegen die Seitenliste. Genau so, wie es
# fuer /assets/ schon immer lief.
schema_count = 0
for p in pages:
    s = open(p, encoding='utf-8').read()
    if '\x02' in s: err(f"Steuerzeichen \\x02 in {p}")
    # Alle Pruefungen lesen JSON-LD nur in genau diesem Tag. Ein Block mit weiteren Angaben (id=...) waere fuer sie unsichtbar.
    if len(re.findall(r'(?i)<script\b[^>]*ld\+json', s)) != s.count('<script type="application/ld+json">'):
        err(f'{p}: Ein JSON-LD-Block steht nicht in <script type="application/ld+json">. In einem anderen Tag prueft ihn hier niemand (§A4)')
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        schema_count += 1
        try:
            data = json.loads(m.group(1))
            # §A4-Invariante (GSC WNC-10030322): Google verlangt an jedem Product offers, review oder
            # aggregateRating. Das dritte ist seit dem 30.12.2026 verboten (testschema.py), es bleiben zwei.
            def _prod_check(o):
                if isinstance(o, dict):
                    if 'Product' in _typen_von(o) and not any(k in o for k in ('offers', 'review')):
                        err(f"Product-Schema ohne offers und ohne review in {p} (§A4/GSC)")
                    for v in o.values(): _prod_check(v)
                elif isinstance(o, list):
                    for x in o: _prod_check(x)
            _prod_check(data)
        except Exception as e:
            err(f"JSON-LD kaputt in {p}: {e}")
    for href in re.findall(r'href="(/[^"#?]*)"', s):
        # Ein Link auf die index.html-Form erzeugt eine zweite URL fuer dieselbe Seite.
        # Vor dem 20.12.2026 fiel das nebenbei durch das Gate (die Form stand nicht in
        # `existing`); mit der Pruefung gegen die Platte liegt die Datei da und waere
        # stumm durchgegangen. Also ausdruecklich benannt statt als Nebenwirkung.
        if href.endswith('/index.html'):
            err(f"§B2: {p} verlinkt {href} — kanonisch ist die Verzeichnisform ohne "
                f"index.html, sonst zeigen zwei URLs dieselbe Seite")
        # Datei oder Verzeichnis? Eine Endung entscheidet, und unter /assets/ wird
        # ohnehin alles gegen die Platte geprueft — dort liegen auch Verzeichnisse, auf
        # die verlinkt werden darf. Gemessen am 20.12.2026 traegt KEIN Seitenverzeichnis
        # dieser Domain einen Punkt im Namen, die Unterscheidung ist also eindeutig.
        elif href.startswith('/assets/') or (not href.endswith('/')
                                             and os.path.splitext(href)[1]):
            if not _liegt_da(href.strip('/')):
                err(f"Verlinktes Ziel fehlt: {href} (in {p}) (§B5)")
        elif (href if href.endswith('/') else href + '/') not in existing:
            err(f"Interner Link kaputt: {href} (in {p}) (§B5)")
    # Amazon nie hart verlinkt (außer JS baut sie) — im statischen HTML nur data-asin.
    # Das Muster hiess `amazon\.de/dp/` und verlangte `dp` DIREKT hinter der Domain. Die
    # Form, die Adresszeile und SiteStripe liefern, ist aber
    # `amazon.de/<Produktname>/dp/<ASIN>` -- die ging durch, mit richtigem Tag und ohne
    # data-asin (R26 gemessen, an dieser Stelle und am JS-Gate). _AMAZON_LINK deckt beide
    # Stellen, damit sie nicht wieder auseinanderlaufen.
    # DIESELBE Konstante auch in der Schleife. Vorher stand hier ein eigenes,
    # handgeschriebenes Hostmuster -- der Auslöser benutzte _AMAZON_LINK, die Pruefung
    # dahinter die alte Form. Vier Dinge liefen damit durch (R27, je gemessen):
    # `amzn.to` und `amzn.eu` (genau die Formen, deren Tag unsichtbar ist und die der
    # eigene Fehlertext als die gefaehrlichsten benennt), ein Zeilenumbruch nach `<a`,
    # und `AMAZON.DE` in Grossschreibung. re.S und re.I decken die letzten zwei.
    if re.search(_AMAZON_LINK, s, re.I):
        # erlaubt in Schema (offers.url) — prüfe nur echte <a href>
        # Beide Anfuehrungszeichen-Formen: `href='...'` fiel offen, weil der Ausloeser
        # ueber die ganze Seite feuerte und die Schleife danach kein Tag fand (R28).
        for _am2 in re.finditer(r'<a\s[^>]*href\s*=\s*(?:"[^"]*"|\'[^\']*\')[^>]*>',
                                s, re.S | re.I):
            _tag = _am2.group(0)
            # Bis 29.12.2026 galt ein data-asin daneben als Entschuldigung. Die feste Adresse liefe trotzdem ohne Tag und Zaehlung.
            if any(re.search(_AMAZON_LINK, _w, re.I) for _, _w in re.findall(r'href\s*=\s*(["\'])(.*?)\1', _tag, re.S | re.I)):
                err(f'Harter Amazon-Link in {p} (§A3), Kaufknöpfe tragen href="#" und data-asin: {_tag[:140]}')
    # §A3 gilt auch fuer inline <script> einer Seite: Das JS-Gate liest nur
    # assets/js/*.js, das Statik-Gate nur <a href>. Eine Amazon-URL in einem
    # Seiten-Skript war von keinem der beiden erfasst (R27).
    # NUR ausfuehrbare Skripte. Ein `application/ld+json`-Block ist Daten, und dort ist
    # die Amazon-URL ausdruecklich erlaubt (`offers.url`) -- die erste Fassung dieses
    # Gates hat deshalb 30 Produktseiten gemeldet, alle zu Recht gruen.
    # Der TYPE wird geparst, nicht als Substring ueber alle Attribute gesucht. Die erste
    # Fassung schloss jedes <script> aus, dessen Attributtext irgendwo "json" enthielt --
    # vier ausfuehrbare Formen liefen damit durch (`data-json="1"`, `id="jsonld-helper"`,
    # `class="json"`, `type="text/JSONP"`), gemessen in R28.
    _inline = ' '.join(_m3.group(2) for _m3 in
                       re.finditer(r'<script\b(?![^>]*\bsrc=)([^>]*)>(.*?)</script>',
                                   s, re.S | re.I)
                       if not _ist_datenskript(_m3.group(1) or ''))
    _im = re.search(_AMAZON_LINK, _ohne_kommentare(_inline, True), re.I)
    if _im:
        err(f"§A3: {p} schreibt in einem inline <script> eine Amazon-URL "
            f"(\"{_im.group(0)}\") — Kauflinks entstehen ausschliesslich in "
            f"assets/js/main.js aus data-asin")

# ---------- 4 · Sitemap ----------
try:
    xml.dom.minidom.parse('sitemap.xml')
    sm = open('sitemap.xml', encoding='utf-8').read()
    locs = re.findall(r'<loc>([^<]+)</loc>', sm)
    if len(locs) != len(set(locs)): err("Sitemap: doppelte URLs")
    for u in locs:
        path = u.replace('https://smartphone-controller.com', '').strip()
        f = (path.strip('/') + '/index.html') if path not in ('', '/') else 'index.html'
        if not os.path.exists(f): err(f"Sitemap-URL ohne Datei: {u}")
        if '/ratgeber/' in u: err(f"Sitemap enthält ratgeber: {u}")
    # Rückrichtung: indexierbare Seiten in Sitemap?
    for p in pages:
        s = open(p, encoding='utf-8').read()
        if 'noindex' in s: continue
        url = 'https://smartphone-controller.com/' + ('' if p == 'index.html' else os.path.dirname(p) + '/')
        # err statt warn: Eine indexierbare Seite, die nicht in der Sitemap steht,
        # wird schlechter gefunden — das ist ein Fehler, keine Randnotiz. Gemessen
        # vor der Umstellung: 0 Seiten betroffen, die Verschaerfung bricht nichts.
        if url not in locs:
            err(f"§B: Indexierbare Seite fehlt in der Sitemap: {url}")
except Exception as e:
    err(f"Sitemap: {e}")

# robots.txt inhaltlich (§B). Bis 01.10. wurde nur geprueft, DASS die Datei existiert.
# Ein versehentliches "Disallow: /" haette die komplette Domain aus dem Index genommen,
# und alle vier Gates waeren gruen geblieben — der teuerste denkbare Fehler mit der
# billigsten denkbaren Ursache.
if os.path.exists('robots.txt'):
    _rb = open('robots.txt', encoding='utf-8').read()
    # Nur der Block fuer "User-agent: *" zaehlt; die KI-Crawler-Bloecke duerfen eigene
    # Regeln haben.
    _bloecke = re.split(r'(?mi)^User-agent:', _rb)
    _stern = next((b for b in _bloecke if b.strip().startswith('*')), '')
    if not _stern:
        err("§B: robots.txt hat keinen Block fuer \"User-agent: *\"")
    _dis = re.findall(r'(?mi)^\s*Disallow:\s*(\S*)', _stern)
    if '/' in _dis:
        err("§B: robots.txt sperrt mit \"Disallow: /\" die komplette Domain")
    # Die Sitemap-Zeile muss auf unsere Sitemap zeigen.
    _smz = re.search(r'(?mi)^\s*Sitemap:\s*(\S+)', _rb)
    if not _smz:
        err("§B: robots.txt nennt keine Sitemap")
    elif _smz.group(1) != 'https://smartphone-controller.com/sitemap.xml':
        err(f"§B: robots.txt verweist auf die Sitemap {_smz.group(1)}, erwartet ist "
            f"https://smartphone-controller.com/sitemap.xml")
    # Keine URL der Sitemap darf von robots.txt gesperrt sein. Eine Seite anzubieten und
    # gleichzeitig das Crawlen zu verbieten ist ein Widerspruch, den Google meldet.
    if os.path.exists('sitemap.xml'):
        _locs2 = re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml', encoding='utf-8').read())
        for _u in _locs2:
            _pfad = _u.replace('https://smartphone-controller.com', '') or '/'
            for _d in _dis:
                if not _d:
                    continue
                if re.match('^' + re.escape(_d).replace(r'\*', '.*'), _pfad):
                    err(f"§B: sitemap.xml fuehrt {_pfad}, robots.txt sperrt es mit "
                        f"\"Disallow: {_d}\"")

# ---------- 5 · No-JS-Statik (§A2) ----------
# KARTEN zaehlen, nicht Vorkommen des Klassen-Praefix. Bis 21.12.2026 stand hier
# `.count('class="pcard')` -- und `class="pcard` steht NEUNMAL pro Karte: pcard, pcard-img,
# pcard-body, pcard-brand, pcard-name, pcard-claim, pcard-specs, pcard-foot, pcard-actions.
# Die Mindestzahl 20 war damit faktisch 3: Man konnte 21 der 24 Karten von
# /controller/ios/ loeschen und der Lauf blieb gruen. Gemessen, nicht vermutet (echte
# Karten am 21.12.2026: ios 24, android 26, universal 26, produkte 42, finder 16).
# Es ist dieselbe Falle, vor der der Kommentar in gen_hubs.py seit Monaten warnt; sie
# stand nur hier, wo niemand sie gesucht hat.
# Seit dem 22.12.2026 stehen auf dem iPhone-Hub 22 und auf dem Universal-Hub 21 Karten: Fuenf
# Controller, die ihr Listing nur fuer Android fuehrt, sind dort heraus. Die genaue Deckung mit
# products.json prueft weiter unten das Gate zum Zaehler, hier geht es um Anwesenheit.
for f, minimum in [('controller/ios/index.html', 15), ('controller/android/index.html', 20),
                   ('controller/universal/index.html', 15), ('produkte/index.html', 38),
                   # Der Finder lieferte sein Ergebnis bis 21.12.2026 NUR per JavaScript:
                   # `<div id="finderMatches">` ging leer raus, und diese Seite war damit
                   # die einzige Produktseite des Hauses ohne eine einzige statische
                   # Karte -- waehrend sie im Seitentext eine Empfehlung zusagt. Die
                   # Statik kommt jetzt aus scripts/gen_finder.py.
                   #
                   # 10, nicht 16, obwohl heute 16 Karten dastehen. Die Schwelle fragt
                   # ANWESENHEIT ab, die exakte Deckung beweist das --check-Gate darunter.
                   # Mit 16 war sie eine Falle ohne Luft: Faellt EIN Modell unter die
                   # §A6-Schwelle von 3,8 -- gewoehnliche Datenpflege --, bleiben 15
                   # Karten, die Seite ist korrekt, --check sagt "aktuell", und dieses
                   # Gate meldete trotzdem einen §A2-Defekt. Gemessen, nicht vermutet.
                   # Die vier Seiten darueber haben aus demselben Grund Luft (22/15,
                   # 26/20, 21/15, 42/38).
                   ('controller-finder/index.html', 10)]:
    if os.path.exists(f):
        n = len(re.findall(r'<article class="pcard', open(f, encoding='utf-8').read()))
        if n < minimum: err(f"No-JS-Statik: {f} hat nur {n} statische Karten (min {minimum}) (§A2)")
    else:
        err(f"Seite fehlt: {f}")

# Und die Statik des Finders muss zu dem passen, was finder.js HEUTE ausgibt. Ohne diese
# Pruefung waere der Block eine Momentaufnahme: Eine Aenderung an score() oder an
# products.json haette die Tabelle still falsch gemacht, und zwar unsichtbar, weil die
# Kartenzahl dabei gleich bleiben kann.
if not os.path.exists('scripts/gen_finder.py'):
    err("scripts/gen_finder.py fehlt — die Finder-Statik ist dann ungeprueft")
else:
    import shutil as _sh5
    if not _sh5.which('node'):
        # OHNE node ist die Statik UNGEPRUEFT, nicht abweichend. Die erste Fassung
        # schrieb hier "weichen ab", obwohl nichts abwich und die Seite unberuehrt war:
        # gen_finder.py bricht ohne node mit Exit 1 ab, und der Rueckgabewert wurde als
        # Befund gelesen. Das ist genau die Klasse "Fehler mit erfundener Ursache", die
        # finder_probe.js im eigenen Kopfkommentar abhakt.
        # Zweitens aendert err() hier das Verhalten des Deploys: .github/workflows/
        # deploy.yml haelt fest, dass verify ohne node eine WARNUNG und Exit 0 liefert,
        # und kompensiert selbst mit `grep -q 'node fehlt'`. Ein err() an dieser Stelle
        # haette das Commit-Gate auf jeder Maschine ohne node unpassierbar gemacht.
        warn('§A2: node fehlt — die statischen Finder-Empfehlungen wurden NICHT gegen '
             'assets/js/finder.js geprueft. Sie sind in diesem Lauf ungeprueft, nicht '
             'bestaetigt')
    else:
        _rf2 = _gate('gen_finder.py', '--check')
        if _rf2.returncode != 0:
            _l = (_rf2.stdout.strip().splitlines() or [_rf2.stderr.strip()[:200]])[-1]
            err(f"§A2: die statischen Finder-Empfehlungen weichen von dem ab, was "
                f"assets/js/finder.js ausgibt. Fix: python3 scripts/gen_finder.py — {_l}")

# ---------- 6 · Marken-Hubs gegen products.json (§A1, 30.09.2026) ----------
# Die Erfahrungs- und Plattform-Sektionen der vier Marken-Hubs werden generiert und
# tragen Preise, Sterne und Bewertungszahlen im Fließtext. Ändert der preis-loop
# products.json, müssen die Hubs nachgezogen werden, sonst divergiert Geld-Content
# von der Produktwahrheit. Diese Invariante fängt genau das.
if os.path.exists('scripts/gen_brand_sections.py'):
    import subprocess
    # Lief bis hierher ganz ohne `timeout`: ein Haenger haette verify.py unbegrenzt
    # blockiert, und ein Gate, das nicht endet, meldet auch nichts.
    _r = _gate('gen_brand_sections.py', '--check')
    if _r.returncode != 0:
        err(f"Marken-Hubs: gen_brand_sections.py --check schlägt fehl (§A1)\n"
            f"         {_r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else _r.stderr.strip()[:200]}")
    elif 'wären geändert worden: keine' not in _r.stdout:
        _last = _r.stdout.strip().splitlines()[-1]
        err(f"Marken-Hubs sind nicht mehr deckungsgleich mit products.json (§A1). "
            f"Fix: python3 scripts/gen_brand_sections.py — {_last}")

else:
    err("scripts/gen_brand_sections.py fehlt — Marken-Hub-Invariante kann nicht prüfen")

# Die Preisfrage-Seite ist VOLLSTAENDIG gerechnet (Spanne, Median, Baender, Lesezeit) --
# und ihr `--check`-Modus existierte, wurde aber von keinem Gate aufgerufen. Drei
# Mutationen ("mittlere Preis 50 -> 70 €", "30 bis 190 -> 240 €", "28 -> 31 Controller")
# blieben damit gruen (R27). Die Absicherung lag nur in der Idempotenzprobe, und die ist
# ausdruecklich nicht in CI.
if os.path.exists('scripts/gen_preisfrage.py'):
    _rp = _gate('gen_preisfrage.py', '--check')
    if _rp.returncode != 0:
        _zeilen = (_rp.stdout + _rp.stderr).strip().splitlines()
        err(f"§A1: scripts/gen_preisfrage.py --check schlaegt fehl — die Preisfrage-Seite "
            f"weicht von dem ab, was aus products.json folgt. Fix: "
            f"'python3 scripts/gen_preisfrage.py'. {_zeilen[-1][:160] if _zeilen else ''}")
else:
    err('scripts/gen_preisfrage.py fehlt — die Preisfrage-Seite ist dann ungegatet')

# Dieselbe Luecke, zwei Monate spaeter noch einmal (21.12.2026): gen_tablet_hub.py und
# gen_zubehoer_sections.py tragen je einen Beleg-Zwang, ein Aussagen-Gate und ein
# Drift-Gate, und kein Gate rief sie auf. Gefunden hat es eine Gegenprobe, die gruen
# blieb: der G8 Plus (BT+USB-C) als "nur Funk" eingetragen, ein Groessen-Beleg auf einen
# Text gesetzt, den es nicht gibt. Beide Pruefungen stehen im Generator und liefen nur,
# wenn ihn jemand von Hand startete. Der --check-Modus gab zudem auch bei Abweichung 0
# zurueck. gen_pins.py war der dritte Fall (Prueflauf 22.12.2026): Er prueft die Zahlen auf
# den Pinterest-Pins, und mit dem vierten Tablet-Modell stimmte eine nicht mehr. Die Lehre
# vom 04.10. galt fuer EINEN Generator, gebraucht haette sie jeder mit --check: Die Schleife
# unten ist deshalb eine Liste und keine dritte Kopie.
_FIX_PINS = ('BELEGE und Pin-Text in scripts/gen_pins.py anpassen. Der Pin auf Pinterest ist '
             'damit noch nicht ersetzt, das gehoert in den LOOP-STATE')
for _skript, _seiten, _fix in [
        ('gen_tablet_hub.py', 'Tablet-Hub', "'python3 scripts/gen_tablet_hub.py'"),
        ('gen_mini_hub.py', 'Mini-Gamepad-Hub', "'python3 scripts/gen_mini_hub.py'"),
        ('gen_zubehoer_sections.py', 'Zubehoer-Seiten', "'python3 scripts/gen_zubehoer_sections.py'"),
        ('gen_pins.py', 'Pinterest-Pins', _FIX_PINS)]:
    if not os.path.exists('scripts/' + _skript):
        err(f"§A1: scripts/{_skript} fehlt — damit ungegatet: {_seiten}")
        continue
    _rt = _gate(_skript, '--check')
    if _rt.returncode != 0:
        _fehlerzeilen = _rt.stderr.strip().splitlines()
        _abweichung = [z.strip() for z in _rt.stdout.splitlines()
                       if re.search('geändert|ABWEICHUNG|UNGEDECKT', z)]
        _kern = (_fehlerzeilen[-1] if _fehlerzeilen
                 else '; '.join(_abweichung) if _abweichung else 'ohne Ausgabe')
        err(f"§A1/§A5: scripts/{_skript} --check schlaegt fehl ({_seiten}): {_kern[:300]} "
            f"— entweder steht dort etwas anderes, als aus products.json folgt, oder "
            f"ein Beleg traegt nicht mehr. Fix: {_fix}")

# B6: Die vier Bestenlisten waren die SIEBTE Renderstelle fuer Produktdaten und die
# einzige ungegatete -- sechs andere sind am 30.09. geschlossen worden. Gemessen am
# 04.10.: 14 Spec-Chips mit Werten, die products.json nicht fuehrt, null sichtbare
# Bewertungen auf vier Seiten, deren Zweck eine Rangfolge ist, und eine Sortier-Regel,
# die "Ergonomie" nennt -- ein Kriterium, das es im Datenkern nicht gibt.
if os.path.exists('scripts/gen_bestenliste.py'):
    _rb = _gate('gen_bestenliste.py', '--check')
    if _rb.returncode != 0:
        _zb = (_rb.stdout + _rb.stderr).strip().splitlines()
        err(f"§A1: scripts/gen_bestenliste.py --check schlaegt fehl — eine Bestenliste "
            f"weicht von dem ab, was aus products.json folgt. Fix: "
            f"'python3 scripts/gen_bestenliste.py'. {_zb[-1][:160] if _zb else ''}")
else:
    err('scripts/gen_bestenliste.py fehlt — die vier Bestenlisten sind dann ungegatet')

# Massnahme 9: Die fuenf Direktvergleiche waren die ACHTE Renderstelle fuer Produktdaten
# ohne Generator. Gemessen am 06.10.2026: 103 bis 428 Woerter (drei davon Thin Pages nach
# demselben Massstab, den B6 an die Bestenlisten angelegt hat), die Zeilen-Labels liefen
# auseinander, und **die Amazon-Bewertung stand auf zwei von fuenf Seiten** -- auf einer
# Vergleichsseite fehlte also das Signal, nach dem jemand entscheidet. Verfuegbarkeit
# stand auf keiner, obwohl der Backbone Pro in einem der Duelle steht und nicht kaufbar
# ist. Jetzt kommen Tabelle, Siegerbox und Gegenrede aus products.json; redaktionell
# bleiben Paarung, Sieger und Urteil.
if os.path.exists('scripts/gen_vergleich.py'):
    _rv = _gate('gen_vergleich.py', '--check')
    if _rv.returncode != 0:
        _zv = (_rv.stdout + _rv.stderr).strip().splitlines()
        err(f"§A1: scripts/gen_vergleich.py --check schlaegt fehl — ein Direktvergleich "
            f"weicht von dem ab, was aus products.json folgt. Fix: "
            f"'python3 scripts/gen_vergleich.py'. {_zv[-1][:160] if _zv else ''}")
else:
    err('scripts/gen_vergleich.py fehlt — die sieben Direktvergleiche sind dann ungegatet')

# Ein "Mehr erfahren" einer Produktkarte darf nicht auf die eigene Seite zeigen. Gefunden
# beim Umbau auf die Karten-Regel: Auf /zubehoer/handy-kuehler/ zeigten ZWEI von drei
# Karten dorthin statt auf die Produktseite. Die beiden Kuehler hingen damit an keinem
# Kategorie-Hub, und die erste B7-Messung hat das verdeckt statt es zu finden -- sie zaehlte
# jeden Link, auch den aus einem Vergleichssatz, und fand deshalb "jedes Produkt haengt an
# mindestens einer Uebersicht".
# Nur Karten MIT data-product: Eine Karte ohne hat kein bekanntes Ziel. Die einzige (ROG Phone 9 Pro
# auf /gaming-phones/) ist seit dem 29.12.2026 weg, neue meldet produktkarte.OHNE_PRODUKT.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _u = '/' if _f == 'index.html' else '/' + os.path.dirname(_f).replace(os.sep, '/') + '/'
    _m = re.search(r'<main\b.*?</main>', _h, re.S)
    if not _m:
        continue
    for _k in re.finditer(r'<article[^>]*class="[^"]*\bpcard\b[^"]*"[^>]*>.*?</article>',
                          _m.group(0), re.S):
        if 'data-product=' not in _k.group(0):
            continue
        for _a in re.finditer(r'<a[^>]*class="[^"]*btn-detail[^"]*"[^>]*href="([^"]*)"'
                              r'|<a[^>]*href="([^"]*)"[^>]*class="[^"]*btn-detail[^"]*"',
                              _k.group(0)):
            _z = (_a.group(1) or _a.group(2) or '').split('?')[0].split('#')[0]
            if _z.rstrip('/') == _u.rstrip('/'):
                _sl = re.search(r'data-product="([^"]+)"', _k.group(0))
                err(f"§B7: {_f} — die Karte fuer "
                    f"{_sl.group(1) if _sl else '?'} verlinkt \"Mehr erfahren\" auf die "
                    f"Seite selbst statt auf die Produktseite")

# B10 (Heath, das Unerwartete): Wo ein guenstigeres Geschwister DERSELBEN MARKE und
# Kategorie BESSER bewertet ist, steht das auf der Seite des teureren Modells -- an der
# Stelle, an der die Annahme "teurer ist besser" am staerksten wirkt.
# Gemessen am 05.10.2026: Sechs Produkte trifft die Regel, und KEINE ihrer Seiten sagte
# es; vier nannten das guenstigere Modell irgendwo, keine nannte es besser bewertet.
# Geprueft wird die EIGENSCHAFT am ausgelieferten Stand, nicht der Lauf eines Generators:
# Den Block setzen zwei Wege (gen_pages.py und sync_guenstiger.py).
if os.path.exists('scripts/sync_guenstiger.py'):
    _rg = _gate('sync_guenstiger.py', '--check')
    if _rg.returncode != 0:
        _zg = (_rg.stdout + _rg.stderr).strip().splitlines()
        err(f"§B10: scripts/sync_guenstiger.py --check schlaegt fehl. Fix: "
            f"'python3 scripts/sync_guenstiger.py'. {_zg[-1][:160] if _zg else ''}")
else:
    err('scripts/sync_guenstiger.py fehlt — der B10-Hinweis ist dann ungegatet')

try:
    from guenstiger import finden as _b10_finden, MARKER as _B10_M
except Exception as _e:                                       # pragma: no cover
    _b10_finden = None
    err(f'§B10: guenstiger.py nicht importierbar ({_e}) — der Hinweis ist ungegatet')
if _b10_finden is not None:
    for _p10 in items:
        _d10 = (_pfeld(_p10, 'detail') or '').strip('/')
        _f10 = _d10 + '/index.html'
        if not _d10 or not os.path.exists(_f10):
            continue
        _h10 = open(_f10, encoding='utf-8').read()
        _hat = f'<!-- {_B10_M}:START -->' in _h10
        _soll = _b10_finden(_p10, items)
        if _soll is not None and not _hat:
            err(f"§B10: {_f10} — {_pfeld(_soll, 'name')} ist guenstiger UND besser "
                f"bewertet, die Seite sagt es aber nicht. Das ist die Zahl, die gegen "
                f"den eigenen Preis spricht, und sie gehoert auf die Seite")
        elif _soll is None and _hat:
            err(f"§B10: {_f10} fuehrt einen B10-Hinweis, obwohl es kein guenstigeres, "
                f"besser bewertetes Geschwister (mehr) gibt — ein Hinweis auf ein "
                f"Angebot, das es nicht gibt")
        elif _soll is not None:
            # Der genannte Name und beide Zahlen muessen im Block stehen. Drei Loecher,
            # alle im Pruefbericht zu B10 belegt:
            # (1) `.index(END)` brach mit ValueError ab, wenn nur der START-Marker stand.
            #     Ein Gate, das abbricht, prueft nicht nur diesen Fall nicht -- es nimmt
            #     die 250 err()-Stellen mit, die dahinter liegen. Also `find()` + Meldung.
            # (2) `wert not in block` ist ein Teilstring-Test: "88 €" steckt in "188 €",
            #     "4,4" in "14,4". Beide Zahlen werden daher mit Ziffergrenzen geprueft.
            # (3) Ein leerer Name machte die Zusicherung wirkungslos (`'' in x` ist immer
            #     wahr) und lieferte den Linktext "Der Razer </a>". Der Name wird deshalb
            #     im Linktext auf die Zielseite geprueft -- das ist die Aussage, die der
            #     Satz macht -- und ein leerer Name ist selbst der Befund.
            _a10 = _h10.index(f'<!-- {_B10_M}:START -->')
            _e10 = _h10.find(f'<!-- {_B10_M}:END -->')
            if _e10 < _a10:
                err(f"§B10: {_f10} — der B10-Marker hat keinen Partner (START ohne END "
                    f"oder END vor START). Fix: 'python3 scripts/sync_guenstiger.py' "
                    f"bzw. 'python3 scripts/gen_pages.py --regen'")
                continue
            _roh10 = _h10[_a10:_e10]
            _blk = _klartext(_roh10)
            # Der Link wird im auskommentar-befreiten Markup gesucht, nicht im rohen: Ein
            # Block, der komplett in einem HTML-Kommentar steht, traegt sein `<a>` sonst
            # weiter und die Zusicherung haelt an einem unsichtbaren Satz fest.
            _sicht10 = re.sub(r'<!--.*?-->', '', _roh10, flags=re.S)
            _sn, _sc = _bewertung(_soll)
            _nm10 = _pfeld(_soll, 'name').strip()
            _zl10 = (_pfeld(_soll, 'detail') or '').rstrip('/') + '/'
            _lk10 = re.search(rf'<a[^>]*href="{re.escape(_zl10)}"[^>]*>(.*?)</a>',
                              _sicht10, re.S)
            if not _nm10:
                err(f"§B10: {_f10} — das guenstigere Modell traegt in products.json "
                    f"keinen Namen; der Hinweis kann es nicht benennen")
            elif not (_lk10 and _nm10 in _klartext(_lk10.group(1))):
                err(f"§B10: {_f10} — der Hinweis nennt \"{_nm10}\" nicht im Linktext auf "
                    f"{_zl10} (Fix: 'python3 scripts/sync_guenstiger.py' bzw. "
                    f"'python3 scripts/gen_pages.py --regen')")
            for _was, _wert in (('Sterne', _sterne_text(_sn)),
                                ('Preis', f"{_preis_zahl(_soll)} €")):
                if not re.search(rf'(?<![\d,.]){re.escape(str(_wert))}(?!\d)', _blk):
                    err(f"§B10: {_f10} — der Hinweis nennt {_was} \"{_wert}\" nicht "
                        f"(Fix: 'python3 scripts/sync_guenstiger.py' bzw. "
                        f"'python3 scripts/gen_pages.py --regen')")

    # Der Gegentest ueber ALLE Seiten. Die Schleife oben laeuft ueber products.json und
    # sieht deshalb nur Produktseiten: Ein Block auf einer Blog- oder Hub-Seite war fuer
    # §B10 unsichtbar (gemessen am 05.10.2026, je ein eingeschmuggelter Block auf
    # blog/hall-effect-erklaert/ und controller/universal/ blieb gruen). "Wo nicht, steht
    # keiner" gilt fuer die ganze Site, nicht fuer die 42 Seiten der Datei.
    _b10_ok = {(_pfeld(_p10, 'detail') or '').strip('/') + '/index.html' for _p10 in items}
    for _f10 in pages:
        if (f'<!-- {_B10_M}:START -->' in open(_f10, encoding='utf-8').read()
                and _f10 not in _b10_ok):
            err(f"§B10: {_f10} fuehrt einen B10-Hinweis, ist aber keine Produktseite — "
                f"der Hinweis gehoert auf die Seite des teureren Modells, sonst nirgends")

# B11 (Dunford, Obviously Awesome): Die echte Alternative des Lesers ist Amazon selbst und
# ein Video, nicht ein anderer Blog. Gemessen am 05.10.2026 ueber alle 127 Seiten: "YouTube"
# stand auf 0 Seiten, "Amazon" auf der Startseite dreimal im Seiteninhalt und jedes Mal
# als Datenquelle (mit Footer vier, die vierte ist der Provisionshinweis).
# Positioniert wurde gegen "klassische Affiliate-Seiten" -- gegen einen Gegner, den der
# Leser gar nicht erwaegt. Drei Eigenschaften, alle am ausgelieferten Stand:
if os.path.exists('scripts/sync_positionierung.py'):
    _rp11 = _gate('sync_positionierung.py', '--check')
    if _rp11.returncode != 0:
        _z11 = (_rp11.stdout + _rp11.stderr).strip().splitlines()
        err(f"§B11: scripts/sync_positionierung.py --check schlaegt fehl. Fix: "
            f"'python3 scripts/sync_positionierung.py'. {_z11[-1][:160] if _z11 else ''}")
else:
    err('scripts/sync_positionierung.py fehlt — die Positionierung ist dann ungegatet')

try:
    from positionierung import (MARKER as _B11_M, SEITEN as _B11_S, ZAHLWORT as _B11_W,
                                fakten as _b11_fakten, _spanne as _b11_spanne,
                                schwaechen as _b11_schwaechen)
except Exception as _e:                                       # pragma: no cover
    _B11_M = None
    err(f'§B11: positionierung.py nicht importierbar ({_e}) — die Positionierung ist '
        f'ungegatet')
if _B11_M:
    _f11 = _b11_fakten(items)
    _b11_soll = {d for d, _ in _B11_S}
    # 1 · Die Zahlen im Block muessen die gemessenen sein. Teilstring-Tests waeren hier
    # besonders wertlos: "42" steckt in "142" und "13" in "130". Darum Ziffergrenzen,
    # dieselbe Lehre wie bei §B10.
    _b11_zahlen = {
        'start': (('Produktseiten mit Kompatibilitaets-Aussage', _f11['kompat']),
                  ('davon mit Negativzeile', _f11['kompat_nein']),
                  ('Produkte', _f11['produkte']),
                  ('Controller', _f11['controller']),
                  ('Controller unter der Schwelle', _f11['unter_schwelle']),
                  ('Seiten mit B10-Hinweis', _f11['guenstiger'])),
        'methode': (('Produkte', _f11['produkte']),
                    ('eigene Tests', _f11['tests']),
                    ('Kurzchecks', _f11['kurzchecks'])),
    }
    for _d11, _art11 in _B11_S:
        if not os.path.exists(_d11):
            err(f"§B11: {_d11} fehlt — die Seite traegt die Positionierung")
            continue
        _h11 = open(_d11, encoding='utf-8').read()
        _a11 = _h11.find(f'<!-- {_B11_M}:START -->')
        _e11 = _h11.find(f'<!-- {_B11_M}:END -->')
        if _a11 < 0:
            err(f"§B11: {_d11} traegt keinen Positionierungs-Block (Fix: "
                f"'python3 scripts/sync_positionierung.py')")
            continue
        if _e11 < _a11:
            err(f"§B11: {_d11} — der Marker hat keinen Partner (START ohne END oder END "
                f"vor START). Fix: 'python3 scripts/sync_positionierung.py'")
            continue
        # BEIDE Marker zaehlen. Die erste Fassung zaehlte nur START und nahm von END das
        # erste Vorkommen: Ein verwaistes zweites END blieb damit stumm gruen, obwohl
        # "Marker gepaart" als gepruefte Eigenschaft ausgewiesen war. Folgenlos fuer den
        # Leser, aber es verschiebt beim naechsten Umzug die Reichweite von `entferne()`.
        for _mk11, _nz11 in ((f'<!-- {_B11_M}:START -->', _h11.count(f'<!-- {_B11_M}:START -->')),
                             (f'<!-- {_B11_M}:END -->', _h11.count(f'<!-- {_B11_M}:END -->'))):
            if _nz11 != 1:
                err(f"§B11: {_d11} traegt den Marker {_mk11} {_nz11}x, erwartet genau 1")
        if (_h11.count(f'<!-- {_B11_M}:START -->') != 1
                or _h11.count(f'<!-- {_B11_M}:END -->') != 1):
            continue
        _t11 = _klartext(_h11[_a11:_e11])
        for _was11, _wert11 in _b11_zahlen[_art11]:
            if not re.search(rf'(?<![\d,.]){_wert11}(?!\d)', _t11):
                err(f"§B11: {_d11} — der Block nennt die gemessene Zahl {_wert11} "
                    f"({_was11}) nicht (Fix: 'python3 scripts/sync_positionierung.py')")
        # Und die Gegenrichtung (P-11, Mechanismus 2): KEINE Zahl im Block darf
        # ungedeckt sein. Die Anwesenheitspruefung allein genuegt nicht, weil "42"
        # zweimal im Abschnitt steht: Wird eine der beiden zu "142", bleibt die andere
        # stehen und die Eigenschaft gilt weiter. Gemessen am 05.10.2026 -- diese Form
        # wurde nur ueber den Zeichenvergleich des Sync-Skripts rot, nicht ueber §B11.
        _txt11 = _t11
        for _nm11 in sorted({_pfeld(_p, _k) for _p in items for _k in ('name', 'brand')}, key=len, reverse=True):
            if _nm11:
                _txt11 = _txt11.replace(_nm11, ' ')
        _txt11 = re.sub(r'\b(iPhone|iPad|iOS|Android|Galaxy|Generation|Gen\.?)\s*\d+',
                        ' ', _txt11)
        _erl11 = {str(_v) for _v in _f11.values() if _v is not None}
        _erl11.add(_sterne_text(A6_SCHWELLE))
        for _z11 in re.findall(r'\d+(?:,\d+)?', _txt11):
            if _z11 not in _erl11:
                err(f"§B11: {_d11} — die Zahl {_z11} im Positionierungs-Block ist aus "
                    f"keiner Regel abgeleitet (gedeckt waeren {sorted(_erl11)}). Fix: "
                    f"'python3 scripts/sync_positionierung.py'")
        if _art11 == 'start':
            # 2 · Die Alternative muss BENANNT sein. Das ist die Massnahme selbst: Ein
            # Positionierungs-Abschnitt, der Amazon und das Video nicht nennt, positioniert
            # wieder gegen niemanden.
            for _alt11 in ('Amazon', 'Video'):
                if _alt11 not in _t11:
                    err(f"§B11: {_d11} — der Positionierungs-Abschnitt nennt \"{_alt11}\" "
                        f"nicht; er soll die echte Alternative benennen")
            if _b11_spanne(_f11) not in _t11:
                err(f"§B11: {_d11} — die Lesezeit-Spanne \"{_b11_spanne(_f11)}\" steht "
                    f"nicht im Block (Fix: 'python3 scripts/sync_positionierung.py')")
            # Die Zahl der Schwaechen steht als WORT im Satz ("mindestens zwei"), also
            # faellt sie durch die Ziffernpruefung oben. Geprueft wird deshalb das Wort,
            # das die Regel fuer den gemessenen Mindestwert rendert.
            _w11 = str(_B11_W.get(_f11['min_cons'], _f11['min_cons']))
            if _w11 not in _t11:
                err(f"§B11: {_d11} — der Block nennt die gemessene Mindestzahl der "
                    f"Schwaechen (\"{_w11}\") nicht (Fix: "
                    f"'python3 scripts/sync_positionierung.py')")
    for _f11n in pages:
        if (f'<!-- {_B11_M}:START -->' in open(_f11n, encoding='utf-8').read()
                and _f11n not in _b11_soll):
            err(f"§B11: {_f11n} fuehrt einen Positionierungs-Block, gehoert aber nicht zu "
                f"den drei Seiten, die ihn tragen")


    # 3 · Solange nicht JEDES Produkt einen eigenen Test hat, soll keine Methodenseite eine
    # All-Aussage ueber eigene Tests machen. Genau die stand bis zum 05.10. auf beiden:
    # "Jeder Controller wird ueber mehrere Wochen im echten Gaming-Alltag getestet",
    # waehrend die Startseite daneben "13 von 42" sagte und 13 Seiten einen Test tragen.
    #
    # WAS DIESE PRUEFUNG IST, UND WAS SIE NICHT IST. Sie sucht ein SPRACHMUSTER, kein
    # Datum. Die erste Fassung hat sich im Kommentar "Eigenschaft statt Satz" genannt und
    # das nicht eingeloest: Von zehn echten All-Aussagen fing sie eine (Verb zuerst,
    # Fuellwort zwischen Quantor und Nomen, "Test" als Substantiv, "Geraet" statt
    # "Modell", "kein X ohne Test" rutschten durch), und neun legitime Saetze wurden rot,
    # darunter die Korrektur "NICHT jeder Controller ist von uns getestet" -- die Meldung
    # schnitt das "Nicht" ab und legte der Seite das Gegenteil in den Mund.
    # Jetzt: zwei Satzstellungen, Fuellwoerter, mehr Nomen und Verben, die Sonderform
    # "kein X ohne Test", und drei Ausnahmen (Verneinung, Frage, Satz nennt die gemessene
    # Zahl). Eine Verneinung IN einer Aussage, die daneben einen All-Anspruch erhebt,
    # findet sie weiterhin nicht, und ein deutscher Satz laesst sich immer so bauen, dass
    # ein Muster ihn verfehlt. Das ist eine Stichprobe auf die bekannten Formen, kein
    # Beweis -- so steht es auch in P-16 und im Protokoll.
    _B11_NOMEN = r'(?:Controller|Modelle?n?|Produkte?n?|Ger(?:ä|ae)te?n?|Gamepads?)'
    _B11_QUANT = r'(?:jede[rsmn]?|alle[nrs]?|s(?:ä|ae)mtliche[nrs]?)'
    _B11_TEST = (r'(?:getestet|testen|teste|gepr(?:ü|ue)ft|durchlaufen|'
                 r'Test\b|Tests\b|Testprozess)')
    # Die zweite Satzstellung nimmt NUR die Test-Verben. Mit "geprueft" und den
    # Substantiven darin genuegte irgendein Testwort, gefolgt von irgendeinem Quantor
    # binnen 120 Zeichen -- und auf einer Methodenseite ist genau dieses Vokabular der
    # Normalfall: "Im Test zeigte sich, dass alle Controller mit Android laufen" wurde
    # rot, eine Aussage, die mit eigenen Tests gar nichts zu tun hat. Gemessen fielen so
    # 7 von 14 legitimen Saetzen; mit dieser Zeile ist es einer, und der steht als
    # genannte Grenze unten.
    _B11_TEST2 = r'(?:getestet|testen|teste|durchlaufen)'
    _B11_ALL = re.compile(
        rf'{_B11_QUANT}\s+(?:\w+\s+){{0,2}}{_B11_NOMEN}\b[^.!?]{{0,120}}?\b{_B11_TEST}'
        rf'|\b{_B11_TEST2}\b[^.!?]{{0,120}}?{_B11_QUANT}\s+(?:\w+\s+){{0,2}}{_B11_NOMEN}\b'
        rf'|\bkein(?:e[nrs]?)?\s+(?:\w+\s+){{0,2}}{_B11_NOMEN}\b[^.!?]{{0,70}}\bohne\b'
        rf'[^.!?]{{0,50}}\bTest', re.I)
    _B11_VERNEINT = re.compile(r'\b(nicht|nie|niemals|selten|nur wenige|nein)\b', re.I)
    # Die Schwelle haengt an der Klasse, die der Satz nennt: "Jeder CONTROLLER wird
    # getestet" ist wahr, sobald alle 28 Controller einen Test tragen, auch wenn die 14
    # Zubehoerteile keinen haben. Die erste Fassung verglich immer gegen alle 42 und
    # haette diesen richtigen Satz blockiert.
    for _d11, _art11 in _B11_S:
        if _art11 != 'methode' or not os.path.exists(_d11):
            continue
        for _satz in re.split(r'(?<=[.!?])\s+', _klartext(open(_d11, encoding='utf-8').read())):
            _m11 = _B11_ALL.search(_satz)
            if not _m11:
                continue
            _kein = _m11.group(0).lower().startswith('kein')
            if (not _kein and _B11_VERNEINT.search(_satz)) or _satz.rstrip().endswith('?'):
                continue            # Verneinung oder Frage ist keine All-Behauptung
            _ctrl11 = re.search(r'Controller', _m11.group(0), re.I)
            _ist, _soll11 = ((_f11['tests_controller'], _f11['controller']) if _ctrl11
                             else (_f11['tests'], _f11['produkte']))
            # Die Ausnahme gilt der FORM, nicht jeder Ziffer im Satz: entweder steht die
            # gemessene Zahl in einer einschraenkenden Wendung ("13 davon", "13 von 42"),
            # oder Zahl UND Grundgesamtheit stehen beide da ("Von allen 42 Produkten
            # tragen 13 einen eigenen Test"). Vorher genuegte eine nackte 13 irgendwo, und
            # "ein 13-Punkte-Test im Alltag" war damit freigestellt.
            # BEKANNTE GRENZE: "Alle Modelle werden getestet, 13 davon besonders
            # gruendlich" bleibt gruen. Der Satz nennt die Zahl in der richtigen Form und
            # erhebt daneben trotzdem einen All-Anspruch; der Unterschied zur wahren
            # Startseiten-Fassung liegt allein im Verb (gepruefT gegen getesteT). Das
            # trennt kein Muster, und es wird hier auch nicht behauptet.
            if (re.search(rf'(?<![\d,.]){_ist}(?!\d)\s*(?:von|der|davon|/)\b', _satz)
                    or (re.search(rf'(?<![\d,.]){_ist}(?!\d)', _satz)
                        and re.search(rf'(?<![\d,.]){_soll11}(?!\d)', _satz))):
                continue            # der Satz nennt die gemessene Zahl in ihrer Rolle
            if _ist < _soll11:
                _zit = re.sub(r'[¶\s]+', ' ', _satz).strip()
                err(f"§B11: {_d11} behauptet im Satz \"{_zit[:140]}\", aber nur "
                    f"{_ist} von {_soll11} tragen einen eigenen Test — eine All-Aussage "
                    f"auf der Methodenseite ist genau da falsch, wo der Leser sie prueft")

# ---------- §A6 · mindestens zwei echte Schwaechen je Produktseite ----------
# Der ungegatete Teil der Verfassung: "Jedes Review nennt mindestens zwei echte
# Schwaechen." Das stand seit dem ersten Tag als Gesetz da und wurde von NICHTS geprueft,
# aufgefallen erst, als B11 den Satz auf die Startseite geschrieben hat. Auf den 29
# generierten Seiten faengt der §A1-Zeichenvergleich eine geloeschte Schwaeche zufaellig
# mit; die 13 handgepflegten Reviews hatten gar keinen Rueckhalt (gemessen: eine
# Review-Seite von 4 auf 1 Schwaeche gekuerzt, Lauf blieb gruen).
# Gemessen am 05.10.2026: 42 Seiten, Minimum 2, Verteilung 16x2 / 16x3 / 9x4 / 1x5.
# EIGENER try: Ein Verfassungs-Gate darf nicht daran haengen, ob die Positionierung
# importierbar ist -- sonst schaltet das Entfernen einer Massnahme ein Gesetz mit ab.
try:
    from positionierung import schwaechen as _schwaechen
except Exception as _e:                                       # pragma: no cover
    _schwaechen = None
    err(f"§A6: die Schwaechen-Zaehlung ist nicht importierbar ({_e}) — damit ist das "
        f"Gesetz 'jedes Review nennt mindestens zwei echte Schwaechen' ungegatet")
if _schwaechen is not None:
    for _p6 in items:
        _d6 = (_pfeld(_p6, 'detail') or '').strip('/') + '/index.html'
        if not _pfeld(_p6, 'detail') or not os.path.exists(_d6):
            continue
        _n6 = _schwaechen(open(_d6, encoding='utf-8').read())
        if _n6 < 2:
            err(f"§A6: {_d6} nennt {_n6} Schwaeche(n), gefordert sind mindestens zwei. "
                f"Ein Review ohne echte Schwaechen ist eine Werbeseite, und die "
                f"Startseite behauptet das Gegenteil fuer alle {len(items)} "
                f"Produktseiten")

# B9 (Cialdini, Autoritaet am Entscheidungspunkt): Die Beschriftung des Detail-Knopfs
# sagt, WAS den Leser erwartet -- ein eigener Test oder ein Datenblatt. Gemessen am
# 05.10.2026 ueber alle 200 Produktkarten der Site, VOR der Massnahme:
#   66 zeigten auf einen eigenen Test und sagten "Mehr erfahren"  (Signal verschenkt)
#   95 zeigten auf ein Datenblatt und sagten dasselbe             (nichtssagend)
#    2 zeigten auf ein Datenblatt und sagten "Zum Test"           (schlicht falsch)
# Dazu benannte main.js jeden Knopf um, dessen Text auf /zum test|details/i passte, und
# loeschte damit 35 der 37 richtigen Beschriftungen. Die zwei "Zum Kurzcheck" ueberlebten
# die Regel -- auf zwei von 200 Karten war die Unterscheidung also auch mit JavaScript da,
# auf 198 nicht. Drei Eigenschaften:
from produktdaten import (detail_label as _b9_label, LABEL_TEST as _B9_T,
                          LABEL_DATENBLATT as _B9_D, BTN_DETAIL as _B9_MUSTER,
                          btn_ziel_text as _b9_ziel, PRODUKT_PRAEFIXE as _B9_P)

_B9_A = re.compile(_B9_MUSTER)
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    # Weiterleitungs-Stubs ueberspringen, aber NICHT jede Seite mit `noindex`: 404.html
    # traegt `noindex, follow` im Head und steht trotzdem ausdruecklich in `pages`
    # ("sonst waere sie die einzige ausgelieferte HTML-Datei ohne Gate"). Die erste
    # Fassung sprang ueber sie hinweg und liess damit genau die Datei ungeprueft, die der
    # Kommentar oben aufnimmt.
    if 'http-equiv="refresh"' in _h[:_h.find('</head>') + 7]:
        continue
    _h2 = re.sub(r'<!--.*?-->', ' ', _h, flags=re.S)
    for _m in _B9_A.finditer(_h2):
        _z, _x = _b9_ziel(_m)
        if not _z.startswith(_B9_P):
            continue
        _soll = _b9_label(_z)
        if _x.strip() != _soll:
            err(f"§B9: {_f} beschriftet den Knopf zu {_z} mit \"{_x.strip()}\", "
                f"abgeleitet waere \"{_soll}\" — "
                f"'python3 scripts/sync_product_values.py' bzw. den Generator laufen lassen")

# Drei Skripte bauten selbst Karten und fuehrten die Regel deshalb ein zweites Mal. Seit dem 23.12.2026 baut keines mehr eine,
# das prueft der Abschnitt "Eine Vorlage fuer die grosse Produktkarte".

# main.js darf die Beschriftung NICHT zur Laufzeit ueberschreiben. Genau das hat sie
# geloescht, und §A2 verlangt ohnehin, dass JS identisches Markup hydratisiert.
if os.path.exists('assets/js/main.js'):
    _mj9 = _ohne_kommentare(open('assets/js/main.js', encoding='utf-8').read(), True)
    # Geprueft wird die EIGENSCHAFTS-KLASSE, nicht eine Schreibweise. Die erste Fassung
    # suchte woertlich `detailLink.textContent =` -- `innerHTML`, `innerText` und ein
    # anderer Variablenname blieben still gruen, obwohl sie dasselbe tun. Das ist die
    # Lehre dieses Pakets ("ein Gate, das die Erwaehnung prueft, prueft nicht die
    # Verwendung") eine Ebene tiefer, und `innerHTML` ist genau die Variante, die jemand
    # beim naechsten "for consistency" tippt.
    # Der Variablenname wird aus dem `.btn-detail`-Query ABGELEITET, nicht geraten.
    _b9_vars = set(re.findall(r'(?:const|let|var)\s+(\w+)\s*=\s*[^;\n]*'
                              r'querySelector(?:All)?\([^)]*btn-detail', _mj9))
    _b9_schreib = r'(?:textContent|innerText|innerHTML|outerHTML|replaceChildren|' \
                  r'insertAdjacentHTML|append|textContent)'
    for _v in _b9_vars or {'detailLink'}:
        if re.search(rf'\b{re.escape(_v)}\s*\.\s*{_b9_schreib}\s*(?:=[^=]|\()', _mj9):
            err(f"§B9/§A2: assets/js/main.js schreibt die Beschriftung des Detail-Knopfs "
                f"zur Laufzeit um (ueber `{_v}`) — damit sieht der Leser mit JavaScript "
                f"etwas anderes als der ohne, und das Autoritaetssignal der Karte ist weg")

# B8 (Cialdini): Sternzahl und Bewertungszahl sind ZWEI Signale. "4,8 aus 12 Bewertungen"
# und "4,4 aus 3.147" sind sehr verschiedene Aussagen, und wer nur den Wert zeigt, zeigt
# die halbe. Gemessen am 04.10. stand der Wert in 26px/800 und die Anzahl in 11px im
# schwaechsten Farbton des Systems -- Faktor 2,4 in der Groesse, blassester Ton.
#
# ZWEITE FASSUNG. Die erste hatte in beide Richtungen Loecher, und beide Male an der
# Stelle, an der sie die eigentliche Arbeit tun sollte:
#   · `<div class="rb-count">([^<]*)</div>` verlangte reinen Text. Die Anzahl mit
#     <strong> hervorzuheben -- also genau das, was B8 will -- machte den Lauf ROT.
#     Umgekehrt genuegte IRGENDEINE Ziffer: "Platz 3" kam durch.
#   · `if _st and _lab:` ohne `else` hat sich still abgeschaltet. Sechs Formen mit FUENF
#     vollen Sternen neben "8,7 von 10" blieben gruen -- `.stars` als <span>, mit zweiter
#     Klasse, mit einfachen Anfuehrungszeichen, ohne rb-label, "von 10 Punkten", "von
#     zehn". Und die Glyphen-GESAMTzahl wurde nie geprueft: ★★★★☆☆☆ ging durch.
# Das wiegt besonders, weil die vier Seiten mit Zehner-Skala die HANDGEPFLEGTEN sind --
# dort gibt es keinen Generator-Abgleich, der einspringt.
_B8_ZAHL = re.compile(r'\d')
_B8_WORT = re.compile(r'Bewertung', re.I)


def _b8_text(_s):
    """Tag-freier Text eines Fragments, Entities aufgeloest."""
    return html.unescape(re.sub(r'<[^>]+>', ' ', _s))


def _b8_element(_bd, _klasse):
    """Inhalt des ERSTEN Elements mit dieser Klasse, per Tag-Zaehlung statt Regex.

    Tag-unabhaengig (div, span, p) und klassen-token-genau, damit "stars rb-stars"
    genauso trifft wie "stars".
    """
    _m = re.search(r'<([a-z]+)[^>]*class\s*=\s*["\'][^"\']*\b'
                   + _klasse + r'\b[^"\']*["\'][^>]*>', _bd, re.I)
    if not _m:
        return None
    _tag = _m.group(1).lower()
    _tiefe, _i = 1, _m.end()
    for _t in re.finditer(rf'<{_tag}\b|</{_tag}\s*>', _bd[_i:], re.I):
        _tiefe += 1 if not _t.group(0).startswith('</') else -1
        if _tiefe == 0:
            return _bd[_i:_i + _t.start()]
    return _bd[_i:]


for _f in pages:
    _roh = open(_f, encoding='utf-8').read()
    # Kommentare und nicht ausgelieferte Container raus: ein Badge in <template> oder in
    # einem Kommentar steht nicht auf der Seite und darf nicht geprueft werden.
    _h = re.sub(r'<!--.*?-->', ' ', _roh, flags=re.S)
    _h = re.sub(r'<(template|noscript|script|style)\b.*?</\1>', ' ', _h, flags=re.S)
    if 'rating-badge' not in _h:
        continue
    _badges = []
    for _bm in re.finditer(r'<div[^>]*class\s*=\s*["\'][^"\']*\brating-badge\b', _h):
        _tiefe, _ende = 0, None
        for _m in re.finditer(r'<div\b|</div\s*>', _h[_bm.start():]):
            _tiefe += 1 if not _m.group(0).startswith('</') else -1
            if _tiefe == 0:
                _ende = _bm.start() + _m.end()
                break
        if _ende is None:
            err(f"§B8: {_f} hat ein rating-badge, dessen <div> nicht geschlossen wird")
            continue
        _badges.append(_h[_bm.start():_ende])
    for _bd in _badges:
        _num_r = _b8_element(_bd, 'rb-num')
        if _num_r is None:
            err(f"§B8: {_f} hat ein rating-badge ohne Wert (rb-num)")
            continue
        _num = _b8_text(_num_r).strip()
        # 1 · Die Anzahl steht da, als ANZAHL -- Ziffer UND das Wort "Bewertung".
        _cnt_r = _b8_element(_bd, 'rb-count')
        if _cnt_r is None:
            err(f"§B8: {_f} zeigt die Bewertung {_num}, aber kein `.rb-count` — Wert und "
                f"Anzahl sind zwei Signale, und eines davon fehlt")
            continue
        _cnt = _b8_text(_cnt_r)
        if not (_B8_ZAHL.search(_cnt) and _B8_WORT.search(_cnt)):
            err(f"§B8: {_f} — `.rb-count` nennt keine Bewertungszahl "
                f"(\"{' '.join(_cnt.split())[:60]}\"). Eine Ziffer allein genuegt nicht")
        # 2 · Nicht als Fussnote gesetzt.
        if re.search(r'<[a-z]+[^>]*\brb-count\b[^>]*style="[^"]*font-size', _bd) or \
                re.search(r'<[a-z]+[^>]*style="[^"]*font-size:\s*(?:[0-9]|1[01])px[^"]*"'
                          r'[^>]*>[^<]*\d[^<]*Bewertung', _bd, re.I):
            err(f"§B8: {_f} setzt die Bewertungszahl als Inline-Fussnote statt in "
                f"`.rb-count` mit eigener Regel")
        # 3 · Glyphen gegen die GENANNTE Skala. Fehlt eine der beiden Angaben, ist das
        #     ein Befund und kein Grund, die Pruefung zu ueberspringen.
        _st_r = _b8_element(_bd, 'stars')
        _lab_r = _b8_element(_bd, 'rb-label')
        if _st_r is None:
            err(f"§B8: {_f} zeigt {_num} ohne Sterne-Darstellung (`.stars`) — dann ist "
                f"die Skalentreue nicht pruefbar")
            continue
        if _lab_r is None:
            err(f"§B8: {_f} zeigt Sterne ohne Skalen-Angabe (`.rb-label`) — dann ist "
                f"nicht pruefbar, worauf sich {_num} bezieht")
            continue
        _lz = re.search(r'(\d+)', _b8_text(_lab_r))
        _nz = re.search(r'(\d+(?:[.,]\d+)?)', _num)
        if not _lz or not _nz:
            err(f"§B8: {_f} — Skala oder Wert nicht als Zahl lesbar "
                f"(Wert \"{_num[:20]}\", Skala \"{_b8_text(_lab_r).strip()[:20]}\")")
            continue
        _glyph = _b8_text(_st_r)
        _voll, _leer = _glyph.count('★'), _glyph.count('☆')
        if _voll + _leer != 5:
            err(f"§B8: {_f} zeigt {_voll + _leer} Sterne-Glyphen statt 5 "
                f"({_voll}x voll, {_leer}x leer) — eine Fuenfer-Darstellung hat fuenf")
            continue
        _skala = int(_lz.group(1))
        _wert = float(_nz.group(1).replace(',', '.'))
        _soll = max(0, min(5, round(_wert / _skala * 5))) if _skala else 0
        if _voll != _soll:
            err(f"§B8: {_f} zeigt {_voll} volle Sterne fuer \"{_num} von {_skala}\" — "
                f"auf einer Fuenfer-Darstellung sind das {_soll}")

# B7: Der Rueckweg. Jede Produktseite verlinkt zurueck auf jede Uebersicht, die sie
# fuehrt. Gemessen am 04.10., VOR dieser Massnahme: Alle vier Marken-Hubs verlinkten
# lueckenlos ihre Produkte, und alle 14 Produkte dieser Marken verlinkten NICHT zurueck;
# 29 von 42 Produktseiten nannten keinen einzigen Plattform-Hub. Die Verlinkung war nicht
# duenn, sie war EINSEITIG -- genau das meint B7 mit "systematisch statt punktuell".
#
# Geprueft wird die EIGENSCHAFT am ausgelieferten Stand, nicht der Lauf eines Generators:
# Den Block setzen zwei verschiedene Wege (gen_pages.py fuer /produkte/, sync_hublinks.py
# fuer die handgepflegten Reviews), und ein Gate, das nur einen davon kennt, deckt die
# Haelfte nicht ab.
if os.path.exists('scripts/sync_hublinks.py'):
    _rh = _gate('sync_hublinks.py', '--check')
    if _rh.returncode != 0:
        _zh = (_rh.stdout + _rh.stderr).strip().splitlines()
        err(f"§B7: scripts/sync_hublinks.py --check schlaegt fehl. Fix: "
            f"'python3 scripts/sync_hublinks.py'. {_zh[-1][:160] if _zh else ''}")
else:
    err('scripts/sync_hublinks.py fehlt — der Rueckweg ist dann ungegatet')

try:
    from hublinks import (taxonomie_karte as _b7_karte, _rumpf as _b7_rumpf,
                          _kartenziele as _b7_ziele)
    _B7_KARTE, _B7_OHNE_H1 = _b7_karte()
except Exception as _e:                                       # pragma: no cover
    _B7_KARTE, _B7_OHNE_H1 = None, []
    err(f'§B7: hublinks nicht importierbar ({_e}) — der Rueckweg-Gate faellt aus')
for _u7 in _B7_OHNE_H1:
    err(f"§B7: {_u7} ist eine Uebersicht ohne <h1>. Ohne sie gibt es keine Beschriftung, "
        f"und der Rueckweg zeigt die nackte URL als Satzbaustein")
if _B7_KARTE is not None:
    for _p in items:
        _det = (_pfeld(_p, 'detail') or '').rstrip('/')
        _f7 = _det.lstrip('/') + '/index.html'
        if not _det or not os.path.exists(_f7):
            continue
        _soll = {_u.rstrip('/') for _u, _ in _B7_KARTE.get(_det, [])}
        if not _soll:
            err(f"§B7: {_f7} steht in keiner Uebersicht — die Produktseite ist dann nur "
                f"ueber die Suche erreichbar")
            continue
        _ist = {_m.group(1).rstrip('/') for _m in
                re.finditer(r'href="(/[^"#?]*)"',
                            _b7_rumpf(open(_f7, encoding='utf-8').read()))}
        _fehlt = sorted(_soll - _ist)
        if _fehlt:
            err(f"§B7: {_f7} wird von {', '.join(sorted(_soll))} gefuehrt, verlinkt aber "
                f"nicht zurueck auf {', '.join(_fehlt)} — "
                f"'python3 scripts/sync_hublinks.py' bzw. 'gen_pages.py --regen'")

# Zwei Eigenschaften, die der Generator herstellt und die deshalb am AUSGELIEFERTEN Stand
# nachgewiesen werden, nicht an seinem Quelltext:
#   1. Die Sortier-Begruendung steht INNERHALB des Blocks. Ein stehengebliebener
#      Hand-Satz daneben hiesse: zwei Regeln auf einer Seite, die sich widersprechen.
#      Genau so war es, bevor der Generator kam (die "Ergonomie"-Fassung).
#   2. Die ItemList fuehrt dieselben Produkte in derselben Reihenfolge wie die Karten.
#      Eine Rangfolge, deren Schema eine andere Ordnung behauptet als die Seite, ist
#      §A4-Verstoss am Kern: Das Schema IST die sichtbare Wahrheit.
try:
    from gen_bestenliste import LISTEN as _B6_LISTEN, vollname as _b6_vollname
except Exception as _e:                                       # pragma: no cover
    _B6_LISTEN = []
    err(f'§A1: gen_bestenliste nicht importierbar ({_e}) — die Bestenlisten-Gates '
        f'fallen damit aus')
for _ld in _B6_LISTEN:
    _bf = _ld['datei']
    if not os.path.exists(_bf):
        err(f"§A1: {_bf} aus gen_bestenliste.LISTEN fehlt")
        continue
    _bt = open(_bf, encoding='utf-8').read()
    _a, _e2 = _bt.find('<!-- BESTEN:START -->'), _bt.find('<!-- BESTEN:END -->')
    if _a < 0 or _e2 < 0:
        err(f"§A1: {_bf} hat keinen BESTEN-Block mehr — die Bestenliste ist dann wieder "
            f"Handtext (Fix: 'python3 scripts/gen_bestenliste.py')")
        continue
    _innen, _ausserhalb = _bt[_a:_e2], _bt[:_a] + _bt[_e2:]
    # Ankern am KRITERIEN-Vokabular. Zwei Fassungen, zwei Befunde, beide aus derselben
    # Zeile -- das Muster aus P-13 Mechanismus 16:
    #   1. Die nackte Zeichenkette "Sortiert nach" machte einen legitimen Satz rot
    #      ("Sortiert nach Veroeffentlichung findest du unsere Tests im Blog").
    #   2. Der Zusatz "mindestens ein 'und'" hatte Loch UND Fehlalarm: Der alte
    #      Handsatz mit Komma-Aufzaehlung ("Preis, Sticks, Ergonomie, Kompatibilitaet.")
    #      kam durch -- also genau der Befund, der B6 erzwungen hat -- und ein einziges
    #      "und" im Blog-Satz holte den Fehlalarm zurueck.
    # Eine Sortier-Regel nennt KRITERIEN. Danach wird gesucht, nicht nach Bindewoertern.
    _regelform = re.compile(
        r'(?i)(sortiert|geordnet|gerankt|gereiht|Reihenfolge)\s+nach\s+[^.!?]{0,160}'
        r'(Preis|Stick|Ergonomie|Kompatibilit|Bewertung|Stern|Plattform|Verbindung|'
        r'Akku|Gewicht|Urteil|Ausstattung)')
    if _regelform.search(_klartext(_ausserhalb)):
        err(f"§A6: {_bf} nennt eine Sortier-Regel AUSSERHALB des BESTEN-Blocks. Die "
            f"Seite behauptet damit zwei Reihenfolgen-Begruendungen, und nur eine davon "
            f"wird gegen products.json gerechnet")
    # Reihenfolge: sichtbare Karten gegen ItemList
    _karten = re.findall(r'<article\b[^>]*\bdata-product="([^"]+)"', _innen)   # der Knopf darin traegt den Slug auch
    # "Top N" im Titel, in den Social-Metas und in den Ueberschriften ist eine Zusage
    # ueber die Seite. Wer eine Position aus `LISTEN` nimmt, bricht sie -- und nichts hat
    # das gemerkt: Nach dem Entfernen standen viermal "Top 10" ueber neun Karten, alle
    # Gates gruen, und die eigene Batterie fuehrte den Vorgang als LEGITIM. Dieselbe
    # Gate-Klasse gibt es fuer den Finder laengst.
    # NUR die Stellen, an denen "Top N" eine Zusage ueber DIESE Seite ist: Titel, die
    # beiden Social-Titel und der Ueberschriftentext. Die erste Fassung las jedes
    # "Top N" der ganzen Datei -- und haette damit einen Querverweis auf die
    # Schwesterseite rot gemacht ("Beste Android Controller Top 5" als Linktext auf der
    # Top-10-Seite), also ausgerechnet den naechsten geplanten Schritt im content-loop
    # (B7, interne Verlinkung). Ein Gate, das die naechste Korrektur blockiert, hat die
    # falsche Regel (P-13 Mechanismus 6).
    # Linktexte werden aus den Ueberschriften gestrichen, weil eine Ueberschrift sehr
    # wohl auf eine andere Seite verlinken darf.
    _zusagen = re.findall(r'<title>([^<]*)</title>', _bt)
    _zusagen += re.findall(r'<meta[^>]+property="og:title"[^>]+content="([^"]*)"', _bt)
    _zusagen += re.findall(r'<meta[^>]+name="twitter:title"[^>]+content="([^"]*)"', _bt)
    for _hm in re.finditer(r'<h[12][^>]*>(.*?)</h[12]>', _bt, re.S):
        _zusagen.append(re.sub(r'<a\b[^>]*>.*?</a>', ' ', _hm.group(1), flags=re.S))
    # GRENZE, gemessen: /vergleich/beste-budget-controller/ nennt an keiner dieser
    # Stellen eine Zahl. Dort traegt allein der `topn`-Befund im Generator.
    for _tm in {m for _z in _zusagen
                for m in re.findall(r'\bTop[\s-](\d+)\b', re.sub(r'<[^>]+>', ' ', _z))}:
        if int(_tm) != len(_karten):
            err(f"§A6: {_bf} verspricht \"Top {_tm}\", der BESTEN-Block fuehrt aber "
                f"{len(_karten)} Positionen")
    # Dieselbe Zusage in anderen Worten, in Beschreibung und Einleitung: "Die 5 besten Controller", "unsere zehn Favoriten".
    _kopf = re.findall(r'<meta[^>]+="(?:og:|twitter:)?description"[^>]+content="([^"]*)"', _bt)
    _kopf += re.findall(r'<p class="lead">(.*?)</p>', _bt, re.S)
    _worte = dict(zip('drei vier fünf sechs sieben acht neun zehn elf zwölf'.split(), range(3, 13)))
    for _tm in set(re.findall(r'(\w+)\s+(?:besten|Modelle|Favoriten)\b', _klartext(' ¶ '.join(_kopf)))):
        _tz = int(_tm) if _tm.isdigit() else _worte.get(_tm.lower())
        if _tz is not None and _tz != len(_karten):
            err(f"§A6: {_bf} spricht in Beschreibung oder Einleitung von {_tm} Modellen, der BESTEN-Block fuehrt aber "
                f"{len(_karten)} Positionen")
    _il = None
    for _sm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',
                           _innen, re.S):
        try:
            _o = json.loads(_sm.group(1))
        except Exception:
            continue
        if 'ItemList' in _typen_von(_o):
            _il = _o
    if _il is None:
        err(f"§A4: {_bf} fuehrt {len(_karten)} Positionen, aber kein ItemList-Schema — "
            f"eine Rangfolge ohne Listen-Auszeichnung")
        continue
    _ile = _il.get('itemListElement') or []
    if [e.get('position') for e in _ile] != list(range(1, len(_ile) + 1)):
        err(f"§A4: {_bf} ItemList-Positionen sind nicht 1..{len(_ile)} in Reihenfolge")
    # `vollname` aus dem Generator, NICHT hier nachgebaut. Die erste Fassung dieses
    # Gates hat die Regel "Marke plus Name, ohne die Marke zu doppeln" ein zweites Mal
    # geschrieben -- auf einer Seite, die genau diese Klasse zehnmal geschlossen hat.
    # Ein Gate, das seine eigene Fassung der Regel fuehrt, prueft sich selbst.
    _slug_von_name = {_b6_vollname(_p): _pfeld(_p, 'slug') for _p in items}
    _schema_slugs = [_slug_von_name.get(e.get('name')) for e in _ile]
    if _schema_slugs != _karten:
        err(f"§A4: {_bf} — die ItemList fuehrt eine andere Reihenfolge als die Karten.\n"
            f"        Karten : {_karten}\n"
            f"        Schema : {_schema_slugs}")


# ---------- 6b · §A1-Vollaudit: HTML gegen products.json (30.09.2026) ----------
# Abschnitt 6 prüft nur die vier Marken-Hubs. Dieses Audit deckt das ab, was zwischen
# den Generator-Markern NICHT geprüft wird und wo am 30.09. elf Abweichungen lagen:
# jede Produktkarte auf allen Seiten (Preis und alle Spec-Chips), die Schema-Werte
# (offers/price) und die Hub-Zugehörigkeit gegen worksOn.
if os.path.exists('scripts/sync_product_values.py'):
    import subprocess
    _a = subprocess.run([sys.executable, 'scripts/sync_product_values.py', '--audit'],
                        capture_output=True, text=True)
    if _a.returncode != 0:
        for _zeile in _a.stdout.strip().splitlines():
            _z = _zeile.strip()
            if (_z and not _z.startswith('0 Abweichung') and 'Abweichung(en)' not in _z
                    and 'Fließtext-Hinweis' not in _z and not _z.startswith('?')):
                err(f"§A1-Audit: {_z}")
else:
    err("scripts/sync_product_values.py fehlt — §A1-Vollaudit kann nicht prüfen")

# Alle Dateien, die Produktaussagen tragen koennen. Eine Liste fuer alle Abschnitte:
# Die VERBOTEN-Liste, die Hall-Invariante und die Bestandszahlen pruefen dieselbe Menge.
# gen_longtail.py, gen_brand_sections.py und gen_pages.py stehen mit drin, weil auch sie
# Produktwerte als Literal tragen koennen und bisher von keinem Prosa-Gate gelesen wurden.
_zu_pruefen = list(pages) + [p for p in ['llms.txt', 'assets/data/longtail.json'] + \
                             sorted(glob.glob('scripts/gen_*.py'))
                             if os.path.exists(p)] + sorted(glob.glob('assets/js/*.js'))

# ---------- 6a2 · Tag-Bilanz der <div>-Ebene (30.09.2026) ----------
# Zwei Hub-Seiten schlossen ihren container-<div> nie: Der Browser holt das am </section>
# selbst nach, deshalb sah die Seite jahrelang richtig aus und keine Prüfung sprach an.
# Verlassen kann man sich darauf nicht, und ein zusätzlicher Wrapper im Markup verschiebt
# die Reparatur an eine andere Stelle.
for _f in pages:
    _t = open(_f, encoding='utf-8').read()
    _tiefe = 0
    for _m in re.finditer(r'<div\b[^>]*>|</div>', _t):
        _tiefe += -1 if _m.group(0).startswith('</') else 1
    if _tiefe > 0:
        err(f"HTML: {_f} lässt {_tiefe} <div> offen")
    elif _tiefe < 0:
        err(f"HTML: {_f} hat {-_tiefe} überzählige </div>")

# ---------- 6b2 · Fließtext gegen products.json (§A1, 30.09.2026) ----------
# Das Wert-Audit prüft strukturierte Felder. Preise und Bewertungen stehen zusätzlich im
# redaktionellen Text, in FAQ-Antworten und Metas — dort lagen nach dem Amazon-Abgleich über
# 50 veraltete Werte, teils als gekipptes Urteil ("gleich teuer" bei 70 gegen 32 Euro).
if os.path.exists('scripts/audit_prosa.py'):
    import subprocess
    # timeout: Ohne ihn konnte dieser Aufruf den ganzen Lauf anhalten, statt ihn rot zu
    # machen -- ein leeres `name`-Feld genuegte (Ursache jetzt in audit_prosa.py selbst
    # behoben). Ein Gate, das nicht endet, meldet auch nichts, was es schon gefunden hat.
    try:
        _pr = subprocess.run([sys.executable, 'scripts/audit_prosa.py'],
                             capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        err('§A1-Fließtext: scripts/audit_prosa.py ist nach 180 s nicht fertig geworden '
            'und wurde abgebrochen — das Fließtext-Audit ist in diesem Lauf NICHT '
            'gelaufen. Haeufigste Ursache: ein leeres oder sehr kurzes Produktfeld, das '
            'als Suchname an jeder Position trifft')
        _pr = None
    if _pr is not None and _pr.returncode != 0:
        # Ein Traceback in audit_prosa.py landet auf STDERR, und stdout ist dann LEER.
        # Die alte Fassung iterierte nur ueber stdout: Das Fliesstext-Audit fiel damit
        # lautlos aus, waehrend verify 20 andere Fehler meldete und kein Wort darueber
        # verlor, dass die groesste Einzelpruefung in diesem Lauf nicht stattgefunden hat.
        # Gemessen am 06.10.2026 mit einem Nicht-String-Slug (Pruefbericht Runde 2, B8).
        if not _pr.stdout.strip():
            err(f"§A1-Fließtext: scripts/audit_prosa.py ist mit Exit {_pr.returncode} "
                f"abgebrochen und hat NICHTS ausgegeben — das Fliesstext-Audit ist in "
                f"diesem Lauf nicht gelaufen. Letzte Zeile auf stderr: "
                f"{(_pr.stderr.strip().splitlines() or ['(leer)'])[-1][:120]}")
        for _z in _pr.stdout.strip().splitlines():
            if _z.strip() and 'Abweichung(en)' not in _z:
                err(f"§A1-Fließtext: {_z.strip()}")
else:
    err("scripts/audit_prosa.py fehlt — Fließtext-Werte werden nicht geprüft")

# `\s*€` trifft „68&nbsp;€" nicht. Die sechs Preisregeln in dieser Datei lesen Seiten deshalb mit audit_prosa.lies(), nicht mit open() (29.12.2026).
try:
    from audit_prosa import lies as _lies
except Exception as _e:                                       # pragma: no cover
    err(f'§A1: scripts/audit_prosa.py nicht ladbar, die Preisregeln lesen feste Leerzeichen nicht ({type(_e).__name__}: {_e})')

    def _lies(_f):
        with open(_f, encoding='utf-8') as _d:
            return _d.read()

# Karten tragen neben Preis und Claim eine Kurzwertung in <div class="pro"> / <div class="con">.
# sync_cards fasst die nicht an, das Karten-Audit meldete die Karte trotzdem als korrekt:
# am 30.09. stand so "✗ Teuer (149 €)" neben einer span.price mit korrekten 152 €.
for _f in pages:
    _h = _lies(_f)
    for _am in re.finditer(r'<article class="pcard[^"]*"', _h):
        _ende = _h.find('</article>', _am.end())
        if _ende < 0:
            continue
        _blk = _h[_am.start():_ende]
        _dm = re.search(r'data-product="([^"]+)"', _blk)
        if not _dm:
            continue
        _p = next((x for x in items if x.get('slug') == _dm.group(1)), None)
        if not _p:
            continue
        _soll = re.search(r'(\d+)', str(_p.get('price') or '').replace('.', ''))
        for _cm in re.finditer(r'<div class="(?:pro|con)">(.*?)</div>', _blk, re.S):
            _txt = re.sub(r'<[^>]*>', '', _cm.group(1))
            for _em in re.finditer(r'(\d+(?:[.,]\d+)?)\s*(?:€|Euro)', _txt):
                if _soll and int(float(_em.group(1).replace(',', '.'))) != int(_soll.group(1)):
                    err(f"§A1: {_f} Karte {_p['slug']} — Kurzwertung nennt "
                        f"{_em.group(1)} €, products.json {_p['price']}")

# Die Marken-Tabelle "Die vier Marken im Bewertungsvergleich" führt einen GEWICHTETEN
# Schnitt (so steht es auch in der Fußnote). Sie wird hier nachgerechnet, damit niemand
# sie mit dem einfachen Mittelwert gegenprüft: Am 30.09. hat ein Prüflauf genau das getan
# und alle 16 Zellen als falsch gemeldet, obwohl alle 16 stimmten.
_MARKEN_TABELLE = {'8BitDo': 2, 'Backbone': 3, 'Razer': 3, 'GameSir': 5}
for _marke, _n_soll in _MARKEN_TABELLE.items():
    _ps = []
    for _p in items:
        if _p.get('brand') != _marke or _p.get('type') != 'controller':
            continue
        # str(): Ein Nicht-String-Wert in Bew. liess re.match mit TypeError statt einer
        # Meldung abbrechen -- dieselbe Klasse wie bei Verb., eine Stelle uebersehen.
        _bw = _spec_wie(_p, 'Bew')
        _m2 = re.match(r'([\d,]+)\s*\(([\d.]+)\)', _bw)
        if _m2:
            _ps.append((float(_m2.group(1).replace(',', '.')), int(_m2.group(2).replace('.', ''))))
    if not _ps:
        continue
    _summe = sum(c for _, c in _ps)
    _gew = f"{sum(s * c for s, c in _ps) / _summe:.2f}".replace('.', ',')
    if len(_ps) != _n_soll:
        err(f"§A1: {_marke} hat jetzt {len(_ps)} Controller, die Marken-Tabelle ist auf "
            f"{_n_soll} gebaut — Zeile und Bewertungssumme prüfen")
    for _bf in glob.glob('marken/*/index.html'):
        _h = open(_bf, encoding='utf-8').read()
        if 'Die vier Marken im Bewertungsvergleich' not in _h:
            continue
        _zeile = re.search(r'<td>(?:<strong>)?' + re.escape(_marke) + r'(?:</strong>)?</td>'
                           r'<td>(\d+)</td><td>([\d,]+)</td><td>([\d.]+)</td>', _h)
        if not _zeile:
            err(f"§A1: {_bf} — Marken-Tabellenzeile für {_marke} nicht lesbar")
            continue
        if _zeile.group(2) != _gew:
            err(f"§A1: {_bf} — Ø {_marke} steht mit {_zeile.group(2)}, gewichtet aus "
                f"products.json sind es {_gew}")
        if _zeile.group(3).replace('.', '') != str(_summe):
            err(f"§A1: {_bf} — Bewertungssumme {_marke} steht mit {_zeile.group(3)}, "
                f"products.json ergibt {_summe}")

# ---------- 6b3 · Maschinenlesbare Werte und Generator-Literale (§A1, 30.09.2026) ----------
# data-price steuert die Sortierung "Preis aufsteigend" auf dem Controller-Hub. Vier der
# acht Werte waren nach dem Amazon-Abgleich veraltet, während die SICHTBAREN Preise
# daneben stimmten: ein funktionaler Fehler, den keine Textprüfung sehen kann.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _m in re.finditer(r'<[^>]*data-price="(\d+)"[^>]*>', _h):
        _dm = re.search(r'data-product="([^"]+)"', _m.group(0))
        if not _dm:
            continue
        _p = next((x for x in items if x.get('slug') == _dm.group(1)), None)
        if not _p:
            continue
        _soll = re.search(r'(\d+)', str(_p.get('price') or '').replace('.', ''))
        if _soll and _m.group(1) != _soll.group(1):
            err(f"§A1: {_f} data-price=\"{_m.group(1)}\" für {_p['slug']}, "
                f"products.json sagt {_p['price']} — die Preissortierung rechnet falsch")

# data-platform ist der Zwilling von data-price: Es steuert den Live-Filter
# (iPhone/Android/Universal) auf dem Controller-Hub. Fünf von acht Werten wichen von
# worksOn ab, unter anderem erschien der kabelgebundene Ultimate 2C im iPhone-Filter —
# genau die Aussage, die eine Runde zuvor aus dem TEXT entfernt worden war. Im Attribut
# hat sie überlebt und dort funktional gewirkt.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _m in re.finditer(r'<[^>]*data-platform="([^"]*)"[^>]*>', _h):
        _dm = re.search(r'data-product="([^"]+)"', _m.group(0))
        if not _dm:
            continue
        _p = next((x for x in items if x.get('slug') == _dm.group(1)), None)
        if not _p:
            continue
        _ist, _soll = set(_m.group(1).split()), set(_pliste(_p, 'worksOn'))
        if _ist != _soll:
            err(f"§A1: {_f} data-platform=\"{_m.group(1)}\" für {_p['slug']}, worksOn sagt "
                f"{' '.join(sorted(_soll))} — der Hub-Filter zeigt das Produkt falsch an")

# data-asin erzeugt den Affiliate-Link. Ein falscher Wert verkauft ein fremdes Produkt.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _m in re.finditer(r'<[^>]*data-asin="([^"]*)"[^>]*>', _h):
        _dm = re.search(r'data-product="([^"]+)"', _m.group(0))
        if not _dm:
            continue
        _p = next((x for x in items if x.get('slug') == _dm.group(1)), None)
        if _p and _m.group(1) != _p.get('asin'):
            err(f"§A1: {_f} data-asin=\"{_m.group(1)}\" für {_p['slug']}, products.json sagt "
                f"{_p['asin']} — der Kauflink führt zum falschen Produkt")

# worksOn ist handgepflegt und wurde bisher gegen NICHTS geprueft. Runde 4 hat
# data-platform aus worksOn gesetzt und damit einen falschen Wert nur sauber ins
# Attribut propagiert: viture-8bitdo trug "ios", waehrend der claim DESSELBEN Eintrags
# "Kein iOS, kein Bluetooth" sagt und specs "USB-C" fuehrt. Das Produkt stand als Karte
# im iPhone-Hub, mit genau diesem Satz sichtbar darauf.
for _p in items:
    # str(): claim als Zahl liess re.search hier mit TypeError abbrechen (Runde 18).
    _claim = str(_p.get('claim') or '')
    _verb = _spec(_p, 'Verb.')
    _w = set(_pliste(_p, 'worksOn'))
    if re.search(r'\bKein iOS\b|\bohne iOS\b|\bnicht .{0,12}iPhone\b', _claim, re.I) and 'ios' in _w:
        err(f"§A1: {_p['slug']} hat 'ios' in worksOn, der eigene claim sagt aber "
            f"\"{_claim[:70]}\"")
    if re.search(r'\bKein Bluetooth\b|\bohne Bluetooth\b', _claim, re.I) and 'Bluetooth' in _verb:
        err(f"§A1: {_p['slug']} fuehrt Bluetooth in den Specs, der eigene claim "
            f"widerspricht: \"{_claim[:70]}\"")
    if 'kabelgebunden' in _verb.lower() and re.search(r'\bkabellos\b|\bper Bluetooth\b', _claim, re.I):
        err(f"§A1: {_p['slug']} ist laut specs kabelgebunden, der claim sagt kabellos")

# ItemList-Zähler gegen die tatsächliche Länge und gegen die Kartenzahl. Genau diese
# Klasse hat die unvollständige Entfernung des VITURE aus dem iPhone-Hub überlebt:
# Karte, Listeneintrag und sichtbarer Zähler waren korrigiert, "numberOfItems" blieb
# auf 25. Ein Zähler, den niemand nachrechnet, ist ein stiller Widerspruch im Schema.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _sm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', _h, re.S):
        try:
            _obj = json.loads(_sm.group(1))
        except Exception:
            continue
        if isinstance(_obj, list): _obj = {'@graph': _obj}   # eine Liste an der Wurzel ist gueltiges JSON-LD
        for _node in (_obj.get('@graph') if isinstance(_obj.get('@graph'), list) else [_obj]):
            if not isinstance(_node, dict) or 'ItemList' not in _typen_von(_node):
                continue
            _liste = _node.get('itemListElement') or []
            if _node.get('numberOfItems') is not None and int(_node['numberOfItems']) != len(_liste):
                err(f"§A4: {_f} ItemList numberOfItems={_node['numberOfItems']}, "
                    f"die Liste hat {len(_liste)} Einträge")
            # Bewusst NICHT gegen die Kartenzahl: Mehrere Seiten führen absichtlich eine
            # Top-Auswahl im Schema und zeigen mehr Karten. numberOfItems gegen die
            # Listenlänge gilt dagegen immer.

# Die position-Werte JEDER Liste muessen 1..n in Reihenfolge sein. Gilt fuer ItemList und
# BreadcrumbList gleichermassen: Eine Liste mit den Positionen 1, 7, 3 ist kaputte
# strukturierte Daten, ob sie eine Rangfolge oder einen Pfad beschreibt.
# Gefunden hat das die eigene B6-Batterie: Ein Fall, der eine ItemList-Position verbiegen
# sollte, traf die BreadcrumbList derselben Seite -- und blieb gruen. Die Luecke war
# nicht der Fall, sondern das fehlende Gate. Vorher war die Pruefung nur INNERHALB des
# BESTEN-Blocks verankert, also auf vier von 127 Seiten.
# Gemessen beim Einbau: 124 Listen-Schemas, 0 mit kaputter Folge.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _sm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', _h, re.S):
        try:
            _obj = json.loads(_sm.group(1))
        except Exception:
            continue
        if isinstance(_obj, list): _obj = {'@graph': _obj}   # eine Liste an der Wurzel ist gueltiges JSON-LD
        for _node in (_obj.get('@graph') if isinstance(_obj.get('@graph'), list)
                      else [_obj]):
            if not isinstance(_node, dict):
                continue
            if not ({'ItemList', 'BreadcrumbList'} & set(_typen_von(_node))):
                continue
            _el = [e for e in (_node.get('itemListElement') or []) if isinstance(e, dict)]
            _pos = [e.get('position') for e in _el]
            # Eine ungeordnete Liste (ItemListUnordered) darf laut schema.org ganz ohne
            # `position` auskommen. Die erste Fassung machte so eine Liste rot -- ein
            # Fehlalarm auf voellig konformem Markup. Geprueft wird die FOLGE, und zwar
            # nur, wenn ueberhaupt eine behauptet wird.
            if all(e.get('position') is None for e in _el):
                continue
            if _pos != list(range(1, len(_el) + 1)):
                err(f"§A4: {_f} {'/'.join(sorted(_typen_von(_node)))} hat die "
                    f"position-Werte {_pos}, erwartet 1..{len(_el)} in Reihenfolge")

# Ueberschriften-Hierarchie: keine Ebene darf uebersprungen werden (h1 -> h3). Das ist
# eine Struktur-Zusage an Crawler und Screenreader, und sie war ungegatet -- aufgefallen,
# weil der erste Bestenlisten-Generator `h3` fest verdrahtete und damit auf drei Seiten,
# die vorher `h2` trugen, einen Sprung h1 -> h3 erzeugt hat. Gefunden hat das der
# Pruefbericht, nicht ein Gate.
# Gemessen beim Einbau: 127 Seiten, 0 Spruenge.
for _f in pages:
    # HTML-Kommentare raus, sonst zaehlt eine auskommentierte Ueberschrift mit.
    _h = re.sub(r'<!--.*?-->', ' ', open(_f, encoding='utf-8').read(), flags=re.S)
    _h = re.sub(r'<(script|style|template|noscript)[^>]*>.*?</\1>', ' ', _h, flags=re.S)
    _vorher = None
    for _m in re.finditer(r'<h([1-6])\b', _h):
        _e = int(_m.group(1))
        if _vorher is not None and _e > _vorher + 1:
            err(f"§B: {_f} ueberspringt eine Ueberschriften-Ebene (h{_vorher} -> h{_e})")
            break
        _vorher = _e

# Der Affiliate-Tag ist die Geldleitung und stand nur in main.js, von keinem Gate gelesen.
if os.path.exists('assets/js/main.js'):
    _mj = open('assets/js/main.js', encoding='utf-8').read()
    if "AFFILIATE_TAG = 'ygmedia-21'" not in _mj:
        err("§A3: assets/js/main.js führt nicht mehr den PartnerNet-Tag ygmedia-21 — "
            "jeder Kauflink liefe auf ein fremdes Konto")
# Repoweit: KEIN anderer PartnerNet-Tag darf irgendwo stehen. Die Pruefung auf
# Anwesenheit des richtigen Tags in einer Datei deckte nur eine von drei Stellen ab
# (main.js, gen_pages.py, ein Product-Schema). Abwesenheit des falschen schlaegt
# Anwesenheit des richtigen - dieselbe Lehre wie bei der Hall-Invariante.
# ALLE Textdateien, nicht nur HTML/Python/JS: Ein fremder Tag in products.json,
# sitemap.xml oder style.css blieb sonst unentdeckt - genau die drei Orte, die der
# Pruefer getestet hat.
_TAG_DATEIEN = [x for x in glob.glob('**/*', recursive=True)
                if os.path.isfile(x) and x.split('.')[-1] in
                ('html', 'py', 'js', 'json', 'txt', 'css', 'xml', 'md')
                and not x.startswith(('brain/', 'SPC-Gaming-Visuals/', '.git/'))]
for _f in _TAG_DATEIEN:
    if not os.path.exists(_f):
        continue
    # Nur die Formen, die WIRKLICH Geld bewegen: der URL-Parameter (`?tag=` / `&tag=`)
    # und die Konstante, aus der main.js den Link baut. Das Muster hiess vorher bloss
    # `tag=([A-Za-z0-9_-]+)` ueber alle Textdateien -- und traf damit ein ganz normales
    # Python-Schluesselwortargument (`_tag=None`) in verify.py selbst, mit der Meldung
    # "enthält den fremden PartnerNet-Tag \"None\"". Gemessen, und zwar als Eigenschaft statt als Anzahl:
    # KEIN Vorkommen von `tag=` mit einem echten Affiliate-Wert steht ausserhalb von
    # `?`/`&`. Eine Anzahl stand hier als "19" und war nicht reproduzierbar (drei
    # Zaehlregeln: 30, 32, 39) -- sie ist entfernt, die Eigenschaft bleibt.
    _inhalt = open(_f, encoding='utf-8').read()
    for _tm in re.finditer(r'[?&]tag=([A-Za-z0-9_-]+)', _inhalt):
        if _tm.group(1) != 'ygmedia-21':
            err(f"§A3: {_f} enthält den fremden PartnerNet-Tag \"{_tm.group(1)}\" in "
                f"einem Kauflink — die Provision liefe auf ein anderes Konto")
    for _tm in re.finditer(r'AFFILIATE_TAG\s*[=:]\s*[\'"]([A-Za-z0-9_-]+)[\'"]', _inhalt):
        if _tm.group(1) != 'ygmedia-21':
            err(f"§A3: {_f} setzt AFFILIATE_TAG auf \"{_tm.group(1)}\" — jeder daraus "
                f"gebaute Kauflink liefe auf ein fremdes Konto")


# §A8: Custom Events NUR als dataLayer.push, NIE als gtag('event', ...). Das ist eine
# harte Regel in CLAUDE.md und war repoweit UNBEWACHT (Hinweis aus dem 24. Pruefbericht;
# gemessen: `gtag('event', ...)` in finder.js blieb gruen). Der heutige Stand ist korrekt,
# die Regel hatte nur kein Gate -- genau die Klasse, die dieses Paket schliesst.
#
# Zwei Praezisierungen, beide aus dem ersten Lauf dieses Gates:
#   · Nur die AUSGELIEFERTE Flaeche (Seiten und assets/js). Die erste Fassung lief ueber
#     alle Textdateien und meldete verify.py SELBST, weil das Muster in dieser Zeile
#     steht.
#   · KOMMENTARE heraus. `main.js` traegt in Zeile 352 den Hinweis "NICHT gtag('event',
#     ...)" -- eine Dokumentation der Regel, die das Gate als Verstoss gemeldet hat.
#     `gtag('consent', ...)` ist ausserdem Consent Mode und kein Custom Event; das Muster
#     verlangt deshalb ausdruecklich 'event'.

def _js_flaeche(_f):
    """Der JS-Code einer Datei: bei .js die Datei, bei HTML nur die <script>-Bloecke.

    Beides ohne Kommentare. Die erste Fassung entTagte HTML nur von `<!-- -->` -- und
    `gtag(` kann auf einer Seite NUR in einem <script> stehen, also genau dort, wo die
    Kommentar-Entfernung nicht griff. Zwei Fehlalarme (R26): eine Doku-Zeile in einem
    <script>-Kommentar und ein Satz in der Prosa, der die verbotene Form nennt. Prosa ist
    kein Code; sie wird jetzt gar nicht mehr gelesen.
    """
    _roh = open(_f, encoding='utf-8').read()
    if _f.endswith('.js'):
        return _ohne_kommentare(_roh, True)
    # Inline-Handler sind auch JS. Der Docstring behauptete "`gtag(` kann auf einer Seite
    # NUR in einem <script> stehen" -- das Repo widerlegt es selbst: controller/index.html
    # traegt fuenf `onclick=`/`onchange=`-Handler (R27). Ein gtag('event', ...) darin
    # laeuft und war vom Gate nicht gelesen.
    _aus = [_ohne_kommentare(_m.group(1), True) for _m in
             re.finditer(r'<script\b[^>]*>(.*?)</script>', _roh, re.S | re.I)]
    # Auch unquotierte Werte, und OHNE Kommentare: Der Docstring sagte "beides ohne
    # Kommentare", die on*-Attribute gingen aber roh durch -- ein Kommentar darin, der die
    # Regel dokumentiert, wurde als Verstoss gemeldet (R28, Fehlalarm). Und nur quotierte
    # Werte zu lesen war ein Loch.
    # HTML-Kommentare zuerst heraus: Ein auskommentierter Inline-Handler, der die Regel
    # dokumentiert, waere sonst ein Fehlalarm (Hinweis R29).
    _ohne_html_komm = re.sub(r'<!--.*?-->', ' ', _roh, flags=re.S)
    for _m in re.finditer(r'\son[a-z]+\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))',
                          _ohne_html_komm, re.I):
        _wert = html.unescape(_m.group(1) or _m.group(2) or _m.group(3) or '')
        _aus.append(_ohne_kommentare(_wert, True))
    return ' '.join(_x for _x in _aus if _x)


for _f in list(pages) + sorted(glob.glob('assets/js/*.js')):
    if not os.path.exists(_f):
        continue
    _ih = _js_flaeche(_f)
    # Backticks sind gueltiges JS und waren nicht erfasst (Hinweis R25).
    for _gm in re.finditer(r"gtag\s*\(\s*['\"`]event['\"`]", _ih):
        err(f"§A8: {_f} feuert ein Custom Event per gtag('event', ...) — erlaubt ist nur "
            f"dataLayer.push({{event: '...'}}), sonst greifen die GTM-Trigger und die "
            f"DLV-Namen (product_name, destination, platform, budget, prio) nicht")

# §A3 fuer die JS-Seite: Die Kauflinks entstehen aus data-asin in main.js. Eine hart
# geschriebene Amazon-URL in einer ANDEREN JS-Datei umgeht diese eine Stelle -- mit
# richtigem Tag blieb sie gruen (Hinweis aus dem 24. Pruefbericht). Das statische HTML
# prueft das Gate weiter oben; hier fehlte die JS-Seite.
for _f in sorted(glob.glob('assets/js/*.js')):
    if os.path.basename(_f) == 'main.js':
        continue   # DIE eine Stelle, die Kauflinks baut
    # Kommentare heraus: Das Gate las das Rohfile und haette einen Kommentar, der §A3
    # dokumentiert, als Verstoss gemeldet (R25). Dazu zwei weitere Formen aus demselben
    # Bericht: der SiteStripe-Kurzlink `amzn.to/...` traegt sein Tag unsichtbar, und
    # Die Formen stehen in _AMAZON_LINK, geteilt mit der Statik-Pruefung.
    _jh = _ohne_kommentare(open(_f, encoding='utf-8').read(), True)
    _mm = re.search(_AMAZON_LINK, _jh)
    if _mm:
        err(f"§A3: {_f} schreibt eine Amazon-URL direkt (\"{_mm.group(0)}\") — Kauflinks "
            f"entstehen ausschliesslich in assets/js/main.js aus data-asin, sonst gibt es "
            f"zwei Stellen, an denen der Affiliate-Tag richtig sein muss. Ein Kurzlink "
            f"(amzn.to) traegt sein Tag ausserdem unsichtbar, also greift auch die "
            f"Tag-Pruefung nicht")

# Der Footer nennt die Empfehlungsschwelle und wird in 111 Seiten injiziert. Er stand
# auf "4★+", während §A6 bei 3,8 liegt und 11 Produkte darunter empfohlen werden.
# Eine Schwelle, die an zwei Stellen steht, muss an beiden dieselbe sein.
# (Stand ausgerueckt: Der Block lag versehentlich IN der Tag-Schleife und meldete
# denselben Fehler 141 Mal, einmal pro gepruefter Datei. Fehlte main.js, starb verify
# mit NameError statt zu melden, dass die Schwelle fehlt.)
_mj_pfad = 'assets/js/main.js'
if not os.path.exists(_mj_pfad):
    err("§A6: assets/js/main.js fehlt — Footer, Affiliate-Tag und Empfehlungsschwelle "
        "sind damit ungeprueft")
else:
    _sm2 = re.search(r'Empfehlungsschwelle liegt bei <strong>([\d,]+) Sternen',
                     open(_mj_pfad, encoding='utf-8').read())
    if not _sm2:
        err("§A6: assets/js/main.js nennt die Empfehlungsschwelle nicht mehr — "
            "der Footer trug schon einmal eine andere Zahl als verify.py")
    elif _sm2.group(1).replace(',', '.') != str(A6_SCHWELLE):
        err(f"§A6: assets/js/main.js nennt {_sm2.group(1)} Sterne als Schwelle, "
            f"verify.py prüft gegen {A6_SCHWELLE}")

# Bestands- und Testzahlen auf der Startseite und im Header. Sie standen auf
# "100+ Controller getestet" neben "40+ Modelle im Sortiment" auf derselben Seite:
# unbelegt, in sich widersprüchlich, und auf der meistbesuchten Seite. Zahlen, die
# den eigenen Bestand beziffern, werden gerechnet.
_n_produkte = len(items)
_n_reviews = len([p for p in items if (p.get('detail') or '').startswith('/controller/')])
# REPOWEIT und ueber ALLE Vorkommen. Vorher: zwei fest benannte Dateien und `re.search`,
# also genau EIN Treffer je Datei. index.html traegt "Modelle im Sortiment" viermal, und
# seit die Navigation statisch ausgeliefert wird, steht die Zahl auf fast jeder Seite statt auf
# einer Laufzeitstelle. Ein gefaelschtes zweites Vorkommen blieb damit unsichtbar.
# "Modelle verglichen" stand im SELBEN fb-stat-Block wie die geprueften Zahlen und nannte
# 40, waehrend der Finder damals 28 verglich. Die 40 stammte aus der Zeit von "40
# Produkte"; der Kommentar oben zitiert genau dieses Markup als Vorbild und hat die
# Nachbarzahl nicht mitgenommen.
# ZWEITER FEHLER, diesmal von mir selbst erzeugt: Am 02.10. habe ich den §A6-Filter in
# finder.js eingebaut, womit der Finder nur noch Modelle ab 3,8 vergleicht. Die Zahl sank
# damit von 28 auf 27, waehrend dieses Gate weiter aus dem Typ allein ableitete -- es
# verteidigte also die falsche Zahl gegen Korrektur, wortlich Mechanismus 6 des Patterns,
# das in diesem Paket neu geschrieben wurde. Abgeleitet wird jetzt so, wie der Finder
# filtert: Typ UND Bewertung ueber der Schwelle.
# DRITTER FEHLER an derselben Zahl (23.12.2026): Der Finder laesst jetzt auch weg, was es nicht regulaer gibt. Er vergleicht
# seitdem 23 Modelle, und dieses Gate hielt auf zwei Seiten die 27 fest. Die Rechnung kennt den Lieferstatus jetzt, und unter
# h) im Finder-Abschnitt wird sie am laufenden Finder nachgemessen: Der naechste Filter faellt dann auf.
def _bew_wert(_p):
    _v = _spec_wie(_p, 'Bew')
    _m = re.match(r'([\d,.]+)', str(_v or ''))
    return float(_m.group(1).replace(',', '.')) if _m else None
_n_alle_ctrl = len([p for p in items if p.get('type') == 'controller'])
_n_unter = len([p for p in items if p.get('type') == 'controller'
                and (_bew_wert(p) or 0) < A6_SCHWELLE])
_n_weg = len([p for p in items if p.get('type') == 'controller'
              and (_bew_wert(p) or 0) >= A6_SCHWELLE and p.get('stock') != 'ja'])
_n_controller = _n_alle_ctrl - _n_unter - _n_weg
# Die Zahl der Finder-Fragen wird an mehreren Stellen als Versprechen genannt. Am 01.10.
# hat der B3-Lauf eine falsche Stelle korrigiert ("vier Fragen" in 404.html) und dabei
# behauptet, eine bestimmte Zahl von Stellen sage korrekt "3 Fragen" (die Zahl ist nicht reproduzierbar, siehe unten) -- eine sagte "5 Fragen", und keine
# Pruefung las sie.
#
# DREI VORFASSUNGEN, DREI FEHLER, und der dritte ist der Grund fuer die jetzige Form:
#  1. `.finder-step`-Elemente in index.html gezaehlt -- davon gibt es dort null, weil der
#     Finder per JS rendert. Stiller Leerlauf.
#  2. Jedes "N Fragen" im Repo als Finder-Aussage behandelt. Ein Satz ueber einen FREMDEN
#     Fragebogen wurde rot, und vier ausgelieferte Stellen blieben ungeprueft, weil sie
#     anders formuliert sind.
#  3. Nur noch gezaehlt, wo in +-400 Zeichen ein Finder-Bezug steht. Das ist zu grob: Auf
#     controller-finder/ liegen 75 % des Textes in dieser Reichweite, auf 404.html 56 %.
#     Der Pruefer hat die seiteneigene Leser-Checkliste in blog/huellen-kompatibilitaet von
#     drei auf vier Punkte erweitert -- eine gewoehnliche, danach WAHRE Redaktion -- und
#     das Gate wurde rot. Sieben von zwanzig wahren Saetzen waren betroffen. Gleichzeitig
#     blieben neun falsche Varianten gruen, darunter "in 4 kurzen Fragen" (die flektierte
#     Form, waehrend das Repo selbst "3 kurze Fragen" schreibt) und der ausgelieferte Satz
#     "Finder in drei Schritten", also dieselbe Zusage mit anderem Substantiv.
#
# Konsequenz, dieselbe wie bei den Mengensaetzen: Nicht jede moegliche Formulierung
# erkennen, sondern genau die Formen, die das Repo tatsaechlich benutzt. Gemessen gibt es genau
# diese; die beiden Checklisten-Saetze in huellen-kompatibilitaet unterscheiden sich im
# Wortlaut klar davon und werden deshalb nicht mehr beruehrt.
# GRENZE: Eine neu formulierte Zusage wird nicht geprueft. Der Anker darunter meldet, wenn
# eine der 9 Formen nirgends mehr steht; dann gehoert die neue Fassung hierher.
FINDER_JS = 'assets/js/finder.js'
# sieben/acht/neun fehlten, waehrend acht der zehn Muster sie zulassen: Der Wert kam
# als None zurueck, und die Richtigkeitspruefung sprang still ab.
_ZAHLWORT = {'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'fuenf': 5, 'sechs': 6,
             'sieben': 7, 'acht': 8, 'neun': 9, 'zehn': 10}
_FRAGEN_FORMEN = [
    (re.compile(r'in (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen die passenden Modelle'),
     'in N Fragen die passenden Modelle'),
    # `\d+ Sekunden` statt der harten 60: Die Dauer gehoert seit B12 zeitversprechen.py,
    # und eine zweite Kopie derselben Zahl liess verify auch dann rot bleiben, wenn die
    # Quelle geaendert UND der Sync gelaufen war -- mit einer Meldung, die auf die falsche
    # Datei zeigte. Dieses Muster prueft die FRAGENzahl, die Dauer prueft §A5/B12.
    (re.compile(r'\d+ Sekunden: (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen zu Handy'),
     'Meta-Description der Finder-Seite'),
    (re.compile(r'(\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) kurze Fragen zu deinem Handy'),
     'Startseiten-Hero'),
    (re.compile(r'Beantworte (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) kurze Fragen'),
     'Finder-Seite, Aufforderung'),
    # Die faule Luecke dieser Form war die letzte Heuristik im Block und hat drei
    # wahre Saetze rot gemacht ("Unser Finder und diese Liste in vier Schritten
    # ergaenzen sich"). Ersetzt durch die eine konkrete Zusage, die sie gedeckt hat.
    (re.compile(r'Finder in (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs) '
                r'Schritten ab'),
     'Finder in N Schritten (was-ist-ein-smartphone-controller)'),
    # Hier steht Markup zwischen Name und Zahl: `Controller-Finder →</a> — 3 Fragen`.
    (re.compile(r'Controller-Finder\s*(?:→|&rarr;)?\s*(?:</a>)?\s*[—–-]?\s*'
                r'(\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen'),
     'Finder-Link mit Zahl'),
    (re.compile(r'[Mm]atch in (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen'), 'Match-in-N-Fragen'),
    (re.compile(r'[Ii]n (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen zur Empfehlung'), '404-Kachel'),
    (re.compile(r'Controller-Finder: (\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Fragen'),
     'Kopfkommentar in finder.js'),
    # "Genau diese drei Punkte fragt unser Finder ab" -- steht sichtbar UND im
    # FAQPage-Schema. Der Nachbarsatz "Unsere Reviews bewerten alle drei Punkte" ist
    # KEINE Finder-Zusage, deshalb verlangt das Muster "fragt unser Finder ab".
    (re.compile(r'(\d+|[Zz]wei|[Dd]rei|[Vv]ier|[Ff]ünf|[Ss]echs|[Ss]ieben) Punkte '
                r'fragt unser Finder ab'),
     'FAQ der Finder-Seite, sichtbar und im Schema'),
]
# WO jede Form lebt. Runde 20 hat gezeigt, dass "irgendwo in der Datei" als Abdeckung
# nicht reicht: Die Zusage von der Startseite genommen und als JSON-LD-"slogan" hinterlegt
# liess den Anker erfuellt und die Seite stumm. Seitdem deckt eine Zusage nur dort, wo sie
# den Leser erreicht -- 'sichtbar' im Seitentext, 'meta' in der Description, 'quelle' fuer
# die Kopie im Quelltext, die ausdruecklich keine Leser-Zusage ist.
# Reihenfolge wie _FRAGEN_FORMEN. Die erste Fassung hatte acht Eintraege fuer zehn Formen
# -- das Gate direkt darunter hat das im ersten Lauf gemeldet.
_FORM_ORT = [
    'sichtbar',   # 0 "in N Fragen die passenden Modelle"
    'meta',       # 1 Meta-Description der Finder-Seite
    'sichtbar',   # 2 Startseiten-Hero
    'sichtbar',   # 3 Finder-Seite, Aufforderung
    'sichtbar',   # 4 "Finder in N Schritten" (was-ist-ein-smartphone-controller)
    'sichtbar',   # 5 Finder-Link mit Zahl
    'sichtbar',   # 6 "Match in N Fragen"
    'sichtbar',   # 7 404-Kachel
    'quelle',     # 8 Kopfkommentar in finder.js -- keine Leser-Zusage
    'sichtbar',   # 9 FAQ der Finder-Seite (steht sichtbar UND im Schema)
]
if len(_FORM_ORT) != len(_FRAGEN_FORMEN):
    err(f'§A5: _FORM_ORT hat {len(_FORM_ORT)} Eintraege, _FRAGEN_FORMEN hat '
        f'{len(_FRAGEN_FORMEN)} — jede Form muss sagen, wo sie lebt')
_fm = (re.search(r'const answers\s*=\s*\{([^}]*)\}', open(FINDER_JS, encoding='utf-8').read())
       if os.path.exists(FINDER_JS) else None)
if not _fm:
    err(f'§A5: das answers-Objekt in {FINDER_JS} ist nicht gefunden worden — die Zahl der '
        f'Finder-Fragen laesst sich nicht ableiten')
else:
    # In REIHENFOLGE, nicht nur die Anzahl: Die Schritte auf der Seite muessen den
    # Schluesseln in dieser Reihenfolge entsprechen, sonst steht eine Frage ueber fremden
    # Antworten (R21).
    _answers_keys = re.findall(r'(\w+)\s*:', _fm.group(1))
    _n_fragen = len(_answers_keys)
    if _n_fragen < 2:
        err(f'§A5: {FINDER_JS} ergibt {_n_fragen} Finder-Frage(n) — keine plausible '
            f'Ableitung, Struktur von answers geaendert?')
    _ft = [0] * len(_FRAGEN_FORMEN)
    for _f in _zu_pruefen:
        # Klartext plus Metas: `in <strong>9 Fragen</strong>` blieb vorher
        # ungeprueft, und die Zusage der Finder-Seite steht in der
        # Meta-Description, also in einem Attribut.
        _roh_f = open(_f, encoding='utf-8').read()
        _fh = _text_und_metas(_roh_f)
        _sicht = _klartext(_roh_f)
        _meta_f = _metatexte(_roh_f)
        for _i, (_mu, _was) in enumerate(_FRAGEN_FORMEN):
            _ort = _FORM_ORT[_i] if _i < len(_FORM_ORT) else 'quelle'
            _deckt = (_mu.search(_sicht) if _ort == 'sichtbar'
                      else _mu.search(_meta_f) if _ort == 'meta'
                      else _mu.search(_roh_f))
            for _m in _mu.finditer(_fh):
                # Gezaehlt wird nur, wo die Zusage den Leser erreicht (siehe _FORM_ORT).
                # Der WERT wird weiter ueberall geprueft, denn eine falsche Zahl ist auch
                # in einer Description und in einem Kommentar falsch.
                if _deckt and (_ort != 'sichtbar' or _f in pages):
                    _ft[_i] += 1
                _roh = _m.group(1)
                _ist = int(_roh) if _roh.isdigit() else _ZAHLWORT.get(_roh.lower())
                if _ist is not None and _ist != _n_fragen:
                    err(f'§A5: {_f} verspricht "{_m.group(0)[:60]}" ({_was}), der Finder '
                        f'stellt {_n_fragen} (answers-Objekt in {FINDER_JS})')
    for _i, (_mu, _was) in enumerate(_FRAGEN_FORMEN):
        if not _ft[_i]:
            err(f'§A5: die Finder-Zusage "{_was}" steht nirgends mehr im Repo — sie wurde '
                f'entfernt oder umformuliert. Dann gehoert die neue Fassung in '
                f'_FRAGEN_FORMEN in scripts/verify.py, sonst altert die Zahl ungeprueft')
    # Die Finder-SEITE zaehlt ihre Fragen selbst mit ("Frage 1 von 3") und baut sie als
    # statische Schritte. Beides war ungegatet: Ein kompletter vierter Schritt samt
    # "Frage 4 von 4" blieb gruen, und umgekehrt blieb die Seite bei "von 3" stehen,
    # nachdem eine vierte Frage in answers ergaenzt und alle 48 Textstellen nachgezogen
    # waren -- also genau am Ende des regulaeren, vom Gate abgesegneten Aenderungswegs.
    _FINDER_SEITE = 'controller-finder/index.html'
    if os.path.exists(_FINDER_SEITE):
        # Markup normalisieren, bevor gesucht wird: einfache Anfuehrungszeichen zu
        # doppelten, Leerraum um das Gleichheitszeichen weg, Inline-Tags aus dem
        # Zaehlertext entfernt. Ohne das meldete das Gate Fehler, die es nicht gibt --
        # Im Repo stehen 101 einfach gequotete `class`-Attribute (alles generierte
        # Seiten), und `Frage <b>1</b> von 3` ist gueltiges Markup. Die erste Fassung
        # dieses Kommentars bezog die 101 auf `class='finder-step'` -- diese Schreibweise
        # steht nirgends, die Zahl gehoert zu den Attributen insgesamt. Das Lesezeit-Gate
        # in derselben Datei hat dieses Problem laengst geloest; dieses hatte es nicht
        # uebernommen.
        _fs_roh = open(_FINDER_SEITE, encoding='utf-8').read()
        _fs = re.sub(r"(\w)\s*=\s*'([^']*)'", r'\1="\2"', _fs_roh)
        _fs = re.sub(r'(\w)\s*=\s*"', r'\1="', _fs)
        _fs = re.sub(r'Frage\s*(?:<[^>]*>\s*)*(\d+)\s*(?:<[^>]*>\s*)*\s*von\s*'
                     r'(?:<[^>]*>\s*)*(\d+)', r'Frage \1 von \2', _fs)
        # a) "Frage N von M": M muss die Fragenzahl sein, N darf sie nicht ueberschreiten
        _vonm = re.findall(r'Frage\s+(\d+)\s+von\s+(\d+)', _fs)
        if not _vonm:
            err(f'§A5: {_FINDER_SEITE} nennt keine "Frage N von M" mehr — die Zaehlung der '
                f'Seite war bisher gegen das answers-Objekt gebunden')
        for _nr, _ges in _vonm:
            if int(_ges) != _n_fragen:
                err(f'§A5: {_FINDER_SEITE} sagt "Frage {_nr} von {_ges}", der Finder stellt '
                    f'{_n_fragen} (answers-Objekt in {FINDER_JS})')
            elif int(_nr) > _n_fragen or int(_nr) < 1:
                err(f'§A5: {_FINDER_SEITE} sagt "Frage {_nr} von {_ges}" — die Nummer liegt '
                    f'ausserhalb von 1 bis {_n_fragen}')
        if len(_vonm) != _n_fragen:
            err(f'§A5: {_FINDER_SEITE} traegt {len(_vonm)} Fragen-Zaehler, der Finder '
                f'stellt {_n_fragen} Fragen')
        # b) die statischen Schritte und die Fortschrittspunkte
        for _kl, _was2 in (('finder-step', 'Frage-Abschnitte'),
                           ('fp-step', 'Fortschrittspunkte')):
            # Als TOKEN zaehlen, nicht per \b: `class="finder-step-alt"` wurde
            # mitgezaehlt, weil der Bindestrich eine Wortgrenze ist. Die Nachbesserung
            # aus Runde 19 war nur in der Anwesenheitspruefung 130 Zeilen weiter unten
            # gelandet, nicht hier -- eine von drei umbenannten Klassen hielt damit
            # beide Pruefungen gruen, waehrend zwei Fragen gleichzeitig sichtbar waren.
            _n_kl = sum(1 for _cm in re.finditer(r'class\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', _fs)
                        if _kl in (_cm.group(1) or _cm.group(2) or '').split())
            if _n_kl != _n_fragen:
                err(f'§A5: {_FINDER_SEITE} hat {_n_kl} {_was2} ({_kl}), der Finder stellt '
                    f'{_n_fragen} Fragen')
        # c) jede Frage braucht ihre Antwortgruppe in answers
        _gruppen = set(re.findall(r'data-key="(\w+)"', _fs))
        _keys = set(re.findall(r'(\w+)\s*:', _fm.group(1)))
        if _gruppen != _keys:
            err(f'§A5: die Antwortgruppen auf {_FINDER_SEITE} ({sorted(_gruppen)}) '
                f'stimmen nicht mit answers in {FINDER_JS} ({sorted(_keys)}) ueberein')

# ---------------------------------------------------------------------------------------
# §A5 · EIN PLATTFORM-CHIP AUF EINER KARTE MUSS ZU worksOn PASSEN.
# Aus der Aufarbeitung der 14 ungedeckten Spec-Chips (06.10.2026): Zwei davon sind
# `Plattform: iOS+Android` auf den G8-Galileo-Karten. Sie sind WAHR, stehen aber in
# keinem `specs`-Eintrag, also hat sie kein Gate geprueft -- und `sync_product_values`
# vergleicht nur die Schluessel, die es kennt. Geprueft wird deshalb die EIGENSCHAFT
# gegen worksOn und nicht der Wortlaut: Wer "iPhone" oder "iOS" schreibt, muss 'ios'
# fuehren, wer "Android" schreibt, 'android' -- und was fehlt, darf auch nicht dastehen.
_PCHIP = re.compile(r'<span class="spec-tag"><span class="k">(Plat+form|L(?:ä|&auml;)uft mit)</span>\s*([^<]*)'
                    r'</span>', re.I)
for _f in pages:
    _hp = open(_f, encoding='utf-8').read()
    for _km in re.finditer(r'<article class="pcard[^"]*".*?</article>', _hp, re.S):
        _blk = _km.group(0)
        _sm = re.search(r'data-product="([^"]+)"', _blk)
        if not _sm:
            continue
        _pp = next((p for p in items if _pfeld(p, 'slug') == _sm.group(1)), None)
        if _pp is None:
            continue
        _wo = set(_pliste(_pp, 'worksOn'))
        for _k, _w in _PCHIP.findall(_blk):
            _txt = _w.lower()
            for _flag, _woerter in (('ios', ('ios', 'iphone')), ('android', ('android',))):
                _genannt = any(_x in _txt for _x in _woerter)
                if _genannt and _flag not in _wo:
                    err(f'§A5: {_f} — Karte {_sm.group(1)} nennt im {_k}-Chip "{_w}", '
                        f'aber worksOn fuehrt {_flag} nicht')
                if not _genannt and _flag in _wo:
                    err(f'§A5: {_f} — Karte {_sm.group(1)} nennt im {_k}-Chip "{_w}", '
                        f'laesst aber {_flag} aus, das in worksOn steht')
# ---------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------
# §A1 · EINE BEWERTUNG HINTER EINEM PRODUKTLINK GEHOERT DIESEM PRODUKT.
# Gefunden beim Nachmessen des X2s-Retro-Winkels (05.10.): Auf marken/gamesir stand
# "X3 Pro (4,0) und X2s (3,8) liegen unter dem gleich teuren X5 Lite (4,2)" -- der X2s
# hat 3,9, und mit 53 € ist er auch nicht gleich teuer. Kein Gate hat das gesehen:
# `audit_prosa.py` prueft die Fliesstext-Werte, die es kennt, und das Drift-Gate der
# Marken-Sektionen fragt nur, ob eine Zahl irgendwo in den Daten vorkommt -- 3,8 kommt
# vor, es ist die §A6-Schwelle und die Bewertung des Scuf Nomad. Eine Zahl, die anderswo
# gedeckt ist, besteht jede Abdeckungspruefung; geprueft werden muss die ROLLE.
# Gemessen gab es repoweit genau eine Stelle dieser Form, und sie war falsch.
_A1_LINKBEW = re.compile(r'<a[^>]*href="([^"]+)"[^>]*>([^<]{1,60})</a>\s*\((\d,\d)\)')
_a1_ziel = {(_pfeld(_p, 'detail') or '').rstrip('/') + '/': _p for _p in items
            if _pfeld(_p, 'detail')}
for _f in pages:
    for _m in _A1_LINKBEW.finditer(open(_f, encoding='utf-8').read()):
        _z = _m.group(1) if _m.group(1).endswith('/') else _m.group(1) + '/'
        _p1 = _a1_ziel.get(_z)
        if _p1 is None:
            continue
        _st1 = _bewertung(_p1)[0]
        if _st1 is None:
            err(f'§A1: {_f} nennt hinter dem Link auf {_z} eine Bewertung '
                f'"({_m.group(3)})", das Produkt fuehrt aber keine')
        elif _sterne_text(_st1) != _m.group(3):
            err(f'§A1: {_f} schreibt "{_m.group(2)} ({_m.group(3)})", der Link zeigt aber '
                f'auf {_z} mit {_sterne_text(_st1)} Sternen')
# ---------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------
# §A1/B12 · ANWESENHEITSPFLICHT LESEZEIT. Eigener Abschnitt mit Trennmarken, und zwar aus
# gegebenem Anlass: Dieser Block stand zuerst zwischen dem B12-Kommentar und dem
# Zeitversprechen-Gate, und beim Ersetzen des Nachbarblocks habe ich ihn mitgeloescht --
# verify blieb gruen, weil eine geloeschte Pruefung nichts meldet. Dasselbe ist dem
# Finder-§A6-Gate zwei Abschnitte weiter unten zweimal passiert, und die Lehre dazu stand
# schon da. Trennmarken sind billiger als die dritte Wiederholung.
#
# Das Lesezeit-Gate weiter unten prueft nur Seiten, die eine Lesezeit NENNEN. Eine Seite,
# die ihre wieder verliert, blieb damit stumm gruen (eigene Probe am 05.10.). Deshalb hier
# die Pflicht, abgeleitet statt aufgezaehlt: jede Produktseite aus products.json, alles
# unter /produkte/ (29 Datenblaetter plus 10 Longtail-Seiten) und jeder Blog-Artikel.
_b12_pflicht = {(_pfeld(_p, 'detail') or '').strip('/') + '/index.html' for _p in items
                if _pfeld(_p, 'detail')}
_b12_pflicht |= set(glob.glob('produkte/*/index.html'))
# glob('blog/*/index.html') trifft die Listenseite blog/index.html nicht, die liegt eine
# Ebene hoeher. Die erste Fassung filterte sie trotzdem heraus, und der Kommentar daneben
# erklaerte einen Filter, der nie etwas getan hat.
_b12_pflicht |= set(glob.glob('blog/*/index.html'))
for _f12 in sorted(_b12_pflicht):
    if not os.path.exists(_f12):
        continue            # fehlende Ziele meldet §A1 an seiner Stelle
    if not _lz_BYLINE.search(open(_f12, encoding='utf-8').read()):
        err(f'§A1/B12: {_f12} nennt keine Lesezeit. Jede PRODUKTSEITE und jeder '
            f'BLOG-ARTIKEL sagt vorher, wie lange er dauert (Fix: "python3 '
            f'scripts/sync_lesezeit.py" bzw. "gen_pages.py --regen" / "gen_longtail.py"). '
            f'Die Bestenlisten unter /vergleich/ und die Marken-Hubs tragen bewusst keine: '
            f'Sie werden ueberflogen, nicht gelesen')
# ---------------------------------------------------------------------------------------

# B12 (Hormozi, der Nenner der Wert-Gleichung): Das Zeitversprechen zum Finder steht an
# sieben Stellen und hat seit dem 05.10. EINE Quelle (scripts/zeitversprechen.py). Die
# erste Fassung suchte es repoweit per Muster und entschied am Umfeld, ob eine Zahl eine
# Finder-Zusage ist. Der Pruefer hat beide Richtungen zerlegt: fuenf Umformulierungen
# ("in zwei Minuten", "in 90 s", "in neunzig Sekunden", Zusage entfernt, Kachel ersetzt)
# blieben gruen, weil die uebrigen Stellen weiter 60 sagten -- und ein Fehlersuche-Artikel
# wurde faelschlich rot, weil "Wahl" und "Ergebnis" Alltagswoerter sind.
# Jetzt: zeichengleicher Vergleich gegen die gepflegte Zahl, Anwesenheitspflicht je
# Stelle, plus ein enger Sweep auf genau den zwei Seiten, auf denen jede Sekundenangabe
# eine Finder-Zusage ist. Ob 60 Sekunden stimmen, prueft das Gate ausdruecklich nicht.
if os.path.exists('scripts/sync_zeitversprechen.py'):
    _rz = _gate('sync_zeitversprechen.py', '--check')
    if _rz.returncode != 0:
        _zz = (_rz.stdout + _rz.stderr).strip().splitlines()
        err(f"§A5/B12: scripts/sync_zeitversprechen.py --check schlaegt fehl. Fix: "
            f"'python3 scripts/sync_zeitversprechen.py'. {_zz[-1][:160] if _zz else ''}")
else:
    err('scripts/sync_zeitversprechen.py fehlt — das Finder-Zeitversprechen ist ungegatet')

try:
    from zeitversprechen import STELLEN as _B12_STELLEN, pruefe as _b12_pruefe
except Exception as _e:                                       # pragma: no cover
    _B12_STELLEN = None
    err(f'§A5/B12: zeitversprechen.py nicht importierbar ({_e}) — das Zeitversprechen '
        f'ist ungegatet')
if _B12_STELLEN:
    for _dz in sorted({_d for _d, _, _ in _B12_STELLEN}):
        if not os.path.exists(_dz):
            err(f'§A5/B12: {_dz} fehlt, traegt aber eine Finder-Zusage')
            continue
        for _bz in _b12_pruefe(_dz, open(_dz, encoding='utf-8').read())[0]:
            err(f'§A5/B12: {_bz}')

# ---------------------------------------------------------------------------------------
# §A6 IM CONTROLLER-FINDER. Eigener Abschnitt mit Trennmarken, weil dieses Gate schon
# ZWEIMAL durch eine Block-Ersetzung im Nachbarbereich geloescht wurde, ohne dass etwas
# rot wurde (02.10., beide Male beim Umbau des Fragenzahl-Gates darueber). Beim zweiten
# Mal hatte ich die Lehre dazu eine Runde vorher selbst aufgeschrieben.
# Inhalt: Der Finder gibt Kaufempfehlungen aus, also darf kein Produkt unter der Schwelle
# in die Ergebnisse. Bis zum 02.10.2026 stand die 3.8 dort nur als Ranking-Gewicht, und
# STATUS behauptete trotzdem "Schwelle als benannte Konstante mit Filter vor der Ausgabe".
# Dass kein Modell unter 3,8 in die Top 3 kam, war ein Ergebnis der Gewichtung, keine
# Garantie (ueber alle 36 Antwortkombinationen, platform 3 x budget 4 x prio 3: 0 Faelle).
if os.path.exists(FINDER_JS):
    _fj_roh = open(FINDER_JS, encoding='utf-8').read()
    # Kommentare entfernen, BEVOR gesucht wird: Sonst genuegt es, die Filterzeile
    # auszukommentieren und eine kaputte daneben zu stellen.
    _fj = re.sub(r'/\*.*?\*/', ' ', _fj_roh, flags=re.S)
    _fj = re.sub(r'(?m)^\s*//.*$', ' ', _fj)
    _fk = re.findall(r'const A6_SCHWELLE\s*=\s*([\d.]+)', _fj)
    if not _fk:
        err(f'§A6: {FINDER_JS} hat keine aktive Konstante A6_SCHWELLE — die '
            f'Empfehlungsschwelle liegt dann wieder nur als Ranking-Gewicht im Code')
    elif len(_fk) > 1:
        err(f'§A6: {FINDER_JS} setzt A6_SCHWELLE {len(_fk)}x ({", ".join(_fk)}) — welche '
            f'gilt, ist nicht entscheidbar')
    elif float(_fk[0]) != A6_SCHWELLE:
        err(f'§A6: {FINDER_JS} nennt {_fk[0]} als Schwelle, verify.py prueft gegen '
            f'{A6_SCHWELLE}')
    # Der Filter muss IN renderResults stehen und ALLEIN in seinem Ausdruck: in eine nicht
    # aufgerufene Funktion verschoben wirkt er nicht, und `true || ...` entwertet ihn.
    _rr = re.search(r'function renderResults\s*\([^)]*\)\s*\{(.*?)\n  \}', _fj, re.S)
    if not _rr:
        err(f'§A6: renderResults() in {FINDER_JS} ist nicht gefunden worden — der Filter '
            f'gegen A6_SCHWELLE laesst sich nicht verorten')
    else:
        _rr_t = re.sub(r'\s+', ' ', _rr.group(1))
        # Der Parametername ist frei: `.filter(prod => ratingOf(prod) >= A6_SCHWELLE)`
        # wurde vorher als "filtert nicht" gemeldet, also mit falscher Ursache.
        if not re.search(r'\.filter\(\s*\(?\s*(\w+)\s*\)?\s*=>\s*ratingOf\(\s*\1\s*\)'
                         r'\s*>=\s*A6_SCHWELLE\s*\)', _rr_t):
            err(f'§A6: renderResults() in {FINDER_JS} filtert nicht allein gegen '
                f'A6_SCHWELLE — ein Produkt unter der Schwelle kann als Empfehlung '
                f'ausgespielt werden. Eine andere Schreibweise ist erlaubt, muss aber in '
                f'scripts/verify.py mitgezogen werden, sonst laeuft die Pruefung ins Leere')
    # Die Schrittgrenze in finder.js ist hart verdrahtet (`if (step < 2) show(step + 1)`).
    # Am Ende des vom Gate abgesegneten Aenderungswegs -- vierter Key in answers, vierter
    # Zaehler, vierter Abschnitt, alle Textstellen nachgezogen -- rendert der Finder nach
    # Frage 3 trotzdem das Ergebnis. Die Grenze muss zur Fragenzahl passen.
    _sg = re.search(r'if\s*\(\s*step\s*<\s*(\d+)\s*\)', _fj)
    if not _sg:
        err(f'§A5: die Schrittgrenze (`if (step < N)`) in {FINDER_JS} ist nicht gefunden '
            f'worden — ob der Finder alle Fragen zeigt, laesst sich nicht pruefen')
    elif int(_sg.group(1)) != _n_fragen - 1:
        err(f'§A5: {FINDER_JS} schaltet nur bis `step < {_sg.group(1)}` weiter, bei '
            f'{_n_fragen} Fragen muss die Grenze {_n_fragen - 1} sein — sonst wird die '
            f'letzte Frage nie gezeigt')

    # ratingOf muss die Bewertung noch lesen, sonst laeuft der Filter ins Leere. Die
    # erste Fassung sprang still ab, wenn das Funktionsmuster nicht traf: Als
    # `const ratingOf = (p) => 5;` geschrieben fiel die Pruefung wortlos aus.
    # Verlangt wird die Hausform `function ratingOf(...)`. Die Pfeilfunktion zuzulassen
    # war ein Loch: `const ratingOf = (p) => 5;` liess das Muster in den Rumpf der
    # NAECHSTEN Funktion laufen, dort stand "bew", und die Pruefung blieb gruen, waehrend
    # jeder Controller die Bewertung 5 bekam. Eine Umstellung auf Pfeilfunktion ist
    # erlaubt, muss aber hier mit angepasst werden -- derselbe Vertrag wie bei _SAETZE.
    if not re.search(r'function\s+ratingOf\s*\(', _fj):
        err(f'§A6: ratingOf() in {FINDER_JS} ist nicht mehr als `function ratingOf(...)` '
            f'deklariert. Erlaubt, aber dann muss die Pruefung in scripts/verify.py mit '
            f'angepasst werden, sonst laeuft sie ins Leere')
        _ro = None
    else:
        _ro = re.search(r'function\s+ratingOf\s*\([^)]*\)\s*\{(.*?)\n  \}', _fj, re.S)
    if _ro and not (re.search(r'bew', _ro.group(1), re.I)
                    and re.search(r'\bspecs\b', _ro.group(1))):
        # Die erste Fassung verlangte nur das Token "bew" im Rumpf. `function ratingOf(p)
        # { const bew = 5; return bew; }` blieb damit gruen, waehrend jeder Controller 5
        # bekam, der Filter nichts mehr ausschloss und die 27 auf der Seite falsch wurde.
        err(f'§A6: ratingOf() in {FINDER_JS} liest das Bew.-Feld nicht mehr aus den specs '
            f'— der Filter gegen A6_SCHWELLE laeuft dann ins Leere')

    _fp = 'scripts/finder_probe.js'
    _fseite = 'controller-finder/index.html'

    # DER VERTRAG ZWISCHEN SEITE UND SKRIPT WIRD AUSGEFUEHRT, NICHT GESUCHT.
    #
    # Drei Pruefrunden lang war das hier eine Sammlung von Mustern ueber Markup, und jede
    # Runde hat eine Nachbarform gefunden, die durchlief, waehrend der Finder auf der Seite
    # tot war:
    #   R18  Script-Tag entfernt · fuenf Element-Namen umbenannt
    #   R19  Script-Tag auskommentiert · in <noscript> · `data-step` umbenannt · Klasse mit
    #        Suffix umbenannt (\b trifft `finder-step-alt`) · `data-back` nur im CSS-Kommentar
    #   R20  `data-step` am FALSCHEN Element · `data-step` gedoppelt · Script-Tag im <head>
    #        ohne `defer` · Startzustand `is-active` entfernt
    # Jede dieser Formen war "Anwesenheit irgendwo" statt "wirkt". Deshalb wird die Seite
    # jetzt GEPARST (scripts/dom_baum.py), finder.js laeuft dagegen (scripts/finder_probe.js),
    # und geprueft werden die ZUSTAENDE: wie viele Schritte, welcher ist aktiv, welche
    # Schrittnummern tragen die Abschnitte, wie viele Karten erscheinen, was empfiehlt er.
    # Drei Dinge bleiben Quelltext-Pruefung, weil sie keinen Zustand erzeugen: die
    # Ladeordnung des Script-Tags, die CSS-Bindung der umgeschalteten Klasse und das
    # fetch-Ziel.
    #
    # WAS DIESE PRUEFUNG NICHT KANN -- benannt, nicht geschlossen, weil ein vollstaendiger
    # Browser-Nachbau der Regress waere, vor dem Lehre 174 warnt (alle vom Pruefer in
    # Runde 21 gemessen und als gruen belegt):
    #   · CSS: Die Auswertung steht in scripts/css_kaskade.py und rechnet Spezifitaet,
    #     `!important`, Attribut-Selektoren, `:not()` und At-Regeln mit. WAS SIE NICHT
    #     KANN, steht im Docstring DIESES Moduls und nur dort -- hier stand lange eine
    #     zweite, veraltete Liste, die vier inzwischen geschlossene Punkte als offen
    #     fuehrte (R26). Zwei widersprechende GRENZEN-Bloecke in einer Funktion sind
    #     schlimmer als keiner: Wer den ersten liest, hoert auf zu lesen.
    # Geprueft wird dagegen alles, was im geparsten Baum steht: `disabled` (auch am
    # <fieldset>), `hidden`, inline `display`/`visibility`, `aria-hidden`, die Zuordnung
    # Frage zu Antwortgruppe, der Karteninhalt und das fetch-Ziel.
    _fp = 'scripts/finder_probe.js'
    _fseite = 'controller-finder/index.html'
    _CSS = 'assets/css/style.css'

    if not os.path.exists(_fp) or not os.path.exists('scripts/dom_baum.py'):
        err(f'§A6: {_fp} oder scripts/dom_baum.py fehlt — der Finder wird dann nur noch '
            f'im Quelltext gelesen, nicht ausgefuehrt')
    elif os.path.exists(_fseite):
        _fsh_roh = open(_fseite, encoding='utf-8').read()

        # 1 · LADEORDNUNG. Erzeugt keinen Zustand, den der Harness sehen koennte: Im
        # <head> ohne `defer` ist #finder beim Lauf noch nicht geparst, finder.js kehrt in
        # Zeile 6 wortlos zurueck, kein Klick wirkt, keine Fehlermeldung. (R20 gemessen.)
        from dom_baum import baum as _dom_baum, ladeordnung as _ladeordnung
        _lo, _ = _ladeordnung(_fsh_roh, FINDER_JS)
        if _lo == 'fehlt':
            err(f'§A5: {_fseite} laedt {FINDER_JS} nicht per <script src> (ausserhalb von '
                f'Kommentar, <template> und <noscript>) — der Finder laeuft dann gar '
                f'nicht, waehrend die Seite seine Leistung zusagt')
        elif _lo == 'vor':
            err(f'§A5: {_fseite} laedt {FINDER_JS} VOR dem Element id="finder" und ohne '
                f'`defer` — das Skript findet den Finder dann nicht und kehrt wortlos '
                f'zurueck. Script-Tag ans Ende des <body> oder `defer` setzen')
        elif _lo == 'async':
            err(f'§A5: {_fseite} laedt {FINDER_JS} mit `async` — ob #finder dann schon '
                f'geparst ist, ist ein Wettlauf. `defer` setzen oder das Tag ans Ende '
                f'des <body>')

        # 2 · CSS-BINDUNG, als KASKADE und fuer JEDES Element auf dem Weg.
        # Zwei Fassungen vorher, zwei Befunde: Die erste suchte IRGENDEINE Regel (R21: eine
        # spaetere Regel gewinnt, Finder leer, Lauf gruen). Die zweite nahm die letzte
        # passende Regel, fragte aber nur `.finder-step` und `.finder-result` ab und
        # verlangte, dass der ganze Selektor eine einfache Klassenkette ist. R22 hat damit
        # BEIDE Richtungen gezeigt: `.finder-options{display:none}` am Ende von style.css
        # blieb gruen (Nachbarelement, gleiche Schadensform), und ein voellig korrektes
        # `#finder .finder-step{display:none}` wurde rot mit falscher Begruendung.
        # Jetzt steht die Auswertung in scripts/css_kaskade.py: Spezifitaet ueber alle
        # Verbundgruppen, Attribut-Selektoren, `:not()`, At-Regeln, `!important`. Abgefragt
        # wird jede Klasse, ID und jeder Tag-Name auf dem Weg von #finder bis zu den
        # Schritten, dem Ergebnis und den Antwort-Knoepfen; diese Ketten kommen aus dem
        # geparsten Baum, nicht aus einer Liste hier.
        #
        # WAS DIE AUSWERTUNG NICHT KANN, steht im Docstring von scripts/css_kaskade.py und
        # NUR DORT. Hier stand bis Runde 27 eine zweite Liste, die vier inzwischen
        # geschlossene Punkte als offen fuehrte -- und zwar 45 Zeilen unter dem Satz, der
        # genau das verbietet. Ich habe beide Bloecke in derselben Arbeit geschrieben: den
        # richtigen Verweis und die veraltete Liste darunter. Wer die Liste liest, haelt
        # @media, Spezifitaet, !important und visibility/opacity fuer unbewacht und baut
        # sie zum vierten Mal.
        # Die Budget-Schwellen AUS score() lesen, nicht tippen: Die Beschriftungen
        # ("Bis 50 €", "50-100 €", "Über 100 €") nennen genau diese Zahlen, und wenn die
        # Logik sich verschiebt, muessen sie mit. Abgeleitet aus den Bedingungen
        # `answers.budget === 'x' && price <= N`.
        _BUDGET_GRENZEN = {}
        for _bm in re.finditer(r"answers\.budget\s*===\s*'(\w+)'([^;]*);", _fj):
            _BUDGET_GRENZEN[_bm.group(1)] = set(re.findall(r'price\s*[<>]=?\s*(\d+)',
                                                           _bm.group(2)))

        # Die CSS-Quellen: das Stylesheet UND der <style>-Block der Seite. Die
        # Auswertung selbst (Spezifitaet, Attribut-Selektoren, :not(), At-Regeln,
        # !important) steht in scripts/css_kaskade.py, mit Falltabelle. Was sie nicht
        # kann, steht im Docstring DIESES Moduls -- und nur dort.
        # Dieser Aufbau stand hier einmal doppelt (toter Code, Hinweis R26).
        _css_quellen = []
        if os.path.exists(_CSS):
            _css_quellen.append((_CSS, open(_CSS, encoding='utf-8').read()))
        for _sm in re.finditer(r'<style\b[^>]*>(.*?)</style>', _fsh_roh, re.S | re.I):
            _css_quellen.append((f'{_fseite} (<style>)', _sm.group(1)))
        _umschaltet = sorted(set(re.findall(r"classList\.toggle\(\s*'([\w-]+)'", _fj)
                                 + re.findall(r'classList\.toggle\(\s*"([\w-]+)"', _fj)))

        def _sichtbar(_eintrag, _zusatz=()):
            return _css_sichtbar(_css_quellen, _eintrag, _zusatz)

        # 3 · FETCH-ZIEL. Nicht nur "die Datei existiert": R21 hat den Pfad auf
        # longtail.json gezeigt -- Datei vorhanden, Lauf gruen, und der Finder zeigte fuer
        # JEDE Kombination "Keine perfekte Uebereinstimmung", also genau das Schadensbild,
        # das die Meldung dieser Pruefung wortwoertlich ankuendigt. Der Harness laedt
        # inzwischen GENAU diesen Pfad, die Ausfuehrungsprobe unten faellt also mit auf;
        # hier wird zusaetzlich geprueft, dass die Datei die Felder fuehrt, die der Finder
        # liest. Beides zusammen, weil die Meldung sonst nur "keine Empfehlung" sagt und
        # nicht, woran es liegt.
        _ff = [_x for _x in re.findall(r'fetch\(\s*[\'"](/[^\'"]+)[\'"]', _fj)]
        for _fu in _ff:
            _lokal = _fu.lstrip('/')
            if not os.path.exists(_lokal):
                err(f'§A5: {FINDER_JS} laedt {_fu}, diese Datei gibt es nicht — der '
                    f'Finder bleibt dann ohne Produkte und zeigt dauerhaft '
                    f'"Keine perfekte Übereinstimmung"')
                continue
            try:
                _dd = json.load(open(_lokal, encoding='utf-8'))
            except Exception as _e:
                err(f'§A5: {FINDER_JS} laedt {_fu}, das kein lesbares JSON ist ({_e})')
                continue
            _FELDER_FINDER = ('slug', 'type', 'specs', 'price')
            _ok = (isinstance(_dd, list) and _dd
                   and all(isinstance(_x, dict) for _x in _dd)
                   and any(all(_k in _x for _k in _FELDER_FINDER) for _x in _dd)
                   and any(_x.get('type') == 'controller' for _x in _dd))
            if not _ok:
                err(f'§A5: {FINDER_JS} laedt {_fu}, aber dort steht nicht der '
                    f'Produktbestand: der Finder braucht Einträge mit '
                    f'{", ".join(_FELDER_FINDER)} und mindestens einen vom Typ '
                    f'"controller". Mit dieser Datei zeigt er fuer jede Antwort '
                    f'"Keine perfekte Übereinstimmung"')

        import shutil as _shutil
        if not _shutil.which('node'):
            # Sichtbar statt stumm: ohne node laeuft diese Pruefung nicht, und das muss
            # im Lauf stehen. err() waere falsch, weil node keine Zusage dieses Repos ist.
            warn(f'§A6: node fehlt — der Finder wurde NICHT ausgefuehrt. Der Vertrag '
                 f'zwischen {_fseite} und {FINDER_JS} und die Wirkung des '
                 f'§A6-Filters sind in diesem Lauf ungeprueft')
        else:
            def _finder_lauf(_nutzlast):
                try:
                    _pr = subprocess.run([_shutil.which('node'), _fp], input=json.dumps(
                        _nutzlast), capture_output=True, text=True, timeout=180)
                except subprocess.TimeoutExpired:
                    return {'fehler': 'node hat nach 180 s nicht geantwortet'}
                try:
                    return json.loads(_pr.stdout or '{}')
                except Exception as _e:
                    return {'fehler': f'Ausgabe unlesbar ({_e}): {_pr.stdout[:200]} '
                                      f'{_pr.stderr[:300]}'}

            _dom = _dom_baum(_fsh_roh)
            _b = _finder_lauf({'dom': _dom})
            if _b.get('fehler'):
                err(f'§A6: die Ausfuehrungsprobe des Finders ist fehlgeschlagen: '
                    f'{str(_b["fehler"])[:300]}')
            elif _b.get('startfehler'):
                err(f'§A6: {FINDER_JS} stuerzt beim Start gegen {_fseite} ab '
                    f'({_b["startfehler"][:120]}) — der Finder reagiert dann auf keinen '
                    f'Klick')
            elif _b.get('kein_finder'):
                err(f'§A5: {_fseite} fuehrt kein Element id="finder" — {FINDER_JS} kehrt '
                    f'wortlos zurueck, der Finder ist tot, die Seite sagt seine Leistung '
                    f'aber weiter zu')
            else:
                # a) Die Elemente, die finder.js braucht, in der WIRKUNG geprueft.
                for _feld, _was in (('hat_ergebnis', '.finder-result in #finder'),
                                    ('hat_grid', 'id="finderMatches"'),
                                    ('hat_titel', 'id="finderResultTitle"'),
                                    ('hat_neustart', 'id="finderRestart"')):
                    if not _b.get(_feld):
                        err(f'§A5: {_fseite} fuehrt {_was} nicht — {FINDER_JS} greift '
                            f'darauf zu und bricht dort ab')
                if _b.get('schritte') != _n_fragen:
                    err(f'§A5: im geparsten {_fseite} findet {FINDER_JS} '
                        f'{_b.get("schritte")} .finder-step-Abschnitte, es stellt aber '
                        f'{_n_fragen} Fragen')
                if _b.get('fragen') != _n_fragen:
                    err(f'§A5: die Antwort-Schaltflaechen auf {_fseite} ergeben '
                        f'{_b.get("fragen")} Fragengruppen, {FINDER_JS} kennt '
                        f'{_n_fragen}')
                # JEDER Schritt traegt genau eine Antwortgruppe, und zwar die, die an
                # dieser Stelle in `answers` steht. R21 hat die Antwortgruppen von
                # Schritt 2 und 3 vertauscht: Die Budget-Ueberschrift stand ueber den
                # Prioritaets-Antworten, und alle Zustaende blieben korrekt, weil die
                # Gruppen nur nach Schluessel gebildet wurden.
                _kjs = _b.get('keys_je_schritt') or []
                _soll_keys = [[_k] for _k in _answers_keys]
                if _kjs != _soll_keys:
                    err(f'§A5: die Antwortgruppen liegen je Schritt bei {_kjs}, erwartet '
                        f'ist {_soll_keys} — die Reihenfolge der Schritte auf {_fseite} '
                        f'muss der Reihenfolge in `answers` ({", ".join(_answers_keys)}) '
                        f'folgen, sonst steht eine Frage ueber fremden Antworten')
                if _b.get('knoepfe_in_schritten') != _b.get('knoepfe'):
                    err(f'§A5: {_b.get("knoepfe")} .finder-opt-Schaltflaechen auf '
                        f'{_fseite}, aber nur {_b.get("knoepfe_in_schritten")} liegen in '
                        f'einem .finder-step — die uebrigen gehoeren zu keiner Frage')
                # Deaktiviert = fuer den Leser nicht benutzbar. Der Harness ruft den
                # Handler deshalb nicht auf; ohne diese Meldung waere das Ergebnis nur
                # "keine Empfehlung" und nicht die Ursache. (R21, im Browser belegt.)
                if _b.get('knoepfe_deaktiviert'):
                    err(f'§A5: {_b["knoepfe_deaktiviert"]} Antwort-Schaltflaeche(n) auf '
                        f'{_fseite} sind `disabled` (am Knopf oder an einem <fieldset>) — '
                        f'der Leser kann den Finder dann nicht bedienen, waehrend die '
                        f'Seite seine Leistung zusagt')
                # Unsichtbar ohne Stylesheet: hidden, inline display/visibility,
                # aria-hidden. Diese drei stehen im Baum und brauchen keinen
                # CSS-Interpreter, deshalb werden sie geprueft (R21).
                if _b.get('finder_versteckt'):
                    err(f'§A2/§A5: der Finder-Bereich auf {_fseite} ist versteckt '
                        f'({_b["finder_versteckt"]}) — weder mit noch ohne JavaScript '
                        f'sichtbar')
                if _b.get('schritte_versteckt'):
                    err(f'§A2/§A5: Frage-Abschnitte auf {_fseite} sind versteckt '
                        f'({", ".join(_b["schritte_versteckt"])}) — der Leser sieht die '
                        f'Frage nicht')
                # Zurueck-Knoepfe: einer je Schritt ausser dem ersten, abgeleitet aus
                # der Fragenzahl. Und sie muessen WIRKEN -- R19 hat `data-back` von den
                # Knoepfen entfernt und das Wort in einem CSS-Kommentar gelassen, womit
                # die Mustersuche erfuellt und die Knoepfe tot waren.
                if _b.get('zurueck') != _n_fragen - 1:
                    err(f'§A5: {_fseite} fuehrt {_b.get("zurueck")} Zurueck-Schaltflaechen '
                        f'([data-back]), erwartet ist eine je Schritt ausser dem ersten, '
                        f'also {_n_fragen - 1}')
                elif _b.get('zurueck_mit_handler') != _b.get('zurueck'):
                    err(f'§A5: nur {_b.get("zurueck_mit_handler")} von '
                        f'{_b.get("zurueck")} Zurueck-Schaltflaechen bekommen von '
                        f'{FINDER_JS} einen Klick-Handler')
                elif _b.get('zurueck_wirkt') is not True:
                    err(f'§A5: die Zurueck-Schaltflaeche fuehrt nicht zum vorhergehenden '
                        f'Schritt (gemessen durch Ausfuehrung gegen {_fseite}) — der '
                        f'Leser kommt dann nicht zurueck')
                if _b.get('knoepfe_ohne_key'):
                    err(f'§A5: {_b["knoepfe_ohne_key"]} .finder-opt-Schaltflaeche(n) auf '
                        f'{_fseite} haben kein data-key oder kein data-value — ihr Klick '
                        f'beantwortet keine Frage')
                # a2) CSS-KASKADE ueber die Ketten aus dem geparsten Baum.
                _kt = _b.get('ketten') or {}
                _AK = _b.get('aktiv_klasse') or 'is-active'
                # Der Finder selbst und alle Vorfahren auf dem Weg muessen sichtbar sein.
                for _rolle, _ketten in (('der Finder-Bereich', [_kt.get('finder')]),
                                        ('ein Frage-Abschnitt', _kt.get('schritte') or []),
                                        ('das Ergebnis', [_kt.get('ergebnis')]),
                                        ('eine Antwort-Schaltflaeche', _kt.get('knoepfe') or [])):
                    for _kette in _ketten:
                        if not _kette:
                            continue
                        for _i2, _e in enumerate(_kette):
                            _eigen = (_i2 == 0)
                            # Ob ein Element umgeschaltet wird, sagt der Harness (er hat
                            # die echten Knoten), nicht eine Klassenliste hier. Und es
                            # gilt auch fuer VORFAHREN: Die Antwort-Knoepfe von Schritt 2
                            # und 3 liegen unter einem `.finder-step` ohne die aktive
                            # Klasse, also korrekt versteckt -- die erste Fassung hat sie
                            # als Defekt gemeldet.
                            if _e.get('u'):
                                # Ohne die aktive Klasse MUSS er versteckt sein, mit ihr
                                # MUSS er sichtbar sein. Das Element wird dafuer mit
                                # SEINEN Attributen uebergeben, nicht nur mit Klassen:
                                # `.finder-step[data-step]{display:none}` war sonst
                                # unsichtbar fuer diese Pruefung (R24).
                                _ohne = set(_e['c']) - {_AK}
                                _e_ohne = dict(_e); _e_ohne['c'] = sorted(_ohne)
                                _d, _offen = _css_wert(_css_quellen, _e_ohne, 'display')
                                # Nur melden, was das Ergebnis aendern koennte: Eine
                                # unentscheidbare Regel mit demselben Wert wie die
                                # geltende kippt nichts (R29).
                                _ist_none = bool(_d) and _d[0].strip().lower() == 'none'
                                _offen = [x for x in _offen
                                          if (x[0].strip().lower() == 'none') != _ist_none]
                                if _offen:
                                    err(f'§A2/§A5: eine CSS-Regel fuer '
                                        f'`.{".".join(sorted(_ohne))}` ist nicht '
                                        f'entscheidbar (`{_offen[0][2]}` in '
                                        f'{_offen[0][1]}) — das Gate kann fuer dieses '
                                        f'Element nichts zusichern. `:has()` haengt am '
                                        f'Teilbaum darunter, den die Probe nicht liefert')
                                if not _d or _d[0].lower() != 'none':
                                    err(f'§A2/§A5: `.{".".join(sorted(_ohne))}` wird nicht '
                                        f'per `display: none` versteckt (letzte passende '
                                        f'Regel: {_d[0] if _d else "keine"}'
                                        f'{" in " + _d[1] + " via " + _d[2] if _d else ""})'
                                        f' — dann stehen alle Schritte gleichzeitig auf '
                                        f'der Seite, egal was {FINDER_JS} umschaltet')
                                _ok, _d2 = _sichtbar(_e, {_AK})
                                if not _ok:
                                    err(f'§A2/§A5: `.{".".join(sorted(set(_e["c"]) | {_AK}))}` '
                                        f'wird von der geltenden Regel versteckt (Spezifitaet, dann Reihenfolge) '
                                        f'({_d2[0]} in {_d2[1]} via {_d2[2]}), '
                                        f'{FINDER_JS} schaltet aber `{_AK}` um — der '
                                        f'umgeschaltete Zustand hat dann keine Wirkung, '
                                        f'auch ohne JavaScript')
                                continue
                            _ok, _d2 = _sichtbar(_e)
                            if not _ok:
                                _wer = ('das Element selbst' if _eigen
                                        else 'ein Vorfahr davon')
                                # Die URSACHE aus _sichtbar nennen, nicht `display: none`
                                # behaupten: Bei `visibility:hidden` und `opacity:0` stand
                                # vorher die falsche Eigenschaft in der Meldung (R25).
                                err(f'§A2/§A5: {_rolle} ist per CSS versteckt — {_wer} '
                                    f'(`{_d2[2]}` in {_d2[1]}) setzt `{_d2[0]}`, und das '
                                    f'ist nach Spezifitaet und Reihenfolge die geltende '
                                    f'Regel. Der Finder ist dann unbenutzbar, mit und '
                                    f'ohne JavaScript')

                # a3) Beschriftung gegen data-value. R22: ios/android vertauscht, die
                # Beschriftungen unveraendert -- ein Leser mit iPhone drueckte "iPhone"
                # und bekam die Android-Auswahl, Lauf gruen.
                # Beschriftung gegen Wert, fuer ALLE drei Fragen. Die erste Fassung
                # deckte nur die Plattform; R23 hat die Werte der dritten Frage rotiert --
                # der Leser drueckte "Beste Qualitaet" und bekam die Rangfolge fuer
                # "Kompakt fuer unterwegs", Lauf gruen. Dieselbe Defektform wie der
                # Blocker, der diese Pruefung erzwungen hat, drei Zeilen daneben.
                # VERTRAG wie bei _SAETZE: Diese Zuordnung ist redaktionell, nicht
                # ableitbar. Wer eine Beschriftung umformuliert, zieht das Muster hier mit
                # -- sonst laeuft die Pruefung ins Leere, und DAS meldet der Anker darunter.
                _WORT = {'ios': r'iPhone|iOS', 'android': r'Android',
                         'quality': r'Qualit|Präzision|Praezision',
                         'value': r'Preis-Leistung|Preis/Leistung|Preis-Leistungs',
                         'portable': r'[Kk]ompakt|unterwegs|[Pp]ortabel'}
                _wort_treffer = 0
                for _o in _b.get('optionen') or []:
                    _mu2 = _WORT.get((_o.get('value') or '').lower())
                    if _mu2:
                        _wort_treffer += 1
                    if _mu2 and not re.search(_mu2, _o.get('text') or '', re.I):
                        err(f'§A5: die Antwort-Schaltflaeche "{(_o.get("text") or "")[:30]}" '
                            f'auf {_fseite} traegt data-value="{_o.get("value")}" — '
                            f'Beschriftung und Wert gehoeren nicht zusammen, der Leser '
                            f'waehlt etwas anderes als er liest')
                    # Die Budget-Beschriftungen nennen Zahlen; sie muessen zu den
                    # Schwellen in score() passen.
                    # (Anker fuer die Wort-Zuordnung steht nach der Schleife.)
                    if (_o.get('key') == 'budget' and _o.get('value') in _BUDGET_GRENZEN):
                        _soll_z = _BUDGET_GRENZEN[_o['value']]
                        _zahlen = set(re.findall(r'(\d+)', _o.get('text') or ''))
                        if _soll_z and not (_soll_z & _zahlen):
                            err(f'§A5: die Budget-Schaltflaeche '
                                f'"{(_o.get("text") or "")[:30]}" nennt {sorted(_zahlen)}, '
                                f'die Schwelle fuer "{_o["value"]}" in {FINDER_JS} ist '
                                f'{sorted(_soll_z)} — Beschriftung und Logik gehen '
                                f'auseinander')

                # Anker: Jeder Wert, zu dem ein Wortmuster existiert, muss auch
                # vorkommen. Sonst deckt eine Umbenennung der Werte die Pruefung still ab.
                _werte = {(_o.get('value') or '').lower() for _o in _b.get('optionen') or []}
                _fehlt_wort = sorted(set(_WORT) - _werte)
                if _fehlt_wort:
                    err(f'§A5: zu den Antwortwerten {_fehlt_wort} fuehrt verify.py ein '
                        f'Beschriftungsmuster, aber {_fseite} kennt diese Werte nicht '
                        f'mehr — entweder wurden sie umbenannt (dann _WORT in '
                        f'scripts/verify.py mitziehen) oder die Antwort ist weg')

                # b) Die Schrittnummern muessen 0..n-1 GENAU EINMAL vorkommen. R20:
                # `data-step` an den Frage-Abschnitten entfernt (das Attribut stand
                # weiter an den Fortschrittspunkten, also war "irgendwo vorhanden"
                # erfuellt) und `data-step="2"` auf "1" gedoppelt -- beide Male blieb der
                # Lauf gruen, und nach der ersten Antwort war der Finder-Bereich LEER.
                _sw = _b.get('step_werte') or []
                if sorted(_sw, key=lambda x: (x is None, x)) != [str(_i) for _i in range(_n_fragen)]:
                    err(f'§A5: die data-step-Werte der Frage-Abschnitte in {_fseite} sind '
                        f'{_sw}, erwartet ist jede Zahl von 0 bis {_n_fragen - 1} genau '
                        f'einmal — sonst ist `+s.dataset.step` undefined oder doppelt, '
                        f'und es wird kein oder mehr als ein Schritt angezeigt')
                # c) Startzustand: genau ein Schritt aktiv, auch ohne JavaScript (§A2).
                # finder.js ruft beim Laden kein show(0); fehlt `is-active` im Markup,
                # ist keine Frage sichtbar, mit und ohne JS.
                if _b.get('aktiv_start') != [0]:
                    err(f'§A2/§A5: beim Ausliefern von {_fseite} sind die Schritte '
                        f'{_b.get("aktiv_start")} aktiv, erwartet ist genau der erste '
                        f'([0]). {FINDER_JS} schaltet beim Laden nichts ein, also zeigt '
                        f'die Seite sonst keine Frage — auch ohne JavaScript nicht')
                # d) Nach jedem Klick genau ein Schritt aktiv, nach dem letzten das
                # Ergebnis. Ueber alle Kombinationen, schlechtester Zustand gewinnt.
                # ALLE beobachteten Werte je Position, nicht nur den ersten Weg: Die
                # erste Fassung uebernahm einen spaeteren Wert nur, wenn er != 1 war --
                # an der LETZTEN Position ist der Defektwert aber 1 (die Frage bleibt
                # neben dem Ergebnis stehen), also war dort jede Kombination ausser der
                # ersten blind (R22, 12 der 36 Faelle).
                _ajp = _b.get('aktiv_je_position') or []
                _soll_ank = [1] * (_n_fragen - 1) + [0]
                if len(_ajp) != len(_soll_ank) or any(
                        set(_ajp[_i]) != {_soll_ank[_i]} for _i in range(len(_ajp))):
                    err(f'§A5: nach den Klicks sind je Position {_ajp} Schritte aktiv '
                        f'(alle beobachteten Werte ueber {_b.get("kombis")} '
                        f'Kombinationen), erwartet ist genau {_soll_ank} — nach jeder '
                        f'Antwort eine Frage, nach der letzten keine und dafuer das '
                        f'Ergebnis')
                if _b.get('ergebnis_aktiv_am_ende') != [True]:
                    err(f'§A5: das Ergebnis von {FINDER_JS} wird nicht in jeder '
                        f'Antwortkombination angezeigt (is-active am Ende: '
                        f'{_b.get("ergebnis_aktiv_am_ende")})')
                # e) Die Trefferzahl wird GEMESSEN, nicht aus dem Quelltext gelesen. Das
                # Muster `.slice(0, N)` war zweimal ein Stellvertreter: erst traf es die
                # Spec-Chip-Zeile, dann ein dekoratives slice innerhalb der ranked-Kette.
                # Beide Male las das Gate 3, waehrend der Finder 27 Karten ausgab.
                # Eine Karte ohne Kauflink ist keine Empfehlung, sondern ein leeres
                # <article>. R21 hat die Kartenvorlage ausgehoehlt und nur
                # `data-product` stehen gelassen: Die Probe meldete weiter 3 Karten, im
                # Browser standen drei leere Kaesten ohne ein einziges data-asin -- die
                # Geldleitung aus dem Finder war weg (§A3).
                if _b.get('karten_ohne_asin'):
                    err(f'§A3: {_b["karten_ohne_asin"]} der vom Finder erzeugten Karten '
                        f'tragen kein data-asin — aus ihnen entsteht kein Affiliate-Link')
                if _b.get('karten_ersatz'):
                    err(f'§A2: Zu {", ".join(_b["karten_ersatz"])} steht auf {_FINDER_SEITE} keine Karte im Abschnitt '
                        f'#finderKarten — als Ergebnis kaeme nur ein Link. Fix: python3 scripts/gen_finder.py')
                if _b.get('karten_ohne_text'):
                    err(f'§A5: {_b["karten_ohne_text"]} der vom Finder erzeugten Karten '
                        f'haben praktisch keinen sichtbaren Inhalt — der Leser sieht eine '
                        f'leere Empfehlung')
                # Leeres Ergebnis nur mit dem Ausweichtitel. R22: ein Antwortzweig
                # lieferte 0 Karten, waehrend der Titel "Deine Top 3 Empfehlungen"
                # versprach -- 9 der 36 Kombinationen, und jedes berichtete Feld stand auf
                # seinem guten Wert, weil nur das MAXIMUM der Kartenzahl gemessen wurde.
                _fbm = re.search(r"title\.textContent\s*=\s*'([^']+)'", _fj)
                _ausweich = _fbm.group(1) if _fbm else None
                if not _ausweich:
                    err(f'§A5: der Ausweichtitel fuer "keine Treffer" ist in {FINDER_JS} '
                        f'nicht gefunden worden — ob ein leeres Ergebnis als solches '
                        f'benannt wird, laesst sich nicht pruefen')
                for _paar in _b.get('paare') or []:
                    _nz, _titel = _paar.split('|', 1)
                    if int(_nz) == 0 and _ausweich and _titel.strip() != _ausweich:
                        err(f'§A5: eine Antwortkombination zeigt KEINE Karte, der Titel '
                            f'sagt aber "{_titel[:50]}" statt "{_ausweich}" — der Leser '
                            f'liest eine Empfehlung und sieht nichts')
                    elif int(_nz) and _ausweich and _titel.strip() == _ausweich:
                        err(f'§A5: eine Antwortkombination zeigt {_nz} Karte(n), der Titel '
                            f'sagt aber "{_ausweich}"')
                # Die PLATTFORM-Zusage je Kombination gegen worksOn. R23: Faellt der
                # Filter `else return -1` aus score(), empfiehlt der Finder einem
                # iPhone-Nutzer den 8BitDo Ultimate 2C (worksOn android/universal, und das
                # Repo sagt an mehreren Stellen "Kein iOS-Support") -- Lauf gruen. Lauf 22
                # hatte das als Grenze eingeordnet, aber die Maschinerie liegt bereits
                # vollstaendig vor: Antworten und Empfehlungen je Kombination plus worksOn.
                # Eine Grenze, die nichts Schweres verdeckt, ist keine (Lehre 189).
                for _kk in _b.get('je_kombi') or []:
                    _plat = (_kk.get('antworten') or {}).get('platform')
                    if not _plat or _plat == 'any':
                        continue
                    for _slug in _kk.get('slugs') or []:
                        _sp = next((x for x in items if x.get('slug') == _slug), None)
                        if _sp is None:
                            continue   # eigene Meldung weiter unten
                        _wo = set(_pliste(_sp, 'worksOn'))
                        # KEIN Freifahrtschein fuer 'universal'. Die erste Fassung hat
                        # 'universal' als "passt an alles" gelesen und die Pruefung damit
                        # stumm abgeschaltet -- gemessen: vier Controller fuehren
                        # ('android', 'universal') UND `platformLabel: "Android"`, darunter
                        # genau das Modell, das der Pruefer gefunden hat
                        # (8bitdo-ultimate-2c, "Kein iOS-Support" im Repo). 'universal' ist
                        # eine Bauform-Kategorie, keine Plattform-Zusage; kein einziger
                        # Controller fuehrt es allein. Die Plattform muss ausdruecklich
                        # dastehen.
                        if _plat not in _wo:
                            err(f'§A1/§A5: der Finder empfiehlt auf die Antwort '
                                f'"{_plat}" das Modell {_slug}, dessen worksOn '
                                f'{sorted(_wo)} diese Plattform nicht nennt — der Leser '
                                f'bekommt ein Modell empfohlen, das an seinem Geraet '
                                f'nicht laeuft (nachgewiesen durch Ausfuehrung)')
                if _b.get('doppelte_karten'):
                    err(f'§A5: in {_b["doppelte_karten"]} Antwortkombination(en) erscheint '
                        f'dasselbe Modell mehrfach unter den Empfehlungen — dreimal '
                        f'dasselbe Modell als "Top 3" ist eine sichtbar falsche Seite')
                _max = _b.get('max_karten') or 0
                _top_treffer = 0
                for _f2 in _zu_pruefen:
                    _roh2 = open(_f2, encoding='utf-8').read()
                    _t2 = _text_und_metas(_roh2)
                    _TOPM = r'Top[- ]?(\d+)[- ]?(?:Match|Empfehlung|Treffer)'
                    for _tm in re.finditer(_TOPM, _t2):
                        # Sichtbar, nicht bloss ausgeliefert: R20 hat die Zusage von der
                        # Startseite genommen und als "slogan" ins Organization-Schema
                        # gelegt -- Anker erfuellt, Seite stumm.
                        if _f2 in pages and re.search(_TOPM, _klartext(_roh2)):
                            _top_treffer += 1
                        if int(_tm.group(1)) != _max:
                            err(f'§A5: {_f2} verspricht "Top-{_tm.group(1)}", der Finder '
                                f'zeigt hoechstens {_max} Karten (gemessen ueber alle '
                                f'{_b.get("kombis")} Antwortkombinationen). Entweder die '
                                f'Begrenzung in {FINDER_JS} oder die Zusage stimmt nicht')
                if not _top_treffer:
                    err(f'§A5: keine SEITE nennt mehr eine Top-N-Zusage zum Finder — die '
                        f'gemessene Trefferzahl ({_max}) prueft damit nichts mehr. Die '
                        f'Zusage stand auf der Startseite ("Top-3-Matches"); wurde sie '
                        f'umformuliert, gehoert das Muster hier mitgezogen')

                # f) §A6: GEGENPROBE. Die Probe mit den echten Daten allein beweist den
                # Filter nicht -- ein `if (p) return 5;` in ratingOf macht ihn wirkungslos,
                # und die Ausgabe bleibt identisch, weil die Rangfolge das schwache Modell
                # ohnehin aus den Top 3 haelt. Deshalb ein Satz, der NUR aus Produkten
                # unter der Schwelle besteht: empfiehlt er dann etwas, filtert er nicht.
                _schwach = [p for p in items if p.get('type') == 'controller'
                            and (_bew_wert(p) or 0) < A6_SCHWELLE]
                if not _schwach:
                    # Heute genau einer (turtle-beach-atom, 3,5). Faellt er aus dem
                    # Sortiment, hat die Gegenprobe keinen Eingabewert und wuerde stumm
                    # bestehen. Dann wird einer gebaut: abgeleitet von einem echten
                    # Eintrag. Pruefmittel in verify.py, products.json bleibt unberuehrt.
                    _vorlage = next((p for p in items if p.get('type') == 'controller'), None)
                    if _vorlage:
                        _probe_p = json.loads(json.dumps(_vorlage))
                        _probe_p['slug'] = 'pruefmittel-unter-schwelle'
                        _probe_p['specs'] = [[_k, '1,0 (99)' if _k.startswith('Bew') else _v]
                                             for _k, _v in _spec_paare(_vorlage)]
                        if not any(_k.startswith('Bew') for _k, _v in _spec_paare(_vorlage)):
                            _probe_p['specs'].append(['Bew.', '1,0 (99)'])
                        _schwach = [_probe_p]
                if _schwach:
                    _gp = _finder_lauf({'dom': _dom, 'produkte': _schwach})
                    if _gp.get('fehler'):
                        err(f'§A6: die Gegenprobe des Finders ist fehlgeschlagen: '
                            f'{str(_gp["fehler"])[:300]}')
                    elif _gp.get('slugs'):
                        err(f'§A6 VERLETZT: mit einem Produktsatz, der NUR aus Modellen '
                            f'unter {A6_SCHWELLE} Sternen besteht, empfiehlt der Finder '
                            f'trotzdem {", ".join(_gp["slugs"])} — der Filter in '
                            f'renderResults() wirkt nicht. Steht er im Quelltext, wird er '
                            f'von ratingOf unterlaufen (nachgewiesen durch Ausfuehrung)')

                # g) Was er mit den echten Daten empfiehlt, muss ueber der Schwelle liegen.
                if not _b.get('slugs'):
                    err(f'§A6: die Ausfuehrungsprobe hat ueber alle {_b.get("kombis")} '
                        f'Kombinationen KEINE einzige Empfehlung erhalten — damit beweist '
                        f'sie nichts. Laedt der Finder products.json noch?')
                for _slug in _b.get('slugs') or []:
                    _sp = next((x for x in items if x.get('slug') == _slug), None)
                    if _sp is None:
                        err(f'§A6: der Finder empfiehlt "{_slug}", das products.json '
                            f'nicht kennt')
                    elif _bew_wert(_sp) is None:
                        err(f'§A6: der Finder empfiehlt {_slug}, dessen Bewertung sich '
                            f'aus products.json nicht lesen laesst')
                    elif _bew_wert(_sp) < A6_SCHWELLE:
                        err(f'§A6 VERLETZT: der Finder spielt {_slug} mit '
                            f'{_bew_wert(_sp)} Sternen als Kaufempfehlung aus, die '
                            f'Schwelle ist {A6_SCHWELLE} — nachgewiesen durch '
                            f'Ausfuehrung, nicht durch Quelltextlesen')

                # h) Wie viele Controller er vergleicht, steht auf der Startseite und auf der Finder-Seite. Zweimal war die Zahl
                # falsch, weil finder.js einen Filter bekam und dieses Gate den alten nachrechnete. Deshalb gemessen: immer so viele
                # Controller auf einmal, wie er zeigt. Wen er vergleicht, der erscheint dann auf mindestens einem Weg.
                _ctrl, _drin = [p for p in items if p.get('type') == 'controller'], set()
                for _i in range(0, len(_ctrl) if _max else 0, _max or 1):
                    _drin.update(_finder_lauf({'dom': _dom, 'produkte': _ctrl[_i:_i + _max]}).get('slugs') or [])
                if len(_drin) != _n_controller:
                    err(f'§A5: {FINDER_JS} vergleicht {len(_drin)} der {_n_alle_ctrl} Controller, verify.py rechnet mit {_n_controller}. '
                        f'Ein Filter ist dazugekommen oder weggefallen: die Rechnung bei _n_controller und die Zahlen auf index.html und '
                        f'{_fseite} nachziehen')

# ENDE §A6 IM CONTROLLER-FINDER
# ---------------------------------------------------------------------------------------

# Die Zahl der eigenen Tests steht auf der Startseite auch in PROSA ("13 davon ausfuehrlich
# getestet"). Die Stat-Bloecke waren gegatet, die zwei Prosa-Stellen nicht -- dieselbe Zahl,
# halb geprueft. Das ist die Klasse, die P-13 beschreibt.
for _f in pages:
    _kt = _klartext(open(_f, encoding='utf-8').read())
    for _m in re.finditer(r'(\d+)\s+davon\s+ausf(?:ü|ue)hrlich\s+getestet', _kt):
        if int(_m.group(1)) != _n_reviews:
            err(f"§A5: {_f} sagt \"{_m.group(1)} davon ausfuehrlich getestet\", "
                f"products.json ergibt {_n_reviews} Produkte mit eigener Testseite")

_ZAHL_PAARE = [(str(_n_produkte), 'Modelle im Sortiment'),
               (str(_n_reviews), 'ausführliche Tests'),
               (str(_n_controller), 'Modelle verglichen'),
               ]
# Die Finder-Seite nennt den Vergleichs-Pool im Verhaeltnis zum Sortiment. Zwei Fassungen
# davor waren falsch, und die zweite hat mein eigenes Gate erzwungen:
#   "allen 28 Controllern aus dem Sortiment" -- stimmte vor dem §A6-Filter, danach nicht.
#   "allen 27 Controllern aus dem Sortiment" -- meine Korrektur. Sie hat die Zahl
#   verschoben und den Rahmen stehen gelassen: "im Sortiment" sind 28, und "allen"
#   behauptet Vollstaendigkeit ueber genau die Eigenschaft, die der Filter aufgegeben hat.
#   Das Gate war an das Label gebunden und machte die ehrliche Fassung rot -- Mechanismus 6
#   des eigenen Patterns, zum zweiten Mal an derselben Zahl.
# Geprueft wird deshalb die Verhaeltnis-Aussage: N der M Controller, N = was der Finder vergleicht
# (ab Schwelle und regulaer lieferbar), M = alle Controller. Damit ist die ehrliche Fassung die gruene.
_POOL_SATZ = re.compile(r'(\d+)\s+der\s+(\d+)\s+Controller im Sortiment')
# Der Begruendungssatz nennt, wie viele Modelle die Schwelle verfehlen. Die erste Fassung
# sagte "Der eine, der fehlt" und war damit ungegatet: Sinkt ein zweites Modell unter 3,8,
# zieht der regulaere Aenderungsweg die Verhaeltniszahl nach (das Gate verlangt es), und
# der Begruendungssatz bleibt bei "der eine". Der Pruefer hat das Ende zu Ende gezeigt.
# Beide Wortstellungen: "1 Modell liegt unter ..." und "Davon liegt 1 Modell unter ...".
# Die zweite entstand, weil die erste mit einer Ziffer am Satzanfang begann (Hinweis aus
# dem 24. Pruefbericht) -- und das Gate hat die Umformulierung korrekt gemeldet, genau wie
# der Vertrag es ankuendigt. Hier steht sie jetzt mit drin.
_UNTER_SATZ = re.compile(r'(?:(\d+)\s+Modelle?\s+(?:liegt|liegen)'
                         r'|(?:liegt|liegen)\s+(\d+)\s+Modelle?)'
                         r'\s+unter unserer Empfehlungsschwelle von ([\d,]+) Sternen')
# Beide Wortstellungen deckt das Muster; die Satzeinleitung ("Von den 28", "Davon") ist
# ihm gleichgueltig, und das ist richtig: Sie traegt keine Zahl, die altern kann. Der
# sechsundzwanzigste Bericht hat angemerkt, dass "Davon" zuerst auf die 27 liest -- jetzt
# steht "Von den 28", und beides erfuellt dasselbe Muster.
_unter_treffer = 0
for _f in _zu_pruefen:
    for _m in _UNTER_SATZ.finditer(_klartext(open(_f, encoding='utf-8').read())):
        if _f in pages:
            _unter_treffer += 1
        # Gruppe 1 ODER 2, je nach Wortstellung; Gruppe 3 ist die Schwelle.
        _zahl = _m.group(1) or _m.group(2)
        if int(_zahl) != _n_unter:
            err(f'§A5: {_f} sagt "{_zahl} Modell(e) liegt unter der '
                f'Empfehlungsschwelle", products.json ergibt {_n_unter}')
        if _m.group(3).replace(',', '.') != str(A6_SCHWELLE):
            err(f'§A5: {_f} nennt {_m.group(3)} Sterne als Empfehlungsschwelle, '
                f'verify.py prueft gegen {A6_SCHWELLE}')
if not _unter_treffer:
    err('§A5: der Satz zur Zahl der Modelle unter der Empfehlungsschwelle steht auf keiner '
        'Seite mehr — er begruendet die Luecke zwischen Pool und Sortiment und war in '
        'seiner ersten Fassung ("der eine, der fehlt") ungegatet')
# Der zweite Grund, nur auf der Finder-Seite: Eine Uebersicht darf fuer ihre Auswahl eine andere Zahl nennen.
_f = 'controller-finder/index.html'
_weg_zahlen = re.findall(r'(\d+)\s+(?:weiteren?\s+)?(?:Modelle?\s+)?gibt\s+es\s+gerade\s+nicht\s+regulär',
                         _klartext(open(_f, encoding='utf-8').read())) if os.path.exists(_f) else []
if any(int(_z) != _n_weg for _z in _weg_zahlen) or (_n_weg and not _weg_zahlen):
    err(f'§A5: {_f} nennt {" und ".join(_weg_zahlen) or "nirgends"} Modelle, die es gerade nicht regulär gibt, products.json ergibt '
        f'{_n_weg} Controller ab {A6_SCHWELLE} Sternen, die der Finder deshalb weglaesst')
_pool_treffer = 0
for _f in _zu_pruefen:
    # Klartext, nicht rohes Markup: `<strong>27</strong> der 28` hat den richtigen Satz rot
    # gemacht, und eine Kopie mit falscher Zahl plus Markup blieb gruen.
    for _m in _POOL_SATZ.finditer(_klartext(open(_f, encoding='utf-8').read())):
        # Fuer den Anker zaehlen nur SEITEN. Repoweit gezaehlt deckte eine Kopie in
        # llms.txt den Rueckfall auf die als falsch belegte Fassung auf der Seite.
        if _f in pages:
            _pool_treffer += 1
        if (int(_m.group(1)), int(_m.group(2))) != (_n_controller, _n_alle_ctrl):
            err(f'§A5: {_f} sagt "{_m.group(1)} der {_m.group(2)} Controller im '
                f'Sortiment", der Finder vergleicht {_n_controller} von {_n_alle_ctrl} '
                f'(Typ controller, Bewertung ab {A6_SCHWELLE}, regulaer lieferbar)')
if not _pool_treffer:
    err('§A5: die Verhaeltnis-Aussage zum Finder-Pool ("N der M Controller im Sortiment") '
        'steht nirgends mehr im Repo — sie war zweimal falsch und gehoert deshalb gegatet')
_gefunden = {lbl: 0 for _, lbl in _ZAHL_PAARE}
for _f in _zu_pruefen:
    # Klartext, nicht rohes Markup. Dieses Gate war das letzte des Pakets, das die Datei
    # direkt gelesen hat, und es scheiterte in beide Richtungen: `<strong>99 Modelle</strong>
    # im Sortiment` und `Modelle&nbsp;im Sortiment` blieben gruen, Ziffern als Entity
    # ebenfalls; umgekehrt machte eine auskommentierte Altfassung ("Stand 08/2026: 40
    # Modelle im Sortiment") die richtige Kachel rot. Die frueher noetige Tag-Toleranz
    # zwischen Zahl und Label (`<div class="num">13</div><div class="cap">...`) erledigt
    # _klartext mit, weil Block-Grenzen zu einem Pilcrow werden -- der Zwischenraum darf
    # deshalb Pilcrows enthalten.
    _h = _klartext(open(_f, encoding='utf-8').read())
    for _zahl, _label in _ZAHL_PAARE:
        for _m in re.finditer(r'([\d.]+\+?)[\s\u00b6]*' + re.escape(_label), _h):
            # Fuer den Anker zaehlen nur SEITEN: Repoweit gezaehlt deckte eine Kopie in
            # llms.txt oder einem Generator das Umbenennen des Labels auf der Seite.
            if _f in pages:
                _gefunden[_label] += 1
            if _m.group(1) != _zahl:
                err(f"§A5: {_f} nennt {_m.group(1)} {_label}, products.json ergibt {_zahl}")
for _zahl, _label in _ZAHL_PAARE:
    if not _gefunden[_label]:
        err(f"§A5: die Zahl zu \"{_label}\" steht nirgends mehr im Repo — sie stand "
            f"schon einmal unbelegt bei 100+")
# Kategorie-Kacheln der Startseite gegen den Hub-Bestand
for _flag, _label in [('ios', 'iPhone Controller'), ('android', 'Android Controller'),
                      ('universal', 'Universal / Multi')]:
    _soll = len([p for p in items if _flag in _pliste(p, 'worksOn') and p.get('type') == 'controller'])
    _hi = open('index.html', encoding='utf-8').read()
    _m = re.search(re.escape(_label) + r'</div>\s*<div class="cat-count">(\d+)', _hi)
    if _m and int(_m.group(1)) != _soll:
        err(f"§A5: index.html Kachel \"{_label}\" nennt {_m.group(1)} Modelle, "
            f"worksOn ergibt {_soll}")

# Der Zaehler ueber der Kartenliste ("24 Modelle") war statisch und niemand prueft ihn: Nach
# dem 22.12.2026 standen auf zwei Hubs 24 und 26, wo 22 und 21 Karten lagen. JavaScript zaehlt
# neu, wer die Seite ohne JavaScript liest (GEO, §A2), bekam die alte Zahl.
for _f, _flag in [('controller/ios/index.html', 'ios'), ('controller/android/index.html', 'android'),
                  ('controller/universal/index.html', 'universal')]:
    if not os.path.exists(_f):
        continue
    _hh = open(_f, encoding='utf-8').read()
    _soll = len([p for p in items if _flag in _pliste(p, 'worksOn') and p.get('type') == 'controller'])
    _mz = re.search(r'id="hubCount">\s*(\d+) Modelle\s*<', _hh)
    _karten = len(re.findall(r'<article class="pcard', _hh))
    if not _mz or int(_mz.group(1)) != _soll or _karten != _soll:
        err(f"§A1: {_f} zaehlt {_mz.group(1) if _mz else 'nichts'} Modelle, zeigt {_karten} Karten, "
            f"worksOn ergibt {_soll}. Fix: 'python3 scripts/gen_hubs.py'")

# Finger Sleeves: "4 Sets" steht auf drei Seiten als Karte oder Dachzeile (22.12.2026).
_n_sleeves = len([p for p in items if 'sleeves' in str(p.get('slug') or '')])
for _f in ('index.html', 'zubehoer/index.html', 'zubehoer/finger-sleeves/index.html'):
    if not os.path.isfile(_f):
        err(f"§A5: {_f} fehlt — die Zahl der Finger-Sleeve-Sets ist dort ungeprueft")
        continue
    _treffer = re.findall(r'(\d+) Sets\b', _klartext(open(_f, encoding='utf-8').read()))
    if not _treffer:
        err(f"§A5: {_f} nennt die Zahl der Finger-Sleeve-Sets nicht mehr als \"N Sets\" — "
            f"dann prueft sie hier auch niemand")
    for _t in _treffer:
        if int(_t) != _n_sleeves:
            err(f"§A5: {_f} nennt {_t} Sets Finger Sleeves, products.json fuehrt {_n_sleeves}")

# Suchvolumen gehoert nicht auf die Seite (22.12.2026). "500 Suchen/Monat" stand auf zwei
# Karten und in den Dachzeilen zweier Hubs, "meistgesucht" an vier Stellen: Zahlen und
# Aussagen aus der Keyword-Planung, ohne Quelle auf der Seite.
# Gelesen werden auf den Seiten Text, Schema und die Attribute aus _text_und_metas, dazu
# llms.txt. WAS ES NICHT KANN: eine Umschreibung ohne die Woerter in diesem Muster erkennen.
_SUCHVOLUMEN = re.compile(r'(?i)suchanfrage|suchvolumen|meistgesucht|\bsuchen\s*(?:/|pro|im|je)\s*monat'
                          r'|\d[\d.]*\s*\+?\s*(?:tsd\.?\s*)?suchen\b|\d[\d.]*\s*\+?\s*(?:/|pro|im|je)\s*monat\b')
for _f in pages + [_x for _x in ('llms.txt',) if os.path.isfile(_x)]:
    for _m in _SUCHVOLUMEN.finditer(_text_und_metas(open(_f, encoding='utf-8').read()).replace('­', '')):
        err(f"§A6: {_f} zeigt ein Suchvolumen (\"{_m.group(0)}\") — das kommt aus der "
            f"Keyword-Planung, ist keine Auskunft fuer Besucher und dort nicht belegt")

# REPOWEIT: Jede Stelle, die "N Controller für <Plattform>" behauptet, muss den
# gerechneten Bestand nennen. llms.txt stand als EINZIGE Stelle auf 28 iPhone-Controllern,
# waehrend products.json, der Hub, sein ItemList-Zaehler, sein hubCount und die
# Startseiten-Kachel uebereinstimmend 24 sagen. Die Invariante war auf index.html
# festgenagelt - dieselbe Bindung an eine Datei, die schon zweimal Befunde durchgelassen hat.
# Zahlwoerter fuer die Prosa-Pruefungen darunter. Sie stehen VOR ihrer ersten Nutzung:
# verify.py ist ein flaches Skript, und eine Definition weiter unten waere ein NameError
# genau in dem Lauf, der den Fehler melden soll.
_ZW_S1 = {'ein': 1, 'eine': 1, 'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'fuenf': 5,
          'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9, 'zehn': 10, 'elf': 11,
          'zwölf': 12, 'dreizehn': 13, 'vierzehn': 14, 'fünfzehn': 15, 'sechzehn': 16}

# 'mini' kam am 05.10. dazu (S1-Zitier-Pass Lauf 3): Der Mini-Gamepad-Hub nennt die
# Zahl jetzt im Einstiegssatz, und sie ist dieselbe Ableitung wie bei den anderen
# Hubs -- Produkte mit dem Flag in `worksOn`. Das Muster darunter deckt beide
# Schreibweisen ab ("Mini-Gamepads" und "Controller fuer Mini-Gamepads" waeren
# zwei Saetze fuer dieselbe Menge, deshalb steht die Wortform in der Tabelle).
_PLATTFORM_WORT = {'ios': r'(?:iPhone|iOS)', 'android': r'Android',
                   'universal': r'Universal'}
# Eigene Form, weil der Satz "Zwei Mini-Gamepads fuehren wir im Sortiment" das Wort
# Controller gar nicht enthaelt. Zahlwort wie bei der Hall-Pruefung, damit "Zwei"
# geprueft wird und nicht nur "2". Seit dem 22.12.2026 fuehren wir EIN Mini-Gamepad, das
# Muster kennt deshalb auch die Einzahl.
_MINI_SOLL = len([p for p in items if 'mini' in _pliste(p, 'worksOn')
                  and p.get('type') == 'controller'])
_MINI_RE = re.compile(r'(\d+|[A-Za-zÄÖÜäöü]+)\s+Mini-Gamepads?\s+f(?:ü|ue)hren wir')
for _flag, _wort in _PLATTFORM_WORT.items():
    _soll = len([p for p in items if _flag in _pliste(p, 'worksOn') and p.get('type') == 'controller'])
    for _f in _zu_pruefen:
        for _m in re.finditer(r'(\d{1,3})\s+Controller\s+(?:für|fuer)\s+' + _wort, 
                              open(_f, encoding='utf-8').read()):
            if int(_m.group(1)) != _soll:
                err(f"§A5: {_f} nennt {_m.group(1)} Controller für {_flag}, "
                    f"worksOn ergibt {_soll}")

for _f in _zu_pruefen:
    for _m in _MINI_RE.finditer(open(_f, encoding='utf-8').read()):
        _roh = _m.group(1)
        _ist = int(_roh) if _roh.isdigit() else _ZW_S1.get(_roh.lower())
        if _ist is None:
            err(f'§A5: {_f} nennt "{_m.group(0)}" — die Zahl ist weder Ziffer noch ein '
                f'Zahlwort, das dieses Gate kennt, und bleibt damit ungeprueft')
        elif _ist != _MINI_SOLL:
            err(f'§A5: {_f} sagt "{_roh} Mini-Gamepads", worksOn ergibt {_MINI_SOLL}')

# §A5 · DIE STICK-TECHNIK IN DER PROSA GEGEN DEN DATENKERN (S1-Zitier-Pass, 05.10.2026).
# blog/hall-effect-erklaert ist mit 28 Impressionen in 28 Tagen unsere staerkste
# Inhaltsseite, und die Sektion "Welche Smartphone-Controller haben Hall-Effect-Sticks?"
# begann ohne einen einzigen Satz: direkt drei Karten. Jetzt steht dort eine
# Direktantwort mit zwei Zahlen, und Zahlen in handgepflegter Prosa altern -- genau
# dafuer ist dieses Gate da. Geprueft wird die FORM "N der M Controller ... Hall-Effect"
# ueberall im Repo, nicht nur auf dieser Seite.
_HALL_N = len([_p for _p in items if _pfeld(_p, 'type') == 'controller'
               and 'Hall' in _spec_wie(_p, 'Sticks')])
_TMR_LISTE = [_p for _p in items if _pfeld(_p, 'type') == 'controller'
              and 'TMR' in _spec_wie(_p, 'Sticks')]
_CTRL_N = len([_p for _p in items if _pfeld(_p, 'type') == 'controller'])
_S1_HALL = re.compile(r'(\d+|[A-Za-zÄÖÜäöü]+)\s+der\s+(\d+)\s+Controller'
                      r'[^.!?]{0,90}?Hall-Effect', re.I)
for _f in _zu_pruefen:
    for _m in _S1_HALL.finditer(open(_f, encoding='utf-8').read()):
        _roh = _m.group(1)
        _ist = int(_roh) if _roh.isdigit() else _ZW_S1.get(_roh.lower())
        if _ist is None:
            err(f'§A5: {_f} nennt "{_m.group(0)[:60]}" — die Zahl ist weder Ziffer noch '
                f'ein Zahlwort, das dieses Gate kennt, und bleibt damit ungeprueft')
            continue
        if _ist != _HALL_N:
            err(f'§A5: {_f} sagt "{_roh} der {_m.group(2)} Controller" mit '
                f'Hall-Effect, der Datenkern fuehrt {_HALL_N}')
        if int(_m.group(2)) != _CTRL_N:
            err(f'§A5: {_f} nennt {_m.group(2)} Controller im Sortiment, '
                f'products.json fuehrt {_CTRL_N}')
# Die TMR-Aussage derselben Sektion: Sie nennt EIN Modell, und das muss das einzige mit
# TMR sein. Steht TMR morgen bei zweien, ist der Satz still falsch.
# Die Aufzaehlung muss VOLLSTAENDIG sein und die Verbform zur Anzahl passen. Die erste
# Fassung verlangte genau einen TMR-Controller und haette beim zweiten nur gemeldet,
# dass es zwei gibt -- richtig, aber danach waere der korrigierte Satz ("X und Y nutzen
# TMR") durch das Muster gefallen und ungeprueft gewesen. Gemessen am 06.10., als der
# Kishi V3 Pro seinen belegten TMR-Spec bekam.
for _f in _zu_pruefen:
    _h5 = open(_f, encoding='utf-8').read()
    for _m in re.finditer(r'(?:Der|Die)\s+(.{2,70}?)\s+(nutzt|nutzen)\s+TMR', _h5):
        _satz5, _verb5 = _m.group(1), _m.group(2)
        _fehlt = [_pfeld(_p, 'name') for _p in _TMR_LISTE
                  if _pfeld(_p, 'name') not in _satz5]
        if _fehlt:
            err(f'§A5: {_f} sagt "{_m.group(0)[:70]}", nennt aber nicht alle Controller '
                f'mit TMR im Datenkern — es fehlen: {", ".join(_fehlt)}')
        _soll_verb = 'nutzt' if len(_TMR_LISTE) == 1 else 'nutzen'
        if _verb5 != _soll_verb:
            err(f'§A5: {_f} schreibt "{_verb5} TMR", der Datenkern fuehrt '
                f'{len(_TMR_LISTE)} Controller mit TMR — richtig waere "{_soll_verb}"')

# Datenstand: EINE Zahl fuer das ganze Repo. Vor dieser Invariante standen fuenf
# verschiedene Angaben gleichzeitig live (Juni, Juli, August, September, 30.09.), und
# neunzehn Seiten mit "Stand Juli 2026" trugen Preise, die erst am 30.09. entstanden.
# Bei jedem Preis-Sync wird EINE Zeile geaendert -- in scripts/datenstand.py --, das Gate
# haelt den Rest nach. Dass die Konstante dort steht und nicht hier, hat der Vollabgleich
# am 06.10.2026 erzwungen: Sie stand in fuenf Zeilen in vier Dateien, und nach dem
# Umstellen HIER haben drei Generatoren den alten Monat in 35 Seiten zurueckgeschrieben.
from datenstand import (MONAT as DATENSTAND_MONAT, TAG as DATENSTAND_TAG,
                        ISO as _DS_ISO)
for _f in _zu_pruefen:
    _h = open(_f, encoding='utf-8').read()
    for _dm in re.finditer(r'(?:Stand|Datenstand|Aktuell)[:\s]*'
                           r'((?:Januar|Februar|März|April|Mai|Juni|Juli|August|September'
                           r'|Oktober|November|Dezember)\s*\d{4}|\d{2}\.\d{2}\.\d{4})', _h):
        if _dm.group(1) not in (DATENSTAND_MONAT, DATENSTAND_TAG):
            err(f"§A5: {_f} nennt den Datenstand \"{_dm.group(1)}\", aktuell ist "
                f"{DATENSTAND_MONAT} ({DATENSTAND_TAG})")

# Dieselbe Pruefung ueber ALLE scripts/*.py, nicht nur ueber `gen_*.py`. Beim
# Vollabgleich am 06.10.2026 hat `md_to_pdf.py` weiter "Stand 30.09.2026" auf
# Oktober-PDFs gestempelt: Es stand in keinem der beiden globs von `_zu_pruefen`, wird
# von keinem Gate aufgerufen (es braucht reportlab) und ist deshalb ein toter Winkel,
# in dem ein Literal beliebig lange altern kann.
# KOMMENTARE sind ausgenommen, und zwar ueber `tokenize`, nicht per Heuristik: Fuenf der
# sechs Fundstellen sind Vorgeschichte ("Hier stand er bis zum 06.10. als zweites
# Literal"), und ein Gate, das wahre historische Saetze rot macht, wird umgangen.
# Docstrings bleiben DRIN -- in `gen_content.py` steht die Produktprosa in
# String-Literalen, sie auszunehmen wuerde das eigentliche Ziel blind machen.
try:
    sys.path.insert(0, 'scripts')
    from audit_prosa import maskiere_kommentare as _ohne_komm, NichtLesbar as _NichtLesbar
except Exception as _e:
    _ohne_komm = None
    err(f"§A5: Kommentar-Maskierung nicht ladbar ({type(_e).__name__}: {_e}) — die "
        f"Datenstand-Pruefung ueber scripts/*.py faellt in diesem Lauf aus")
if _ohne_komm:
    for _f in sorted(glob.glob('scripts/*.py') + glob.glob('scripts/*.js')):
        try:
            _code = _ohne_komm(open(_f, encoding='utf-8').read(), _f)
        except _NichtLesbar as _e:
            err(f"§A5: {_e}")
            continue
        # (?i) und der ausgeschriebene Tag: "Preisstand" mit kleinem s und
        # "Stand 30. September 2026" liefen vorbei (Pruefbericht Runde 2, Befund e);
        # die Kleinschreib-Form stand bereits in gen_brand_sections.py.
        for _dm in re.finditer(r'(?:[Ss]tand|Datenstand|Aktuell)[:\s]*'
                               r'(?:\d{1,2}\.\s*)?'
                               r'((?:Januar|Februar|März|April|Mai|Juni|Juli|August'
                               r'|September|Oktober|November|Dezember)\s*\d{4}'
                               r'|\d{2}\.\d{2}\.\d{4})', _code):
            if _dm.group(1) not in (DATENSTAND_MONAT, DATENSTAND_TAG):
                err(f"§A5: {_f}:{_code[:_dm.start()].count(chr(10)) + 1} fuehrt den "
                    f"Datenstand \"{_dm.group(1)}\" ausserhalb eines Kommentars, aktuell "
                    f"ist {DATENSTAND_MONAT} ({DATENSTAND_TAG}) — die EINE Quelle ist "
                    f"scripts/datenstand.py")

# Die MASCHINENLESBARE Fassung des Datums muss zur sichtbaren passen. Eine Seite, die
# "Stand September 2026" zeigt und im Schema dateModified 2026-07-18 fuehrt, sagt
# Menschen und Google Verschiedenes - und Google liest das Schema. Geprueft wird nur,
# dass dateModified nicht AELTER ist als der ausgewiesene Datenstand.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if not re.search(r'(?:Stand|Datenstand|Aktuell)[:\s]*' + re.escape(DATENSTAND_MONAT), _h):
        continue
    for _dm in re.finditer(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', _h):
        if _dm.group(1) < _DS_ISO:
            err(f"§A5: {_f} zeigt \"{DATENSTAND_MONAT}\", fuehrt im Schema aber "
                f"dateModified {_dm.group(1)} — Google liest das Schema")

# Sitemap: lastmod darf nicht aelter sein als die letzte Aenderung der Datei selbst.
# 88 von 108 Eintraegen standen auf Juli, waehrend die Seiten am 30.09. geaendert wurden.
# Header und Footer werden vorher entfernt: seit die Navigation statisch ausgeliefert wird
# (§A2), traegt der Trust-Strip den Datenstand auf JEDER Seite. Das ist eine Aussage ueber
# den Produktdatenbestand, nicht ueber die einzelne Seite — wuerde sie mitzaehlen, feuerte
# dieses Gate entweder fuer alle 109 Seiten oder fuer keine und pruefte damit nichts mehr.
_CHROME = re.compile(r'<header[^>]*id="site-header".*?</header>'
                     r'|<footer[^>]*id="site-footer".*?</footer>', re.S)
if os.path.exists('sitemap.xml'):
    _sm = open('sitemap.xml', encoding='utf-8').read()
    for _um in re.finditer(r'<url>\s*<loc>https://smartphone-controller\.com/([^<]*)</loc>\s*'
                           r'<lastmod>([^<]+)</lastmod>', _sm):
        _datei = (_um.group(1) or '') + 'index.html'
        if not os.path.exists(_datei):
            continue
        _hs = _CHROME.sub(' ', open(_datei, encoding='utf-8').read())
        if re.search(r'(?:Stand|Datenstand|Aktuell)[:\s]*' + re.escape(DATENSTAND_MONAT), _hs) \
                and _um.group(2) < _DS_ISO:
            err(f"§B: sitemap.xml fuehrt fuer /{_um.group(1)} lastmod {_um.group(2)}, "
                f"die Seite weist aber {DATENSTAND_MONAT} aus")

# Und lastmod ist nicht aelter als der Text: Aendert sich eine Seite gegenueber dem letzten Commit um mehr als ein Prozent ihrer Woerter, traegt sie den Tag.
# Am 30.12.2026 standen 43 Seiten zu alt da. Im CI gibt es keinen Unterschied zum Commit, dort sieht diese Regel nichts. Grenzen: scripts/sync_lastmod.py
try:
    import sync_lastmod as _sync_lastmod
    for _befund in _sync_lastmod.befunde():
        err(f'§B: {_befund}')
except Exception as _e:                                                                  # noqa: BLE001
    err(f'§B: scripts/sync_lastmod.py brach ab. UNGEPRUEFT: ob sitemap.xml den Tag der letzten Aenderung nennt ({type(_e).__name__}: {_e})')

# "Preise woechentlich geprueft" ist eine Prozessbehauptung, die der eigene Verlauf
# widerlegt: letzte Preispflege 21.07., naechste 30.09., also zehn Wochen. Solche
# Frequenz-Zusagen gehoeren nicht auf die Seite, solange sie niemand einhaelt.
# Offen gefasst statt aufgezaehlt: "laufend gepflegt" ist dieselbe Zusage wie
# "laufend geprueft" und stand nach Runde 9 weiter live. Adverb und Partizip werden
# jeweils als Gruppe geprueft, nicht als Paarliste.
_FREQUENZ = re.compile(
    r'\b(?:wöchentlich|täglich|monatlich|laufend|fortlaufend|regelmäßig|ständig|stets)\s*'
    r'(?:aktualisiert|gepflegt|geprüft|kontrolliert|nachgezogen)'
    r'|\b(?:immer|stets)\s+aktuell\b', re.I)
for _f in _zu_pruefen:
    for _fm in _FREQUENZ.finditer(open(_f, encoding='utf-8').read()):
        err(f"§A5: {_f} verspricht \"{_fm.group(0)}\" — eine Frequenz-Zusage, die der "
            f"Verlauf nicht hergibt (Preispflege 21.07. -> 30.09.)")

# §A2 + §C2: Pflichtangaben muessen OHNE JavaScript dastehen. Der Footer wurde bis zur
# zehnten Pruefrunde ausschliesslich per main.js injiziert - ohne JS gab es auf 109
# Seiten keinen Affiliate-Hinweis, kein Impressum und keinen Datenschutz-Link. Der
# No-JS-Check prueft bisher nur Produktkartenzahlen auf vier Hubs.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if 'http-equiv="refresh"' in _h:
        continue
    _h = re.sub(r'<!--.*?-->', '', _h, flags=re.S)
    _fehlt = [_n for _n, _p in (('Impressum-Link', r'href="/impressum/"'),
                                ('Datenschutz-Link', r'href="/datenschutz/"'),
                                ('Affiliate-Hinweis', r'Transparenz-Hinweis'),
                                # Amazon verlangt ihn klar und deutlich auf der Website. Erlaubt ist auch ein frueher erlaubter aehnlicher Satz, wir nehmen
                                # den heutigen. Wie gross er ist, prueft §C2 weiter unten bei style.css
                                ('Amazons Pflichtsatz', r'<p class="foot-affiliate">\s*<strong>Als Amazon-Partner verdiene ich an qualifizierten Verkäufen\.</strong>'))
              if not re.search(_p, _h)]
    if _fehlt:
        err(f"§A2/§C2: {_f} zeigt ohne JavaScript nicht: {', '.join(_fehlt)}")
    if _h.count('foot-affiliate') > 1:
        err(f"§C2: {_f} nennt \"foot-affiliate\" noch einmal. Der Hinweis im Footer bekommt sein Aussehen nur aus style.css, sonst liesse er sich dort ausblenden")

# §C2: An jedem Kaufknopf steht sichtbar „Affiliate-Link", nicht nur im Footer. Was zaehlt und was das nicht sieht, steht in scripts/kaufknopf.py.
import kaufknopf as _kaufknopf
for _x in _kaufknopf.befunde([_f for _f in pages if not _f.startswith('brain')]):
    err(f'§C2: {_x}')

# Preis direkt hinter einem Produktlink (§A1). Die zwoelfte Datenquelle: Beide Audits
# binden Preise ueber NAMEN und Aliase an Produkte. Ein Preis, der ueber
# href="/produkte/<slug>/" an ein Produkt gebunden ist, war fuer beide unsichtbar --
# obwohl der Slug maschinenlesbar danebensteht. So standen in
# blog/mobile-gaming-setup/ ein Kuehler mit 18 statt 16 Euro und ein Trigger-Link auf
# ein 20-Euro-Produkt neben der Aussage "ab 9 Euro", waehrend alle drei Gates gruen waren.
# Der Schwanz endet am naechsten Link ODER am naechsten Produktnamen: ein festes
# Zeichenfenster nahm sonst den Preis des naechsten Produkts mit (belegt an
# blog/guenstige-handy-controller/, wo 50 Euro zum EasySMX M15 gehoeren, nicht zum davor
# verlinkten MGPXPRO).
# Abgeschnitten wird an MARKEN, nicht an Produktnamen: im Fliesstext steht "EasySMX M15",
# in products.json heisst das Produkt "M15 Controller (Mecha)" -- der Name trifft den Text
# also nie, die Marke schon.
# str(): brand oder name als Zahl liess sorted() mit TypeError abbrechen, als Liste mit
# "cannot use 'tuple' as a set element" -- vier Abbruchstellen aus Runde 18, alle in
# derselben Klasse wie die Spec-Werte aus Runde 17. Die FORM selbst meldet formfehler().
_MARKEN = sorted({(str(p['brand']), str(p['slug'])) for p in items if p.get('brand')})
_NAMEN = sorted({(str(p.get('name') or ''), str(p['slug'])) for p in items if p.get('name')})
# Der Link darf Attribute VOR href tragen: zwei Links im Bestand schreiben class= zuerst
# und waren fuer die erste Fassung dieses Gates unsichtbar.
# WAS DIESES GATE NICHT KANN: Es sieht nur HINTER den Link. Ein Preis DAVOR, dessen
# Produktbezug allein im Linktext steht ("24 Euro teure <a …>Peltier-Kuehler</a>"), faellt
# durch. Eine Pruefung davor haette Fehlalarme auf legitime Differenzsaetze erzeugt
# ("Der Kishi V3 Pro kostet 64 Euro mehr"); alle 232 Stellen wurden am 30.09. von Hand
# auf diese Klasse abgesucht, ohne echten Fund.
# Der Schwanz steht in einem LOOKAHEAD, wird also nicht mitkonsumiert. Als er Teil des
# Treffers war, verschluckte jeder Match bis zu 200 Zeichen und finditer setzte dahinter
# auf: ein Produktlink, der dicht hinter einem anderen stand, wurde stumm uebersprungen.
# Auf blog/mobile-gaming-setup/ fehlte dadurch genau der Link, dessen falscher Preis
# diesen Gate ueberhaupt ausgeloest hat.
_PLINK = re.compile(r'<a\b[^>]*?href="/produkte/([^"/]+)/"[^>]*>(.*?)</a>(?=(.{0,200}))', re.S)
for _f in pages:
    _h = _lies(_f)
    for _m in _PLINK.finditer(_h):
        _slug = _m.group(1)
        # Der Schwanz darf Tags ENTHALTEN, sie werden entfernt. Ein Muster, das am
        # naechsten "<" endet, liess sich mit einem <strong> um den Preis aushebeln --
        # genau der Original-Defekt blieb so gruen.
        _schwanz = _m.group(3).split('<a ')[0]
        # Am Blockende abschneiden. Ohne das reichte das Fenster ueber den Absatz hinaus:
        # auf produkte/razer-phone-cooler/ steht hinter dem Link auf den Black Shark der
        # naechste Abschnitt mit der EIGENEN Preistabelle (70 €) — als Abweichung gemeldet,
        # obwohl beide Angaben stimmen. "Direkt hinter dem Link" endet am Block.
        _schwanz = re.split(r'</(?:p|div|li|td|h[1-6]|section)\b|<(?:h[1-6]|table|tr|section)\b',
                            _schwanz)[0]
        _schwanz = re.sub(r'<[^>]*>', ' ', _schwanz)
        _eigen = next((x for x in items if x['slug'] == _slug), None)
        _eigene_marke = (_eigen or {}).get('brand')
        for _n, _s in list(_MARKEN) + list(_NAMEN):
            if _s == _slug or len(_n) < 4 or _n == _eigene_marke:
                continue
            _i = _schwanz.find(_n)
            if _i >= 0:
                _schwanz = _schwanz[:_i]
        _pm = re.search(r'(?<![\d.,])(\d+)(?:,\d\d)?\s*(?:€|Euro)', _schwanz)      # „46,99 €" ist 46, nicht 99
        if not _pm:
            continue
        if not _eigen:
            err(f"§A1: {_f} verlinkt /produkte/{_slug}/, das products.json nicht kennt")
            continue
        _soll = _preis_zahl(_eigen)
        if _soll is not None and _soll != int(_pm.group(1)):
            err(f"§A1: {_f} nennt {_pm.group(1)} € direkt hinter dem Link auf "
                f"/produkte/{_slug}/, products.json sagt {_eigen['price']}")

# "ab N €" ist eine Untergrenzen-BEHAUPTUNG, keine blosse Zahl (§A5). Das Fliesstext-Audit
# nimmt solche Stellen bewusst von der Preisprüfung aus, weil sie zu keinem einzelnen
# Produkt gehoeren — damit waren sie bis 30.09.2026 voellig ungeprueft. Laut Protokoll ist
# genau daran schon einmal "Hall-Effect ab 20 €" live gegangen, obwohl der guenstigste
# Hall-Controller 30 € kostet.
# WAS DIESES GATE NICHT KANN: Es kennt die gemeinte Menge nicht ("ab 30 €" kann sich auf
# das Sortiment, eine Kategorie oder eine Marke beziehen) und prueft deshalb NICHT, ob N
# wirklich das Minimum dieser Menge ist. Es prueft nur, dass N ueberhaupt ein Preis ist,
# den wir fuehren. Ob die Untergrenze stimmt, bleibt Handarbeit.
_PREISE_ROH = {str(_preis_zahl(p)) for p in items if _preis_zahl(p) is not None}
# Tausenderpunkt: zwei Leser desselben Feldes rechnen verschieden. `preis_zahl()` in
# produktdaten.py wirft den Punkt weg ("1.299 €" -> 1299), das eigene `preis()` in
# gen_preisfrage.py nimmt die erste Ziffernfolge ("1.299 €" -> 1). Heute traegt kein Preis
# einen Tausenderpunkt, also ist der Unterschied latent -- und ein latenter Unterschied,
# der in einem Kommentar als "heute kein Problem" steht, ist genau die Form, die hier
# schon mehrfach still live gegangen ist. Statt der Beschreibung steht jetzt die
# Eigenschaft im Gate: Der erste vierstellige Preis macht den Lauf rot, nicht die Seite
# falsch. Fix ist dann beide Stellen auf `preis_zahl()` zu ziehen (§A1, eine Wahrheit).
for _p in items:
    if re.search(r'\d\.\d{3}', str((_p or {}).get('price') or '')):
        err(f"§A1: {_p.get('slug')} hat den Preis \"{_p.get('price')}\" mit "
            f"Tausenderpunkt. produktdaten.preis_zahl() liest daraus "
            f"{_preis_zahl(_p)}, gen_preisfrage.preis() dagegen die erste Ziffernfolge "
            f"— beide Stellen auf preis_zahl() ziehen, bevor dieser Preis live geht.")
# Preisband-Ueberschriften sind keine Untergrenzen-Behauptung: "Ab 100 Euro: Premium" auf
# /geschenke/ benennt ein Budget-Segment. Ausgenommen wird nur, was eine Ueberschrift
# EROEFFNET — "Hall-Effect ab 20 €" als h2 bleibt damit geprueft, und genau diese Form ist
# laut Protokoll schon einmal falsch live gegangen.
# Nur den KOPF der Ueberschrift maskieren, nicht ihren Rest: die erste Fassung entfernte
# die ganze Ueberschrift, damit waere "Controller ab 5 Euro" im selben h2 unsichtbar
# geworden.
_BANDTITEL = re.compile(r'(<h[1-4][^>]*>\s*)(?:Ab|ab)\s+\d+\s*(?:€|Euro)')
# Preis eines Geraets, das wir nicht fuehren. Dass er an seinem Satz steht und belegt ist, prueft das Modul daneben
_FREMDPREIS = {_gaminghandy.SEITE: _gaminghandy.BELEG['RedMagic, Preis'][0]}
for _f in pages:
    _h = re.sub(r'<[^>]*>', ' ', _BANDTITEL.sub(r'\1', _lies(_f)))
    # `(?:€|Euro)\b` griff nie vor einem Leerzeichen, gelesen wurden 11 von 63 Stellen (30.12.2026). „Preisklasse ab 80 €" benennt wie die
    # Überschriften oben ein Segment, kein Angebot.
    for _m in re.finditer(r'(?<!Preisklasse )\bab\s+(?:ca\.\s*)?(?:€\s*)?(\d+)\s*(?:€|Euro\b)', _h, re.I):
        if _m.group(1) not in _PREISE_ROH and _m.group(1) not in _FREMDPREIS.get(_f, ()):
            err(f"§A5: {_f} behauptet \"{_m.group(0).strip()}\", aber kein Produkt in "
                f"products.json kostet {_m.group(1)} € — eine Untergrenze muss ein Preis "
                f"sein, den wir tatsaechlich fuehren")

# platformLabel gegen worksOn (§A1). platformLabel steuert ueber ALT_PLATFORM in
# gen_pages.py den Alt-Text jedes Produktbildes: "Universal" wird zu "fuer Android &
# iPhone". Als der VITURE-Eintrag in Runde 6 sein falsches worksOn-ios verlor, blieb
# platformLabel auf "Universal" stehen — die Seite sagte im Lead "Kein iOS, kein
# Bluetooth" und im Alt-Text derselben Seite "fuer Android & iPhone". platformLabel kam
# in keinem der drei Pruefskripte vor.
_LABEL_VERLANGT = {'Universal': ('android', 'ios'), 'iPhone': ('ios',), 'Android': ('android',)}
for _p in items:
    _lbl = _pfeld(_p, 'platformLabel')   # als Liste/Objekt war es ein dict-Schluessel
    if _lbl not in _LABEL_VERLANGT:
        continue
    _fehlt = [f for f in _LABEL_VERLANGT[_lbl] if f not in _pliste(_p, 'worksOn')]
    if _fehlt:
        err(f"§A1: {_p['slug']} traegt platformLabel \"{_lbl}\", worksOn fuehrt aber "
            f"{', '.join(_fehlt)} nicht — das Label steuert den Alt-Text jedes "
            f"Produktbildes dieser Seite")

# Product-Schema "image" darf nur das Hauptbild fuehren (§A5/§C3). Google liest dieses
# Feld als DAS Produktbild. In den Amazon-Galerien liegen nachweislich A+-Werbebanner mit
# eingebrannter Herstellerwerbung: beim Kishi V3 alle drei, beim ROG Tessen alle drei,
# dazu mindestens je eins bei GameSir und Backbone. Ueber die URL sind sie nicht von
# echten Produktfotos zu unterscheiden, nur durch Ansehen. Das Hauptbild ist die einzige
# Klasse, die garantiert werbefrei ist, weil Amazon dafuer weissen Hintergrund ohne Text
# vorschreibt.
# WAS DIESES GATE NICHT KANN: Es sagt nichts ueber die SICHTBAREN Galerien. Die bleiben
# stehen und sind als Katalogbilder ausgewiesen; ob dort Werbung stehen darf, ist eine
# Lizenz- und Kennzeichnungsfrage fuer Yasin (siehe STATUS).
# Gebunden an DAS Produkt dieser Seite, nicht an eine repoweite Freigabeliste. Die erste
# Fassung pruefte nur "ist irgendein Hauptbild aus dem Sortiment" — damit lief das
# ASUS-ROG-Bild als GameSir-Testsieger wieder durch, also genau der Fehler, der die ganze
# Bildarbeit ausgeloest hat. Derselbe Freibrief-Bauplan wie das geloeschte ALLE_PREISE.
# Aufgeloest wird ueber die SEITE (Pfad, sonst die data-asin darauf), NICHT ueber den
# Namen im Schema. Die zweite Fassung tat das Umgekehrte und kehrte bei eindeutigem
# Namenstreffer sofort zurueck — der ASIN-Zweig war toter Code. Wer Schema-name UND
# -image gemeinsam auf ein fremdes Produkt stellte, kam durch: die Seite lieferte ein
# Product-Schema mit fremdem Namen und fremdem Foto, aber eigenem Preis und eigener
# Bewertung. Ein Gate, das an die Behauptung bindet statt an die Identitaet, prueft die
# Behauptung gegen sich selbst.
def _hat_produktschema(_html):
    """Geparst, nicht gegreppt. Die String-Variante ('\"@type\": \"Product\"') liess sich
    mit einem Leerzeichen mehr lautlos abschalten, und damit stand der Ursprungsbefund
    wieder offen: fremdes Werbebild als Testsieger, alle Gates gruen."""
    for _sm in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>',
                           _html, re.S):
        try:
            _d = json.loads(_sm.group(1))
        except Exception:
            continue
        for _o in (_d.get('@graph', [_d]) if isinstance(_d, dict) else _d):
            if isinstance(_o, dict) and 'Product' in _typen_von(_o):
                return True
    return False


def _externes_produkt(_f):
    """Das Produkt dieser Seite, bestimmt NUR aus Pfad und products.json[].detail.
    Beides sind externe Identitaeten: Sie stehen im Dateisystem bzw. im Datenkern und
    lassen sich durch eine Aenderung AN der Seite nicht verschieben. Genau deshalb darf
    die Pflicht, ein Product-Schema zu fuehren, nur hieran haengen — nicht am Vorhandensein
    des Schemas selbst."""
    _rel = _f.replace(os.sep, '/')
    _m = re.match(r'produkte/([^/]+)/index\.html$', _rel)
    if _m:
        _p = next((x for x in items if x['slug'] == _m.group(1)), None)
        if _p:
            return _p
    _d = [x for x in items
          if (x.get('detail') or '').strip('/') and
             (x['detail']).strip('/') == os.path.dirname(_rel)]
    return _d[0] if len(_d) == 1 else None


def _seiten_produkt(_f, _html):
    """Das Produkt, zu dem DIESE Seite gehoert.
    Reihenfolge: Pfad, dann das detail-Feld aus products.json, erst dann die data-asin
    der Seite. Die ersten beiden sind EXTERNE Identitaeten — sie stehen im Datenkern bzw.
    im Dateisystem und lassen sich durch eine Aenderung an der Seite nicht verschieben.
    Die data-asin ist eine Behauptung der Seite und bleibt nur die letzte Rueckfallebene.
    Vorher hingen die 13 handgepflegten Review-Seiten ausschliesslich an ihr: ein zweiter,
    voellig legitimer Kauf-Button ("Alternative ansehen") machte verify rot UND liess
    zugleich das og:image-Gate still durchlaufen."""
    _rel = _f.replace(os.sep, '/')
    _m = re.match(r'produkte/([^/]+)/index\.html$', _rel)
    if _m:
        _p = next((x for x in items if x['slug'] == _m.group(1)), None)
        if _p:
            return _p
    # Leeres detail darf nicht auf die Wurzel-index.html matchen
    # (os.path.dirname('index.html') ist '').
    _ueber_detail = [x for x in items
                     if (x.get('detail') or '').strip('/')
                     and x['detail'].strip('/') == os.path.dirname(_rel)]
    if len(_ueber_detail) == 1:
        return _ueber_detail[0]
    _asins = set(re.findall(r'data-asin="([^"]+)"', _html))
    _auf_seite = [x for x in items if x.get('asin') and x['asin'] in _asins]
    return _auf_seite[0] if len(_auf_seite) == 1 else None


def _name_passt(_name, _p):
    if not _name:
        return False
    _voll = f"{_p.get('brand','')} {_p.get('name','')}".strip()
    return _name in (_p.get('name'), _voll) or _name.replace(f"{_p.get('brand','')} ", '') == _p.get('name')

for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _sm in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', _h, re.S):
        try:
            _d = json.loads(_sm.group(1))
        except Exception:
            continue
        for _obj in (_d.get('@graph', [_d]) if isinstance(_d, dict) else _d):
            if not isinstance(_obj, dict) or 'Product' not in _typen_von(_obj):
                continue
            _pr = _seiten_produkt(_f, _h)
            if not _pr:
                err(f"§A5: {_f} traegt ein Product-Schema, aber die Seite laesst sich "
                    f"keinem Produkt zuordnen (weder ueber den Pfad noch ueber genau "
                    f"eine data-asin) — ohne Zuordnung ist sie nicht pruefbar")
                continue
            # Identitaetspruefungen ZUERST und unabhaengig vom Bild. Vorher standen sie
            # hinter einem `if not _bilder: continue`: ein Product-Schema ohne image-Feld
            # konnte beliebig behaupten, ein anderes Produkt zu sein. Betraf genau eine
            # von 42 Seiten (backbone-one-2-review) — die Pruefung deckte 41 ab, und
            # genau deshalb fiel die Luecke niemandem auf.
            if not _name_passt(_obj.get('name'), _pr):
                err(f"§A5: {_f} gehoert zu {_pr['slug']}, ihr Product-Schema nennt aber "
                    f"\"{_obj.get('name')}\" — ein Schema, das ein anderes Produkt "
                    f"behauptet, als die Seite verkauft")
            # offers.url traegt eine ASIN. Der Affiliate-Tag darin ist repoweit gegated,
            # die ASIN daneben war es nicht — waehrend fuer data-asin genau das seit
            # Langem geprueft wird. Ein Kauflink im Schema, der auf ein fremdes Produkt
            # zeigt, ist derselbe Fehler an einer anderen Stelle.
            _offers = _obj.get('offers') or {}
            if isinstance(_offers, dict) and _offers.get('url') and _pr.get('asin'):
                _am = re.search(r'/dp/([A-Z0-9]{10})', str(_offers['url']))
                if _am and _am.group(1) != _pr['asin']:
                    err(f"§A5: {_f} gehoert zu {_pr['slug']} (ASIN {_pr['asin']}), "
                        f"offers.url im Schema zeigt aber auf {_am.group(1)}")
            _bilder = _obj.get('image')
            _bilder = _bilder if isinstance(_bilder, list) else ([_bilder] if _bilder else [])
            if not _bilder:
                continue
            if len(_bilder) > 1:
                err(f"§A5: {_f} fuehrt {len(_bilder)} Bilder im Product-Schema — dort "
                    f"gehoert nur das Amazon-Hauptbild hin, Galeriebilder koennen "
                    f"Werbebanner sein")
            for _b in _bilder:
                if _b != _pr.get('img'):
                    err(f"§A5: {_f} fuehrt im Product-Schema von {_pr['slug']} das Bild "
                        f"{_b}, das Hauptbild dieses Produkts ist aber {_pr.get('img')}")

# og:image, twitter:image und das sichtbare Produktfoto gegen das Produkt der Seite
# (§A1/§A5). Der urspruengliche Befund ("ASUS-ROG-Werbebild als GameSir-Testsieger")
# betraf ausdruecklich auch og:image und twitter:image — ein Gate bekam aber nur der
# Schema-Zweig. Jede dieser Stellen liess sich auf ein fremdes Produkt umstellen, ohne
# dass eins der vier Gates etwas sagte.
# Geprueft wird nur auf Seiten MIT Product-Schema, also echten Produktseiten. Die
# Vergleichsseiten tragen bewusst das Standard-OG-Bild der Domain und haben kein
# Product-Schema; sie wuerden sonst drei Fehlalarme erzeugen.
# NICHT geprueft wird der <title>: "Backbone One – PlayStation Edition" steht dort als
# "Backbone One PlayStation Edition" (Gedankenstrich), eine Normalisierung brauchte mehr
# Regeln als der Fall wert ist.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    # Die Vorbedingung haengt an der EXTERNEN Identitaet der Seite, nicht am Schema.
    # Vorher stand hier "hat die Seite ein Product-Schema?" — wer das Schema entfernte
    # oder sein @type auf "Thing" aenderte, schaltete damit die komplette Bildpruefung ab
    # (nachgewiesen: alle vier Bilder auf ein fremdes Produkt, verify gruen). Eine
    # Vorbedingung, die der Prueffling selbst stellt, ist keine.
    _pr = _externes_produkt(_f)
    if not _pr or not _pr.get('img'):
        continue
    # Und die Pflicht andersherum: Eine Produktseite OHNE Product-Schema ist selbst ein
    # Befund. Die 13 handgepflegten Review-Seiten haben keinen Generator-Zeichenvergleich,
    # der das sonst auffangen wuerde.
    if not _hat_produktschema(_h):
        err(f"§A4: {_f} gehoert zu {_pr['slug']}, traegt aber kein Product-Schema — "
            f"ohne das greift keine der schemagebundenen Pruefungen")
    _stellen = []
    for _feld in ('og:image', 'twitter:image'):
        _m = (re.search(r'(?:property|name)="' + re.escape(_feld) + r'"\s+content="([^"]*)"', _h)
              or re.search(r'content="([^"]*)"\s+(?:property|name)="' + re.escape(_feld) + r'"', _h))
        if _m:
            _stellen.append((_feld, _m.group(1)))
    # Das Foto der Kaufbox prueft kaufbox.befunde(): Es ist dasselbe Bild in kleinerer Groesse, die Adresse ist deshalb nicht dieselbe.
    for _feld, _wert in _stellen:
        if _wert != _pr['img']:
            err(f"§A1: {_f} gehoert zu {_pr['slug']}, {_feld} zeigt aber {_wert} statt "
                f"des Hauptbildes {_pr['img']}")

# canonical muss auf die eigene URL zeigen (§B). Ein falscher Wert deindexiert die Seite
# still: Google folgt ihm und wirft die Seite aus dem Index, ohne dass sich sichtbar etwas
# aendert. 109 von 109 sind korrekt, geprueft hat es bisher nichts.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    # Das Gate schuetzt INDEXIERBARE Seiten: Nur dort entscheidet ein falscher canonical
    # darueber, ob die Seite im Index landet. Redirect-Stubs zeigen bewusst auf ihr Ziel,
    # und 404.html hat gar keine eigene URL — sie antwortet unter jeder. Ein
    # Selbst-canonical waere dort sogar falsch.
    if 'http-equiv="refresh"' in _h or 'noindex' in _h:
        continue
    _soll = 'https://smartphone-controller.com/' + ('' if _f == 'index.html' else os.path.dirname(_f) + '/')
    _m = re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]*)"', _h) or \
         re.search(r'<link[^>]*href="([^"]*)"[^>]*rel="canonical"', _h)
    if not _m:
        err(f"§B: {_f} hat kein rel=\"canonical\"")
    elif _m.group(1).rstrip('/') + '/' != _soll:
        err(f"§B: {_f} zeigt canonical auf {_m.group(1)}, die eigene URL ist {_soll} — "
            f"ein falscher canonical nimmt die Seite still aus dem Index")

# Video-Herkunft (§A5). 21 Seiten binden ein Amazon-Produktvideo samt Poster ein. Die
# Poster-URLs stehen weder in img noch in gallery und fielen damit nicht unter die
# Herkunftsregel fuer Produktbilder, obwohl sie dieselbe Rolle spielen.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _m in re.finditer(r'<video[^>]*>', _h):
        for _attr in ('src', 'poster'):
            _a = re.search(_attr + r'="([^"]*)"', _m.group(0))
            if _a and not _a.group(1).startswith(('https://m.media-amazon.com/',
                                                  'https://m.media-amazon.com/images/S/')):
                err(f"§A5: {_f} bindet ein Video mit {_attr} \"{_a.group(1)}\" ein — "
                    f"Produktvideos und ihre Poster muessen aus dem Amazon-Katalog kommen")
    # Und gegen products.json: url, poster und duration sind dort gepflegt, auf der Seite
    # standen sie bisher ungeprueft. duration kam in keinem der vier Gates vor, wird aber
    # sichtbar als "Laenge N Min." ausgespielt.
    _pv = _externes_produkt(_f)
    # video als Zahl/bool/Liste liess .get() hier mit AttributeError abbrechen.
    _vd = (_pv or {}).get('video')
    _vd = _vd if isinstance(_vd, dict) else {}
    if _vd:
        for _feld, _muster in (('url', r'<video[^>]*src="([^"]*)"'),
                               ('poster', r'<video[^>]*poster="([^"]*)"')):
            _vm = re.search(_muster, _h)
            if _vm and _vd.get(_feld) and _vm.group(1) != _vd[_feld]:
                err(f"§A1: {_f} zeigt video.{_feld} \"{_vm.group(1)}\", products.json "
                    f"fuehrt fuer {_pv['slug']} \"{_vd[_feld]}\"")
        if _vd.get('duration') and '<video' in _h and str(_vd['duration']) not in _h:
            err(f"§A1: {_f} nennt die Videolaenge {_vd['duration']} aus products.json "
                f"nirgends, bindet das Video aber ein")

# Ungueltige "<" im Markup (§A2). Zwei Klassen, mit unterschiedlicher Schwere:
#   1. Ein "<", das ein Tag EROEFFNET, aber nie mit ">" schliesst — der Parser
#      verschluckt alles bis zum naechsten ">", typischerweise den ganzen Absatz samt
#      schliessendem Tag. Das ist der gefaehrliche Fall.
#   2. Ein rohes "<" im Text ("<10mm") — ungueltiges Markup, aber der Parser behaelt den
#      Text. Wird gemeldet, mit eigener, zutreffender Begruendung.
#
# Zwei Fehlversuche davor, beide lehrreich:
# 1. `<(?![a-zA-Z!/?])` war gegenueber seiner eigenen Begruendung INVERTIERT: Es meldete
#    "<10mm" (harmlos, "1" kann kein Tag-Name sein, der Text bleibt stehen) und liess
#    "<ab 20 Millimeter" durch (schaedlich).
# 2. Eine Liste gueltiger Elementnamen war eine FREIGABELISTE und damit genau die Bauart,
#    die der Pattern-Katalog verbietet: "<b 200 Gramm" kam durch, weil "b" auf der Liste
#    steht, und gleichzeitig meldete sie 21 gueltige Elemente (<abbr>, <mark>, <clipPath>)
#    als Fehler -- mit der Anweisung, sie als &lt; zu schreiben, was das Markup zerstoert
#    haette.
#
# Die Regel ist jetzt STRUKTURELL, nicht namensbasiert: Zwischen einem tag-eroeffnenden
# "<" und dem naechsten "<" muss ein ">" stehen. Das braucht keine Liste und kennt damit
# auch Elemente, die wir noch nie benutzt haben. Geprueft: 0 Befunde auf den 125
# Bestandsseiten, 10/10 in der Gegenprobe.
# Maskiert wird alles, worin ein "<" legitim steht: script, style, Kommentare UND
# Attributwerte. Ohne die Attributmaske meldete das Gate alt="Gewicht < 200 g" und
# onclick="if(a<b)go()" als Fehler — mit html.parser nachgemessen bleiben beide intakt,
# die Meldung "der Parser frisst alles bis zum naechsten >" war dort schlicht falsch.
_MASKE = re.compile(r'<(script|style)\b[^>]*>.*?</\1>|<!--.*?-->|="[^"]*"|=\'[^\']*\'', re.S)
for _f in pages:
    _roh = _MASKE.sub(lambda m: ' ' * len(m.group(0)), open(_f, encoding='utf-8').read())
    for _m in re.finditer(r'<', _roh):
        _i = _m.start()
        _rest = _roh[_i + 1:]
        _stelle = _roh[max(0, _i - 35):_i + 40].replace('\n', ' ')
        if not re.match(r'[a-zA-Z!/?]', _rest):
            # Diese Klasse ist nicht gefaehrlich: "<10mm" ueberlebt den Parser, der Text
            # bleibt vollstaendig stehen (mit html.parser nachgemessen). Sie ist trotzdem
            # ungueltiges Markup und ein Zeichen dafuer, dass jemand ein "<" getippt hat,
            # wo &lt; hingehoert. Deshalb gemeldet, aber mit zutreffender Begruendung --
            # die alte Meldung behauptete hier faelschlich dasselbe wie beim gefaehrlichen
            # Fall.
            err(f"§A2: {_f} enthaelt ein rohes \"<\" im Text (…{_stelle}…) — ungueltiges "
                f"Markup, als &lt; schreiben (der Text selbst bleibt sichtbar)")
            continue
        _nz, _ng = _rest.find('<'), _rest.find('>')
        if _ng < 0 or (0 <= _nz < _ng):
            err(f"§A2: {_f} oeffnet ein Tag, das nie mit \">\" schliesst "
                f"(…{_stelle}…) — der Parser frisst alles bis zum naechsten \">\"")

# longtail.json verweist mit "alternatives" auf Slugs aus products.json. Ein haengender
# Verweis liess den Generator mit KeyError sterben und riss damit den gesamten
# Generator-Abgleich mit -- 40 Pruefungen weg, ersetzt durch eine Zeile, die keine davon
# nannte. Der Generator laesst die unbekannte Alternative jetzt weg; gemeldet wird sie
# hier. 13 der 42 Produkte sind als Alternative verdrahtet, das trifft also jedes dritte.
_LT = "assets/data/longtail.json"
if os.path.exists(_LT):
    try:
        _ltd = json.load(open(_LT, encoding="utf-8"))
    except Exception as _e:
        err(f"§A1: {_LT} ist kein gueltiges JSON ({_e})")
        _ltd = []
    _slugs = {x["slug"] for x in items}
    # Struktur statt nur Rohtext. longtail.json wurde von zwei Gates gelesen, aber nur als
    # Zeichenkette (Datenstand, verbotene Formulierungen, Preise im Fliesstext). Dass ein
    # Pflichtfeld leer ist oder zwei Eintraege denselben Slug tragen, haette keins gemerkt
    # — products.json hat beide Pruefungen seit Langem.
    _lt_slugs, _lt_kw = set(), set()
    for _e in (_ltd if isinstance(_ltd, list) else []):
        for _feld in ('slug', 'brand', 'name', 'keyword', 'claim', 'verdict', 'desc',
                      'specs', 'availability', 'faqs', 'alternatives'):
            if not _e.get(_feld):
                err(f"§A1: {_LT}: {_e.get('slug', '?')} hat kein \"{_feld}\"")
        if _e.get('slug') in _lt_slugs:
            err(f"§A1: {_LT}: Slug doppelt: {_e.get('slug')}")
        if _e.get('keyword') in _lt_kw:
            err(f"§A1: {_LT}: Keyword doppelt: {_e.get('keyword')} — zwei Seiten auf "
                f"dasselbe Suchwort machen sich gegenseitig Konkurrenz")
        _lt_slugs.add(_e.get('slug'))
        _lt_kw.add(_e.get('keyword'))
        if _e.get('slug') in _slugs:
            err(f"§A1: {_LT}: {_e.get('slug')} steht auch in products.json — ein Slug "
                f"gehoert in genau eine der beiden Quellen")
    for _e in (_ltd if isinstance(_ltd, list) else []):
        _alt = _e.get("alternatives") or []
        _bekannt_alt = [_a for _a in _alt if _a in _slugs]
        for _a in _alt:
            if _a == _e.get("slug"):
                err(f"§A1: {_LT}: {_e.get('slug')} fuehrt sich selbst als Alternative")
            elif _a not in _slugs:
                err(f"§A1: {_LT}: {_e.get('slug')} verweist als Alternative auf "
                    f"\"{_a}\", das products.json nicht kennt — der Verweis laeuft ins "
                    f"Leere und die Karte fehlt still auf der Seite")
        # Der leere Fall war bis zur 19. Runde ungemeldet, waehrend der Generator daran
        # mit IndexError starb: Die Reparatur der Vorrunde hatte den Fehler nur zwei
        # Zeilen weiter geschoben. Diese Seiten leben davon, auf etwas Aktuelles zu
        # verweisen — ohne Alternative sind sie eine Sackgasse.
        if not _bekannt_alt:
            err(f"§A1: {_LT}: {_e.get('slug')} hat keine einzige bekannte Alternative — "
                f"die Seite verweist auf kein aktuelles Produkt mehr")
        # Auf der X3-Seite war die "Beste Alternative" ein Modell, das products.json als nicht verfuegbar fuehrt, und
        # drei Seiten zaehlten so eins unter "aktuell kaufbar" auf (bis 22.12.2026). Gelesen wird die fertige Seite.
        _lt_seite = f"produkte/{_e.get('slug')}/index.html"
        if os.path.exists(_lt_seite):
            _lt_html = open(_lt_seite, encoding="utf-8").read()
            _ziele = {(_p.get('detail') if isinstance(_p.get('detail'), str) and _p.get('detail')
                       else f"/produkte/{_p.get('slug')}/"): _p for _p in items if isinstance(_p, dict)}
            _top = re.search(r'<a class="btn btn-primary" href="([^"]+)">Beste Alternative: ', _lt_html)
            if _top and _stock(_ziele.get(_top.group(1), {})) != 'ja':
                err(f"§A6: {_lt_seite} nennt als \"Beste Alternative\" {_top.group(1)}, das ist laut products.json "
                    f"nicht lieferbar")
            for _ziel, _preis in re.findall(r'<a href="([^"]+)" class="related-card">.*?<div class="rc-price">(.*?)</div>',
                                            _lt_html, re.S):
                _p = _ziele.get(_ziel, {})
                if _stock(_p) != 'ja' and _STOCK_LABEL.get(_stock(_p), 'nicht verfügbar').lower() not in _preis:
                    err(f"§A6: {_lt_seite} zeigt {_ziel} ohne den Hinweis, dass es nicht regulaer lieferbar ist")

# products.json gegen das Vokabular in assets/js/produkte.js (§A1). Die Felder `platform`
# und `type` waren bis 01.10. nur auf Nicht-Leer geprueft, obwohl sie im Browser die
# Filterleiste und die Label steuern: Ein Wert, den PLAT_ORDER nicht kennt, erzeugt gar
# keinen Filter-Chip, ein unbekannter `type` zeigt den Rohwert statt eines Labels.
# `platformLabel` ist nicht frei waehlbar, sondern genau das Label zu `platform`. Diese
# Regel hat sofort eine Abweichung gefunden, die ich selbst eingebaut hatte: viture-8bitdo
# trug platform "universal" und label "Android", waehrend seine zwei Geschwister mit
# identischem worksOn beides auf "android" haben.
_PJS = 'assets/js/produkte.js'
if os.path.exists(_PJS):
    _pjs = open(_PJS, encoding='utf-8').read()

    def _js_karte(_name):
        _m = re.search(_name + r"\s*=\s*\{(.*?)\}", _pjs, re.S)
        return dict(re.findall(r"'?([\w-]+)'?\s*:\s*'([^']*)'", _m.group(1))) if _m else {}

    def _js_liste(_name):
        _m = re.search(_name + r"\s*=\s*\[(.*?)\]", _pjs, re.S)
        return re.findall(r"'([^']+)'", _m.group(1)) if _m else []

    _PLAT_LABELS = _js_karte('PLATFORM_LABELS')
    _TYPE_LABELS = _js_karte('TYPE_LABELS')
    _PLAT_ORDER = _js_liste('PLAT_ORDER')
    if not (_PLAT_LABELS and _TYPE_LABELS and _PLAT_ORDER):
        err(f"§A1: Vokabular in {_PJS} nicht lesbar (PLATFORM_LABELS / TYPE_LABELS / "
            f"PLAT_ORDER) — ohne es laesst sich products.json nicht dagegen pruefen")
    else:
        for _p in items:
            # str(): platform/type als Liste oder Objekt liessen den dict-Zugriff mit
            # "unhashable type" abbrechen (Runde 18, breite Typprobe).
            _pl, _ty = _pfeld(_p, 'platform'), _pfeld(_p, 'type')
            if _pl not in _PLAT_ORDER:
                err(f"§A1: {_p['slug']} hat platform \"{_pl}\", das PLAT_ORDER in {_PJS} "
                    f"nicht kennt — fuer diesen Wert entsteht kein Filter-Chip")
            if _pl not in _PLAT_LABELS:
                err(f"§A1: {_p['slug']} hat platform \"{_pl}\" ohne Label in {_PJS}")
            elif _pfeld(_p, 'platformLabel') != _PLAT_LABELS[_pl]:
                err(f"§A1: {_p['slug']} traegt platformLabel \"{_pfeld(_p, 'platformLabel')}\", "
                    f"zu platform \"{_pl}\" gehoert aber \"{_PLAT_LABELS[_pl]}\"")
            if _ty not in _TYPE_LABELS:
                err(f"§A1: {_p['slug']} hat type \"{_ty}\", das TYPE_LABELS in {_PJS} nicht "
                    f"kennt — die Seite zeigt dann den Rohwert statt eines Labels")

# Die Stub-Regel kommt aus hublinks.py und steht NICHT ein zweites Mal hier. Die erste
# Fassung hat sie nachgebaut (`'noindex' in _h`) -- genau die "zweite Wahrheit", die P-15
# Mechanismus 1 verbietet, und mit demselben Fehler: Ein Blog-Artikel, der das Wort
# "noindex" im Text nennt, fiel still als Linkquelle aus dem Waisen-Gate.
from hublinks import ist_stub as _ist_stub_quelle, stub_art as _stub_art
from html.parser import HTMLParser as _HTMLParser


class _LinkLeser(_HTMLParser):
    """Jeder Verweis im Markup: <a href> und <area href>, gelesen mit html.parser.

    EIN Leser fuer das Waisen-Gate und fuer Kopf- und Fusszeile (21.12.2026). Vorher gab es
    zwei, und der Prueflauf hat an beiden andere Luecken gefunden.

    tags:  je Start-Tag (Tag, erstes href oder None, Zahl der href-Attribute)
    links: je Verweis (href oder None, sichtbarer Text, Zahl der href, geschlossen?)
    frei:  der Text ausserhalb der Verweise, in Stuecken
    basis: True, wenn die Seite ein <base>-Element traegt
    Ein href kommt so zurueck, wie html.parser ihn liefert: Entities sind aufgeloest, sonst
    ist nichts bereinigt. Kommentare liest der Parser nicht als Markup, <script> und
    <style> auch nicht. <template> und <textarea> werden stummgeschaltet: Ihr Inhalt ist
    kein Verweis, und html.parser behandelt <textarea> je nach Python-Version verschieden.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.links, self.frei, self.basis = [], [], [], False
        self._offen, self._stumm = None, 0

    def _ablegen(self, _geschlossen):
        self.links.append((self._offen[0], ' '.join(self._offen[1].split()),
                           self._offen[2], _geschlossen))
        self._offen = None

    def handle_starttag(self, tag, attrs):
        if tag in ('template', 'textarea'):
            self._stumm += 1
            return
        if self._stumm:
            return
        if tag == 'base':
            self.basis = True
        if tag not in ('a', 'area'):
            return
        _hrefs = [_v for _k, _v in attrs if _k == 'href']
        _erstes = _hrefs[0] if _hrefs else None
        self.tags.append((tag, _erstes, len(_hrefs)))
        if tag == 'area':
            self.links.append((_erstes, (dict(attrs).get('alt') or '').strip(),
                               len(_hrefs), True))
            return
        if self._offen is not None:             # das vorige <a> wurde nie geschlossen
            self._ablegen(False)
        self._offen = [_erstes, '', len(_hrefs)]

    def handle_data(self, data):
        if self._offen is not None:
            self._offen[1] += data
        elif not self._stumm:
            self.frei.append(data)

    def handle_endtag(self, tag):
        if tag in ('template', 'textarea'):
            self._stumm = max(0, self._stumm - 1)
        elif tag == 'a' and self._offen is not None:
            self._ablegen(True)

    def close(self):
        super().close()
        if self._offen is not None:
            self._ablegen(False)


_EIGENER_HOST = 'smartphone-controller.com'
# DIE VIER FORMEN, in denen ein Verweis in Kopf- und Fusszeile stehen darf. Verglichen wird
# der Wert des href, wie der Leser oben ihn liefert, und zwar als Ganzes. Nichts wird vorher
# bereinigt, normalisiert oder aufgeloest: Was keine der vier Formen hat, ist rot, auch wenn
# ein Browser es verstuende.
#   seite    /pfad/ oder /datei.xml. Genau ein / am Anfang, jedes Segment beginnt mit
#            Buchstabe oder Ziffer, danach Buchstaben, Ziffern, Punkt, Binde- und
#            Unterstrich. Dahinter wahlweise ?… und #…
#   anker    #name
#   kontakt  mailto:… oder tel:…
#   fremd    https:// mit einem Host aus Kleinbuchstaben, Ziffern, Bindestrich und Punkt,
#            ohne Port und Benutzerteil. Die eigene Domain und alles unter ihr gehoert
#            NICHT dazu: Eigene Seiten stehen als Pfad.
# Bis zur dritten Fassung wurde zuerst aufgeloest und dann nur der Pfad geprueft. Damit
# musste das Gate die eigene Domain in jeder Schreibweise selbst erkennen, und das gelang
# nicht: Ein weicher Trennstrich, ein U+3002 statt des Punkts oder ein breitenloses
# Leerzeichen im Host machten einen Verweis auf uns zu einem fremden (dritter Prueflauf).
_SEGMENT = r'[A-Za-z0-9][A-Za-z0-9._-]*'
_FORM_SEITE = re.compile(rf'(/(?:{_SEGMENT}/)*(?:{_SEGMENT})?)'
                         r'(?:\?[A-Za-z0-9._~=&%+-]*)?(?:#[A-Za-z0-9._~%-]*)?\Z')
_FORM_ANKER = re.compile(r'#[A-Za-z0-9][A-Za-z0-9._-]*\Z')
_FORM_KONTAKT = re.compile(r'(?:mailto|tel):[A-Za-z0-9+][!-~]*\Z')
_LABEL = r'[a-z0-9](?:[a-z0-9-]*[a-z0-9])?'
_FORM_FREMD = re.compile(rf'https://((?:{_LABEL}\.)+{_LABEL})(?:[/?#][!-~]*)?\Z')


def _verweis_form(_href):
    """(Form, Wert) nach der Regel oben, oder (None, '') fuer alles andere.

    Der Wert ist bei `seite` der Pfad ohne ? und #, bei `fremd` der Host, sonst der ganze
    href.
    """
    _roh = _href or ''
    _m = _FORM_SEITE.match(_roh)
    if _m:
        return 'seite', _m.group(1)
    if _FORM_ANKER.match(_roh):
        return 'anker', _roh
    if _FORM_KONTAKT.match(_roh):
        return 'kontakt', _roh
    _m = _FORM_FREMD.match(_roh)
    if _m and _m.group(1) != _EIGENER_HOST and not _m.group(1).endswith('.' + _EIGENER_HOST):
        return 'fremd', _m.group(1)
    return None, ''


def _lies_links(_markup):
    """Markup durch den Link-Leser. Ein Abbruch des Parsers ist ein Befund, kein Absturz."""
    _l = _LinkLeser()
    try:
        _l.feed(_markup)
        _l.close()
    except Exception as _e:
        return None, f'{type(_e).__name__}: {_e}'
    return _l, ''


def _datei_genau(_pfad):
    """Gibt es die Datei in genau dieser Gross- und Kleinschreibung?

    os.path.isfile sagt auf einem Mac auch zu Sitemap.xml ja, wenn sitemap.xml daliegt.
    Der Server unterscheidet; dort waere das ein 404.
    """
    _ort = '.'
    for _teil in _pfad.split('/'):
        try:
            if _teil not in os.listdir(_ort):
                return False
        except OSError:
            return False
        _ort = os.path.join(_ort, _teil)
    return os.path.isfile(_ort)




# Verwaiste Seiten im SEO-Sinn (§B): indexierbar, in der Sitemap, aber von keiner
# einzigen Seite verlinkt. Die Rueckrichtung war bis 01.10. nur fuer /produkte/ gegen die
# Generatoren geprueft, nicht gegen die Verlinkung — und die ist es, die zaehlt: Eine Seite
# ohne einen einzigen internen Link wird selten gecrawlt und rankt entsprechend.
# Gefunden hat die erste Messung genau eine: produkte/gamesir-g4s/, waehrend die neun
# anderen Longtail-Datenblaetter alle von einem Marken-Hub verlinkt sind.
# noindex-Seiten und Redirect-Stubs sind ausgenommen — die sollen bewusst unverlinkt sein.
# LINKS AUS DEN JS-DATEIEN ZAEHLEN SEIT DEM 21.12.2026 NICHT MEHR MIT. Bis dahin taten sie
# es, mit der Begruendung "Navigation und Footer entstehen dort". Genau diese Ausnahme hat
# verdeckt, dass die Link-Spalten der Fusszeile nur per JavaScript existierten:
# /ueber-uns/ hatte statisch NULL eingehende Links und galt hier als verlinkt, weil der
# Pfad in main.js stand. Ein Link, den erst ein Skript baut, ist fuer jeden Abruf ohne
# JavaScript kein Link, und §A2 verlangt die Seite ohne JavaScript. Navigation und
# Fusszeile stehen inzwischen statisch in jeder Seite (sync_header.py, sync_footer.py),
# die Ausnahme hat also keinen Gegenstand mehr und waere nur noch ein Loch.
_url_zu_datei = {('/' if _f == 'index.html' else '/' + os.path.dirname(_f).replace(os.sep, '/') + '/'): _f
                 for _f in pages}
_verlinkt = set()
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    # B7: Ein Link von einer noindex-Weiterleitung ist KEIN Link. Die Seite sagt dem
    # Crawler "indexiere mich nicht, geh woanders hin" -- was sie verlinkt, bekommt davon
    # kein Signal. Bis zum 04.10. zaehlten solche Quellen mit, und genau daran haben
    # DREI Seiten vorbeigelebt: produkte/ipega-pg-9023/, produkte/ipega-pg-9083s/ und
    # produkte/mocute-050/ hatten je genau EINE eingehende Quelle, und die war in beiden
    # Faellen eine Weiterleitung (/marken/ipega/, /marken/mocute/). Entstanden ist das
    # beim Zurueckbauen der zwei Marken-Hubs zu Stubs: Die Seiten verloren ihren einzigen
    # echten Link, und das Gate hat nichts gemerkt, weil es die Quelle nicht angesehen hat.
    if _ist_stub_quelle(_h):
        continue
    # Gezaehlt wird, was ein Verweis IST: das href eines <a> oder <area>, nicht jede
    # Zeichenfolge `href="/…"`. Bis zum 21.12.2026 zaehlte auch ein Pfad in einem
    # Inline-Skript oder in einem Kommentar (Probe des Prueflaufs: eine sonst unverlinkte
    # Seite galt damit als verlinkt). Dieselbe Luecke wie bei den JS-Dateien, eine Ebene
    # tiefer. Die zweite Fassung las per Regex und zaehlte deshalb `data-href` und einen
    # Verweis in <template> als Link, `<area href>` dagegen nicht; jetzt liest derselbe
    # Parser wie im Gate fuer Kopf- und Fusszeile.
    # Gezaehlt wird ein Verweis nur in der Form `seite` (_verweis_form): /pfad/. Relativ
    # oder mit ausgeschriebener Domain zaehlt er nicht; davon gibt es heute keinen.
    # WAS DIESER ZAEHLER NICHT KANN: Er fragt nach EINEM eingehenden Verweis, nicht ob die
    # Seite von der Startseite aus erreichbar ist. rel="nofollow", ein per CSS versteckter
    # Verweis und einer in <noscript> zaehlen mit.
    _ll, _ll_fehler = _lies_links(_h)
    if _ll is None:
        err(f"§B: {_f} laesst sich nicht als HTML lesen ({_ll_fehler}) — die Verweise "
            f"dieser Seite sind damit ungezaehlt")
        continue
    if _ll.basis:
        # Jedes Gate hier loest Verweise gegen die eigene Domain auf. Ein <base> wuerde
        # das fuer die ganze Seite aendern, ohne dass ein einziger Link anders aussieht.
        err(f"§B5: {_f} traegt ein <base>-Element — es biegt jeden Verweis der Seite um, "
            f"und alle Linkpruefungen hier rechnen ohne es")
    for _tag, _href, _n_href in _ll.tags:
        _form, _u = _verweis_form(_href)
        if _form != 'seite' or '.' in _u.rsplit('/', 1)[-1]:
            continue
        if not _u.endswith('/'):
            _u += '/'
        if _u in _url_zu_datei and _url_zu_datei[_u] != _f:
            _verlinkt.add(_u)
for _u, _f in sorted(_url_zu_datei.items()):
    if _u == '/' or _u in _verlinkt:
        continue
    # Ausgenommen ist, was die Stub-Regel als noindex oder Weiterleitung erkennt. Bis zum
    # 21.12.2026 stand hier `'noindex' in _h`: das WORT statt des Meta-Tags, zwanzig Zeilen
    # unter dem Kommentar, der genau das verbietet.
    if _ist_stub_quelle(open(_f, encoding='utf-8').read()):
        continue
    err(f"§B: {_f} ist indexierbar, wird aber von keiner einzigen Seite verlinkt "
        f"(gezaehlt wird <a href=\"/pfad/\">) — eine Seite ohne internen Link wird "
        f"selten gecrawlt")

# Kompatibilitaets-Antwort (Massnahme B1, §A1). Auf den 29 generierten /produkte/-Seiten
# deckt das der Zeichenvergleich in 6c ab. Die 13 handgepflegten Review-Seiten haben
# keinen Generator: Dort setzt scripts/sync_kompat.py den Block, und ohne dieses Gate
# koennte eine Handaenderung ihn still von products.json wegdriften lassen — genau das
# Muster, das diese Session reihenweise veraltet vorgefunden hat.
try:
    from kompat import kompat_html as _kompat_html
    from gen_hubs import esc as _kesc
except Exception as _e:
    _kompat_html = None
    err(f"§A1: Kompatibilitaets-Block nicht pruefbar ({type(_e).__name__}: {_e})")
if _kompat_html:
    for _p in items:
        _d = (_p.get('detail') or '').strip('/')
        if not _d or _d.startswith('produkte/'):
            continue
        _f = _d + '/index.html'
        if not os.path.exists(_f):
            continue
        _h = open(_f, encoding='utf-8').read()
        _soll = _kompat_html(_p, _kesc)
        _hat = '<div class="kompat-box"' in _h
        if _soll and not _hat:
            err(f"§A1: {_f} fuehrt keinen Kompatibilitaets-Block — "
                f"'python3 scripts/sync_kompat.py' laufen lassen")
        elif _soll and _soll not in _h:
            err(f"§A1: {_f} hat einen Kompatibilitaets-Block, der von products.json "
                f"abweicht — 'python3 scripts/sync_kompat.py' laufen lassen; die Ursache "
                f"gehoert in products.json (worksOn, Verb., iPhone, Handylänge), nicht in die HTML-Datei")
        elif not _soll and _hat:
            err(f"§A1: {_f} fuehrt einen Kompatibilitaets-Block, obwohl products.json "
                f"fuer {_p['slug']} nichts belegbares hergibt")

# Ein Handlungsaufruf pro Seite (Massnahme B3, Grundlage Miller/StoryBrand). Eine Seite
# darf denselben Aufruf mehrfach zeigen -- Wiederholung ist richtig --, aber nicht zwei
# verschiedene primaere Ziele anbieten. Gemessen am 01.10.: Drei Zubehoer-Artikel trugen
# je zwei primaere Aufrufe, einen themennahen und einen generischen Finder-Block, waehrend
# 16 von 19 Artikeln genau einen hatten. Dazu ein Button auf der Startseite, dessen
# BESCHRIFTUNG den Finder versprach und dessen LINK zur Produktliste fuehrte -- schlimmer
# als Redundanz, weil er etwas anderes tut als er sagt.
# Kartenbuttons zaehlen nicht mit: "Kaufen" und "Zum Test" gehoeren zum Eintrag, nicht zur
# Seite. Gezaehlt werden nur btn-primary ausserhalb von Karten, und zwar VERSCHIEDENE
# Ziele, nicht Vorkommen.
_OHNE_KARTEN = [
    (re.compile(r'<(script|style)\b[^>]*>.*?</\1>', re.S), ' '),
    (re.compile(r'<(header|footer)[^>]*id="site-(?:header|footer)".*?</\1>', re.S), ' '),
    (re.compile(r'<article class="pcard.*?</article>', re.S), ' '),
    (re.compile(r'<!-- ARTIKELKARTEN:\w+:START.*?<!-- ARTIKELKARTEN:\w+:ENDE -->', re.S), ' '),
]
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if 'http-equiv="refresh"' in _h:
        continue
    for _re, _ersatz in _OHNE_KARTEN:
        _h = _re.sub(_ersatz, _h)
    _ziele = set()
    for _m in re.finditer(r'<a[^>]*href="([^"]*)"[^>]*class="[^"]*btn-primary[^"]*"'
                          r'|<a[^>]*class="[^"]*btn-primary[^"]*"[^>]*href="([^"]*)"', _h):
        _ziele.add(_m.group(1) or _m.group(2))
    if len(_ziele) > 1:
        err(f"§B3: {_f} bietet {len(_ziele)} verschiedene primaere Handlungsaufrufe an "
            f"({', '.join(sorted(_ziele))}) — eine Seite fuehrt an genau ein Ziel, "
            f"Wiederholung desselben Aufrufs ist erlaubt")

# Abgeleitete Mengenaussagen im Problem-Artikel (§A1). Der Artikel nennt zwei Zahlen, die
# nicht in products.json stehen, sondern aus ihr folgen, und die mit jedem Sortimentswechsel
# falsch werden. Beide werden hier nachgerechnet.
#
# ACHT PRUEFRUNDEN HABEN GEZEIGT, WARUM DIESES GATE SO SCHMAL IST. Die Vorfassungen haben
# versucht, JEDE Formulierung eines solchen Anspruchs zu erkennen: ein Muster mit sieben
# Anspruchswoertern und einer fausen Luecke dazwischen, dazu eine Satzgrenzen-Heuristik mit
# Abkuerzungsliste. Dieser Ansatz hat in jeder Runde entweder ein Loch gelassen oder, viel
# schlimmer, auf WAHREM Text die falsche Zahl erzwungen:
#   - Die faule Luecke band die Zahl an das positionsmaessig erste Anspruchswort, nicht an
#     den Anspruch des Satzes. "6 der 28 Controller funktionieren kabellos und am Kabel"
#     ist wahr, enthaelt "kabellos", und das Gate verlangte 17. Die Meldung schickte den
#     Autor also zu einer Zahl, die products.json widerspricht. 13 von 78 wahren Saetzen
#     waren rot.
#   - Die Satzgrenze scheiterte an "USB-C." (das Wort vor dem Punkt war "C", also ein
#     Abkuerzungspunkt), an "usw." und "etc." (als Ausnahme gefuehrt, stehen aber am
#     Satzende), an fehlenden Tags im Fenster, an Punkt+Gross+Klein und an Punkt+Gross.
# Keine Verfeinerung hat gehalten, weil die Aufgabe "welchen Anspruch erhebt dieser deutsche
# Satz" mit Schluesselwoertern nicht loesbar ist.
#
# Deshalb prueft dieses Gate jetzt GENAU DIE ZWEI SAETZE, die im Artikel stehen, auf dem
# tagfreien Text. Das ist sound: keine Heuristik, kein Fehlalarm, und der Alterungsfall
# (products.json aendert sich, der Satz nicht) wird sicher erkannt. Dazu ein Anker je Satz,
# damit keiner still verschwindet oder umformuliert wird.
# GRENZE, ehrlich und vollstaendig:
#   NICHT geprueft wird ein NEU geschriebener, frei formulierter Mengensatz an einer
#   anderen Stelle ("Zur Einordnung: 19 der 28 Controller sind kabelgebunden" in einem
#   neuen Absatz bleibt gruen). Das ist der bewusste Tausch gegen die Fehlalarme, an denen
#   acht Vorfassungen gescheitert sind.
#   GEPRUEFT wird: die Zahl in den zwei bestehenden Saetzen, gegen products.json, auf
#   tagfreiem Text (Markup zwischen den Woertern hilft nicht), und ihre Anwesenheit. Jede
#   Aenderung am Satz -- Kuerzung, Erweiterung, Umformulierung, Entfernung -- meldet der
#   Anker, weil das Muster den vollen Satz traegt.
#   Wer die Aussage umformulieren will, aendert das Muster hier mit. Genauso fuehren die
#   VERBOTEN-Liste und die Hall-Invariante in diesem Repo ihre Schreibweisen namentlich.
def _verb(_p):
    # .strip(): Ein Feld mit nur Leerzeichen war wahr und rutschte am Pflichtfeld-Gate
    # vorbei, waehrend die Quote es als kabelgebunden zaehlte.
    return _spec(_p, 'Verb.').strip()
_ctrl = [p for p in items if p.get('type') == 'controller']
# Ein Controller ohne Verb.-Feld wuerde als kabellos durchgehen und die Quote still
# verschieben, waehrend das Gate gruen bleibt. Heute fuehren alle 28 das Feld; damit das
# so bleibt, ist das Fehlen selbst ein Fehler.
for _p in _ctrl:
    if not _verb(_p):
        err(f"§A1: Controller {_p.get('slug')} hat kein Spec-Feld \"Verb.\" — die "
            f"Mengenaussagen im Problem-Artikel werden damit still falsch")
# POSITIV abgeleitet, nicht negativ. Die erste Fassung zaehlte "alles ohne BT/Bluetooth"
# als kabelgebunden und fiel damit bei jeder unbekannten Schreibweise OFFEN aus: Der
# Pruefer hat `Verb.` von einem Controller auf "BLE 5.3" gesetzt, alle Gates blieben gruen,
# und die Seite behauptete weiter 11 statt 10. Dasselbe fuer "kabellos", "2,4 GHz Funk",
# "Wireless", "Funk-Dongle", "n/a" und "-" -- neun von neun Proben stumm. products.json
# fuehrt heute neun verschiedene Schreibweisen von `Verb.`; eine zehnte ist keine
# Konstruktion. Kabelgebunden heisst deshalb jetzt: nennt eine Steckverbindung UND keine
# Funkverbindung. Unbekanntes zaehlt zu keiner Gruppe, die Summe sinkt, und der Satz wird
# rot -- die Pruefung faellt geschlossen aus. `scripts/kompat.py` benutzt im selben Repo
# seit B1 schon die positive Form; das Gate hatte die lose.
# VOKABULAR statt zwei Suchbegriffe. Die positive Ableitung war nur halb geschlossen:
# `_funk()` kannte nur BT und Bluetooth, also landete "BLE 5.3 / USB-C" in der Gruppe
# "kabelgebunden" -- Steckbegriff vorhanden, Funkbegriff nicht erkannt, Summe unveraendert,
# Satz gruen, Zahl falsch. Das ist realistisch, weil alle sechs heutigen Doppelmodelle
# genau in dieser Kombinationsschreibweise notiert sind ("BT 5.0 / USB-C" 3x, "BT/USB-C"
# 2x, "BT+USB-C" 1x) -- eine unbekannte Funk-Schreibweise trifft also sofort sechs
# Produkte.
# Hier stand bis R28 zusaetzlich "und der 8BitDo Ultimate 2C real 2,4 GHz plus USB-C ist".
# Das war eine unbelegte Produktaussage (§A5) und vom eigenen Repo widerlegt:
# products.json fuehrt ihn als "Ultimate 2C Wired" mit `Verb.: USB (kabelgebunden)`, die
# VERBOTEN-Liste weiter unten in DIESER Datei nennt "Ultimate 2C als Bluetooth-Gamepad"
# ausdruecklich als widerlegt, und STATUS haelt fest, dass die Frage am 30.09. per
# Amazon-Abgleich geklaert wurde (es ist die Wired-Variante). Waere der Satz wahr, waeren
# es 7 Doppelmodelle statt 6 und 10 kabelgebundene statt 11.
# Jetzt muss JEDES Token des Feldes bekannt sein. Was nicht im Vokabular steht, ist selbst
# ein Befund, und zwar bevor irgendeine Zahl gerechnet wird. Dasselbe Verfahren benutzt
# das Repo schon fuer `platform` und `type` gegen das JS-Vokabular.
_VERB_STECK = {'usb', 'usb-a', 'usb-c', 'lightning'}
_VERB_FUNK = {'bt', 'bluetooth', 'ble'}
_VERB_FUELL = {'kabelgebunden', 'kabellos', 'und', 'oder', 'bzw', 'per', 'via'}


def _verb_tokens(_p):
    return [t for t in re.split(r'[\s/+,()&]+', _verb(_p)) if t]


def _steck(_p):
    return any(t.lower() in _VERB_STECK for t in _verb_tokens(_p))


def _funk(_p):
    return any(t.lower() in _VERB_FUNK for t in _verb_tokens(_p))


for _p in [x for x in items if x.get('type') == 'controller']:
    for _t in _verb_tokens(_p):
        _tl = _t.lower()
        if (_tl in _VERB_STECK or _tl in _VERB_FUNK or _tl in _VERB_FUELL
                or re.fullmatch(r'\d+([.,]\d+)*', _t)):
            continue
        err(f"§A1: Controller {_p.get('slug')} hat Verb.=\"{_verb(_p)}\", und \"{_t}\" "
            f"steht in keinem Vokabular (Steckverbindung, Funkverbindung, Version). "
            f"Solange unklar ist, zu welcher Gruppe das gehoert, sind die Mengenaussagen "
            f"im Problem-Artikel nicht ableitbar — Token in scripts/verify.py ergaenzen")
_kabel_soll = len([p for p in _ctrl if _steck(p) and not _funk(p)])
# Ein Feld, dessen Tokens alle bekannt sind, das aber keiner Gruppe zugeordnet werden
# kann (etwa nur "kabelgebunden" ohne Anschluss), ist ebenfalls ein Befund.
for _p in _ctrl:
    if _verb(_p) and not _steck(_p) and not _funk(_p):
        err(f"§A1: Controller {_p.get('slug')} hat Verb.=\"{_verb(_p)}\" — das nennt weder "
            f"eine Steckverbindung noch eine Funkverbindung, damit laesst sich die "
            f"Mengenaussage im Problem-Artikel nicht ableiten")
# Modelle, die per Funk UND am Kabel laufen. Sie sind der Grund, warum der Artikel dem
# Leser keinen Selbsttest mehr anbietet: Bei ihnen sieht ein leerer Akku genauso aus wie
# gar keiner, und drei Anleitungsversuche sind daran gescheitert.
_beides_soll = len([p for p in _ctrl if _funk(p) and _steck(p)])
# Annahme hinter "kabelgebunden = kein Akku", hier offengelegt: products.json fuehrt nur
# bei einem einzigen Produkt ein Akkufeld (trust-gxt-rgb, also 1 der 42 Produkte und 1 der
# 28 Controller), die Gleichsetzung ist also abgeleitet und nicht gemessen. Heute traegt
# sie, weil jedes kabelgebundene Modell im Sortiment seinen Strom aus dem Handy zieht.
# Kommt ein kabelgebundenes Modell MIT Akku dazu, wuerde der Artikel still falsch; deshalb
# faellt dieser Fall auf (Gegenprobe weiter unten).
# Die Muster treffen den VOLLEN Satz, nicht nur seinen Anfang. Mit dem kuerzeren Praefix
# war beides falsch: Eine Erweiterung blieb unsichtbar (der Praefix traf weiter, also
# schwieg der Anker bei "... sind kabelgebunden oder kabellos" und bei "Keineswegs 11 der
# 28 ... sind kabelgebunden"), und eine Uebernahme der Phrase mit anderer, WAHRER Zahl
# wurde rot ("9 der 28 Controller in unserem Sortiment sind kabelgebunden und tragen
# USB-C" -- neun tun das wirklich). Mit dem vollen Satz ist jede Abweichung eine
# Abweichung, und der Anker meldet sie.
_SAETZE = [
    (re.compile(r'(?:^|(?<=[.!?:;\u00b6]\s))\s*(\d+)\s+der\s+(\d+)\s+Controller in unserem '
                r'Sortiment sind kabelgebunden und ziehen ihren Strom aus dem Handy'),
     lambda: (_kabel_soll, len(_ctrl)), 'kabelgebunden'),
    (re.compile(r'(?:^|(?<=[.!?:;\u00b6]\s))\s*(\d+)\s+der\s+(\d+)\s+Controller in unserem '
                r'Sortiment laufen sowohl per Funk als auch am Kabel, und ein leerer Akku '
                r'sieht genau so aus wie keiner'),
     lambda: (_beides_soll, len(_ctrl)), 'mit Funk UND Kabel'),
]
_satz_treffer = [0] * len(_SAETZE)
# REPOWEIT, nicht nur ueber die Seiten: Eine falsche Kopie des Satzes in llms.txt oder als
# Literal in einem Generator blieb gruen, weil die Schleife nur `pages` las. Das ist Lehre
# 11 aus dem eigenen Protokoll ("repoweit statt an einer Datei festgenagelt"), hier zum
# wiederholten Mal nicht angewandt.
for _f in _zu_pruefen:
    _kh = open(_f, encoding='utf-8').read()
    # Block-Grenzen werden zu einem Satzzeichen, Kommentare verschwinden. Ohne das
    # erste war der Satzanfang-Lookbehind ein Fehlalarm: Nach einer Ueberschrift, in
    # einer Tabellenzelle oder als erster Satz eines Absatzes steht im tagfreien Text
    # kein Satzzeichen davor, und der Anker meldete den wortgleich vorhandenen Satz als
    # verschwunden (6 von 12 Platzierungen). Ohne das zweite erfuellte eine Kopie des
    # Satzes in einem HTML-Kommentar den Anker, waehrend der sichtbare Satz fehlen durfte.
    _kt = re.sub(r'<!--.*?-->', ' ', _kh, flags=re.S)
    _kt = re.sub(r'</?(?:p|li|td|th|h[1-6]|div|section|main|article|blockquote|dd|dt)\b'
                 r'[^>]*>|<br\s*/?>', ' \u00b6 ', _kt, flags=re.I)
    # Auch der Zeilenumbruch ist eine Grenze. Ohne ihn blieb eine falsche Kopie des Satzes
    # in llms.txt gruen: Dort gibt es keine Block-Tags, und das Zusammenziehen des
    # Leerraums machte aus dem Umbruch ein Leerzeichen. Der Preis ist klein und benannt:
    # Steht ein Praefix wie "Keineswegs" vor dem Umbruch, erkennt das Muster den Satz
    # trotzdem -- eine uebersehene Erweiterung, kein Fehlalarm.
    _kt = _kt.replace('\n', ' \u00b6 ')
    # script/style heraus, wie _klartext es tut: Dieser Block baute seinen Text selbst und
    # liess Programmtext stehen. Heute nicht ausnutzbar (der Satzanfang-Lookbehind traf in
    # der Probe des Pruefers nicht), aber es ist dieselbe Abweichung von der
    # "eine Funktion"-Lehre, die sechs Gates einzeln kaputt gemacht hat.
    _kt = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', ' \u00b6 ', _kt, flags=re.S | re.I)
    _kt = html.unescape(re.sub(r'<[^>]*>', ' ', _kt))
    _kt = re.sub(r'\s+', ' ', _kt)
    for _i, (_muster, _sollfn, _was) in enumerate(_SAETZE):
        for _m in _muster.finditer(_kt):
            # Fuer den Anker zaehlen nur SEITEN. Vorher zaehlte er repoweit, womit eine
            # Kopie in llms.txt oder in einem Generator-Literal ihn erfuellte, waehrend
            # der Satz von der Seite verschwinden durfte. Geprueft wird der WERT weiter
            # repoweit, denn eine falsche Kopie ist auch dort falsch.
            if _f in pages:
                _satz_treffer[_i] += 1
            _soll = _sollfn()
            if (int(_m.group(1)), int(_m.group(2))) != _soll:
                err(f'§A1: {_f} sagt "{_m.group(1)} der {_m.group(2)} Controller '
                    f'{_was}", products.json ergibt {_soll[0]} von {_soll[1]}')
for _i, (_muster, _sollfn, _was) in enumerate(_SAETZE):
    if not _satz_treffer[_i]:
        err(f'§A1: der Satz zu "{_was}" steht auf keiner Seite mehr — er wurde entfernt '
            f'oder umformuliert (eine Kopie in llms.txt oder einem Generator zaehlt hier '
            f'nicht). Beides ist erlaubt, aber dann gehoert die neue Fassung in _SAETZE '
            f'in scripts/verify.py, sonst altert die Zahl ungeprueft')
# ---------------------------------------------------------------------------------------
# BLOG-LISTE GEGEN DEN BESTAND. Zwei Befunde am 02.10., beide aus dem B4-Paket vom Vortag:
# Das ItemList-Schema auf /blog/ fuehrte 18 von 19 Artikeln (die Preisfrage-Seite fehlte,
# seit sie als Generator dazukam), und die Karte zu dieser Seite nannte einen anderen Titel
# als die Seite selbst ("... Preise 2026 im Ueberblick" gegen "... Preise 2026", nachdem
# der Generator-Titel wegen §B1 gekuerzt wurde). Beides blieb gruen, weil kein Gate die
# Liste gegen den Bestand und die Kartentitel gegen die Zielseiten hielt.
if os.path.exists('blog/index.html'):
    _bl = open('blog/index.html', encoding='utf-8').read()
    _artikel_dirs = sorted(os.path.dirname(f).replace(os.sep, '/')
                           for f in glob.glob('blog/*/index.html')
                           if 'http-equiv="refresh"' not in open(f, encoding='utf-8').read())
    _il = re.search(r'<script type="application/ld\+json">(\{"@context[^<]*"ItemList".*?)'
                    r'</script>', _bl, re.S)
    if not _il:
        err('§A4: blog/index.html hat kein ItemList-Schema mehr — die Liste der Artikel '
            'war bisher dort maschinenlesbar')
    else:
        try:
            _ild = json.loads(_il.group(1))
        except Exception as _e:
            err(f'§A4: das ItemList-Schema in blog/index.html ist kein gueltiges JSON ({_e})')
            _ild = None
        if _ild:
            _liste = [e.get('url', '').rstrip('/').split('/')[-1]
                      for e in _ild.get('itemListElement', [])]
            _gelistet = set(_liste)
            # Als Menge gelesen blieb ein doppelter Eintrag unsichtbar, und die position
            # wurde nie geprueft (alle auf 1 waere gruen gewesen).
            for _u in sorted(_gelistet):
                if _liste.count(_u) > 1:
                    err(f'§A4: das ItemList-Schema von blog/index.html fuehrt /blog/{_u}/ '
                        f'{_liste.count(_u)}x')
            _pos = [e.get('position') for e in _ild.get('itemListElement', [])]
            if _pos != list(range(1, len(_pos) + 1)):
                err(f'§A4: die position-Werte im ItemList-Schema von blog/index.html '
                    f'lauten {_pos[:6]}..., erwartet ist 1 bis {len(_pos)}')
            for _d in _artikel_dirs:
                _slug = _d.split('/')[-1]
                if _slug not in _gelistet:
                    err(f'§A4: /blog/{_slug}/ fehlt im ItemList-Schema von blog/index.html '
                        f'({len(_gelistet)} Eintraege, {len(_artikel_dirs)} Artikel)')
            for _u in _gelistet:
                if f'blog/{_u}' not in _artikel_dirs:
                    err(f'§A4: das ItemList-Schema von blog/index.html fuehrt /blog/{_u}/, '
                        f'diese Seite gibt es nicht')
            # §A4: der Schema-Name muss dem H1 der Zielseite entsprechen, sonst behauptet
            # die maschinenlesbare Fassung einen anderen Titel als die Seite.
            for _e in _ild.get('itemListElement', []):
                _eu = (_e.get('url') or '').rstrip('/').split('/')[-1]
                _ez = f'blog/{_eu}/index.html'
                if not os.path.exists(_ez):
                    continue
                _eh1 = re.search(r'<h1[^>]*>(.*?)</h1>', open(_ez, encoding='utf-8').read(), re.S)
                if not _eh1:
                    continue
                _eh1t = html.unescape(re.sub(r'<[^>]*>', '', _eh1.group(1))).strip()
                if _eh1t and _eh1t != (_e.get('name') or '').strip():
                    err(f'§A4: das ItemList-Schema von blog/index.html nennt fuer '
                        f'/blog/{_eu}/ "{(_e.get("name") or "")[:50]}", die Seite hat den '
                        f'H1 "{_eh1t[:50]}"')
    # Kartentitel gegen den H1 der Zielseite
    for _href, _ktext in _lz_karten(_bl):
        if not _href or not _href.startswith('/blog/'):
            continue
        _ziel = _href.strip('/') + '/index.html'
        if not os.path.exists(_ziel):
            continue
        _h1 = re.search(r'<h1[^>]*>(.*?)</h1>', open(_ziel, encoding='utf-8').read(), re.S)
        if not _h1:
            # Still uebersprungen hiess: H1 durch <p> ersetzt, und weder dieses noch ein
            # anderes Gate hat es gemerkt.
            err(f'§A4: {_ziel} hat kein <h1> — Kartentitel und Schema-Name lassen sich '
                f'dann gegen nichts pruefen')
            continue
        _h1t = html.unescape(re.sub(r'<[^>]*>', '', _h1.group(1))).strip()
        if _h1t and _h1t not in re.sub(r'\s+', ' ', _ktext):
            err(f'§A1: die Karte zu {_href} auf blog/index.html nennt nicht den Titel der '
                f'Zielseite ("{_h1t[:60]}") — Karte und Seite sind auseinandergelaufen')
# ENDE BLOG-LISTE
# ---------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------
# ABSCHNITTSZAHLEN DES PROBLEM-ARTIKELS. P-13 nennt "Anzahl Abschnitte" ausdruecklich im
# Geltungsbereich, und genau diese Zahl stand nach B5 getippt da: drei Descriptions,
# Article-headline und -description, Breadcrumb-Schema, sichtbarer Breadcrumb, H1,
# Lead und "Kurz gesagt" im Artikel, dazu ItemList-Schema und Karte auf /blog/, der
# Querverweis in huellen-kompatibilitaet und llms.txt. Hier stand "Gemessen: 16 Stellen
# mit der Ursachen-Zahl und 11 mit der Stoerungsbild-Zahl" -- die Zahlen sind entfernt,
# nicht korrigiert: Sie haengen an der Dateimenge UND an der Textbildung, und nach dem
# Umbau von `_text_und_metas` (JSON-LD-Werte dazu) ergaben drei Messungen drei Ergebnisse.
# Wie viele Stellen es sind, zaehlt das Gate selbst; eine getippte Zahl daneben ist genau
# das, was dieses Gate verhindern soll. Der Title traegt KEINE
# Abschnittszahl, die erste Fassung dieses Kommentars hat ihn falsch mitgezaehlt.
# Seit dem 23.12.2026 heissen die weiteren Stoerungsbilder auf der Seite "Sonderfaelle". Fuenf Proben des Pruefers blieben gruen,
# darunter der Regelfall redaktioneller Arbeit: ein h2 zu h3 heruntergestuft, der Abschnitt
# also weg, die Zahlen unveraendert.
# Abgeleitet wird aus der Struktur: Die Ursachen sind als "<h2>1." bis "<h2>N." numeriert,
# die weiteren Stoerungsbilder sind die uebrigen Problem-h2 ohne die drei Abschluss-
# Abschnitte. Beides zusammen deckt jede Formulierung, in der das Repo die Zahlen nennt.
_ART = 'blog/controller-verbindet-nicht/index.html'
_ZW_ART = {'fünf': 5, 'vier': 4, 'drei': 3, 'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9,
           'zwei': 2}
if os.path.exists(_ART):
    # Kommentare entfernen und die Attributnotation normalisieren, BEVOR gezaehlt wird.
    # Ohne das erste blieb ein auskommentierter Stoerungsbild-Abschnitt gruen, waehrend elf
    # Stellen weiter vier nannten; ohne das zweite war `data-rolle='stoerung'` ein
    # Fehlalarm, und einfach gequotete Attribute sind die Notation von 101 Stellen im Repo.
    # Dieser Fix stand schon in Runde 15 im Skript und ist nie gelandet, weil das
    # Batch-Skript vorher an einer Assertion abgebrochen ist -- gemeldet hatte ich ihn
    # trotzdem.
    _ah_roh = open(_ART, encoding='utf-8').read()
    _ah = re.sub(r'<!--.*?-->', ' ', _ah_roh, flags=re.S)
    _ah = re.sub(r"(\w)\s*=\s*'([^']*)'", r'\1="\2"', _ah)
    _ah = re.sub(r'(\w)\s*=\s*"', r'\1="', _ah)
    _h2 = [re.sub(r'<[^>]*>', '', m).strip()
           for m in re.findall(r'<h2[^>]*>.*?</h2>', _ah, re.S)]
    # Die Stoerungsbild-Abschnitte tragen `data-rolle="stoerung"` im Markup. Die erste
    # Fassung zaehlte per AUSSCHLUSS (alle nicht numerierten h2 minus drei Literale) und
    # war damit ein Fehlalarm auf richtigem Inhalt: "Fazit" in "Fazit: Was wirklich hilft"
    # umbenannt oder ein neuer Einleitungsabschnitt erhoehte die Zahl, und das Gate
    # verlangte eine 5, die der Artikel nicht hergibt -- Mechanismus 6 des eigenen
    # Patterns, im eigenen neuen Gate.
    _n_ursachen = len([x for x in _h2 if re.match(r'^\d+\.', x)])
    _n_weitere = len(re.findall(r'<h2[^>]*\bdata-rolle="stoerung"', _ah))
    if _n_ursachen < 2 or _n_weitere < 1:
        err(f'§A1: aus {_ART} lassen sich keine plausiblen Abschnittszahlen ableiten '
            f'({_n_ursachen} numerierte Ursachen, {_n_weitere} weitere) — Struktur der '
            f'h2-Ueberschriften geaendert?')
    else:
        # Die numerierten Ueberschriften muessen 1..N lauten, sonst zaehlt die Ableitung
        # eine Luecke mit.
        _nrn = [int(re.match(r'^(\d+)\.', x).group(1)) for x in _h2 if re.match(r'^\d+\.', x)]
        if _nrn != list(range(1, _n_ursachen + 1)):
            err(f'§A1: die numerierten Abschnitte in {_ART} lauten {_nrn}, erwartet ist '
                f'1 bis {_n_ursachen}')
        _URS = re.compile(r'(\d+|fünf|vier|sechs|sieben|acht|neun|drei|zwei)\s+'
                          r'(?:häufigsten\s+)?Ursachen')
        _WEI = re.compile(r'(\d+|fünf|vier|sechs|sieben|acht|neun|drei|zwei)\s+'
                          r'(?:weitere[nr]?\s+Störungsbilder|Sonderfällen?)')
        _u_treffer = _w_treffer = 0
        for _f in _zu_pruefen:
            # Klartext plus Metas: Die Abschnittszahlen stehen auch in den
            # Descriptions und im Article-Schema, also in Attributen.
            _roh_f = open(_f, encoding='utf-8').read()
            _fh = _text_und_metas(_roh_f)
            _sicht = _klartext(_roh_f)
            for _mu, _soll, _was, _zz in ((_URS, _n_ursachen, 'Ursachen', 'u'),
                                          (_WEI, _n_weitere, 'Sonderfälle', 'w')):
                for _m in _mu.finditer(_fh):
                    # Fuer den Anker zaehlen nur SEITEN: Repoweit gezaehlt deckte eine
                    # Kopie in llms.txt oder einem Generator das Verschwinden von der
                    # Seite. Dieselbe Lehre wie beim Mengensatz- und Pool-Anker.
                    # SICHTBAR muss es sein, nicht bloss ausgeliefert. Runde 20 hat die
                    # Zusage von der Seite genommen und als JSON-LD-Wert hinterlegt: Der
                    # Anker war erfuellt, die Seite zeigte nichts, und §A4 faengt das
                    # nicht (es gibt keine maschinelle Pruefung "Schema-Zeichenkette steht
                    # sichtbar"). Der WERT wird weiter in Metas und JSON-LD geprueft, denn
                    # eine falsche Zahl ist auch dort falsch.
                    if _f in pages and _mu.search(_sicht):
                        if _zz == 'u':
                            _u_treffer += 1
                        else:
                            _w_treffer += 1
                    _r = _m.group(1)
                    _ist = int(_r) if _r.isdigit() else _ZW_ART.get(_r.lower())
                    if _ist is not None and _ist != _soll:
                        err(f'§A1: {_f} nennt "{_m.group(0)}", {_ART} hat {_soll} '
                            f'{_was} (aus den h2-Ueberschriften abgeleitet)')
        if not _u_treffer:
            err(f'§A1: die Zahl der Ursachen steht nirgends mehr sichtbar auf einer '
                f'Seite — sie ist aus {_ART} ableitbar und gehoert dorthin zurueck')
        if not _w_treffer:
            err(f'§A1: die Zahl der Sonderfaelle steht nirgends mehr '
                f'sichtbar auf einer Seite — sie ist aus {_ART} ableitbar')
        # Namensverweise auf Abschnitte muessen auf vorhandene h2 zeigen. Vorher standen
        # hier vier NUMMERN-Verweise ("Punkt 4 oben", "derselbe Punkt wie in Ursache 5"):
        # Der Pruefer hat Ursache 4 und 5 getauscht und korrekt neu numeriert -- das Gate
        # erlaubt Umsortierung ausdruecklich -- und alle vier Verweise zeigten auf den
        # falschen Abschnitt, bei gruenem verify. Ein falscher NAME faellt dem Leser auf,
        # eine falsche Nummer nicht; deshalb stehen jetzt Namen da, und sie werden geprueft.
        # Alle Ueberschriften, nicht nur h2: Der Artikel fuehrt auch h3, und ein Verweis
        # darauf darf nicht rot werden.
        _ueber = {re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', '', m)).strip()
                  for m in re.findall(r'<h[23][^>]*>.*?</h[23]>', _ah, re.S)}
        _ueber = {re.sub(r'^\d+\.\s*', '', t) for t in _ueber} | _ueber
        # "Abschnitten" (Dativ Plural) traf das Muster nicht: Von fuenf Namensverweisen im
        # Artikel waren nur zwei erfasst, und die drei im Fazit blieben ungeprueft -- eine
        # umbenannte Ueberschrift liess sie still auf nichts zeigen.
        # Anfuehrungszeichen: deutsche, englische, gerade und die franzoesischen Guillemets.
        _AUF = r'„|&bdquo;|"|“|»|&raquo;'
        _ZU = r'"|&ldquo;|“|”|«|&laquo;'
        # Aufzaehlungen mitlesen: Das Fazit nennt "Abschnitten" einmal und dann DREI
        # Namen in Folge. Die erste Fassung verlangte das Wort direkt vor jedem
        # Anfuehrungszeichen und erfasste deshalb nur den ersten -- drei von fuenf
        # Verweisen blieben ungeprueft. Gelesen wird deshalb der Satz nach dem Wort und
        # jeder zitierte Name darin.
        _KLAMMER = re.compile(r'(?:' + _AUF + r')([^"„“”»«]{6,70})(?:' + _ZU + r')')
        _refs = []
        _kt_art = _klartext(_ah)
        for _am in re.finditer(r'Abschnitt(?:e|en|es|s)?\s', _kt_art):
            _satz = _kt_art[_am.end():]
            _ende = min((x for x in (_satz.find('. '), _satz.find('\u00b6')) if x >= 0),
                        default=len(_satz))
            _refs += [m.group(1) for m in _KLAMMER.finditer(_satz[:_ende + 1])]
        for _ref in _refs:
            _ref = re.sub(r'\s+', ' ', _ref).strip().rstrip('.,;:')
            # Der Verweis muss eine Ueberschrift GANZ nennen. Die erste Fassung hat
            # beidseitig auf Teilstrings geprueft, womit `Abschnitt "Controller"` und
            # `Abschnitt "Fazit zur Spieleunterstuetzung unter Android"` gruen blieben.
            if _ref not in _ueber:
                err(f'§A1: {_ART} verweist auf einen Abschnitt "{_ref[:50]}", den es so '
                    f'nicht gibt — Ueberschrift umbenannt oder Verweis veraltet (der '
                    f'Verweis muss die Ueberschrift wortgleich nennen)')
# ENDE ABSCHNITTSZAHLEN
# ---------------------------------------------------------------------------------------

# Gegenprobe zur Annahme "kabelgebunden = kein Akku": Eine als kabelgebunden gefuehrte
# Seite, die eine Akkulaufzeit nennt, wird gemeldet. Gesucht wird auf dem Text, in beiden
# Reihenfolgen -- im Bestand stehen sechs Schreibweisen ("40 h Akku", "40h-Akku",
# "12 Stunden Akkulaufzeit"), und drei Vorfassungen sind an der Markup-Form gescheitert.
_EINH = r'(?:h|Std|Stdn|Stunde|Stunden|Min|Minute|Minuten)\.?\b'
_AKKU = (r'(?:Akku|Batterie|Laufzeit)\w*[^<]{0,30}?\d+\s*[-–]?\s*' + _EINH
         + r'|\d+\s*[-–]?\s*' + _EINH + r'[^<]{0,30}?(?:Akku|Batterie|Laufzeit)')
for _p in _ctrl:
    if not (_steck(_p) and not _funk(_p)):
        continue
    _d = (_p.get('detail') or '').strip('/')
    # Beide Kandidatenpfade pruefen, nicht nur den ersten: Eine spaeter ergaenzte
    # produkte/<slug>/-Seite waere sonst von der Gegenprobe ausgenommen.
    _gefunden_eine = False
    for _kand in (f'{_d}/index.html', f"produkte/{_p.get('slug')}/index.html"):
        if not (_kand and os.path.exists(_kand)):
            continue
        _gefunden_eine = True
        _ph = open(_kand, encoding='utf-8').read()
        _pt = re.sub(r'</(?:p|li|td|th|h[1-6]|div)>|<br\s*/?>', ' ¶ ', _ph, flags=re.I)
        _pt = html.unescape(re.sub(r'<[^>]*>', ' ', _pt))
        # Nennt der SATZ ein fremdes Produkt, gehoert die Laufzeit dorthin. Ein Name, der
        # im eigenen Namen steckt ("Kishi V3" in "Kishi V3 Pro"), ist kein Fremdname --
        # sonst sind zwei der elf Seiten komplett blind.
        _eigen = _pfeld(_p, 'name')
        _fremd = [_pfeld(x, 'name') for x in items
                  if x.get('slug') != _p.get('slug') and len(_pfeld(x, 'name')) > 3
                  and _pfeld(x, 'name') not in _eigen]
        for _m in re.finditer(_AKKU, _pt):
            _l = max(_pt.rfind(c, 0, _m.start()) for c in '.!?¶') + 1
            _r = min((x for x in (_pt.find(c, _m.end()) for c in '.!?¶') if x >= 0),
                     default=len(_pt))
            if any(fn in _pt[_l:_r] for fn in _fremd):
                continue
            err(f"§A1: {_p.get('slug')} gilt als kabelgebunden (kein BT/Bluetooth in "
                f"Verb.), aber {_kand} nennt eine Akkulaufzeit. Entweder stimmt die "
                f"Gleichsetzung \"kabelgebunden = ohne Akku\" nicht mehr (dann Zahl und "
                f"Satz im Problem-Artikel pruefen), oder die Laufzeit gehoert zu einem "
                f"Fremdprodukt (dann den Satz umformulieren)")
            break
        # kein break: der zweite Kandidatenpfad wird mitgeprueft
    if not _gefunden_eine:
        err(f"§A1: zu {_p.get('slug')} (kabelgebunden) ist keine Produktseite gefunden "
            f"worden — die Akku-Gegenprobe laeuft fuer dieses Produkt nicht")

# Genannte Lesezeit gegen den tatsaechlichen Textumfang. Die Zahl stand an drei Orten
# getippt (Byline des Artikels, Karte auf /blog/, Karte auf der Startseite) und war am
# 01.10.2026 auf 17 von 19 Seiten zu hoch -- einmal 8 Minuten fuer einen 5-Minuten-Text.
# Ein Artikel hatte drei verschiedene Werte: 3 auf der Startseite, 5 in der eigenen
# Byline, 4 in Wahrheit. Jede Textaenderung macht eine getippte Lesezeit falscher, und
# B5 hat diesen Artikel gerade von 803 auf 1232 Woerter verlaengert (Regel aus
# lesezeit.py). Die erste Fassung dieses Kommentars nannte "272 Woerter" aus einer
# ad-hoc-Zaehlung mit anderem Wortmuster -- dieselbe Sorte unbelegte Zahl, gegen die
# das Gate darunter gebaut ist.
# Die Rechenregel kommt aus lesezeit.py, geteilt mit gen_preisfrage.py und
# sync_lesezeit.py: zwei eigene Formulierungen derselben Regel waeren der Fehler, der
# hier schon dreimal aufgetreten ist.
#
# Abdeckungs-Anker (Pruefer-Befund 01.10.): Die erste Fassung band beide Pruefungen an
# genau ein Markup. Der Pruefer hat sechs Umschreibungen gezeigt, die gruen blieben,
# obwohl die Zahl nachweisbar falsch war: `class="article-byline compact"`,
# `&middot;` statt `·`, "Lesezeit: 9 Min.", "ca. 9 Min. Lesezeit", gedrehte
# Attributreihenfolge in der Karte und eine umbenannte Byline-Klasse. Die letzte ist die
# schwerste, weil sie Byline-Pruefung, Karten-Pruefung UND das Nachziehen in
# sync_lesezeit.py gleichzeitig abschaltet; beide Dateien benutzen dieselben Muster, die
# deshalb seit dem 01.10. in lesezeit.py stehen. In der Nachpruefung kamen zwei weitere
# Loecher dazu: eine Lesezeit in einem title/alt/aria-Attribut, und 20 Zeichen Markup
# zwischen Zahl und Wort. Beide hatten dieselbe Ursache -- das Fenster wurde aus dem
# rohen HTML geschnitten und erst DANACH entTagt.
# Geprueft wird auf dem Text ohne Tags, mit Rueckabbildung auf die Originalposition, und
# verglichen wird die STELLE, nicht die Anzahl: Jedes "Lesezeit" neben einer Zahl oder
# Zeiteinheit muss genau dort stehen, wo eines der beiden Muster seine Zahl liest. Heute
# 41 von 41 (19 Bylines, 19 Karten auf /blog/, 3 auf der Startseite). Attribute,
# Kommentare, CDATA und Skript-Bloecke werden getrennt geprueft, weil sie im Text ohne
# Tags nicht vorkommen.
# Bewusste Einschraenkung: Eine Lesezeit im Fliesstext wird rot, auch wenn sie stimmt.
# Sie gehoert in Byline oder Karte, weil nur dort jemand nachrechnet.
# Beide Muster kommen aus lesezeit.py, geteilt mit sync_lesezeit.py.
_BYLINE, _KARTE_LZ = _lz_BYLINE, _lz_KARTE
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if 'Lesezeit' not in _h:
        continue
    # Eine Lesezeit gehoert in den sichtbaren Text. Steht sie woanders, sieht sie kein
    # Leser, behauptet aber trotzdem etwas.
    # Erste Fassung: vier Attributnamen aufgezaehlt (title/alt/aria-label/content) --
    # data-hinweis, placeholder und summary blieben gruen. Zweite Fassung: alle Namen,
    # aber nur doppelte Anfuehrungszeichen -- `title='9 Min. Lesezeit'` blieb gruen. Das
    # war zweimal dieselbe Form: eine Liste. Jetzt gilt es fuer jede Notation, und die
    # Nicht-Text-Orte sind nach Art getrennt, weil die Meldung sonst die falsche Ursache
    # nennt (ein JS-String wurde als Attribut gemeldet).
    for _bl in re.finditer(r'<(script|style)\b[^>]*>((?:(?!</\1>).)*?Lesezeit(?:(?!</\1>).)*?)</\1>',
                           _h, re.S):
        err(f'§A1: {_f} nennt eine Lesezeit in einem <{_bl.group(1)}>-Block — dort '
            f'rechnet sie kein Gate nach')
    _ohne_bl = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', ' ', _h, flags=re.S)
    for _am in re.finditer(r'[\w-]+\s*=\s*(?:"([^"]*Lesezeit[^"]*)"'
                           r"|'([^']*Lesezeit[^']*)'"
                           r'|([^\s"\'>]*Lesezeit[^\s>]*))', _ohne_bl):
        _wert = next(g for g in _am.groups() if g is not None)
        err(f'§A1: {_f} nennt eine Lesezeit in einem Attribut ("{_wert[:60]}") — '
            f'dort sieht sie kein Leser und kein Gate rechnet sie nach')
    for _cm in re.finditer(r'<!(?:--((?:(?!-->).)*?Lesezeit(?:(?!-->).)*?)--'
                           r'|\[CDATA\[((?:(?!\]\]>).)*?Lesezeit(?:(?!\]\]>).)*?)\]\])>',
                           _h, re.S):
        _wert = next(g for g in _cm.groups() if g is not None)
        err(f'§A1: {_f} nennt eine Lesezeit in einem Kommentar- oder CDATA-Abschnitt '
            f'("{_wert.strip()[:60]}") — sie altert dort ungeprueft')
    # Abdeckung POSITIONSGENAU. Die zweite Fassung verglich nur die ANZAHL der Anspruechte
    # mit der Anzahl der Treffer, und der Pruefer hat gezeigt, dass sich ein Fehlen und
    # ein Zuviel aufheben: Eine Karte auf "neunundneunzig Min. Lesezeit" geaendert senkt
    # beide Zahlen um eins, die Differenz bleibt null, und eine frei erfundene Lesezeit
    # stand gruen auf der Seite. Jetzt wird jeder einzelne Anspruch danach gefragt, ob er
    # in einem Treffer LIEGT.
    # Der Text wird dafuer einmal ohne Tags gebildet, mit Rueckabbildung auf die
    # Originalposition: Damit ist der Abstand zwischen Zahl und Wort der Abstand im Text
    # (200 Zeichen Markup dazwischen schieben die Zahl nicht mehr weg), und die Position
    # bleibt trotzdem pruefbar.
    # Nebenbei wird mitgezaehlt, ob ein Zeichen INNERHALB eines Kastens liegt, in den die
    # Lesezeit gehoert (article-meta in der Karte, article-byline im Artikel). Das steuert
    # nur die URSACHE in der Meldung, nicht ihr Auftreten: Der Fehler wird so oder so
    # gemeldet. Noetig, weil die Meldung bei Inline-Markup in einer Karte vorher
    # "gehoert in eine Artikel-Karte" sagte, waehrend die Zahl genau dort stand -- eine
    # richtige Meldung mit falscher Ursache schickt den Leser in die falsche Richtung,
    # und das ist an diesem Projekt schon mehrfach passiert (sync_footer als Ursache der
    # abgeschnittenen STATUS, "filtert nicht" bei nur anderem Parameternamen).
    _VOID_LZ = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'area', 'col',
                'embed', 'param', 'track', 'wbr', 'base'}
    _klar, _pos, _inbox = [], [], []
    _tiefe, _box_tiefe = 0, None
    for _tm in re.finditer(r'<[^>]*>|[^<]+', _h):
        _roh_t = _tm.group(0)
        if _roh_t.startswith('<'):
            _tn = re.match(r'</?\s*([a-zA-Z][\w-]*)', _roh_t)
            if not _tn or _roh_t.startswith('<!'):
                continue
            _name = _tn.group(1).lower()
            if _roh_t.startswith('</'):
                if _box_tiefe is not None and _tiefe <= _box_tiefe:
                    _box_tiefe = None
                _tiefe = max(0, _tiefe - 1)
            elif _name not in _VOID_LZ and not _roh_t.rstrip().endswith('/>'):
                _tiefe += 1
                if _box_tiefe is None and re.search(
                        r'class="[^"]*\b(?:article-meta|article-byline)\b', _roh_t):
                    _box_tiefe = _tiefe
            continue
        for _k, _ch in enumerate(_roh_t):
            _klar.append(_ch)
            _pos.append(_tm.start() + _k)
            _inbox.append(_box_tiefe is not None)
    _lz_text = ''.join(_klar)
    # S-3 (vierte Pruefung): Die erste positionsgenaue Fassung nahm den ganzen
    # Match-SPAN als abgedeckt. Weil `.*?` in BYLINE bis zum ersten "· Zahl Min.
    # Lesezeit" laeuft, lag eine davor eingefuegte zweite, falsche Lesezeit INNERHALB
    # des Spans und galt damit als geprueft -- "99 Min. Lesezeit, gerundet · 6 Min.
    # Lesezeit" stand gruen und sichtbar auf der Seite. Dasselbe im Karten-Excerpt.
    # Abgedeckt ist deshalb genau die Stelle, die das Muster als Zahl liest: Gruppe 3
    # ist bei beiden Mustern "\s*Min. Lesezeit".
    _erlaubt = {m.start(3) + m.group(3).index('Lesezeit')
                for m in list(_BYLINE.finditer(_h)) + list(_KARTE_LZ.finditer(_h))}
    for _m in re.finditer(r'Lesezeit', _lz_text):
        # Anspruch liegt vor, wenn eine Zahl ODER eine Zeiteinheit in Reichweite steht.
        # Nur auf Ziffern zu pruefen war ein Loch: "neunundneunzig Min. Lesezeit" in einer
        # Karte blieb gruen, weil weder das Karten-Muster (\d+) noch der Anspruch-Test
        # zugriffen. Eine ausgeschriebene Zahl behauptet dasselbe.
        _fenster = _lz_text[max(0, _m.start() - 35):_m.end() + 35]
        if not re.search(r'\d|\bMin\b|\bMinute', _fenster):
            continue  # ohne Zahl und ohne Zeiteinheit ist es das Wort, keine Angabe
        if _pos[_m.start()] not in _erlaubt:
            _umfeld = re.sub(r'\s+', ' ', _lz_text[max(0, _m.start() - 40):_m.end() + 14])
            if _inbox[_m.start()]:
                # Die Zahl steht am richtigen Ort, nur liest das Muster sie nicht mehr.
                _grund = ('Sie steht in einem article-meta- oder article-byline-Kasten, '
                          'also am richtigen Ort — aber das Muster in scripts/lesezeit.py '
                          'liest sie dort nicht mehr. Typische Ursache ist Markup zwischen '
                          'Kasten und Zahl (<strong>6</strong>, ein Kommentar, ein span). '
                          'Entweder das Markup entfernen oder BYLINE/KARTE in '
                          'scripts/lesezeit.py mitziehen')
            else:
                _grund = ('Sie gehoert in die Byline oder in eine Artikel-Karte, denn nur '
                          'dort rechnet sie jemand nach. Hier steht sie ausserhalb beider '
                          'Kaesten, also im Fliesstext: dann verschieben')
            err(f'§A1: {_f} nennt eine Lesezeit, die kein Gate-Muster erfasst '
                f'("...{_umfeld.strip()}..."). {_grund} — eine getippte Lesezeit altert '
                f'ungeprueft, genau das war der Zustand vor dem 01.10.')
# Typografie der Anfuehrungszeichen im sichtbaren Text. Der achtzehnte Pruefbericht hat
# zwei Stellen gefunden, die mit „ oeffnen und mit geradem " schliessen -- beide in Text,
# den dieses Paket neu geschrieben hat, beide sichtbar auf der Seite. Grün blieben sie,
# weil das Namensverweis-Gate das gerade Zeichen absichtlich zulaesst (es soll den Verweis
# FINDEN, auch bei schiefer Typografie). Die Typografie braucht also ihre eigene Pruefung.
# Repoweit gemessen: 2 Treffer, beide aus diesem Paket. Der Bestand ist sauber, das Gate
# kann deshalb scharf stehen.
# Metas und JSON-LD gehoeren dazu: Runde 19 hat gezeigt, dass `„Klick&quot;` in einer
# Meta-Description gruen blieb, waehrend dieselbe Form im sichtbaren Text rot wird. Die
# Description ist ausgelieferter Text wie jeder andere. Bestand vorher gemessen: 0 Treffer,
# das Gate kann also sofort beidseitig scharf stehen.
for _f in pages:
    for _qm in re.finditer(r'„[^„“"»«]{1,90}"',
                           _text_und_metas(open(_f, encoding='utf-8').read())):
        err(f'§: {_f} schliesst ein mit „ geoeffnetes Zitat mit geradem " statt mit “ '
            f'("{_qm.group(0)[:60]}")')

_lz_soll = {}
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _soll = _lesezeit_minuten(_h)
    _pfad = '/' + os.path.dirname(_f.replace(os.sep, '/')) + '/'
    # finditer, nicht search: Die zweite Fassung prueefte nur die ERSTE Byline je Seite,
    # eine zweite mit "99 Min. Lesezeit" blieb gruen.
    for _bm in _BYLINE.finditer(_h):
        _lz_soll[_pfad] = _soll
        if _soll is None:
            # Ohne <main> liefert lesezeit.minuten() None. Die erste Fassung uebersprang
            # das still (`if _soll is not None`), womit eine Seite ohne <main> in Byline
            # UND Karte frei erfundene Zahlen tragen durfte, beide gruen.
            err(f'§A1: {_f} nennt eine Lesezeit, hat aber kein <main>-Element — damit '
                f'laesst sich kein Artikeltext bestimmen und die Zahl ist ungeprueft')
            continue
        if int(_bm.group(2)) != _soll:
            err(f'§A1: {_f} nennt {_bm.group(2)} Min. Lesezeit, der Artikeltext ergibt '
                f'{_soll} (scripts/sync_lesezeit.py zieht nach)')
# Jede Karte muss dasselbe sagen wie die Seite, auf die sie zeigt. Ein unbekanntes Ziel
# ist dabei selbst ein Fehler: Die zweite Fassung uebersprang es stumm (`_soll is None`),
# womit eine Karte auf einen Artikel ohne Byline frei erfinden durfte, was sie wollte --
# und `sync_lesezeit.py` meldete dazu "0 unerfasst", weil mit der Zahl auch das Wort
# verschwand.
for _f in pages:
    for _m in _KARTE_LZ.finditer(open(_f, encoding='utf-8').read()):
        if _m.group(1) not in _lz_soll:
            err(f'§A1: {_f} nennt fuer {_m.group(1)} eine Lesezeit, aber dort findet '
                f'das Byline-Muster keine — entweder fehlt sie, oder ihr Markup bzw. '
                f'ihre Formulierung wurde geaendert (dann steht sie da, ist aber '
                f'ungeprueft). Wiederherstellen oder die Angabe aus der Karte nehmen')
            continue
        _soll = _lz_soll[_m.group(1)]
        if _soll is None:
            continue  # bereits bei der Byline gemeldet
        if int(_m.group(2)) != _soll:
            err(f'§A1: {_f} nennt fuer {_m.group(1)} {_m.group(2)} Min. Lesezeit, '
                f'die Seite selbst ergibt {_soll}')

# Anwesenheits-Anker (M-2/G-2 der vierten Pruefung). Der ganze Block haengt am Wort
# "Lesezeit": Wurde es in Byline UND Karte konsistent zu "Lesedauer" umbenannt oder die
# Angabe ganz entfernt, blieb alles gruen, und sync_lesezeit.py meldete "18 Artikel,
# 0 unerfasst", also wieder seinen Blindfleck als Erfolg. Ein Gate, das nur prueft was da
# ist, merkt nicht, dass etwas fehlt. Jeder Blog-Artikel traegt deshalb genau eine
# gegatete Lesezeit in seiner Byline.
# Redirect-Stubs sind keine Artikel: Sie tragen noindex plus meta-refresh, haben kein
# <main> und keine Byline. Die erste Fassung hielt jede Seite unter blog/ fuer einen
# Artikel, womit ein Stub dort zwei Fehlalarme ausgeloest haette (keine Byline, keine
# Karte). Im Repo liegen 16 solche Stubs, bisher keiner unter blog/.
def _ist_stub(_pfad):
    _t = open(_pfad, encoding='utf-8').read()
    return 'http-equiv="refresh"' in _t
_blog_artikel = sorted(f for f in pages
                       if re.match(r'blog/[^/]+/index\.html$', f.replace(os.sep, '/'))
                       and not _ist_stub(f))
for _f in _blog_artikel:
    _n = len(_BYLINE.findall(open(_f, encoding='utf-8').read()))
    if _n != 1:
        err(f'§A1: {_f} hat {_n} gegatete Lesezeit-Angaben in der Byline, erwartet ist '
            f'genau eine — entfernt, umformuliert oder doppelt gesetzt')
# Dasselbe fuer die 22 Artikel-Karten. Zwei Fassungen vorher: Die erste deckte nur die
# 19 Bylines, also die Haelfte der Stellen. Die zweite haengte an einem Regex ueber
# `<a href=... class="...article-card...">` und war damit an eine Schreibweise gebunden --
# `class` vor `href`, einfache Anfuehrungszeichen, ein Zeilenumbruch nach `<a` oder die
# Karte als `<div>` mit innerem `<a>` schalteten sie ab, waehrend eine falsche Lesezeit
# sichtbar auf der Seite stand. Genau die Lehre, die dieser Anker durchsetzen soll, an ihm
# selbst vorbeigegangen.
# Jetzt wird GEPARST (lesezeit.karten, html.parser): Attribute als Attribute, Tiefe
# gezaehlt. Geprueft wird zweierlei -- jede geparste Karte traegt eine Lesezeit, UND das
# Muster, mit dem sync_lesezeit.py sie pflegt, findet sie auch. Letzteres ist der Punkt,
# an dem eine Umformatierung auffaellt, bevor sie die Pflege still beendet.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _geparst = _lz_karten(_h)
    for _href, _text in _geparst:
        if not _href or not _href.startswith('/blog/'):
            continue
        if not re.search(r'\d+\s*Min\. Lesezeit', _text):
            err(f'§A1: die Artikel-Karte fuer {_href} in {_f} traegt keine Lesezeit — '
                f'Label entfernt oder umformuliert, damit zeigt die Liste eine Zahl, '
                f'die niemand nachrechnet, oder gar keine')
    _blog_karten = [k for k in _geparst if (k[0] or '').startswith('/blog/')]
    _gepflegt = len(_KARTE_LZ.findall(_h))
    if len(_blog_karten) != _gepflegt:
        err(f'§A1: {_f} hat {len(_blog_karten)} Artikel-Karten, aber '
            f'scripts/sync_lesezeit.py findet nur {_gepflegt} davon — das Markup wurde '
            f'so umformatiert, dass der Sync die Lesezeit dort nicht mehr nachzieht')

# Soll-Anzahl der Karten (G-4): Eine ganze Karte konnte aus /blog/ verschwinden, ohne dass
# etwas rot wurde. Jeder Blog-Artikel gehoert genau einmal in die Blog-Liste.
if 'blog/index.html' in pages:
    _bh = open('blog/index.html', encoding='utf-8').read()
    _gelistet = [k[0] for k in _lz_karten(_bh) if (k[0] or '').startswith('/blog/')]
    for _f in _blog_artikel:
        _pf = '/' + os.path.dirname(_f.replace(os.sep, '/')) + '/'
        if _gelistet.count(_pf) != 1:
            err(f'§A1: {_pf} steht {_gelistet.count(_pf)}x als Karte auf /blog/, '
                f'erwartet ist genau einmal')

# Doppelte Schema-Bloecke (§A4). Ein nicht-idempotenter Generator haengt bei jedem Lauf
# an: am 30.09. standen nach einem zweiten `gen_hubs.py`-Lauf ItemList, BreadcrumbList UND
# FAQPage doppelt auf allen drei Haupt-Hubs. verify hat die Bloecke bis dahin nur GEZAEHLT
# und blieb gruen — eine doppelte FAQPage auf einer URL ist ein Rich-Results-Risiko.
# Geprueft wird der @type, nicht der Bytevergleich: zwei ItemLists mit verschiedenen
# Eintraegen waeren genauso falsch wie zwei identische.
_EINMALIG = {'ItemList', 'BreadcrumbList', 'FAQPage', 'Product', 'WebSite', 'Organization'}
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _typen = []
    for _sm in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', _h, re.S):
        try:
            _d = json.loads(_sm.group(1))
        except Exception:
            continue
        for _obj in (_d.get('@graph', [_d]) if isinstance(_d, dict) else _d):
            for _t in _typen_von(_obj):
                if _t in _EINMALIG:
                    _typen.append(_t)
    # Product darf mehrfach vorkommen (Vergleichsseiten fuehren zwei Produkte).
    for _t in set(_typen) - {'Product'}:
        if _typen.count(_t) > 1:
            err(f"§A4: {_f} traegt {_typen.count(_t)}x {_t} — doppelte Schema-Bloecke auf "
                f"einer URL sind ein Rich-Results-Risiko (nicht-idempotenter Generator?)")

# Statischer Pflicht-Footer (§A2/§C2), zeichengleich gegen scripts/sync_footer.py.
# Bis 01.10.2026 pruefte das Gate darunter nur die ANWESENHEIT von Impressum-Link,
# Datenschutz-Link und Transparenz-Hinweis. Der Text selbst lag als Literal an vier Orten
# (drei Generatoren und 111 HTML-Dateien) und haette dort beliebig auseinanderlaufen
# koennen -- genau die Lage, die der Header vor sync_header.py hatte, und genau das
# Muster, nach dem an einem einzigen Tag dreimal zwei Kopien derselben Regel gedriftet
# sind. Quelle ist jetzt buildFooter() in main.js. Ob die Fassung mit JavaScript dasselbe
# sagt, prueft das Gate "Mit und ohne JavaScript dasselbe" weiter unten.
# Ausgenommen sind Weiterleitungen, erkannt am <meta>-Tag (hublinks.stub_art). Bis zum
# 22.12.2026 reichte dafuer die ZEICHENFOLGE http-equiv="refresh": Eine echte Seite, die sie
# als Beispiel im Text traegt, haette ihre Fusszeile verlieren koennen, ohne dass es auffiel.
try:
    import sync_footer as _sf
    _SOLL_FOOTER = _sf.footer_html(*_sf.aus_mainjs())
# SystemExit gehoert dazu: sync_footer.py bricht bei einer Vorlage, die es nicht sicher
# uebersetzen kann, mit `raise SystemExit` ab. `except Exception` faengt das nicht, verify
# endete dann mit der Meldung des Sync-Skripts statt mit seiner eigenen Fehlerliste.
except (Exception, SystemExit) as _e:
    _SOLL_FOOTER = None
    err(f"§C2: Pflicht-Footer nicht ableitbar ({type(_e).__name__}: {_e}) — ohne die "
        f"Quelle in main.js laesst er sich nicht pruefen")
if _SOLL_FOOTER:
    for _f in pages:
        _h = open(_f, encoding='utf-8').read()
        if _stub_art(_h) == 'weiterleitung':
            continue
        _m = re.search(r'<footer[^>]*id="site-footer"[^>]*>(.*?)</footer>', _h, re.S)
        if not _m:
            err(f"§C2: {_f} hat kein site-footer-Element — ohne JavaScript keine "
                f"Pflichtangaben (python3 scripts/sync_footer.py)")
        elif _m.group(1) != _SOLL_FOOTER:
            err(f"§C2: {_f} weicht im site-footer von scripts/sync_footer.py ab — "
                f"'python3 scripts/sync_footer.py' laufen lassen; steht die Abweichung "
                f"absichtlich dort, gehoert sie in buildFooter() in main.js")

# Statische Hauptnavigation (§A2). Bis 30.09.2026 stand auf allen 109 Seiten nur
# <header id="site-header"></header>: ohne JavaScript hatte KEINE Seite eine Navigation,
# die zehn wichtigsten internen Links der Domain existierten fuer jeden nicht-JS-Crawler
# nicht. Gleiche Bauart wie die Footer-Luecke, eine Ebene hoeher und mit mehr SEO-Gewicht.
# Quelle der Linkliste bleibt das nav-Array in main.js; scripts/sync_header.py leitet das
# statische Markup daraus ab.
# Geprueft wird ZEICHENGLEICH gegen den Generator, nicht nur an den hrefs. Die erste
# Fassung verglich nur href="...": ein Nav-Label liess sich durch beliebigen Text
# ersetzen und der Trust-Strip ("Unabhaengig & herstellerneutral", "42 Modelle im
# Sortiment", "Datenstand September 2026") stand auf 109 Seiten voellig ungeprueft.
# Ein FEHLENDES header-Element fiel ebenfalls nicht auf, nur ein leeres. Weiterleitungen
# sind ausgenommen wie beim Footer-Gate.
try:
    sys.path.insert(0, 'scripts')
    import sync_header as _sh
    _SOLL_HEADER = _sh.header_html(_sh.nav_aus_mainjs(), _sh.trust_aus_mainjs())
except (Exception, SystemExit) as _e:        # SystemExit: siehe Fusszeile weiter oben
    _SOLL_HEADER = None
    err(f"§A2: statischer Header nicht ableitbar ({type(_e).__name__}: {_e}) — ohne die "
        f"Quelle in main.js laesst sich die Navigation nicht pruefen")
if _SOLL_HEADER:
    for _f in pages:
        _h = open(_f, encoding='utf-8').read()
        if _stub_art(_h) == 'weiterleitung':
            continue
        _m = re.search(r'<header[^>]*id="site-header"[^>]*>(.*?)</header>', _h, re.S)
        if not _m:
            err(f"§A2: {_f} hat gar kein site-header-Element — ohne JavaScript keine "
                f"Navigation (python3 scripts/sync_header.py)")
            continue
        if not _m.group(1).strip():
            err(f"§A2: {_f} hat einen leeren site-header — ohne JavaScript keine "
                f"Navigation (python3 scripts/sync_header.py)")
        elif _m.group(1) != _SOLL_HEADER:
            err(f"§A2: {_f} weicht im site-header von scripts/sync_header.py ab — "
                f"'python3 scripts/sync_header.py' laufen lassen; steht die Abweichung "
                f"absichtlich dort, gehoert sie ins nav-Array in main.js")

# Ziele in Kopf- und Fusszeile (§B5, 21.12.2026). Was dort steht, steht in jeder Seite.
# Zeigt ein solcher Link auf eine Weiterleitung oder eine noindex-Seite, steht derselbe
# tote Verweis auf der ganzen Domain, und die allgemeine Linkpruefung merkt es nicht: Sie
# fragt nur, ob es die Datei gibt, und die gibt es (nachgestellt mit /marken/ipega/, einer
# "Seite umgezogen"-Seite: verify blieb gruen).
#
# VIERTE FASSUNG (22.12.2026). Drei Prueflaeufe haben drei Fassungen widerlegt, und jedes
# Mal am selben Punkt: Das Gate musste eine falsche Form KENNEN, um sie abzulehnen (erst
# Schreibweisen des Tags, dann der Adresse, dann des Hosts). Jetzt gelten zwei Regeln, die
# das Richtige verlangen:
#   1. Ein Verweis hat eine von vier Formen (_verweis_form, die Liste steht dort).
#   2. Was main.js in Kopf- und Fusszeile schreibt, ist dasselbe wie die statische Fassung,
#      Verweis fuer Verweis und im uebrigen Text. Dafuer wird main.js ausgefuehrt (naechstes
#      Gate), nicht gelesen.
# Von den Verweisen der Form `seite` wird dann geprueft, ob das Ziel existiert, ausgeliefert
# wird und keine Weiterleitung und keine noindex-Seite ist.
#
# Gemessen ist das mit den Gegenproben zum Protokoll vom 21.12.2026, jede einzeln mit
# Fehlerzahl im Anhang (brain/05-protokoll/2026-12-21-site-statischer-fuss-proben.md).
# WAS DIESES GATE NICHT KANN:
#   - Fremde Ziele prueft es nicht. Eine Adresse, die erst ein anderer Server auf uns
#     umleitet (github.io, ein URL-Kuerzer), laeuft als `fremd` durch.
#   - Es prueft <a> und <area>. <form action>, <link href> und Knoepfe mit onclick nicht.
#   - Ob es zu einem #anker die id gibt, prueft es nicht.
#   - Eine Weiterleitung per JavaScript auf der Zielseite sieht es nicht, noindex nur an
#     den <meta>-Tags, die hublinks.ist_stub liest (nicht: robots.txt, HTTP-Kopf,
#     unavailable_after).
#   - Es liest mit html.parser. Ein Browser liest kaputtes Markup anders, und Python 3.12
#     (CI) anders als 3.14. Dagegen steht die Gegenzaehlung; machen Parser und Zaehlung
#     denselben Fehler, merkt es niemand. Den einen bekannten Fall (<!-->) verbietet
#     _lies_chrome.
#   - Ueberstreng, in die sichere Richtung: `<a ` in einem Attributwert bringt die
#     Gegenzaehlung zum Anschlagen, ein Verzeichnis mit Punkt im Namen gilt ohne
#     Schluss-Schraegstrich als Datei.
from html import unescape as _entities_aufloesen

# Die Ausschlussliste ist oben gelesen, wo `pages` entsteht. Verstanden wird genau ein
# rsync-Aufruf aus -a, --exclude mit einem Namen und den zwei Ordnern. Alles andere
# (--exclude-from, --filter, --include …) koennte eine Seite weglassen, ohne dass es hier
# auffaellt. Was deploy.yml danach aus _site/ entfernt (eine andere Zeile, ein anderer
# Schritt), sieht es nicht.
_rsync = re.findall(r'(?m)^(?![ \t]*(?:-[ \t]+)?name:).*?\brsync\b((?:.*\\\n)*.*)$', _deploy_yml)
_rsync_rest = [_t for _b in _rsync for _t in re.sub(
    r"""--exclude[ =]+(?:'[^']+'|"[^"]+"|[^\s'"\\]+)""", ' ', _b).replace('\\\n', ' ').split()]
if _nicht_ausgeliefert and (len(_rsync) != 1 or sorted(_rsync_rest) != ['-a', './', '_site/']):
    err(f"§B5: der rsync-Aufruf in deploy.yml hat eine andere Form, als dieses Gate lesen kann "
        f"({len(_rsync)} Aufrufe, neben --exclude: {' '.join(_rsync_rest)[:80]}) — ob eine Seite "
        f"ausgeliefert wird, ist damit ungeprueft")
if not _nicht_ausgeliefert:
    err("§B5: die Ausschlussliste des Deploys (.github/workflows/deploy.yml, rsync "
        "--exclude) ist nicht lesbar — ob ein Ziel in Kopf- oder Fusszeile "
        "ueberhaupt ausgeliefert wird, ist damit ungeprueft")
for _muster in sorted(_nicht_ausgeliefert):
    if not re.fullmatch(r'[\w.-]+', _muster):
        err(f"§B5: deploy.yml schliesst \"{_muster}\" aus, das ist kein einfacher "
            f"Name. Dieses Gate vergleicht nur einfache Namen; ob ein Ziel in Kopf- "
            f"oder Fusszeile darunter faellt, ist damit ungeprueft")


def _pruefe_chrome_link(_wo, _quelle, _href, _text, _n_href, _geschlossen):
    """Ein Verweis aus Kopf- oder Fusszeile gegen die Regel oben."""
    _name = f'"{_text}"' if _text else 'ohne Text'
    if _n_href > 1:
        err(f"§B5: die {_wo} fuehrt einen Link mit {_n_href} href-Attributen ({_name}) — "
            f"der Browser nimmt das erste, ein Leser des Quelltexts vielleicht das "
            f"letzte. Eines streichen, {_quelle}")
    if not _geschlossen:
        err(f"§B5: die {_wo} fuehrt ein <a>, das nicht geschlossen wird ({_name}) — "
            f"alles dahinter haengt am selben Link. </a> setzen, {_quelle}")
    if _href is None:
        err(f"§B5: die {_wo} fuehrt ein <a> ohne href ({_name})")
        return
    _form, _z = _verweis_form(_href)
    if _form is None:
        err(f"§B5: die {_wo} verlinkt \"{_href}\" ({_name}). Erlaubt sind dort nur vier "
            f"Formen: eine eigene Seite als /pfad/ (oder eine Datei als /datei.xml), "
            f"#anker, mailto: oder tel:, und https:// mit einer fremden Domain in "
            f"Kleinbuchstaben. Ein Link ohne Ziel (leer, #, javascript:) und die eigene "
            f"Domain ausgeschrieben gehoeren nicht dazu. So schreiben, {_quelle}")
        return
    if _form != 'seite':
        return
    _letztes = _z.rsplit('/', 1)[-1]
    if '.' in _letztes:
        # Eine Datei (sitemap.xml, 404.html), keine Seitenadresse.
        _datei = _z.lstrip('/')
        if _letztes == 'index.html':
            err(f"§B5: die {_wo} verlinkt {_href} ({_name}), also die Datei statt der "
                f"Adresse der Seite. Ohne index.html verlinken, {_quelle}")
        elif not _datei_genau(_datei):
            err(f"§B5: die {_wo} verlinkt {_href} ({_name}), die Datei gibt es nicht — "
                f"der Verweis steht in jeder Seite")
        elif not _ausgeliefert(_datei):
            err(f"§B5: die {_wo} verlinkt {_href} ({_name}). Die Datei liegt im Repo, "
                f"wird aber nicht ausgeliefert (deploy.yml schliesst sie aus) — live "
                f"waere das ein 404 auf jeder Seite")
        elif _datei.endswith(('.html', '.htm')) and \
                _ist_stub_quelle(open(_datei, encoding='utf-8').read()):
            err(f"§B5: die {_wo} verlinkt {_href} ({_name}), das ist eine Weiterleitung "
                f"oder eine noindex-Seite — der Verweis steht in jeder Seite. Ziel "
                f"aendern oder die Zeile streichen, {_quelle}")
        return
    _zf = _url_zu_datei.get(_z if _z.endswith('/') else _z + '/')
    if _zf is None and _datei_genau(_z.strip('/') + '/index.html'):
        err(f"§B5: die {_wo} verlinkt {_href} ({_name}). Die Seite liegt im Repo, wird aber "
            f"nicht ausgeliefert (deploy.yml schliesst sie aus) — live waere das ein 404 auf "
            f"jeder Seite")
    elif _zf is None:
        err(f"§B5: die {_wo} verlinkt {_href} ({_name}), die Seite gibt es nicht — "
            f"der Verweis steht in jeder Seite")
    elif _ist_stub_quelle(open(_zf, encoding='utf-8').read()):
        err(f"§B5: die {_wo} verlinkt {_href} ({_name}), das ist eine Weiterleitung "
            f"oder eine noindex-Seite — der Verweis steht in jeder Seite und fuehrt "
            f"Leser wie Crawler ins Leere. Ziel auf die echte Seite aendern oder die "
            f"Zeile streichen, {_quelle}")
    elif not _z.endswith('/'):
        err(f"§B5: die {_wo} verlinkt {_href} ({_name}) ohne Schluss-Schraegstrich — "
            f"der Server leitet dann auf jeder Seite erst um. Mit / am Ende "
            f"schreiben, {_quelle}")


def _lies_chrome(_markup):
    """(gelesene Links oder None, Befunde) zu einem Markup von Kopf- oder Fusszeile.

    Ein Befund ist (Art, Text) mit zwei Platzhaltern: wo er steht und wo man ihn aendert.
    """
    _bef = []
    if '\u2014' in _entities_aufloesen(_markup):
        _bef.append(('strich', '§D: die {} enthaelt einen Gedankenstrich (—, auch als '
                     '&mdash; oder &#8212;). Der Satz steht in jeder Seite; Komma, Punkt '
                     'oder Doppelpunkt setzen, {}'))
    if re.search(r'<!--?-?>', _markup):
        _bef.append(('kommentar', '§B5: die {} enthaelt einen Kommentar, der sofort wieder '
                     'schliesst (<!--> oder <!--->). Browser und html.parser lesen das Folgende '
                     'verschieden. Als <!-- Text --> schreiben oder streichen, {}'))
    _cl, _cl_fehler = _lies_links(_markup)
    if _cl is None:
        return None, _bef + [('lesbar', '§B5: die {} laesst sich nicht als HTML lesen ('
                              + re.sub(r'[{}]', ' ', _cl_fehler)
                              + ') — ihre Verweise sind damit ungeprueft. Suchen {}')]
    _n_tags = len(re.findall(r'<(?:a|area)(?=[\s>/])',
                             re.sub(r'<!--.*?-->', ' ', _markup, flags=re.S), re.I))
    if _n_tags != len(_cl.links):
        _bef.append(('zahl', f'§B5: die {{}} traegt {_n_tags} <a>-Tags, gelesen wurden '
                     f'{len(_cl.links)} Links — der Parser sieht das Markup anders als es '
                     f'dasteht, und was er nicht sieht, prueft hier niemand. Suchen {{}}'))
    return _cl, _bef


_CHROME = (('Kopfzeile', _SOLL_HEADER, 'im nav-Array bzw. in buildHeader() in main.js'),
           ('Fusszeile', _SOLL_FOOTER, 'in buildFooter() in main.js'))
_chrome_statisch, _chrome_befunde = {}, {}
for _wo, _markup, _quelle in _CHROME:
    if not _markup:
        continue
    _cl, _chrome_befunde[_wo] = _lies_chrome(_markup)
    for _art, _b in _chrome_befunde[_wo]:
        err(_b.format(_wo, _quelle))
    if _cl is None:
        continue
    _chrome_statisch[_wo] = _cl
    for _href, _text, _n_href, _zu in _cl.links:
        _pruefe_chrome_link(_wo, _quelle, _href, _text, _n_href, _zu)

# Mit und ohne JavaScript dasselbe (§A2, 22.12.2026). main.js ersetzt Kopf- und Fusszeile
# beim Laden durch seine eigene Fassung. sync_header.py und sync_footer.py leiten die
# statische aus dem Quelltext ab, und ob sie ihn richtig gelesen haben, hat bis zur dritten
# Fassung niemand gemessen, nur begruendet. Der dritte Prueflauf fand vier Wege, auf denen
# alle Gates gruen blieben und im Browser etwas anderes stand (eine auskommentierte Kopie
# der Funktion, Markup in einem label, \/ im href, ein Vergleich mit < in der Vorlage).
# Jetzt fuehrt scripts/kopf_fuss_probe.js das Skript aus, fuer die Adresse jeder Seite, und
# verglichen wird das Ergebnis: die Verweise in ihrer Reihenfolge (Ziel und Text) und der
# Text drumherum, ohne Leerraum.
# Nur mit JavaScript duerfen genau zwei Verweise da sein, je einer:
_NUR_MIT_JS = {'Kopfzeile': ('/blog/', 'Blog'),                  # der Blog-Knopf
               'Fusszeile': ('#', 'Cookie-Einstellungen')}       # oeffnet den Dialog
# Der Blog-Knopf steht nicht in der statischen Fassung; ob sein Ziel taugt, wird hier geprueft.
_pruefe_chrome_link('Kopfzeile', 'in buildHeader() in main.js', *_NUR_MIT_JS['Kopfzeile'],
                    1, True)
# WAS DIESER VERGLEICH NICHT KANN:
#   - Die Probe ist kein Browser. Was sie nicht nachstellt, steht in ihrem Kopf (Fristen,
#     spaet angemeldete Horcher, document.body, die Suche im Dokument). Deshalb gilt unten
#     zusaetzlich die Regel _ANFASSER.
#   - Er kennt einen Zustand: keine gespeicherte Einwilligung, keine Fensterbreite, kein
#     Klick, kein Scrollen. Was main.js nur unter einer anderen Bedingung einsetzt, faellt
#     nicht auf.
#   - Ausgefuehrt wird nur main.js. Ein anderes Skript (im HTML der Seite, ueber GTM), das
#     Kopf oder Fuss veraendert, sieht er nicht.
#   - Er liest beide Fassungen mit html.parser und vergleicht Verweise und Text ohne
#     Leerraum. Bilder und alle Attribute ausser href (class, rel, target, aria-…)
#     vergleicht er nicht.
import shutil as _sh_chrome
_PROBE_CHROME = 'scripts/kopf_fuss_probe.js'


def _ohne_leerraum(_t):
    return re.sub(r'\s+', '', _t)


def _chrome_lauf():
    """Die Laeufe der Probe, einer je Seite, oder None (dann ist der Grund gemeldet)."""
    _seiten = []
    for _f in pages:
        _h = open(_f, encoding='utf-8').read()
        if _stub_art(_h) == 'weiterleitung':
            continue
        _akt = re.search(r'<html\b[^>]*\bdata-active-page="([^"]*)"', _h)
        # data-Merkmale am <header>: main.js liest dort den aktiven Navigationspunkt.
        _kopf_tag = re.search(r'<header\b[^>]*\bid="site-header"[^>]*>', _h)
        _kopf_daten = {re.sub(r'-([a-z])', lambda _m: _m.group(1).upper(), _n): _w
                       for _n, _w in re.findall(r'\sdata-([a-z][a-z0-9-]*)="([^"]*)"',
                                                _kopf_tag.group(0) if _kopf_tag else '')}
        _seiten.append({'pfad': '/' if _f == 'index.html' else '/' + (
                            _f if _f == '404.html' else os.path.dirname(_f) + '/'),
                        'aktiv': _akt.group(1) if _akt else '',
                        'kopfDaten': _kopf_daten})
    try:
        _pr = subprocess.run([_sh_chrome.which('node'), _PROBE_CHROME], text=True,
                             input=json.dumps({'seiten': _seiten}), capture_output=True,
                             timeout=120)
        # Erst der Exit-Code: Bricht node mitten in der Ausgabe ab, ist sie nicht lesbar, und
        # die Meldung hiesse sonst nur "Unterminated string".
        _erg = (json.loads(_pr.stdout or '{}') if _pr.returncode == 0 else
                {'fehler': f'Exit {_pr.returncode}: {_pr.stderr.strip()[-200:]}'})
    except (subprocess.TimeoutExpired, ValueError) as _e:
        _erg = {'fehler': f'{type(_e).__name__}: {str(_e)[:200]}'}
    if len(_erg.get('laeufe') or []) != len(_seiten):
        err(f"§A2: main.js laesst sich nicht ausfuehren ({_erg.get('fehler') or 'keine Ausgabe'}"
            f") — ob Kopf- und Fusszeile mit JavaScript dasselbe sagen wie ohne, ist damit "
            f"ungeprueft")
        return None
    return _erg['laeufe']


# main.js fasst Kopf und Fuss nur an diesen Zeilen an, jede weitere ist ein Fehler. So haengt
# der Vergleich nur noch bei dem an der Probe, was buildHeader(), buildFooter() und activePage
# selbst fragen. Erkannt wird
# eine Zeile an den vier Namen im Suchmuster unten, auch in einem Kommentar; ein Verweis
# href="#site-header" (nach oben) zaehlt nicht. Holt sich main.js die Elemente anders
# (querySelector('footer'), document.body), sehen es weder Regel noch Probe.
_ANFASSER = ["const headerEl = document.getElementById('site-header');",
             "const footerEl = document.getElementById('site-footer');",
             "const activePage = (headerEl && headerEl.dataset.active) ||",
             "if (headerEl) headerEl.innerHTML = buildHeader(activePage);",
             "if (footerEl) footerEl.innerHTML = buildFooter();",
             # Suchfeld auf dem Handy auf- und zuklappen (22.12.2026): nur nach Bedienung,
             # aendert eine Klasse, keinen Inhalt.
             "if (searchToggle && headerEl && searchInput) {",
             "headerEl.classList.toggle('search-open', offen);",
             "const offen = !headerEl.classList.contains('search-open');",
             "if (e.key === 'Escape' && headerEl.classList.contains('search-open')) {"]
try:
    _ist_anfasser = [_z.strip() for _z in open('assets/js/main.js', encoding='utf-8')
                     if re.search(r'(?<!href="#)site-(?:header|footer)|headerEl|footerEl', _z)]
except OSError:
    _ist_anfasser = None                     # dass main.js fehlt, melden andere Gates
if _ist_anfasser not in (None, _ANFASSER):
    _fremde_z = [_z for _z in _ist_anfasser if _z not in _ANFASSER]
    err(f"§A2: main.js fasst Kopf- oder Fusszeile anders an als in den {len(_ANFASSER)} Zeilen der "
        f"Liste _ANFASSER ({_fremde_z[0][:90] if _fremde_z else 'eine fehlt, steht doppelt oder in anderer Reihenfolge'}"
        f"). Der Vergleich mit und ohne JavaScript gilt nur fuer sie. Zeile zuruecknehmen, oder "
        f"die Liste bewusst nachziehen und das Ergebnis im Browser ansehen")

if len(_chrome_statisch) == 2:
    if not os.path.exists(_PROBE_CHROME):
        err(f"§A2: {_PROBE_CHROME} fehlt — ob Kopf- und Fusszeile mit JavaScript dasselbe "
            f"sagen wie ohne, ist damit ungeprueft")
    elif not _sh_chrome.which('node'):
        # Warnung statt Fehler wie bei den anderen node-Proben: Die CI macht aus "node
        # fehlt" selbst einen Abbruch (deploy.yml).
        warn('§A2: node fehlt — main.js wurde NICHT ausgefuehrt. Ob Kopf- und Fusszeile mit '
             'JavaScript dasselbe sagen wie ohne, ist in diesem Lauf ungeprueft')
    else:
        _varianten = {}                      # (Bereich, Markup) -> erste Seite damit
        for _l in _chrome_lauf() or []:
            _varianten.setdefault(('Kopfzeile', _l['kopf']), _l['pfad'])
            _varianten.setdefault(('Fusszeile', _l['fuss']), _l['pfad'])
        _gemeldet = set()
        for (_wo, _markup), _seite in _varianten.items():
            _quelle = dict((_w, _q) for _w, _, _q in _CHROME)[_wo]
            _stat = _chrome_statisch[_wo]
            _cl, _bef = _lies_chrome(_markup)
            # Was die statische Fassung genauso hat, steht oben schon im Bericht.
            _schon = {_art for _art, _ in _chrome_befunde[_wo]}
            for _art, _b in _bef:
                if _art not in _schon and (_wo, _b) not in _gemeldet:
                    _gemeldet.add((_wo, _b))
                    err(_b.format(f'{_wo} mit JavaScript', _quelle))
            if _cl is None:
                continue
            _soll = [(_h, _ohne_leerraum(_t)) for _h, _t, _, _ in _stat.links]
            _ist = [(_h, _ohne_leerraum(_t)) for _h, _t, _, _ in _cl.links]
            _extra = (_NUR_MIT_JS[_wo][0], _ohne_leerraum(_NUR_MIT_JS[_wo][1]))
            _grund = ''
            if _extra not in _ist:
                _grund = f'der Verweis {_extra} fehlt mit JavaScript'
            else:
                _ist.remove(_extra)
                _mehr = [_x for _x in _ist if _x not in _soll]
                _weniger = [_x for _x in _soll if _x not in _ist]
                if _mehr or _weniger:
                    _grund = ((f'nur mit JavaScript da: {_mehr[:3]}' if _mehr else '')
                              + (' · ' if _mehr and _weniger else '')
                              + (f'nur ohne JavaScript da: {_weniger[:3]}' if _weniger else '')
                              + f'; der eine Verweis {_extra}, den es nur mit JavaScript '
                                f'geben darf, ist schon abgezogen')
                elif _ist != _soll:
                    _grund = (f'dieselben Verweise, aber anders sortiert oder verschieden oft '
                              f'({len(_ist)} mit JavaScript, {len(_soll)} ohne)')
                elif _ohne_leerraum(''.join(_cl.frei)) != _ohne_leerraum(''.join(_stat.frei)):
                    _grund = 'der Text ausserhalb der Verweise ist verschieden'
            if _grund and (_wo, _grund) not in _gemeldet:
                _gemeldet.add((_wo, _grund))
                err(f"§A2: die {_wo} sagt mit JavaScript etwas anderes als ohne ({_grund}; "
                    f"zuerst auf {_seite}). Statisch steht, was scripts/sync_"
                    f"{'header' if _wo == 'Kopfzeile' else 'footer'}.py aus main.js liest; "
                    f"der Fehler liegt {_quelle} oder in dieser Ableitung")

# Bildmarke in Kopf und Fuss (§A2, 20.12.2026). main.js baut Header und Footer und trug
# dort bis zu diesem Tag ein generisches Gamepad-Icon -- nicht die Marke, sondern ein
# beliebiger Umriss. Die echte Bildmarke steht in assets/img/brand/logo-mark.svg und lag
# seit dem Pinterest-Konto im Repo, ohne auf der eigenen Seite je aufzutauchen.
# Jetzt steht sie INLINE in main.js, und damit gibt es die Geometrie an zwei Orten. Das
# ist genau die Lage, aus der in diesem Repo schon Header, Footer und CLAUDE.md
# auseinandergelaufen sind, deshalb hier ein Gate statt eines guten Vorsatzes: der
# Inhalt zwischen <svg> und </svg> muss ZEICHENGLEICH sein.
# DAS OEFFNENDE TAG GEHOERT DAZU, und die erste Fassung dieses Gates hat es ausgelassen.
# Sie verglich nur den Inhalt und erklaerte die aeusseren Attribute fuer Dekor. `viewBox`
# ist aber kein Dekor, sondern das Koordinatensystem: `viewBox="0 0 64 64"` statt
# "0 0 512 512" zeigt von der Marke nur noch die linke obere Ecke, in Kopf UND Fuss, auf
# 129 Seiten -- und das Gate blieb dabei gruen (nachgestellt am 20.12.2026, voller
# Ablauf inklusive bump_asset_version). Geprueft wird deshalb das Tag als Ganzes gegen
# ein Literal.
_MARKE_SVG = 'assets/img/brand/logo-mark.svg'
# Bewusst anders als in der Datei: dort stehen feste 512 Pixel und eine Beschriftung,
# hier skaliert das CSS, und der umgebende Link traegt die Beschriftung bereits.
_MARKE_TAG = '<svg viewBox="0 0 512 512">'
if not os.path.exists(_MARKE_SVG):
    err(f"§A2: {_MARKE_SVG} fehlt — die Bildmarke in Kopf und Fuss ist damit unbelegt")
elif not os.path.exists('assets/js/main.js'):
    err("§A2: assets/js/main.js fehlt — Bildmarke nicht pruefbar")
else:
    _msvg = open(_MARKE_SVG, encoding='utf-8').read()
    _mjs = open('assets/js/main.js', encoding='utf-8').read()
    _minner = re.match(r'<svg[^>]*>\n(.*)</svg>\s*\Z', _msvg, re.S)
    _mkonst = re.search(r'const LOGO_MARK = `(<svg[^>]*>)\n(.*?)</svg>`;', _mjs, re.S)
    # Der viewBox der Datei muss zu dem passen, den die Inline-Fassung fest fuehrt. Sonst
    # zeigte das Literal oben auf ein Koordinatensystem, das die Marke gar nicht mehr hat.
    _msvgbox = re.search(r'viewBox="([^"]*)"', _msvg)
    if not _minner:
        err(f"§A2: {_MARKE_SVG} hat nicht die erwartete Form (ein <svg>-Element mit "
            f"Inhalt ab der zweiten Zeile) — Inline-Fassung nicht vergleichbar")
    elif not _msvgbox or _msvgbox.group(1) != '0 0 512 512':
        err(f"§A2: {_MARKE_SVG} fuehrt viewBox "
            f"\"{_msvgbox.group(1) if _msvgbox else 'gar keinen'}\", die Inline-Fassung "
            f"in main.js ist auf \"0 0 512 512\" festgelegt — beide zusammen aendern, "
            f"sonst zeigt eine von zwei Stellen einen Ausschnitt")
    elif not _mkonst:
        err("§A2: assets/js/main.js fuehrt keine LOGO_MARK-Konstante mehr — Kopf- und "
            "Fusszeilen-Logo zeigen dann nicht mehr nachweislich die Bildmarke")
    elif _mkonst.group(1) != _MARKE_TAG:
        err(f"§A2: die Bildmarke in main.js oeffnet mit {_mkonst.group(1)}, erwartet "
            f"{_MARKE_TAG} — ein abweichender viewBox schneidet oder zoomt das Zeichen "
            f"in Kopf und Fuss, ohne dass am Inhalt etwas falsch waere")
    elif _mkonst.group(2) != _minner.group(1):
        err(f"§A2: die Bildmarke in main.js weicht von {_MARKE_SVG} ab — geaendert wird "
            f"sie in der SVG-Datei, danach die Konstante LOGO_MARK zeichengleich "
            f"nachziehen (und 'python3 scripts/gen_favicon.py' fuer den Favicon-Satz)")
    else:
        # Beide Einbauorte muessen die Konstante auch wirklich benutzen -- und zwar JE
        # EINER. Die erste Fassung zaehlte nur, wie oft ${LOGO_MARK} vorkommt, und das
        # misst eine Anzahl, keine Orte: zweimal im Header und gar nichts im Footer ergab
        # ebenfalls 2, waehrend der Footer auf ein handgeschriebenes SVG zurueckfiel und
        # verify gruen blieb (nachgestellt am 20.12.2026).
        for _fn in ('buildHeader', 'buildFooter'):
            _mfn = re.search(r'function ' + _fn + r'\([^)]*\)\s*\{(.*?)\n  \}', _mjs, re.S)
            if not _mfn:
                err(f"§A2: {_fn}() in main.js nicht auffindbar — ob dort die Bildmarke "
                    f"steht, laesst sich damit nicht pruefen")
            elif _mfn.group(1).count('${LOGO_MARK}') != 1:
                err(f"§A2: {_fn}() in main.js setzt ${{LOGO_MARK}} "
                    f"{_mfn.group(1).count('${LOGO_MARK}')}x ein, erwartet genau 1 — "
                    f"diese Stelle zeigt sonst nicht die Bildmarke")

# Favicon-Satz (§A2/§D, 20.12.2026). Bis zu diesem Tag hatte die Domain KEIN Favicon:
# keine favicon.ico im Wurzelverzeichnis, kein <link rel="icon"> auf einer der 129 Seiten.
# Im Tab, in den Lesezeichen und direkt neben jedem Google-Treffer stand das leere
# Standardsymbol, waehrend die Marke seit dem Pinterest-Konto eine Bildmarke hatte.
# Zwei Gates, weil es zwei Fehlerarten sind: die DATEIEN koennen fehlen oder nicht mehr
# zur Marke passen (gen_favicon.py), und die EINBINDUNG kann auf einzelnen Seiten fehlen
# oder abweichen (sync_favicon.py). Der zweite Fall ist der wahrscheinlichere: der <head>
# steht pro Datei im HTML, vier Generatoren tragen ihn als Literal, und genau so sind in
# diesem Repo schon Header und Footer auseinandergelaufen.
# Beide --check-Modi kommen ohne `sips` aus und laufen deshalb auch in CI auf Linux.
for _skript, _was in [('gen_favicon.py', 'Der Favicon-Satz'),
                      ('sync_favicon.py', 'Die Favicon-Einbindung')]:
    if not os.path.exists('scripts/' + _skript):
        err(f"§A2: scripts/{_skript} fehlt — {_was} ist nicht pruefbar")
        continue
    _rf = _gate(_skript, '--check')
    if _rf.returncode != 0:
        _letzte = (_rf.stdout.strip().splitlines() or _rf.stderr.strip().splitlines()
                   or ['ohne Ausgabe'])[-1]
        err(f"§A2: {_was} stimmt nicht — 'python3 scripts/{_skript}' laufen lassen. "
            f"{_letzte}")

# Cache-Busting fuer JEDES nachgeladene Asset. main.js traegt Impressum-, Datenschutz- und
# Affiliate-Hinweis; ohne Versionsparameter behalten wiederkehrende Besucher eine alte
# Fassung, bis ihr Browser-Cache ablaeuft. Der Parameter ist der Inhalts-Hash und muss zum
# aktuellen Dateiinhalt passen.
# Bis zum 30.09.2026 galt das NUR fuer main.js — eine Luecke derselben Bauart wie so viele
# in dieser Session: die Regel war richtig, ihr Geltungsbereich zu eng. style.css
# entscheidet, ob die Pflichtangaben lesbar sind, finder.js und produkte.js entscheiden,
# welche Produktkarten jemand sieht.
import hashlib
_ASSETS = ['assets/css/style.css', 'assets/js/main.js', 'assets/js/finder.js',
           'assets/js/produkte.js']
_ASSET_HASH = {a: hashlib.sha256(open(a, 'rb').read()).hexdigest()[:8]
               for a in _ASSETS if os.path.exists(a)}
for _a in _ASSETS:
    if _a not in _ASSET_HASH:
        err(f"§D: {_a} ist eingeplant, existiert aber nicht — Liste in verify.py und "
            f"scripts/bump_asset_version.py nachziehen")
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if 'http-equiv="refresh"' in _h:
        continue
    for _a, _hash in _ASSET_HASH.items():
        # ALLE Referenzen, nicht nur die erste: re.search haette eine zweite, veraltete
        # Einbindung hinter einer korrekten stumm durchgelassen.
        for _vm in re.finditer(re.escape('/' + _a) + r'(?:\?v=([0-9a-f]+))?(?=["\'])', _h):
            if _vm.group(1) != _hash:
                err(f"§D: {_f} laedt {_a} mit v={_vm.group(1) or 'ohne Version'}, "
                    f"der Inhalts-Hash ist {_hash} — "
                    f"'python3 scripts/bump_asset_version.py' oder die Version von Hand "
                    f"nachziehen")

# ---------- 6b4 · Bildebene (§A1/§A5/§C3, 30.09.2026) ----------
# Die Bildebene hatte bis zur elften Pruefrunde KEIN Gate. Zweimal hintereinander lief
# deshalb ein fremdes Produkt als unseres: ein ASUS-ROG-Werbebild als GameSir-Testsieger
# und ein weisser Backbone One als EasySMX M15 (inklusive og:image, twitter:image und
# Product-Schema). Ein Skript kann kein Bild lesen - aber es kann pruefen, WOHER ein Bild
# kommt und ob die Zuordnung zu products.json stimmt. Alles andere bleibt Augenarbeit.
_PRESSEBILDER = 'assets/img/products-real/'
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    if _PRESSEBILDER in _h:
        err(f"§C3: {_f} bindet ein Bild aus {_PRESSEBILDER} ein — dort liegen "
            f"Hersteller-Pressebilder ohne dokumentierte Lizenz")

# Produktbilder muessen aus products.json stammen. Ein lokales Bild unter
# assets/img/products/ ist nicht verifizierbar und war genau einmal vergeben - an das
# falsche Produkt.
for _p in items:
    for _feld, _wert in [('img', _p.get('img'))] + \
                        [('gallery', g) for g in _pliste(_p, 'gallery')]:
        _wert = str(_wert or '')   # img als Zahl: .startswith mit AttributeError
        if _wert and not _wert.startswith('https://m.media-amazon.com/'):
            err(f"§A5: {_p['slug']} fuehrt {_feld} \"{_wert}\" — Produktbilder muessen "
                f"aus dem Amazon-Katalog der eigenen ASIN stammen, lokale Dateien sind "
                f"nicht belegbar")

# `data-img` war der Weg, auf dem main.js bis zum 23.12.2026 die Kartenfotos nachlud. Heute stehen sie im HTML, und das
# Attribut liest niemand mehr: Wer es setzt, bekommt eine Karte ohne Foto.
for _f in pages:
    if re.search(r'\sdata-img\s*=', re.sub(r'<!--.*?-->', ' ', open(_f, encoding='utf-8').read(), flags=re.S)):
        err(f"§A2: {_f} traegt data-img, das liest kein Skript mehr — das Foto gehoert als <img> ins HTML "
            f"(scripts/fotokarte.py)")

# width/height muessen das echte Seitenverhaeltnis treffen. Getippte Masse veralten still,
# wenn die Bildquelle wechselt: am 30.09.2026 standen an vier Amazon-Bildern noch die Masse
# der frueher dort liegenden lokalen Pressebilder, darunter 1920x700 an einem 1500x1500
# grossen Banner -- ein sichtbarer Layout-Sprung beim Nachladen. Belegt sind die Masse in
# assets/data/bildmasse.json, gefuellt von scripts/mess_bilder.py; so bleibt dieses Gate
# offline lauffaehig.
# WAS DIESES GATE NICHT KANN: Es beweist "HTML passt zum Belegstand", nicht "Belegstand
# passt zu den echten Bildern" -- dafuer misst 'python3 scripts/mess_bilder.py --check'
# jedes Bild live nach. Ohne diesen Hinweis liest der naechste Durchgang Gruen als
# "Masse sind geprueft".
# Geprueft wird das VERHAELTNIS, nicht die absolute Groesse: /assets/img/autor-yg.svg liegt
# in 112x112 vor und steht bewusst mit 56x56 im Markup (Retina-Asset, halb ausgespielt).
# Das ist korrekt; falsch waere erst eine andere Bildform.
_MASSE_DATEI = 'assets/data/bildmasse.json'
if not os.path.exists(_MASSE_DATEI):
    err(f"§A1: {_MASSE_DATEI} fehlt — ohne belegte Pixelmasse laesst sich kein "
        f"width/height pruefen (python3 scripts/mess_bilder.py)")
else:
    _masse = json.load(open(_MASSE_DATEI, encoding='utf-8'))
    for _f in pages:
        _h = open(_f, encoding='utf-8').read()
        for _tag in re.findall(r'<img[^>]*>', _h):
            _w = re.search(r'\bwidth="(\d+)"', _tag)
            _hh = re.search(r'\bheight="(\d+)"', _tag)
            _src = re.search(r'src="([^"]+)"', _tag)
            if not (_w and _hh and _src):
                continue
            _echt = _masse.get(_src.group(1))
            if _echt is None:
                err(f"§A1: {_f} deklariert Masse fuer \"{_src.group(1)}\", das Bild steht "
                    f"aber nicht in {_MASSE_DATEI} (python3 scripts/mess_bilder.py)")
            else:
                _dw, _dh = int(_w.group(1)), int(_hh.group(1))
                _soll, _ist = _echt[0] / _echt[1], _dw / _dh
                if abs(_soll - _ist) / _soll > 0.01:
                    err(f"§A1: {_f} deklariert {_dw}x{_dh} fuer \"{_src.group(1)}\" "
                        f"(Verhaeltnis {_ist:.2f}), das Bild ist aber {_echt[0]}x{_echt[1]} "
                        f"(Verhaeltnis {_soll:.2f}) — das springt beim Nachladen")

# ---------- 6c · Detailseiten gegen ihren Generator (§A1, 30.09.2026) ----------
# Der Prosa-Text der /produkte/-Seiten (verdict, desc, pros, cons, faqs) stammt aus
# scripts/gen_content.py und wird an FÜNF Stellen ausgespielt: meta/og/twitter
# description, Product-Schema "description", sichtbare Einordnungs-Box, Fließtext und
# Stärken/Schwächen-Liste. Am 30.09. lagen dort 62 veraltete Werte, obwohl das
# Wert-Audit grün meldete: Es prüft die strukturierten Felder, nicht den Text.
# Regex-Prüfungen auf diesen Text wären ein Fass ohne Boden. Stattdessen der harte
# Vergleich: Die Datei muss zeichengleich sein mit dem, was der Generator baut.
# Das fängt beides ab — veralteten Text in gen_content.py (er erscheint nach einem
# Regen an allen fünf Stellen und fällt im Audit auf) und Handkorrekturen an der
# Datei, die der nächste Regen stumm überschreiben würde.
try:
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    from gen_pages import generierte_seiten
    from gen_longtail import generierte_seiten as longtail_seiten
    _n_gen = 0
    # Beide Generatoren: gen_pages fuer die 29 Produktseiten, gen_longtail fuer die
    # 10 Datenblaetter. Letzterer hatte keinen __main__-Guard, ein Import schrieb also
    # Dateien - deshalb gab es fuer diese zehn Seiten bisher keinen Zeichenvergleich.
    # Welcher Generator die Seite baut, entscheidet die Reparaturanweisung. Bis 01.10.
    # nannte die Meldung fuer ALLE 39 Seiten 'gen_pages.py --regen <slug>' und
    # 'gen_content.py' — fuer die 10 Longtail-Seiten gibt dieser Befehl "0 Seiten
    # regeneriert" aus und der Fehler bleibt stehen. Eine Reparaturanweisung, die ins
    # Leere zeigt, ist schlimmer als keine: man fuehrt sie aus und glaubt, es sei erledigt.
    _quelle = {}
    for _t in generierte_seiten():
        _quelle[_t[0]] = ('python3 scripts/gen_pages.py --regen ' + _t[0],
                          'scripts/gen_content.py')
    for _t in longtail_seiten():
        _quelle[_t[0]] = ('python3 scripts/gen_longtail.py',
                          'assets/data/longtail.json')
    for _slug, _pfad, _soll in list(generierte_seiten()) + list(longtail_seiten()):
        _n_gen += 1
        if not os.path.exists(_pfad):
            err(f"§A1: {_pfad} fehlt, der Generator kennt das Produkt aber")
            continue
        if open(_pfad, encoding='utf-8').read() != _soll:
            _befehl, _ursprung = _quelle.get(
                _slug, ('python3 scripts/gen_pages.py --regen ' + _slug, 'scripts/gen_content.py'))
            err(f"§A1: produkte/{_slug}/ weicht vom Generator ab — '{_befehl}' und die "
                f"Ursache in {_ursprung} beheben, nicht in der HTML-Datei")
    if _n_gen == 0:
        err("§A1: der Generator liefert keine Detailseiten — Import oder CONTENT-Dict kaputt")
    # Offenlegen, was dieses Gate NICHT abdeckt. Ohne diese Zeilen liest sich Gruen als
    # Vollstaendigkeit, und genau in der ungedeckten Flaeche sass der X2s-Fehler, der
    # vier Pruefrunden ueberlebt hat.
    #   - 13 Review-Seiten unter /controller/<plattform>/<slug>-review/: handgepflegt,
    #     kein Zeichenvergleich. Werte pruefen sync_product_values und audit_prosa.
    #   - Die 10 Longtail-Datenblaetter sind seit der achten Runde MIT abgedeckt:
    #     gen_longtail.py hat jetzt einen __main__-Guard und generierte_seiten().
    _handgepflegt = [p['slug'] for p in items
                     if (p.get('detail') or '') and not (p['detail']).startswith('/produkte/')]
    # Verwaiste Detailseiten: Seite liegt unter /produkte/, kein Generator baut sie und
    # products.json kennt den Slug nicht. Entsteht, wenn ein Produkt aus dem Datenkern
    # entfernt wird und die Seite live stehen bleibt — dann zeigt sie dauerhaft Werte,
    # die keine Quelle mehr hat. Die Liste wurde bisher berechnet und nie benutzt.
    # Gebaut wird aus ZWEI Quellen: products.json ueber gen_pages und longtail.json ueber
    # gen_longtail. Die erste Fassung dieses Gates kannte nur die erste und meldete prompt
    # alle 10 Longtail-Seiten als verwaist — ein Gate, das beim ersten Lauf zehn
    # Fehlalarme erzeugt, hat die Quellenlage nicht verstanden, nicht das Repo.
    # Aus dem, was die Generatoren tatsaechlich LIEFERN, nicht aus dem detail-Feld.
    # detail ist eine Behauptung von products.json; gen_pages verlangt zusaetzlich einen
    # CONTENT-Eintrag. Fehlt der, baut KEIN Generator die Seite, sie faellt stumm aus dem
    # Zeichenvergleich — und das Gate schwieg, waehrend seine eigene Meldung woertlich
    # behauptete, genau das zu pruefen. Wieder ein Proxy statt der Messung.
    _gebaut = {os.path.relpath(_t[1], ROOT).replace(os.sep, '/')
               for _t in list(generierte_seiten()) + list(longtail_seiten())}
    _verwaist = [x for x in glob.glob('produkte/*/index.html') if x not in _gebaut]
    for _v in _verwaist:
        err(f"§A1: {_v} ist verwaist — weder gen_pages (products.json) noch gen_longtail "
            f"(longtail.json) baut diese Seite; ihre Werte haben keine Quelle mehr")
    if len(_handgepflegt) != 13:
        warn(f"§A1: Generator-Abgleich deckt {_n_gen} Seiten; ohne Zeichenvergleich sind "
             f"{len(_handgepflegt)} handgepflegte Review-Seiten (zuletzt 13) — "
             f"Stand in STATUS nachziehen")
except Exception as _e:
    # Dieses except umschliesst den gesamten Abschnitt 6c: Zeichenvergleich aller 39
    # Generator-Seiten, Verwaisten-Gate und die _handgepflegt-Warnung. Faellt hier etwas
    # aus, fallen ALLE diese Pruefungen aus — und die alte Meldung nannte keine einzige
    # davon. Am 01.10. hat ein KeyError im Longtail-Generator genau so 40 Pruefungen
    # unsichtbar gemacht. Die Meldung sagt jetzt, was verloren ging.
    err(f"§A1: Generator-Abgleich abgebrochen ({type(_e).__name__}: {_e}) — damit sind "
        f"der Zeichenvergleich ALLER generierten Seiten, das Verwaisten-Gate und die "
        f"Zaehlung der handgepflegten Seiten in diesem Lauf NICHT gelaufen. Erst diesen "
        f"Abbruch beheben, dann dem Rest des Laufs trauen.")

# §A6: Jedes Produkt unter 3,8 Sternen braucht eine sichtbare Warnung statt Kaufempfehlung,
# und keins ab 3,8 darf noch eine Nicht-Empfehlung tragen. Am 30.09. fehlte die Warnung bei
# vier von sechs schwachen Produkten, während der MGPXPRO mit 4,3 Sternen noch "keine
# Kaufempfehlung" trug — eine handgepflegte Warnung altert in beide Richtungen.
# Eine Warnung, die zählt: der generierte Kasten oder eine ausdrückliche Nicht-Empfehlung.
_WARNUNG = re.compile(r'unter unserer Empfehlungsschwelle|keine (?:uneingeschränkte )?Kaufempfehlung'
                      r'|sprechen keine Kaufempfehlung aus|raten wir ab|zur Notlösung')
# Eine Nicht-Empfehlung, die auf einer starken Seite nichts zu suchen hat. Bewusst enger
# als _WARNUNG: "liegt genau auf unserer Empfehlungsschwelle" ist bei 3,8 korrekt und
# darf nicht als Nicht-Empfehlung gelesen werden.
_ABRATEN = re.compile(r'keine (?:uneingeschränkte )?Kaufempfehlung|sprechen keine Kaufempfehlung aus'
                      r'|raten wir ab|zur Notlösung|unter unserer Empfehlungsschwelle')
for _p in items:
    _bw = _spec_wie(_p, 'Bew', None)
    # str(): ein Nicht-String-Wert liess re.match hier mit TypeError abbrechen
    _m = re.match(r'([\d,]+)\s*\(([\d.]+)\)', str(_bw or ''))
    _d = _p.get('detail') or ''
    if not _m or not _d:
        continue
    _f = _d.lstrip('/') + 'index.html'
    if not os.path.exists(_f):
        continue
    _html = open(_f, encoding='utf-8').read()
    _stern = float(_m.group(1).replace(',', '.'))
    if _stern < A6_SCHWELLE and not _WARNUNG.search(_html):
        err(f"§A6: {_f} zeigt {_m.group(1)} Sterne, aber keine Warnung "
            f"(Schwelle {A6_SCHWELLE})")
    if _stern >= A6_SCHWELLE and _ABRATEN.search(_html):
        err(f"§A6: {_f} rät vom Produkt ab, liegt mit {_m.group(1)} Sternen aber auf oder "
            f"über der Schwelle — Bewertung ist gestiegen, Text nicht nachgezogen")

# ---------- 7 · Widerlegte Aussagen dürfen nicht zurückkehren (§A5/§A6, 30.09.2026) ----------
# Diese Formulierungen standen im Bestandstext, wurden gegen products.json bzw. gegen
# unsere eigenen Review-Seiten widerlegt und korrigiert. Sie stehen teils in Bestand-FAQs,
# die gen_brand_sections.py ins FAQPage-Schema rendert, ohne sie selbst zu erzeugen:
# eine Handkorrektur dort ist verlierbar. Am 30.09. ist genau das passiert (der Fix
# "doppelt so teure" ging durch ein git checkout verloren und fiel erst im dritten
# Prüflauf auf). Diese Invariante fängt jede Rückkehr maschinell ab.
# Die Strings sind bewusst eng gefasst: Sie müssen die widerlegte Aussage treffen und
# dürfen legitime Formulierungen nicht blockieren. "Bluetooth-Gamepads" allein wäre zu
# breit (die Tablet-Seiten empfehlen Bluetooth-Gamepads völlig zu Recht), "Nur der Kishi
# Ultra" ebenso ("Nur der Kishi Ultra hat TPSiV-Sticks" waere richtig). Bis zum 22.12.2026
# stand hier, er sei der einzige mit Klinke und Passthrough: Laden kann man auch am Kishi V3
# und am V3 Pro (siehe das Gate "Laden, Klinke, Huelle, Ruecktasten und Abo").
VERBOTEN = [
    ("doppelt so teure V3 Pro", "marken/razer/index.html",
     "der Preisabstand ist kein Faktor zwei; die konkrete Prozentzahl steht im Text und folgt products.json"),
    ("genauso gut bewertet wie der", "marken/razer/index.html",
     "Amazon-Abgleich 30.09.: der V3 (4,4) steht besser da als der V3 Pro (4,2), nicht gleichauf"),
    ("V3 und V3 Pro sind für Smartphones ausgelegt", "marken/razer/index.html",
     "Amazon-Abgleich 30.09.: der V3 Pro führt Tablets bis 8 Zoll ausdrücklich, nur der V3 nicht"),
    ("läuft an Android, PC und Switch", "marken/8bitdo/index.html",
     "die Ultimate-2C-Review sagt ausdrücklich 'Windows-PC + Android (nicht Switch)'"),
    ("MFi-fähige Gamepads", "marken/8bitdo/index.html",
     "iOS-Eignung der 8BitDo-Modelle ist strittig (products.json gegen Review-Seite), siehe Befund in STATUS"),
    ("Modelle sind Bluetooth-Gamepads", "marken/8bitdo/index.html",
     "Verbindungsart des Ultimate 2C ist strittig (products.json 'Bluetooth' gegen Review 'Wired')"),
    ("Modelle sind klassische Bluetooth-Gamepads", "marken/8bitdo/index.html",
     "dieselbe strittige Verbindungsart, Variante im Bestandstext"),
    ("weder Bluetooth noch iPhone", "marken/gamesir/index.html",
     "der iPhone-Ausschluss des X3 Pro ist nicht belegt (products.json führt worksOn ios)"),
    ("weder Bluetooth noch iOS", "marken/gamesir/index.html",
     "dieselbe Aussage, andere Schreibweise — genau diese Variante ist am 30.09. einmal durchgerutscht"),
    # Der Ultimate 2C: products.json sagt "USB (kabelgebunden)" und worksOn [android,
    # universal], die eigene Review sagt "Kabelgebunden (nicht kabellos)", "(nicht Switch)"
    # und "Kein iOS-Support". Trotzdem stand er am 30.09. auf sechs Seiten als
    # Bluetooth-Gamepad fuer iPhone, zwei davon in FAQPage-Schemas.
    ("Bluetooth-Gamepad wie den 8BitDo Ultimate 2C", "mehrere Seiten",
     "der Ultimate 2C ist kabelgebunden (products.json: USB), kein Bluetooth-Gamepad"),
    ("Bluetooth-Gamepad: Modelle wie der 8BitDo Ultimate 2C", "mehrere Seiten",
     "der Ultimate 2C ist kabelgebunden und laeuft laut worksOn nicht an iOS"),
    ("Bluetooth-Standalone-Controller wie der 8BitDo Ultimate 2C", "mehrere Seiten",
     "der Ultimate 2C ist kabelgebunden"),
    # Footer- und Header-Claims aus main.js, am 30.09. als unbelegt entfernt. Sie standen
    # auf JEDER Seite und haben sich als Selbstbeschreibung angefuehlt, nicht als Aussage,
    # die jemand pruefen muesste. Genau deshalb gehoeren sie hierher.
    ("Bestpreis-Links", "assets/js/main.js",
     "wir verlinken ausschliesslich Amazon, vergleichen keine Haendlerpreise"),
    ("Direkt zum günstigsten Händler", "assets/js/main.js",
     "es gibt nur einen Haendler im Link (Amazon), also auch keinen guenstigsten"),
    ("Offizieller Amazon-Partner", "assets/js/main.js",
     "die Teilnahme am PartnerNet ist kein offizieller Partnerstatus; korrekt ist "
     "'Teilnehmer am Amazon-PartnerNet'"),
    ("Preise & Specs laufend geprüft", "assets/js/main.js",
     "geprueft wird beim Amazon-Abgleich, nicht laufend — der Datenstand steht im Footer"),
    ("100+ Controller getestet", "assets/js/main.js",
     "das Sortiment umfasst 42 Modelle; die Zahl wird aus products.json abgeleitet"),
    # Alt-Texte, die ein Bild beschrieben, das so nicht existiert (elfte Pruefrunde).
    ("TMR-Thumbsticks im Detail", "index.html",
     "das Bild dahinter war ein Razer-Werbebanner mit Person auf dem Sofa, keine "
     "Stick-Nahaufnahme"),
    # Die drei Razer-Bild-IDs standen hier kurzzeitig auf der Sperrliste. Yasin hat am
    # 30.09. entschieden: Galerien bleiben wie sie sind, Banner werden nicht einzeln
    # geprueft. Die Sperre ist deshalb raus. Was bleibt: falsche Alt-Texte (oben) und die
    # Regel, dass Product.image nur das Amazon-Hauptbild fuehrt -- dort liest Google DAS
    # Produktbild, und das ist eine andere Frage als die sichtbare Galerie.
    ("Tessen Controller in den Händen beim Spielen", "asus-rog-tessen-review",
     "das Bild zeigt den Controller freigestellt auf Weiss, ohne Haende und ohne Handy"),
    # Sticks-Vergleich G8 Galileo gegen Kishi V3: widerspricht der eigenen Tabelle
    # (beide driftfrei) und dem eigenen Artikel hall-effect-vs-tmr ("Auf dem Datenblatt
    # gewinnt TMR").
    ("bessere Sticks (Hall-Effect)", "mehrere Seiten",
     "beide Modelle haben driftfreie Sticks; laut eigenem Artikel liegt TMR auf dem "
     "Datenblatt sogar vorn"),
    ("günstiger und hat die besseren Sticks", "razer-kishi-v3-review",
     "dieselbe widerlegte Aussage im Kurz-Urteil"),
    ("den direkten Duell", "vergleich/backbone-one-vs-gamesir-g8",
     "Duell ist saechlich: 'das direkte Duell'"),
    ("Tablet-Angabe gibt es in unserem Sortiment nicht", "blog/controller-fuer-tablet",
     "widerlegt am 01.11.: der Razer Kishi Ultra ist mit 63 Euro guenstiger als der "
     "G8 Plus (72 Euro) und fuehrt 'tablet' in worksOn samt 8-Zoll-Angabe im claim"),
    ("Tablet-Angabe führen wir nicht", "blog/controller-fuer-tablet",
     "dieselbe widerlegte Aussage, zweite Schreibweise im Fliesstext"),
    ("Tablet-Freigabe verbindet bei uns genau ein Modell", "blog/controller-fuer-tablet",
     "widerlegt am 01.11.: der Kishi V3 Pro hat TMR-Sticks ('TMR heisst dauerhaft "
     "driftfrei', eigener Blog-Artikel) UND tablet in worksOn, es sind also zwei"),
    ("Bluetooth-Standalone-Controller wie der abxylute S8", "controller/tablet",
     "der Satz bot zwei Modelle als Alternative zu Clip-Controllern an, davon ist "
     "der G8 Plus selbst ein Teleskop-Clip UND die erste Karte derselben Seite -- "
     "die Seite widersprach sich also. Der abxylute S8 ist seit dem 21.12.2026 "
     "ebenfalls eine Karte dieser Seite UND kein Standalone-Gamepad: Yasins "
     "Amazon-Abzug vom 08.07.2026 zeigt ausziehbare Griffe fuer Tablets bis 216 mm "
     "(brain/03-research/raw/amazon/2026-12-21-juli-abzuege.md)"),
    # --- 21.12.2026: Bauform des abxylute S8 und die Folgen fuer den Tablet-Ratgeber.
    ("(abxylute S8, Mars Gaming) brauchen einen Handy-Ständer", "controller/universal",
     "widerlegt am 21.12.: Der S8 hat ausziehbare Griffe (Amazon-Abzug vom 08.07., "
     "ASIN B0FJ1GGMMZ, drittes Bullet), und der MGP-BT2 traegt 'mit Halterung bis 7 "
     "Zoll' im eigenen claim"),
    ("Als klassisches Multi-Plattform-Gamepad: der abxylute S8", "controller/universal",
     "dieselbe widerlegte Einordnung in der FAQ und im FAQPage-Schema"),
    ("darunter gibt kein Hersteller in unserem Sortiment Tablet-Eignung",
     "blog/controller-fuer-tablet",
     "dritte Schreibweise der am 01.11. widerlegten Aussage, damals uebersehen: "
     "Kishi Ultra (63 Euro) und abxylute S8 (46 Euro) liegen unter dem G8 Plus und "
     "fuehren beide 'tablet'"),
    ("Tablet-Angabe ist nur der Razer Kishi Ultra", "blog/controller-fuer-tablet",
     "widerlegt am 21.12.: der abxylute S8 ist mit 46 Euro guenstiger und nennt "
     "Tablets bis 8,8 Zoll"),
    ("führen das iPad mini offiziell in ihren Kompatibilitätslisten",
     "blog/controller-fuer-tablet",
     "galt fuer den Kishi V3 nie: Seine Kompatibilitaetstabelle (ASIN B0F2JFWSJ5, Abzug "
     "vom 08.07.2026) nennt Telefone, dazu Windows 11 und das iPad per USB-C-Kabel. Das "
     "iPad mini steht nur in einer Ueberschrift, das Listing widerspricht sich also"),
    ("Von Razer ist hier nur ein Modell die belegte Wahl", "blog/controller-fuer-tablet",
     "der Kishi Ultra nennt Tablets bis 8 Zoll ebenfalls (claim), es sind zwei"),
    # Paket "Laden, Klinke, Huelle, Ruecktasten und Abo", 22.12.2026. Belege je Produkt in
    # brain/03-research/raw/amazon/2026-12-22-laden-huelle-ruecktasten.md
    ("Vier frei belegbare Zusatztasten und eine App ohne Abo", "products.json (claim des Kishi V3)",
     "der Kishi V3 hat zwei belegbare Ruecktasten, vier Zusatztasten hat der V3 Pro"),
    ("Lädt beim Spielen nicht", "products.json (claim des Kishi V3 Pro)",
     "der V3 Pro hat eine zweite USB-C-Buchse nur zum Laden"),
    ("Cloud-Gaming-Funktionen erfordern", "controller/beste/index.html",
     "Cloud-Gaming laeuft ohne Backbone+, das Abo schaltet nur Zusatzfunktionen der App frei"),
    ("GeForce Now) erfordern", "controller/beste/index.html",
     "dieselbe widerlegte Aussage im sichtbaren Text der FAQ"),
    ("brauchen das nackte Handy ohne Hülle", "blog/huellen-kompatibilitaet/index.html",
     "dem Backbone Pro liegen magnetische Adapter fuer Handys mit Huelle bei"),
    ("Hardcases unter zwei Millimetern gehen meist durch", "scripts/gen_pins.py",
     "die Grenze haengt am Modell: X2s bis 1 mm, G8 Galileo laut einer Rezension nicht mit 2 bis 3 mm"),
    ("der besten Haptik im Sortiment", "marken/backbone/index.html",
     "der Abzug des Backbone Pro nennt keine Haptik"),
    ("für die Hälfte vergleichbare Stick-Technik", "marken/backbone/index.html",
     "GameSir verbaut Hall-Effect-Sticks, der Backbone Pro ALPS-Sticks ohne Hall-Technik"),
    ("kauft vier Zusatztasten, feinere TMR-Sticks", "marken/razer/index.html",
     "TMR-Sticks haben Kishi V3 und V3 Pro; der Pro hat zwei Bumper mehr, nicht vier Tasten mehr"),
    ("das Sondermodell für Tablets", "marken/razer/index.html",
     "der Kishi V3 Pro nimmt Tablets bis 8 Zoll ebenfalls"),
    ("ShanWan Bluetooth Controller (mit Halterung)", "assets/data/longtail.json",
     "der ShanWan spannt das Handy zwischen seine Griffe, eine Halterung hat er nicht"),
    ("Sehr dicke Hüllen solltest du vor dem Einspannen abnehmen", "scripts/gen_content.py",
     "laut einer Rezension passt in den Trust GXT 735G ein Galaxy S25 Ultra samt Rugged Case"),
    # Paket "Controller gegen ihr Listing", 22.12.2026. Belege je Produkt in
    # brain/03-research/raw/amazon/2026-12-22-controller-gegen-listing.md
    ("Faltbar, 56 Gramm, hält per Magnet am iPhone", "products.json (claim des M4 Snap-On)",
     "das Listing nennt kein Falten, nur einen aufklappbaren Magnetring, und es nennt auch Android"),
    ("lässt sich zusammenfalten und dockt magnetisch", "controller/mini-gamepad/index.html",
     "der M4 Snap-On laesst sich nicht falten"),
    ("56 Gramm, faltbar", "controller/mini-gamepad/index.html",
     "der M4 Snap-On laesst sich nicht falten"),
    ("das meistbewertete Mini-Gamepad in unserem Sortiment", "controller/mini-gamepad/index.html",
     "der Ultimate Mobile nimmt das Handy zwischen die Griffe und ist kein Mini-Gamepad"),
    ("Per Key-Mapping lassen sich auch Spiele ohne Controller-Support belegen",
     "products.json (claim des ShanWan Metallic)",
     "kein ShanWan-Abzug nennt Key-Mapping fuer Touch-Spiele; M1 bis M4 legen vorhandene Tasten neu"),
    ("Key-Mapping-Funktion lassen sich auch Spiele ohne native Controller-Unterstützung",
     "scripts/gen_content.py", "kein ShanWan-Abzug nennt Key-Mapping fuer Touch-Spiele"),
    ("Nicht jedes iOS-Spiel unterstützt Key-Mapping", "scripts/gen_content.py",
     "kein ShanWan-Abzug nennt Key-Mapping fuer Touch-Spiele"),
    ("Hall-Effect-Trigger und hochwertigere Haptik", "scripts/gen_content.py",
     "Hall-Trigger haben Ultimate 2C und Ultimate Mobile, von Haptik steht im Listing nichts"),
    ("wiederholt Stick-Drift-Klagen", "scripts/gen_content.py",
     "im Abzug des HELLCOOL haengen bei einem Kaeufer beide Sticks, Drift nennt keiner"),
    ("Wiederholte Stick-Drift-Klagen", "scripts/gen_content.py",
     "im Abzug des HELLCOOL haengen bei einem Kaeufer beide Sticks, Drift nennt keiner"),
    ("Nein, er nutzt klassische Potentiometer-Sticks", "scripts/gen_content.py",
     "das Listing des Trust GXT nennt die Stick-Technik nicht"),
    ("Beide Modelle sind klassische Gamepads", "scripts/gen_brand_sections.py",
     "der Ultimate Mobile nimmt das Handy zwischen zwei ausziehbare Griffe"),
    ("Es sind Standalone-Gamepads ohne Handy-Halterung", "marken/8bitdo/index.html",
     "der Ultimate Mobile nimmt das Handy zwischen zwei ausziehbare Griffe"),
    ("bringt Hall nur bei den Sticks", "marken/8bitdo/index.html",
     "der Ultimate 2C hat laut Listing Hall-Sticks und Hall-Trigger"),
    ("trotz Hall-Effect ausdrücklich warnen", "blog/guenstige-handy-controller/index.html",
     "das Listing des Turtle Beach Atom nennt kein Hall"),
    ("verbaut die Marke auch 2026 noch klassische Potentiometer-Sticks", "blog/gamesir-oder-backbone/index.html",
     "keine Quelle nennt Potentiometer; beim Backbone Pro stehen ALPS-Sticks im Listing, beim One nichts"),
    ("wie sie etwa Backbone weiterhin verbaut", "blog/hall-effect-vs-tmr/index.html",
     "keine Quelle nennt Potentiometer fuer Backbone"),
    ("unter anderem die Backbone-Modelle. Sie sind top verarbeitet", "blog/hall-effect-vs-tmr/index.html",
     "keine Quelle nennt Potentiometer fuer Backbone"),
    ("mit allen iPhones ab Modell 15 kompatibel", "controller/universal/gamesir-g8-galileo-review/index.html",
     "das Listing nennt die iPhone-15-Serie, spaetere Reihen nicht"),
    ("das koppelt sich mit allem", "blog/geschenke-fuer-mobile-gamer/index.html",
     "Ultimate Mobile und Turtle Beach Atom koppeln per Bluetooth nur mit Android"),
    ("aus der 20-bis-50-Euro-Klasse, das läuft überall", "geschenke/index.html",
     "der Ultimate 2C ist fuer Windows und Android gebaut, der Ultimate Mobile nur fuer Android"),
    ("koppeln mit praktisch jedem aktuellen Smartphone", "blog/was-ist-ein-smartphone-controller/index.html",
     "Ultimate Mobile und Turtle Beach Atom koppeln per Bluetooth nur mit Android"),
    ("passen dagegen an nahezu jedes Handy", "controller-finder/index.html",
     "Ultimate Mobile und Turtle Beach Atom koppeln per Bluetooth nur mit Android"),
    ("Bluetooth kennt diese Grenzen nicht", "blog/usb-c-vs-bluetooth/index.html",
     "Ultimate Mobile und Turtle Beach Atom koppeln per Bluetooth nur mit Android"),
    ("für Shooter optimierten Layout", "products.json (claim des ROG Tessen)",
     "das Listing nennt kein Shooter-Layout"),
    ("18 mm Konsolen-Joysticks", "controller/android/asus-rog-tessen-review/index.html",
     "18 mm ist laut Asus die Hoehe des rechten Sticks"),
    ("zeigen aber: Die Verarbeitung schwankt", "controller/universal/gamesir-x2s-review/index.html",
     "keine Rezension im Abzug nennt das"),
    ("Der Griff fällt kleiner aus als beim G8", "products.json (claim des X2s)",
     "kein Abzug vergleicht die Griffe von X2s und G8"),
    ("Kleinerer Griff als G8", "controller/universal/gamesir-x2s-review/index.html",
     "kein Abzug vergleicht die Griffe von X2s und G8"),
    ("nennen wir in unserem Test die Verarbeitung als Schwachpunkt", "marken/gamesir/index.html",
     "der X2s-Test nennt die Verarbeitung nicht mehr, im Abzug steht dazu nichts"),
    ("wer ihn am iPhone nutzen will, prüft", "scripts/gen_brand_sections.py",
     "der X3 Pro ist laut Titel und Plattformfeld seines Listings nur fuer Android"),
    ("spannen das Handy direkt ein und sind die kompakteste Lösung", "scripts/gen_hubs.py",
     "am kompaktesten ist der M4 Snap-On, und der spannt das Handy nicht ein"),
    ("Call of Duty: Warzone Mobile", "scripts/gen_hubs.py",
     "Activision hat die Server am 17.04.2026 abgeschaltet (support.activision.com)"),
    ('Bluetooth-Controller werden erkannt und gesperrt', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('USB-C-Clip-Controller werden in manchen Modi', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('manche Server akzeptieren sie, andere nicht', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Trigger sind die sicherste Hardware-Verbesserung', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('erkennt das Spiel externe Eingabegeräte an ihren Eingabeprofilen', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('von einem Fingertipp technisch nicht zu unterscheiden', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('erzeugen keine erkennbaren Eingabesignale', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Sie gelten als Hardware-Hilfe wie ein Griff', 'blog/trigger-erlaubt-pubg/index.html',
     'das Turnier-Regelwerk verlangt fuer Zusatzgeraete jeder Art eine Genehmigung (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Erlaubt sind sie dort ebenfalls', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('kombinieren Wettkampf-Spieler Trigger fast immer', 'blog/trigger-erlaubt-pubg/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('welche Trigger du bedenkenlos nutzen kannst', 'index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Warum wird mein Bluetooth-Controller in PUBG Mobile gesperrt?', 'scripts/gen_hubs.py',
     'die Frage setzt eine Sperre voraus, fuer die es keinen Beleg gibt (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('die im Touch-Matchmaking bleiben', 'blog/mobile-gaming-setup/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('offiziell kein Controller-Support im normalen Matchmaking', 'blog/welche-spiele-controller/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('wie Touch-Eingaben zählen', 'blog/welche-spiele-controller/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('voll controller-kompatibel', 'blog/welche-spiele-controller/index.html',
     'Activision nennt eine feste Liste, alles andere ist nicht offiziell unterstuetzt (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Für diese Spiele sind Clip-Controller oder Trigger die bessere Wahl', 'controller/beste/index.html',
     'Call of Duty: Mobile unterstuetzt Controller offiziell (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('von den Nutzungsbedingungen gedeckt', 'scripts/gen_content.py',
     'die Nutzungsbedingungen von KRAFTON verbieten nicht autorisierte Geraete (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('unter professionellen Spielern Standard', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('unter Wettkampf-Spielern ist das der Standard', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('im kompetitiven Mobile-Gaming die mit Abstand verbreitetste Lösung', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Ja, uneingeschränkt. Sie verändern keine Eingaben', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('Größen fallen klein aus', 'scripts/gen_content.py',
     'es gibt nur eine Groesse; eine Rezension nennt sie zu klein, eine passend (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('bester Stückpreis', 'scripts/gen_content.py',
     'das RXKFIGX-Pack kostet je Huelse weniger (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('fährt mit diesem Pack am günstigsten', 'scripts/gen_content.py',
     'das RXKFIGX-Pack kostet je Huelse weniger (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('leiern schneller aus als Marken-Sets', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('gilt als etwas langlebiger und hygienischer', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Handwäsche mit mildem Waschmittel ist unproblematisch', 'scripts/gen_content.py',
     'kein Listing und keine Rezension sagt etwas zum Waschen (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Kein anderes Sleeve-Set im deutschen Markt', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('halten bei täglicher Nutzung mehrere Monate', 'scripts/gen_content.py',
     'eine Rezension nennt fast ein halbes Jahr bei zwei bis sieben Stunden pro Woche (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Polyester ist Silber- und Carbonfaser hier schlicht unterlegen', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Polyester leitet schlechter als Silber-/Carbonfaser', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('verstellbar für jede Fingergröße', 'produkte/index.html',
     'an den Huelsen laesst sich nichts verstellen (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Silberfasern verbessern die Touchscreen-Präzision', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('das funktioniert auf jedem kapazitiven Touchscreen', 'blog/finger-sleeves-sinnvoll/index.html',
     'eine Rezension aus Italien berichtet das Gegenteil (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Sie sind waschbar, verlieren aber mit der Zeit', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Waschen verlängert die Lebensdauer', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Im Zweifel eine Nummer enger wählen', 'blog/finger-sleeves-sinnvoll/index.html',
     'keins der vier Sets hat eine Groessenwahl (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Einen kleineren, aber messbaren Effekt: Die Reibung auf dem Glas sinkt', 'blog/finger-sleeves-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Alle getesteten Modelle findest du in der', 'blog/finger-sleeves-sinnvoll/index.html',
     'wir testen nicht selbst, wir werten Angaben und Rezensionen aus'),
    ('passen immer und jedem', 'geschenke/index.html',
     'laut Rezensionen zu klein, zu eng oder zu locker (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('passen jedem und lösen ein echtes Problem', 'blog/geschenke-fuer-mobile-gamer/index.html',
     'laut Rezensionen zu klein, zu eng oder zu locker (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('MagSafe + Clip', 'scripts/gen_content.py',
     'der FunCooler 6 hat keine Klammer, er haelt nur per Magnet (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('per MagSafe oder Clip', 'scripts/gen_content.py',
     'der FunCooler 6 hat keine Klammer, er haelt nur per Magnet (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Netzteil ≥20W', 'zubehoer/handy-kuehler/index.html',
     'der Hersteller nennt mehr als 20 Watt fuer die beste Leistung, nicht als Pflicht (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Benötigt zwingend ≥20W', 'scripts/gen_content.py',
     'der Hersteller nennt mehr als 20 Watt fuer die beste Leistung, nicht als Pflicht (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('bleibt das Handy auch nach Stunden leistungsstabil', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('MagSafe-Montage (iPhone) + Clip-Option', 'scripts/gen_content.py',
     'unser Listing ist die Android-Ausfuehrung mit Klammern, die iPhone-Version ist ein eigener Artikel (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('per Klemm-Mechanik an praktisch jedem Smartphone', 'scripts/gen_content.py',
     'der Hersteller nennt Android und 67 bis 88 mm Breite (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('hält Flaggschiff-Handys auch in langen Sessions unter der Drossel-Grenze', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('kühlt mindestens gleichwertig', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('MagSafe-Halterung und App-Steuerung', 'blog/handy-kuehler-sinnvoll/index.html',
     'ohne Magnetring haelt der FunCooler 6 nicht, das gehoert zur Empfehlung (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Peltier-Kühler, Lüfterkühler und MagSafe', 'zubehoer/handy-kuehler/index.html',
     'alle drei Kuehler bei uns arbeiten mit Peltier-Element'),
    ('Teure Peltier-Kühler bieten mehr', 'zubehoer/handy-kuehler/index.html',
     'der teuerste Kuehler bei uns ist der am schlechtesten bewertete'),
    ('mit dünner Hülle klappt das meist noch', 'scripts/gen_content.py',
     'zur Huelle sagt das Listing von RISOKA nichts (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('die beigelegten Polster', 'scripts/gen_content.py',
     'dem AK77 liegen laut Listing keine Polster bei (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('USB-Kontakte', 'produkte/index.html',
     'der kleine Ozkak arbeitet mechanisch und hat keinen USB-Anschluss (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('das verhindert Korrosion', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Wer sich die 10 Minuten nimmt, ist danach zufrieden', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('die Klemmen wirken einfacher als beim Ozkak-Pendant', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Abstriche in der Verarbeitungskonstanz', 'scripts/gen_content.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Schnellfeuer mit 5 einstellbaren Stufen', 'scripts/gen_content.py',
     'Stufe 1 ist der normale Schuss, Schnellfeuer sind die Stufen 2 bis 5 (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Dicke Hüllen musst du abnehmen (max. ~10 mm', 'scripts/gen_content.py',
     'zur Huelle sagt das Listing nichts, zwei Kaeufer lassen sie dran (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('die kapazitive Übertragung funktioniert durch übliche Schutzschichten', 'blog/trigger-erlaubt-pubg/index.html',
     'das haengt vom Set ab, die Listings nennen verschiedene Grenzen (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Gute Modelle nicht: Kontaktflächen und Klemmen sind gummiert', 'blog/trigger-erlaubt-pubg/index.html',
     'eine Rezension zum AK77 berichtet von Kratzern am Rahmen ohne Huelle (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Eine dicke Schutzhülle ist der häufigste Grund', 'scripts/gen_zubehoer_sections.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md)'),
    ('Alle modernen Clip-Controller nutzen diesen Anschluss', 'controller/ios/index.html',
     'mehrere Modelle bei uns verbinden sich nur per Bluetooth'),
    ('senken die Temperatur um 5–10°C', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Peltier-Kühler sind deutlich effektiver', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('spürbare Leistungseinbußen nach 20–30 Minuten', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Die ersten 20 bis 30 Minuten laufen butterweich', 'blog/handy-kuehler-sinnvoll/index.html',
     'Digital Trends nennt rund 5 Minuten, Macwelt die ersten Minuten (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('er verhindert den Einbruch nach den ersten 20 bis 30 Minuten', 'blog/handy-kuehler-sinnvoll/index.html',
     'Digital Trends nennt rund 5 Minuten, Macwelt die ersten Minuten (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('das Laden ist neben der Grafik der größte Hitzetreiber', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Diese zwei Handgriffe bringen oft mehr als jede Hardware', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Weniger Hitze ist gut für Akku und Elektronik', 'blog/handy-kuehler-sinnvoll/index.html',
     'Kondenswasser kann dem Handy schaden, das gehoert zur Antwort (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('dann bleibt vom Kühler vor allem ein angenehmeres Griffgefühl', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Bei leichtem Wärmeproblem reicht ein Lüfter', 'blog/handy-kuehler-sinnvoll/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('sinnvoll oder Hype?', 'blog/handy-kuehler-sinnvoll/index.html',
     'alter Titel des Kuehler-Ratgebers, er heisst jetzt "Handy-Kuehler sinnvoll? Was sechs Tests gemessen haben"'),
    ('bei kurzen Runden tut es das meist nicht', 'zubehoer/handy-kuehler/index.html',
     'im Test von Macwelt sank die Leistung schon in den ersten Minuten (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('hängt stärker vom Spiel ab als vom Gerät', 'scripts/gen_zubehoer_sections.py',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Peltier kühlt deutlich stärker', 'zubehoer/handy-kuehler/index.html',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Löst Überhitzungsprobleme', 'controller/android/gamesir-x3-pro-review/index.html',
     'zum X3 Pro haben wir keine Messreihe mit und ohne Kuehler gefunden (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('kein anderer Controller kühlt gleichzeitig', 'controller/android/gamesir-x3-pro-review/index.html',
     'das gilt nur fuer unser Sortiment'),
    ('hält dein Handy beim Gaming kühl', 'controller/android/gamesir-x3-pro-review/index.html',
     'zum X3 Pro haben wir keine Messreihe mit und ohne Kuehler gefunden (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('hält das Handy bei langen Sessions kühl', 'controller/android/gamesir-x3-pro-review/index.html',
     'zum X3 Pro haben wir keine Messreihe mit und ohne Kuehler gefunden (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('wirkt dem Leistungs-Throttling bei langen Sessions entgegen', 'assets/data/longtail.json',
     'dazu gibt es Messwerte, die stehen jetzt da (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('die das Smartphone zum Throtteln bringen, war das ein echtes Argument', 'assets/data/longtail.json',
     'dafuer gibt es keinen Beleg (brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md)'),
    ('Diese aktuell kaufbaren Modelle decken denselben Einsatzzweck ab', 'scripts/gen_longtail.py',
     'auf drei Seiten war eins davon nicht lieferbar'),
    ('mit laufendem Hersteller-Support', 'scripts/gen_longtail.py',
     'dafuer gibt es keinen Beleg'),
    ('KRAFTON verbietet in seinen Nutzungsbedingungen', 'blog/controller-verbindet-nicht/index.html',
     'gelesen haben wir die koreanische Ausgabe, das steht dabei (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('KRAFTON zählt in seinen Nutzungsbedingungen', 'scripts/gen_content.py',
     'gelesen haben wir die koreanische Ausgabe, das steht dabei (brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md)'),
    ('ist speziell für die iPhone-15/16/17-Serie gemacht', 'blog/controller-iphone-15-16-usb-c/index.html',
     'der Backbone One (2. Gen) passt auch an Android mit USB-C (products.json, worksOn)'),
    ('Controller-Klasse ohne Fehlkauf-Risiko', 'blog/geschenke-fuer-mobile-gamer/index.html',
     'der 8BitDo Ultimate 2C aus dieser Klasse läuft nicht am iPhone'),
    ('einfache Tasten ohne Weg', 'scripts/gen_content.py',
     'die Rezension nennt L2 und R2 des Trust ganz normale Tasten, mehr nicht (Abzug S. 6)'),
    ('ist die Datenbasis noch dünn, aber unauffällig', 'scripts/gen_content.py',
     'die einzige deutsche Rezension zum MGP-BT2 im Abzug vergibt einen Stern, drei Tasten gingen nicht (Abzug S. 4)'),
    ('nativ controller-kompatibel. Auf Android gibt es keine native Unterstützung', 'blog/welche-spiele-controller/index.html',
     'Genshin Impact kennt Controller unter Android seit Version 5.5, Maerz 2025 (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('läuft auf dem iPhone direkt, auf Android über eine Mapping-App', 'blog/welche-spiele-controller/index.html',
     'Genshin Impact kennt Controller unter Android seit Version 5.5, Maerz 2025 (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('auf iOS läuft es inzwischen wieder über Cloud-Dienste', 'blog/welche-spiele-controller/index.html',
     'Fortnite gibt es am iPhone in der EU seit August 2024 als App im Epic Games Store (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Auf dem iPhone spielst du es über Cloud-Dienste', 'blog/welche-spiele-controller/index.html',
     'Fortnite gibt es am iPhone in der EU seit August 2024 als App im Epic Games Store (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Kategorie „Controller-Unterstützung“', 'blog/welche-spiele-controller/index.html',
     'Google Play kennzeichnet die Spiele mit dem Hinweis „Gamepad“ (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('PS Remote Play ist offiziell nur auf iOS', 'blog/cloud-gaming-smartphone/index.html',
     'Sony bietet die App fuer iPhone und Android an (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('und der kompletten Konsolen-Bibliothek', 'index.html',
     'kein Dienst hat alle Spiele, GTA 6 zum Beispiel gibt es aus der Cloud nicht am Handy (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('perfekt auf PS Remote Play abgestimmt', 'blog/gamesir-oder-backbone/index.html',
     'Sony nennt sie fuer PS Remote Play, mehr ist nicht belegt (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Perfekt für PS5 Remote Play', 'controller/ios/backbone-one-ps-review/index.html',
     'Sony nennt sie fuer PS Remote Play, mehr ist nicht belegt (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Hunderte, darunter Genshin Impact', 'scripts/gen_hubs.py',
     'die Zahl ist nicht belegt (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Zur Streaming-Verzögerung kommt die Bluetooth-Latenz dazu', 'scripts/gen_content.py',
     'GameStar und GamingTrend bemerkten beim Scuf Nomad keine nennenswerte Verzoegerung (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('Bluetooth statt Kabel: spürbare Latenz', 'scripts/gen_content.py',
     'GameStar und GamingTrend bemerkten beim Scuf Nomad keine nennenswerte Verzoegerung (brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md)'),
    ('in rund einer Millisekunde', 'blog/usb-c-vs-bluetooth/index.html',
     'das war der Takt der Abfrage, nicht die Verzoegerung (brain/03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md)'),
    ('merkt sich immer nur eine Bluetooth-Verbindung', 'blog/controller-mit-handy-verbinden/index.html',
     'Sony nennt vier Plaetze (brain/03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md)'),
    ('Ein Kabel reduziert die Eingabeverzögerung', 'blog/controller-mit-handy-verbinden/index.html',
     'beim DualSense hat Gamepadla am Kabel 11 und per Bluetooth 6 ms gemessen (brain/03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md)'),
    ('Makroaufnahme zweier zerlegter Analogstick-Module', 'blog/hall-effect-vs-tmr/index.html',
     'das Bild war erzeugt und zeigte einen Stick, den es so nicht gibt'),
    ('Im Blindtest merken die meisten Spieler', 'blog/hall-effect-vs-tmr/index.html',
     'einen Blindtest gab es nicht, auch kein fremder Test ist belegt (brain/03-research/raw/messwerte/2026-12-23-stick-drift-hall-tmr.md)'),
    ('laufen Controller besonders rund', 'controller/android/index.html',
     'mit Samsung DeX oder Game Booster, ohne Quelle. Belegt ist die Automatische Sperre (brain/03-research/raw/messwerte/2026-12-23-samsung-galaxy.md)'),
    ('merken sich meist nur eine aktive Verbindung', 'blog/controller-verbindet-nicht/index.html',
     'der DualSense merkt sich vier Geraete (brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md)'),
    ('gelten Android 10 bis 12 und iOS 14.5 als Mindestvoraussetzung', 'blog/controller-verbindet-nicht/index.html',
     'je Controller ist eine andere Version belegt (brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md)'),
    ('ein schwacher Akku meldet sich oft zuerst durch Aussetzer', 'blog/controller-verbindet-nicht/index.html',
     'dafuer gibt es keine Quelle'),
    ('Ein aktives VPN kann die Gerätesuche', 'blog/controller-verbindet-nicht/index.html',
     'dafuer gibt es keine Quelle'),
]
# REPOWEIT statt pro Datei. Die Bindung an EINE Datei hat am 30.09. vier Befunde
# überleben lassen: Dieselbe widerlegte Aussage über den Ultimate 2C stand unverändert
# auf sechs weiteren Seiten, zwei davon in FAQPage-Schemas. Eine widerlegte Aussage ist
# überall widerlegt, nicht nur dort, wo sie zuerst auffiel.
for _s, _hinweis, _grund in VERBOTEN:
    for _f in _zu_pruefen:
        if _s in open(_f, encoding='utf-8').read():
            err(f"WIDERLEGT: \"{_s}\" steht in {_f} — {_grund}")

# (Die frühere Einzelfall-Prüfung für 8bitdo-ultimate-mobile steht nicht mehr hier:
# Sie prüfte die ANWESENHEIT des richtigen Werts in EINER Datei, direkt unter dem
# Kommentar, der genau das verbietet. Abgedeckt ist der Fall längst durch den
# Generator-Abgleich (6c) und das Fließtext-Audit, beide repoweit.)

# ---------- 8 · Datenabgeleitete Superlative nachrechnen (§A6, 30.09.2026) ----------
# Mehrere Claims und Texte behaupten Spitzen- oder Alleinstellungen, die sich aus
# products.json berechnen lassen. Der Amazon-Abgleich vom 30.09. hat fuenf davon
# stumm gekippt, obwohl jede einzelne Zahl im Text belegt war. Diese Invariante
# rechnet sie bei jedem Lauf neu.
def _bew(p):
    # Haertung: Ein Nicht-String-Wert oder ein fehlendes Bew.-Feld liess die Aufrufer mit
    # TypeError bzw. TypeError beim Vergleich abbrechen, statt zu melden. Rueckgabe ist
    # jetzt immer ein Paar; (0.0, 0) heisst "keine lesbare Bewertung", und die
    # Behauptungen darueber werden dann vom Gate als gekippt gemeldet.
    if p is None:
        return (0.0, 0)
    m = re.match(r'([\d,]+)\s*\(([\d.]+)\)', _spec_wie(p, 'Bew'))
    if m:
        return float(m.group(1).replace(',', '.')), int(m.group(2).replace('.', ''))
    return 0.0, 0

def _preis(p):
    # Delegiert, damit es nicht zwei Preisregeln gibt. Der Unterschied bleibt bewusst:
    # hier ist 0 der Ersatzwert, weil die Aufrufer sortieren und vergleichen.
    return _preis_zahl(p) or 0

_ctrl = [p for p in items if p.get('type') == 'controller' and _bew(p)[0]]
_zub = [p for p in items if p.get('type') != 'controller' and _bew(p)[1]]
_kuehler = [p for p in items if 'ühler' in _pfeld(p, 'name') or 'Cooler' in _pfeld(p, 'name')]
_gs = [p for p in items if p.get('brand') == 'GameSir']
_razer = [p for p in items if p.get('brand') == 'Razer' and _bew(p)[0]]

def _produkt(_slug):
    """products.json-Eintrag zu einem Slug, oder None mit Meldung.

    `next(p for p in items if p['slug'] == ...)` ohne Default warf StopIteration, sobald
    ein Produkt umbenannt oder entfernt wurde: alles danach lief nicht mehr, und keine
    Meldung nannte die Ursache.
    """
    _t = next((p for p in items if p.get('slug') == _slug), None)
    if _t is None:
        err(f'§A1: products.json kennt den Slug "{_slug}" nicht mehr — eine Aussage '
            f'darueber laesst sich nicht pruefen (umbenannt oder entfernt?)')
    return _t


def _nicht_leer(_menge, _was):
    """Meldet statt mit ValueError abzubrechen, wenn eine Menge leer ist.

    Ein neuer Controller ohne `detail`-Feld liess `max()` mit "iterable argument is empty"
    sterben, womit alles danach nicht mehr lief und keine Meldung die Ursache nannte --
    dieselbe Klasse wie die Nicht-String-Werte, nur eine Zeile weiter.
    """
    if not _menge:
        err(f'§A1: die Menge "{_was}" ist leer, eine Aussage darueber laesst sich nicht '
            f'pruefen — products.json geaendert (fehlendes Feld, anderer type)?')
        return False
    return True


def _behauptung(bedingung, text):
    if not bedingung:
        err(f"SUPERLATIV gekippt (§A6): {text}")

# Die Aussagen stehen so in den Claims und auf den Marken-Seiten.
_behauptung(_nicht_leer(_razer, "_razer") and max(_razer, key=lambda p: _bew(p)[0])['slug'] == 'razer-kishi-v3',
            '"der bestbewertete Razer" gilt nicht mehr fuer den Kishi V3')
_behauptung(_nicht_leer(_zub, "_zub") and max(_zub, key=lambda p: _bew(p)[1])['slug'] == 'risoka-finger-sleeves',
            '"unser meistbewertetes Zubehoer" gilt nicht mehr fuer die RISOKA Sleeves')
_behauptung(_nicht_leer(_ctrl, "_ctrl") and min(_ctrl, key=lambda p: _bew(p)[0])['slug'] == 'turtle-beach-atom',
            '"am schwaechsten bewerteter Controller" gilt nicht mehr fuer den Turtle Beach Atom')
_behauptung(_nicht_leer(_kuehler, "_kuehler") and min(_kuehler, key=lambda p: _bew(p)[0])['slug'] == 'razer-phone-cooler',
            '"schwaechste Bewertung im Kuehler-Segment" gilt nicht mehr fuer den Razer Phone Cooler')
# Bis zum 21.12.2026 stand hier die Pruefung '"der einzige GameSir mit BT und USB-C" gilt
# fuer den G8 Plus'. Sie hat eine FALSCHE Aussage bewacht: Unsere ASIN B0FYQ1SHHS ist die
# MFi-Variante und haengt nur per USB-C am Geraet (Amazon-Abzug vom 08.07.2026, A+-Tabelle).
# Ein Gate, das Text gegen den Datenkern haelt, bestaetigt auch einen falschen Datenkern;
# es ersetzt keinen Beleg. Dieselbe Stelle bewacht jetzt die Verbindungs-Gruppen, die der
# GameSir-Text auf /marken/gamesir/ nennt ("Nur USB-C", "Nur Bluetooth").
_gs_ctrl = [p for p in _gs if p.get('type') == 'controller']
_gs_funk = re.compile(r'(?i)(?<![\w-])(?:BT|bluetooth)(?![\w])')
_gs_usb = {p['slug'] for p in _gs_ctrl
           if 'USB' in _spec(p, 'Verb.') and not _gs_funk.search(_spec(p, 'Verb.'))}
_gs_bt = {p['slug'] for p in _gs_ctrl
          if _gs_funk.search(_spec(p, 'Verb.')) and 'USB' not in _spec(p, 'Verb.')}
_behauptung(_gs_usb == {'gamesir-x5-lite', 'gamesir-g8-galileo', 'gamesir-g8-plus', 'gamesir-x3-pro'}
            and _gs_bt == {'gamesir-x2s'} and len(_gs_ctrl) == 5,
            'die Verbindungs-Gruppen im GameSir-Text ("Nur USB-C": X5 Lite, G8 Galileo, G8 Plus, '
            'dazu der X3 Pro; "Nur Bluetooth": X2s) passen nicht mehr zum Datenkern')
_tab = {p['slug'] for p in items if 'tablet' in _pliste(p, 'worksOn')}
_behauptung({'gamesir-x5-lite', 'gamesir-g8-plus'} <= _tab and 'razer-kishi-v3' not in _tab,
            'die Tablet-Zuordnung im Razer- oder GameSir-Text passt nicht mehr zu worksOn')
# „Günstiger als G8 Plus und Kishi V3" steht auf der Seite zum Kishi Ultra. preiswelle.py zieht die drei Preise nach, das Wort nicht
_ku, _g8p, _v3 = (next((p for p in items if p.get('slug') == _s), {}) for _s in ('razer-kishi-ultra', 'gamesir-g8-plus', 'razer-kishi-v3'))
_behauptung(0 < _preis(_ku) < min(_preis(_g8p), _preis(_v3)),
            'der Razer Kishi Ultra ist nicht mehr guenstiger als G8 Plus und Kishi V3, das steht so auf seiner Seite (scripts/gen_content.py)')
# Titel und Description von blog/guenstige-handy-controller nennen den Einstiegspreis
# fuer Hall-Effect-Sticks. Er stand dort bei 20 EUR, als der Ultimate 2C noch so viel
# kostete, und wurde beim Abgleich stumm falsch.
_hall = [p for p in items if 'Hall' in _spec(p, 'Sticks') and _preis_zahl(p) is not None]
if _hall:
    _guenstigster = min(_hall, key=_preis_zahl)
    _preis_hall = str(_preis_zahl(_guenstigster))
    # REPOWEIT auf ABWESENHEIT des falschen Werts pruefen, nicht auf Anwesenheit des
    # richtigen an EINER Stelle. Am 30.09. stand "Hall-Effect ab 20 Euro" auf vier
    # weiteren Seiten, eine davon im FAQPage-Schema, waehrend die gebundene Seite
    # laengst korrigiert war. Schwellenaussagen wie "ab 20 Euro" faengt keine
    # Preisregel, weil sie zu keinem Produkt gehoeren - nur diese Invariante.
    # Schreibweisen per grep aus dem Bestand gesammelt, nicht erfunden: Hall-Effect (435x),
    # Hall-Effekt (19x), Hall-Sensorik (17x), Hall-Sensor/-en (14x), driftfrei* (111x),
    # Drift-Schutz (5x). "Hall-Effekt" mit k und das grossgeschriebene "Driftfreie"
    # fehlten und schalteten die Invariante fuer diese Stellen still ab.
    _falsch = [str(x) for x in range(5, int(_preis_hall))]
    # Vollstaendig gegrept, nicht ergaenzt: Hall-Effect 443x, Hall-Sticks 98x,
    # Driftfreie 54x, driftfrei* 64x, Hall-Effekt 21x, Hall-Sensorik 18x,
    # Hall-Trigger 10x, Hall-Sensor/-en 15x, Drift-Schutz 5x, Hall-Technik 4x.
    # "Hall-Sticks" mit 98 Vorkommen hat in der letzten Runde gefehlt.
    _HALLWORT = (r'Hall[- ]?Effe[ck]t\w*|Halleffekt\w*|Hall[- ](?:Sensor|Stick|Trigger|Technik)\w*'
                 r'|drift[- ]?frei\w*|Drift[- ]Schutz')
    _muster = re.compile(r'(?:' + _HALLWORT + r')[^.!?]{0,90}?'
                         r'\b(?:ab|für|schon für|bereits ab)\s*(?:etwa |rund |ca\. )?('
                         + '|'.join(_falsch) + r')(?:,-)?\s*[ -]?(?:€|Euro|EUR)(?!\s*(?:mehr|weniger|Aufpreis|Aufschlag))'
                         r'|\b(?:ab|für|schon für|bereits ab)\s*(?:etwa |rund |ca\. )?('
                         + '|'.join(_falsch) + r')(?:,-)?\s*[ -]?(?:€|Euro|EUR)(?!\s*(?:mehr|weniger|Aufpreis|Aufschlag))'
                         r'[^.!?]{0,90}?(?:' + _HALLWORT + r')', re.I)
    # VERNEINTE Erwaehnungen sind kein Versprechen. Beim Vollabgleich am 06.10.2026 hat
    # dieses Gate den Satz "Potentiometer-Sticks (kein Hall-Effect) und eine Haptik, die
    # man fuer 23 € erwarten darf" als „verspricht Hall-Effect ab 23 EUR" gemeldet --
    # der Satz sagt das Gegenteil. Ausgeloest hat es eine Preisaenderung (34 -> 23 €),
    # die den Abstand zur Schwelle umgedreht hat; der Fehlalarm lag aber schon vorher im
    # Muster. Ein Gate, das wahre Saetze rot macht, wird abgeschaltet oder umgangen.
    _NEIN = re.compile(r'\b(?:kein|keine[mnrs]?|ohne|statt|nicht|verzichtet auf|'
                       r'fehlen|fehlt|mangelt)\s*$', re.I)
    _HALL_RE = re.compile(_HALLWORT, re.I)

    def _verneint(_text, _von, _bis):
        """True, wenn JEDE Hall-Erwaehnung in diesem Fenster verneint ist.

        Reicht eine unverneinte, ist die Aussage ein Versprechen und wird gemeldet.
        Geprueft werden die 40 Zeichen vor dem Begriff -- weiter zurueck wuerde ein
        "kein" aus dem Vorsatz die echte Zusage im Folgesatz decken.
        """
        _fenster = _text[max(0, _von - 40):_bis]
        _versatz = _von - max(0, _von - 40)
        _treffer = list(_HALL_RE.finditer(_fenster))
        if not _treffer:
            return False
        return all(_NEIN.search(_fenster[max(0, _h.start() - 24):_h.start()])
                   for _h in _treffer if _h.end() > _versatz or _h.start() >= _versatz)

    # Eingerueckt: Die Schleife stand ausserhalb ihres Guards und lief in einen
    # NameError, sobald kein Hall-Produkt gefunden wurde - alles danach lief nie.
    for _f in _zu_pruefen:
        _htxt = _lies(_f)
        for _mm in _muster.finditer(_htxt):
            if _verneint(_htxt, _mm.start(), _mm.end()):
                continue
            err(f"SUPERLATIV gekippt (§A6): {_f} verspricht Hall-Effect ab "
                f"{_mm.group(1) or _mm.group(2)} EUR, guenstigster Hall-Controller ist "
                f"{_guenstigster['slug']} mit {_preis_hall} EUR")

# ---------- §A5 · Verfuegbarkeit gegen den Datenkern ----------
# "Verfügbar" stand bis zum 06.10.2026 197 Mal als Literal im Markup und kam aus NICHTS:
# products.json hatte kein solches Feld, fuenf Renderer behaupteten es unabhaengig
# voneinander, und beim Vollabgleich war die Aussage fuer 6 von 42 Produkten nachweislich
# falsch -- darunter der Backbone Pro, der mit "190 € · Verfügbar" bewarb, waehrend Amazon
# "Derzeit nicht verfügbar" sagte UND die ASIN auf eine andere umleitete.
#
# Jetzt kommt sie aus `stock`. Dieses Gate haelt die Ausspielungen zusammen:
#   1 das Badge auf jeder Karte (ueber data-product im <article> aufgeloest)
#   2 `offers.availability` im Product-Schema -- Google liest das Schema, nicht den Absatz
# Was es NICHT prueft: ob `stock` selbst stimmt. Das ist eine Amazon-Lesung (§A5) und
# steht im Beleg unter 03-research/raw/amazon/.
_BADGE = re.compile(r'<span class="(in-stock|out-stock|used-stock)">([^<]*)</span>')
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _am in re.finditer(r'<article class="pcard[^"]*"', _h):
        _ende = _h.find('</article>', _am.end())
        if _ende < 0:
            continue
        _blk = _h[_am.start():_ende]
        _dm = re.search(r'data-product="([^"]+)"', _blk)
        if not _dm:
            continue
        _p = next((x for x in items if x.get('slug') == _dm.group(1)), None)
        if not _p:
            continue
        _bm = _BADGE.search(_blk)
        if not _bm:
            # Kein Badge ist kein Fehler (Bestenlisten-Karten tragen eins, andere
            # Darstellungen nicht), aber ein VERFUEGBARKEITSTEXT ohne Badge-Klasse waere
            # die alte Luecke: hartkodiert und ungeprueft.
            if re.search(r'>\s*(?:Verf(?:ü|ue)gbar|Nicht verf(?:ü|ue)gbar|Nur gebraucht'
                         r'|Nur Drittanbieter)\s*<', _blk):
                err(f"§A5: {_f} Karte {_p['slug']} nennt eine Verfuegbarkeit ausserhalb "
                    f"der Badge-Klassen (in-stock/out-stock/used-stock) — dort prueft sie "
                    f"niemand gegen products.json")
            continue
        if _bm.group(2) != _STOCK_LABEL.get(_stock(_p), ''):
            err(f"§A5: {_f} Karte {_p['slug']} zeigt \"{_bm.group(2)}\", products.json "
                f"fuehrt stock={_pfeld(_p, 'stock')!r} "
                f"(= \"{_STOCK_LABEL.get(_stock(_p), '')}\")")
        elif _bm.group(1) != _STOCK_KLASSE.get(_stock(_p)):
            err(f"§A5: {_f} Karte {_p['slug']} traegt die Klasse \"{_bm.group(1)}\", zu "
                f"stock={_pfeld(_p, 'stock')!r} gehoert \"{_STOCK_KLASSE.get(_stock(_p))}\" "
                f"— die Farbe sagt dann etwas anderes als der Text")

# PREISBAENDER als Ueberschrift ("Unter 20 Euro", "50 bis 100 Euro", "Ab 100 Euro"):
# Jede Produktkarte unter so einer Ueberschrift muss ins Band passen. Der Preis-Sync
# zieht die Karte nach, die Ueberschrift nicht -- auf /geschenke/ stand der Kishi Ultra
# mit 63 € unter "Ab 100 Euro: Premium" (gefunden vom Pruefer am 06.10.2026, aelter als
# der Vollabgleich). Das Fliesstext-Audit kann es nicht sehen: Eine Bandgrenze ist eine
# Schwelle und gehoert zu keinem Produkt, sie wird dort ausdruecklich ausgenommen.
_BAND = re.compile(r'<h[23][^>]*>\s*(Unter|Ab|ab)?\s*(\d+)(?:\s*bis\s*(\d+))?'
                   r'\s*(?:Euro|€)[^<]{0,60}</h[23]>')
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _marken = [(_m.start(), _m) for _m in _BAND.finditer(_h)]
    for _i, (_pos, _m) in enumerate(_marken):
        _ende = _marken[_i + 1][0] if _i + 1 < len(_marken) else len(_h)
        # Ein Band endet auch an der naechsten Ueberschrift ohne Preis (22.12.2026): Der Abschnitt
        # "So schenkst du richtig" stand sonst im Band "Ab 100 Euro", und ein Link darin auf ein
        # Produkt fuer 46 Euro galt als Karte im falschen Band. Kartennamen sind auch <h2>, tragen
        # aber eine Klasse und beenden nichts.
        _naechste = re.search(r'<h2(?![^>]*\bpcard-name\b)[^>]*>', _h[_m.end():_ende])
        if _naechste:
            _ende = _m.end() + _naechste.start()
        _wort = (_m.group(1) or '').lower()
        _a, _b = int(_m.group(2)), (int(_m.group(3)) if _m.group(3) else None)
        # Karten UND Prosa-Links: Auf `blog/geschenke-fuer-mobile-gamer/` sind die
        # Baender aus verlinkten Produktnamen gebaut, nicht aus Karten -- die erste
        # Fassung prueft dort nichts (Pruefbericht Runde 2, Befund f). Beide Wege
        # ueber dieselbe Regel, Reihenfolge egal.
        _ziele = list(re.findall(r'data-product="([^"]+)"', _h[_pos:_ende]))
        _nach_detail = {(x.get('detail') or '').strip(): x.get('slug') for x in items
                        if (x.get('detail') or '').strip()}
        _ziele += [_nach_detail[_z] for _z in re.findall(r'href="(/[^"]+/)"',
                                                         _h[_pos:_ende])
                   if _z in _nach_detail]
        for _slug in dict.fromkeys(_ziele):
            _q = next((x for x in items if x.get('slug') == _slug), None)
            _pz = _preis_zahl(_q) if _q else None
            if _pz is None:
                continue
            if _wort == 'unter':
                _ok = _pz < _a
            elif _wort == 'ab':
                _ok = _pz >= _a
            elif _b is not None:
                _ok = _a <= _pz <= _b
            else:
                continue          # "100 Euro" ohne Wort und ohne Spanne: keine Bandgrenze
            if not _ok:
                err(f"§A1: {_f} fuehrt {_slug} ({_q['price']}) unter der Ueberschrift "
                    f"\"{re.sub(chr(60) + '[^' + chr(62) + ']*' + chr(62), '', _m.group(0))}\" "
                    f"— die Karte passt nicht ins Preisband")

# WAS DIESE GATE-FAMILIE NICHT KANN, ausdruecklich (Pruefbericht Runde 2, Befund g):
# Eine Verfuegbarkeitsaussage im FLIESSTEXT ("Der Backbone Pro ist sofort lieferbar")
# wird nicht geprueft. Ein Muster dafuer waere ein Fehlalarm-Generator: Dieselben Woerter
# stehen harmlos in "PS Remote Play ist nur auf iOS verfuegbar" und "pruefe, ob ein
# System-Update verfuegbar ist", und ein Gate, das wahre Saetze rot macht, wird umgangen
# (siehe die Verneinungs-Ausnahme im Hall-Gate). Gemessen wurde stattdessen der Bestand:
# ueber alle 127 Seiten gibt es heute **0** positive Verfuegbarkeitsaussagen ueber eines
# der 6 nicht kaufbaren Produkte. Geprueft sind Badge, Kaufbox und Schema; der
# Fliesstext bleibt Handarbeit, und das steht hier, damit niemand ihn fuer gedeckt haelt.

# TITEL-QUELLEN einer Seite muessen dieselben Euro-Betraege nennen. <title>, og:title,
# twitter:title, die <h1> und die Article-`headline` sind Fassungen DESSELBEN Satzes;
# wenn sie verschiedene Preise nennen, ist eine davon beim letzten Nachzug liegen
# geblieben. Genau das stand am 06.10.2026 auf `blog/guenstige-handy-controller/`: Title,
# og und twitter sagten "ab 30 €", H1, headline und Breadcrumb "ab 28 €" (Pruefbericht
# Runde 2, B5). Kein Preisgate erreicht es, weil "ab N €" ueberall als SCHWELLE gilt und
# Schwellen zu keinem Produkt gehoeren -- aber ein Widerspruch zwischen zwei Fassungen
# desselben Titels braucht gar kein Produktwissen.
def _euros(_s):
    return sorted(set(re.findall(r'(?<![\d,.])(\d{1,4})\s*(?:€|Euro\b)', _s or '')))


for _f in pages:
    _h = _lies(_f)
    _t = re.search(r'<title>([^<]*)</title>', _h)
    _h1 = re.search(r'<h1[^>]*>(.*?)</h1>', _h, re.S)
    _q = {
        '<title>': _euros(_t.group(1) if _t else ''),
        '<h1>': _euros(re.sub(r'<[^>]*>', '', _h1.group(1)) if _h1 else ''),
        'headline': _euros(' '.join(re.findall(r'"headline"\s*:\s*"([^"]*)"', _h))),
        'og:title': _euros(' '.join(re.findall(
            r'property="og:title"\s+content="([^"]*)"', _h))),
        'twitter:title': _euros(' '.join(re.findall(
            r'name="twitter:title"\s+content="([^"]*)"', _h))),
    }
    # (hiess bis 21.12.2026 _nicht_leer und ueberschrieb damit die Hilfsfunktion oben)
    _mit_betrag = {_k: _v for _k, _v in _q.items() if _v}
    if len({tuple(_v) for _v in _mit_betrag.values()}) > 1:
        err(f"§A1: {_f} nennt in den Fassungen desselben Titels verschiedene "
            f"Euro-Betraege: "
            + ' · '.join(f'{_k} {_v}' for _k, _v in _mit_betrag.items())
            + " — eine davon ist beim letzten Preis-Nachzug liegen geblieben")

# Ein Verfuegbarkeits-Badge DARF NUR an einer Karte stehen, die products.json kennt.
# Gemessen am 06.10.2026: 200 von 201 Badges lagen im Gate-Umfang, eines nicht -- die
# ROG-Phone-Karte auf /gaming-phones/ behauptete "Verfügbar" fuer ein Geraet, zu dem wir
# keinerlei Datenquelle fuehren. Ohne diese Regel ist jedes neue Badge ausserhalb einer
# Produktkarte wieder eine Behauptung ohne Beleg, genau wie die 197 vorher.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    for _bm in re.finditer(r'<span class="(?:in-stock|out-stock|used-stock)">[^<]*</span>',
                           _h):
        _am = None
        for _a in re.finditer(r'<article[^>]*class="[^"]*pcard[^"]*"[^>]*>', _h):
            _e = _h.find('</article>', _a.end())
            if _a.start() < _bm.start() < (_e if _e > 0 else len(_h)):
                _am = _h[_a.start():_e]
                break
        if _am is None or not re.search(r'data-product="([^"]+)"', _am):
            err(f"§A5: {_f} fuehrt ein Verfuegbarkeits-Badge ausserhalb einer "
                f"Produktkarte mit data-product — dort prueft es niemand gegen "
                f"products.json")
            continue
        _slug = re.search(r'data-product="([^"]+)"', _am).group(1)
        if not any(x.get('slug') == _slug for x in items):
            err(f"§A5: {_f} fuehrt ein Verfuegbarkeits-Badge fuer \"{_slug}\", das "
                f"products.json nicht kennt")

# Die Verfuegbarkeits-Zeile der KAUFLEISTE. Sie stand bis zum 06.10.2026 als Literal
# ("✓ Auf Amazon verfügbar") auf 33 Produktseiten und war die 33-fache Ausnahme von der
# Regel, die das Karten-Badge an diesem Tag bekommen hat: Auf drei Seiten behauptete sie
# Verfuegbarkeit, waehrend das Schema derselben Seite OutOfStock fuehrte, und auf drei
# weiteren fehlte sie ganz -- ausgerechnet bei drei der sechs nicht kaufbaren Produkte.
# Das erste §A5-Gate hat das NICHT gefunden, weil es nur Karten las; gefunden hat es der
# Pruefer. Deshalb prueft dieses Gate drei Dinge: Text, Klasse und ANWESENHEIT.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _rel_dir = os.path.dirname(_f.replace(os.sep, '/'))
    _tr = [x for x in items if (x.get('detail') or '').strip('/') == _rel_dir]
    if len(_tr) != 1:
        continue
    _p = _tr[0]
    if 'class="cta-box"' not in _h:
        continue
    _cms = list(re.finditer(r'<div class="cta-available([^"]*)">([^<]*)</div>', _h))
    if len(_cms) > 1:
        err(f"§A5: {_f} fuehrt {len(_cms)} Verfuegbarkeits-Zeilen in der Kaufbox — "
            f"eine Seite sagt ihre Lage einmal, und ein Gate, das nur die erste liest, "
            f"deckt die zweite")
    _cm = _cms[0] if _cms else None
    if not _cm:
        err(f"§A5: {_f} hat eine Kaufbox ohne Verfuegbarkeits-Zeile — Preis und "
            f"Kauf-Knopf stehen da, die Lage nicht ("
            f"'python3 scripts/sync_product_values.py')")
        continue
    if _cm.group(2) != _STOCK_CTA.get(_stock(_p), ''):
        err(f"§A5: {_f} Kaufbox zeigt \"{_cm.group(2)}\", zu "
            f"stock={_pfeld(_p, 'stock')!r} gehoert "
            f"\"{_STOCK_CTA.get(_stock(_p), '')}\"")
    elif _cm.group(1).strip() != (_stock(_p) or 'nein'):
        err(f"§A5: {_f} Kaufbox traegt die Klasse \"{_cm.group(1).strip()}\", zu "
            f"stock={_pfeld(_p, 'stock')!r} gehoert \"{_stock(_p)}\" — die Farbe sagt "
            f"dann etwas anderes als der Text")

# Preise in ATTRIBUTWERTEN (meta description, og/twitter, title, alt). Das Fliesstext-
# Audit laesst dort jede Summe und jede Differenz der Seitenprodukte zu -- eine Regel,
# die im Fliesstext noetig ist ("52 € Preisunterschied"), in einer Meta-Description aber
# zu weit: Auf der Kishi-V3-Seite blieb "für 88 €" dreimal stehen, weil 124 − 36 = 88 in
# der erlaubten Menge lag. In einer Description steht ein Produktpreis, keine Rechnung.
# Gemessen ueber alle 42 Detailseiten: genau diese eine Stelle, 0 Fehlalarme.
try:
    from audit_prosa import (attribut_text as _attr, produkte_im_kontext as _kontext,
                             preis as _ap_preis, kein_produktpreis as _keinpreis)
except Exception as _e:
    _attr = None
    err(f"§A1: Attributpreis-Pruefung nicht ladbar ({type(_e).__name__}: {_e})")
if _attr:
  try:
    # ALLE Seiten, nicht nur Produktdetailseiten. Die enge Fassung hat genau den Fall
    # nicht gesehen, fuer den sie gebaut war: Auf `blog/guenstige-handy-controller/`
    # standen Title, og:title und twitter:title auf "ab 30 €", waehrend H1, headline und
    # Breadcrumb derselben Seite "ab 28 €" sagten (Pruefbericht Runde 2, B5/Befund d).
    # Gemessen ueber alle 127 Seiten: genau ein Treffer, 0 Fehlalarme.
    for _f in pages:
          _h = _lies(_f)
          _ps = _kontext(_f, _h)
          if not _ps:
              continue
          _erlaubt = {_ap_preis(x) for x in _ps}
          _at = _attr(_h)
          for _m in re.finditer(r'(?<![\d,.])(\d{1,4})\s*(?:€|Euro\b)', _at):
              if _keinpreis(_at, _m.start(), _m.end()):
                  continue
              # Eine STATISTIK ist kein Produktpreis. Die Preisfrage-Seite nennt in ihrer
              # Description den Median des Sortiments ("typisch 48 €"); er gehoert
              # absichtlich zu keinem Produkt und wird vom Generator gerechnet. Ohne
              # diese Ausnahme meldet das Gate die einzige Seite rot, deren Aufgabe
              # genau solche Zahlen sind.
              if re.search(r'(?:typisch|Median|im Mittel|im Schnitt|durchschnittlich|'
                           r'Durchschnitt)\w*\s*$',
                           _at[max(0, _m.start() - 30):_m.start()], re.I):
                  continue
              if int(_m.group(1)) in _erlaubt:
                  continue
              err(f"§A1: {_f} nennt in einem Attributwert (Description/Title/alt) "
                  f"{_m.group(1)} €, das zu keinem Produkt dieser Seite gehoert — "
                  f"Summen und Differenzen zaehlen hier NICHT, eine Description nennt "
                  f"einen Preis, keine Rechnung")
  except Exception as _e:
    err(f"§A1: Attributpreis-Pruefung abgebrochen ({type(_e).__name__}: {_e}) — die "
        f"Preise in Descriptions und Titles sind in diesem Lauf NICHT geprueft")

# `offers.availability` gegen den Datenkern. Fehlt das Feld, ist das KEIN Fehler: Sechs
# aeltere Review-Schemas fuehren gar kein `offers` (eigener Merkposten in STATUS). Eine
# FALSCHE Angabe ist einer -- und genau die waere vor dem 06.10. entstanden, weil alle
# 36 Vorkommen "InStock" als Literal trugen.
for _f in pages:
    _h = open(_f, encoding='utf-8').read()
    _rel_dir = os.path.dirname(_f.replace(os.sep, '/'))
    _treffer = [x for x in items if (x.get('detail') or '').strip('/') == _rel_dir]
    if len(_treffer) != 1:
        continue
    _p = _treffer[0]
    for _av in re.finditer(r'"availability"\s*:\s*"([^"]+)"', _h):
        if _av.group(1) != _STOCK_SCHEMA.get(_stock(_p)):
            err(f"§A5/§A4: {_f} fuehrt im Schema availability \"{_av.group(1)}\", zu "
                f"stock={_pfeld(_p, 'stock')!r} gehoert "
                f"\"{_STOCK_SCHEMA.get(_stock(_p))}\" — Google liest das Schema")

# Die Deal-Schwellen auf /black-friday/ sind eine RECHNUNG, nicht ein Text: Die Seite nennt ihre Regel selbst ("stark, wenn es rund 20 Prozent unter dem
# Regulärpreis liegt"). Beim Vollabgleich am 06.10.2026 waren sechs von sieben Schwellen gekippt, und zwar stumm: Den Regulärpreis zog der Preis-Sync nach, die
# daraus gerechnete Spalte tippte jemand. Beim G8 Galileo stand "68 € regulär, starker Deal unter 65 €", das sind 4 Prozent. Seit dem 30.12.2026 schreibt
# sync_deals.py die Liste. Geprueft wird die fertige Seite: Regel aus dem Text, Preis und ASIN aus dem Datenkern, Knopf nur, wo wir empfehlen, jede Zeile lesbar.
_BF = 'black-friday/index.html'
try:
    import sync_deals as _deals
    for _befund in _deals.befunde():
        err(f'§A5: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A5: scripts/sync_deals.py brach ab, die Deal-Schwellen sind UNGEPRUEFT: {type(_e).__name__}: {_e}')

# Der naechste Black Friday ist eine Rechnung: der Tag nach dem vierten Donnerstag im November.
# Bis zum 22.12.2026 kuendigte die Seite fuer den 27.11.2026 Live-Preise an, die nie kamen,
# und stand 25 Tage danach noch so da. Ein vergangener Termin gibt deshalb hier eine
# WARNUNG, keinen Fehler: Der Kalender soll keinen fremden Commit sperren. Gelesen wird der
# Text samt Metas und Schema; jeder Novembertag mit Jahreszahl muss der Black Friday oder der
# Cyber Monday seines Jahres sein.
if os.path.exists(_BF):
    import datetime as _dt
    _bft = _text_und_metas(open(_BF, encoding='utf-8').read())
    def _bf_tag(_jahr):
        return _dt.date(_jahr, 11, 1 + (3 - _dt.date(_jahr, 11, 1).weekday()) % 7 + 22)
    _termine = {(int(_j), int(_t)) for _t, _j in re.findall(r'\b(\d{1,2})\.\s*(?:November|11\.)\s*(\d{4})\b', _bft)}
    _satz = re.findall(r'Am Freitag, (\d+)\. November (\d{4})\. Der Cyber Monday folgt am (\d+)\. (\w+)\.', _bft)
    if len(_satz) != 2 or len(set(_satz)) != 1:
        err(f"§A5: {_BF} nennt den naechsten Black Friday nicht zweimal gleich (sichtbar und im Schema) als "
            f"\"Am Freitag, N. November JJJJ. Der Cyber Monday folgt am N. Monat.\" (gelesen: {_satz})")
    else:
        _soll_bf = _bf_tag(int(_satz[0][1])); _soll_cm = _soll_bf + _dt.timedelta(days=3)
        if (int(_satz[0][2]), _satz[0][3]) != (_soll_cm.day, {11: 'November', 12: 'Dezember'}[_soll_cm.month]):
            err(f"§A5: {_BF} nennt als Cyber Monday den {_satz[0][2]}. {_satz[0][3]}, drei Tage nach dem "
                f"Black Friday ist der {_soll_cm:%d.%m.}")
        if _soll_bf < _dt.date.today():
            warn(f"{_BF} nennt als naechsten Black Friday den {_soll_bf:%d.%m.%Y}, der ist vorbei")
    for _j, _t in sorted(_termine):
        if _dt.date(_j, 11, 1) + _dt.timedelta(days=_t - 1) not in (_bf_tag(_j), _bf_tag(_j) + _dt.timedelta(days=3)):
            err(f"§A5: {_BF} nennt den {_t}. November {_j}. Black Friday ist der {_bf_tag(_j).day}., der Tag "
                f"nach dem vierten Donnerstag.")

# marken/razer nennt den Preisabstand V3 -> V3 Pro als Prozentzahl. Prozentaussagen
# entgehen jeder Wertpruefung, weil die Zahl in keinem Produkt steht: Sie ist erst aus
# zwei Preisen berechenbar. Nach dem Abgleich kippen sie stumm.
_p_v3 = next((p for p in items if p['slug'] == 'razer-kishi-v3'), None)
_p_v3p = next((p for p in items if p['slug'] == 'razer-kishi-v3-pro'), None)
if _p_v3 and _p_v3p:
    _ma, _mb = _preis_zahl(_p_v3), _preis_zahl(_p_v3p)
    if _ma is None or _mb is None:
        # Ohne lesbaren Preis liess .group(1) hier mit AttributeError abbrechen statt
        # zu melden -- die letzte der Stellen aus dem Robustheits-Befund.
        err('§A1: Preis von razer-kishi-v3 oder -v3-pro ist nicht lesbar, die '
            'Aufpreis-Aussage laesst sich nicht pruefen')
    _a, _b = _ma or 0, _mb or 0
    _prozent = round((_b - _a) / _a * 100) if _a else 0
    _rf = 'marken/razer/index.html'
    if os.path.exists(_rf):
        _rh = open(_rf, encoding='utf-8').read()
        for _pm in re.finditer(r'rund (\d+) Prozent teurere', _rh):
            if int(_pm.group(1)) != _prozent:
                err(f"SUPERLATIV gekippt (§A6): {_rf} nennt {_pm.group(1)} Prozent Aufpreis "
                    f"V3 -> V3 Pro, aus products.json sind es {_prozent} Prozent")

_v3, _v3p = _produkt('razer-kishi-v3'), _produkt('razer-kishi-v3-pro')
_behauptung(_v3 is not None and _v3p is not None and _bew(_v3)[0] >= _bew(_v3p)[0],
            '"der Mehrpreis kostet Zufriedenheit" gilt nicht mehr: der V3 Pro liegt jetzt vorn')

# ---------- §A5 · Gewichtsangaben gegen den Datenkern (21.12.2026) ----------
# Bis zum 21.12.2026 standen fuenf Gewichtsangaben auf vier Testseiten, die NIRGENDS
# belegt waren: nicht in products.json, nicht unter 03-research/raw/amazon/. Eine Seite
# widersprach sich dabei selbst (Turtle Beach Atom: "ca. 181 g" in der Spec-Tabelle,
# "Leicht (140 g)" in der Pro-Liste). Der offene Punkt in LOOP-STATE zaehlte vier
# Stellen, die Messung ueber alle Seiten fand fuenf: "Ultrakompakt (138 g)" beim
# Backbone One PS trug das belegte Gewicht des GESCHWISTERS (Backbone One 2. Gen).
#
# Zwei Stufen, weil genau dieser fuenfte Fall eine einstufige Regel durchlaeuft:
#   1 Auf der EIGENEN Detailseite eines Produkts zaehlt nur das eigene Gewicht aus dem
#     Datenkern (`claim` oder `specs`). Karten anderer Produkte auf derselben Seite sind
#     davon ausgenommen und fallen unter Stufe 2.
#   2 Ueberall sonst (Hubs, Blog, Vergleiche, llms.txt) muss die Zahl wenigstens das
#     Gewicht IRGENDEINES Produkts im Datenkern sein.
# Stufe 2 prueft die Zuordnung Zahl zu Produkt NICHT. "Der G8 Galileo wiegt 138 g"
# liefe durch. Das ist die ehrliche Grenze dieser Stufe; sie haelt erfundene Zahlen
# draussen, keine vertauschten. Ihr Deckungsraum wird deshalb gemessen statt geschaetzt
# (§A5, Vorschrift 1): Anteil der zulaessigen Werte am Bereich 20 bis 600 Gramm.
#
# Identitaet statt Teilstring (§A5, Vorschrift 3): eigenstaendiges Zahl-Token, weder
# Wortzeichen noch Dezimalnachbarn davor, kein Wortzeichen danach. "5G", "2,4 GHz" und
# "30 gratis" treffen nicht.
_GRAMM = re.compile(r'(?<![\w,.])(\d{2,4}(?:,\d)?)\s?(?:g|Gramm)(?!\w)')


def _kern_gewichte(_p):
    return set(_GRAMM.findall(' \u00b6 '.join(
        [_pfeld(_p, 'claim')] + [f'{_k} {_v}' for _k, _v in _spec_paare(_p)])))


_gew_je_detail = {}
_gew_alle = set()
for _p in items:
    if not isinstance(_p, dict):
        continue
    _gw = _kern_gewichte(_p)
    _gew_alle |= _gw
    _gew_je_detail[_pfeld(_p, 'detail').strip('/') + '/index.html'] = (_pfeld(_p, 'slug'), _gw)

_GEW_BEREICH = range(20, 601)
_gew_anteil = len({_g for _g in _gew_alle if _g.isdigit() and int(_g) in _GEW_BEREICH}) / len(_GEW_BEREICH)
if _gew_anteil > 0.05:
    err(f"§A5: Stufe 2 des Gewichts-Gates laesst {_gew_anteil:.0%} aller Werte von 20 bis "
        f"600 Gramm zu — das ist keine Pruefung mehr. Die Zuordnung Zahl zu Produkt muss "
        f"dann geprueft werden, nicht nur die Zahl")

_KARTE_BLOCK = re.compile(r'<article class="pcard\b.*?</article>', re.S)
for _f in pages + ['llms.txt']:
    if not os.path.exists(_f):
        continue
    _roh = open(_f, encoding='utf-8').read()
    if _f in _gew_je_detail:
        _slug, _eigen = _gew_je_detail[_f]
        _karten = ' \u00b6 '.join(_KARTE_BLOCK.findall(_roh))
        _rest = _KARTE_BLOCK.sub(' ', _roh)
        for _g in sorted(set(_GRAMM.findall(_text_und_metas(_rest))) - _eigen):
            err(f"§A5: {_f} nennt {_g} g, im Datenkern steht fuer {_slug} "
                f"{'kein Gewicht' if not _eigen else ' / '.join(sorted(_eigen)) + ' g'}. "
                f"Ein Gewicht kommt mit Beleg in products.json oder gar nicht auf die Seite")
        _pruef = _text_und_metas(_karten) if _karten else ''
    else:
        _pruef = _text_und_metas(_roh) if _f.endswith('.html') else _roh
    for _g in sorted(set(_GRAMM.findall(_pruef)) - _gew_alle):
        err(f"§A5: {_f} nennt {_g} g, kein Produkt im Datenkern traegt dieses Gewicht. "
            f"Ein Gewicht kommt mit Beleg in products.json oder gar nicht auf die Seite")

# ---------- §A2/§A7/§D · Kopfzeile, Leiste, Fotos, Rangliste (22.12.2026) ----------
# Sechs Dinge aus dem Design-Paket, die still kaputtgehen, weil keine Seite dabei falsch
# AUSSIEHT, solange man sie nicht auf einem Handy oder ohne JavaScript oeffnet. Einen Browser
# hat dieses Gate nicht, es liest, was in den Dateien steht.
#
# 1 · FESTE HOEHEN DER KOPFZEILE. Die statische Fassung (sync_header.py) traegt nur den
#     Schriftzug, main.js setzt Bildmarke und Suchfeld dazu. Solange die Hoehe aus dem
#     Inhalt kam, sprang JEDE Seite beim Laden um 30 px, auf dem Handy um 57 px (gemessen am
#     21.12.2026). Erlaubt ist fuer die drei Zeilen nur eine Hoehe in px oder eine Variable
#     aus :root, die ueberall in px steht. Geprueft wird in style.css jede Regel mit genau
#     diesem Selektor, auch in @media, dazu position und top der .site-header. WAS ES NICHT
#     KANN: eine Regel mit anderem Selektor (.site-header .header-main) oder im <style> einer
#     Seite, andere Eigenschaften (min-height, block-size, all), Inhalt, der hoeher ist.
# 2 · WECHSEL DER VERTRAUENSLEISTE. Auf dem Handy zeigt die Leiste ihre Aussagen
#     nacheinander. Jede braucht ihre eigene animation-delay, gleich weit versetzt. Eine
#     vierte Aussage in main.js laege sonst genau ueber der ersten. WAS ES NICHT KANN: lesen,
#     was IN @keyframes tsWechsel steht (wie lange eine Aussage zu sehen ist), und merken, dass
#     eine spaetere Kurzform "animation:" die Verzoegerung wieder aufhebt.
# 3 · BILDDATEIEN. Jede eigene Datei aus src und srcset (<img>, <source>) und aus url() im HTML
#     einer Seite gibt es, in genau dieser Schreibweise (der Server unterscheidet Gross und
#     Klein). Relative Adressen werden aufgeloest wie im Browser. WAS ES NICHT KANN: Adressen auf
#     fremden Servern pruefen, Bilder aus style.css, und ob der Inhalt zur Endung passt.
# 4 · DAS FOTO IM ERSTEN BILDSCHIRM der Startseite laedt mit Vorrang.
# 5 · ERZEUGTE FOTOS (§A7) sind im Bild als KI-generiert beschriftet und stehen nicht auf
#     Produkt- und Testseiten. Als erzeugt gilt jede eigene Bilddatei aus Punkt 3, ausser .svg
#     und den Orten aus _KEIN_ERZEUGTES: Logo, Produktbilder, Vorschaubild, Autorenbild, zeichnung/
#     (gezeichnete Titelbilder, die niemand fuer ein Foto haelt) und der gemischte Ordner
#     ratgeber/, der damit ungeprueft bleibt. Ein eigenes Foto braucht einen eigenen Ordner in
#     dieser Liste. Ob in zeichnung/ wirklich nur Zeichnungen liegen, sieht das Gate nicht. Der aeltere Bestand ist unbeschriftet; das zu aendern,
#     entscheidet Yasin (STATUS, Punkt 8). Ausgenommen sind genau die Motive aus _ALT_MOTIVE,
#     auch in den Breiten aus _BREITEN und mit anderer Endung, auf den Seiten aus
#     _ALT_OHNE_HINWEIS. Beide Listen duerfen nur kuerzer werden. WAS ES NICHT KANN: merken,
#     dass unter einem alten Namen ein neues Bild liegt, eine Marke im Foto erkennen, und ob
#     die Beschriftung zu SEHEN ist (hidden, display: none).
# 6 · KEIN EINBLENDEN BEIM SCROLLEN. §A7 schliesst es seit dem 08.07. bewusst aus. Im
#     Design-Paket stand es trotzdem, fertig gebaut; gefunden hat es das Nachlesen im
#     Gesetz, kein Gate. Gelesen werden die Seiten und alle .js und .css unter assets/. WAS ES
#     NICHT KANN: ein Einblenden erkennen, das von Hand am scroll-Ereignis haengt, oder einen
#     Weg, den das Muster nicht nennt.
def _tag_attr(_tag, _name):
    """Wert eines Attributs, mit doppelten, einfachen oder ohne Anfuehrungszeichen."""
    _m = re.search(r'(?<![\w-])' + _name + r'\s*=\s*(?:"([^"]*)"|' + r"'([^']*)'" + r'|([^\s"' + r"'>]+))",
                   _tag, re.I)
    return html.unescape(next(x for x in _m.groups() if x is not None)) if _m else ''

try:
    from css_kaskade import regeln as _css_regeln
    # Kommentare VOR dem Zerlegen entfernen: `regeln()` haengt einen Kommentar, der direkt
    # vor einer Regel steht, an deren Selektor.
    _stil_regeln = _css_regeln(re.sub(r'/\*.*?\*/', ' ', open('assets/css/style.css',
                               encoding='utf-8').read(), flags=re.S), 'style.css')
except Exception as _e:
    _stil_regeln = None
    err(f"§D: assets/css/style.css laesst sich nicht in Regeln zerlegen ({_e}) — die "
        f"Pruefung der Kopfzeile faellt damit aus")

def _css_werte(_selektor, _name):
    """(Wert, unter @media?) aus jeder Regel, deren Selektorliste genau diesen Selektor fuehrt."""
    return [(' '.join(_w.split()), bool(_bed)) for _s, _d, _q, _bed in _stil_regeln
            if _selektor in [_x.strip() for _x in _s.split(',')]
            for _w in re.findall(r'(?i)(?<![\w-])' + re.escape(_name) + r'\s*:\s*([^;]+)', _d)]

def _feste_hoehe(_wert):
    _v = re.fullmatch(r'var\((--[\w-]+)\)', _wert)
    if not _v:
        return bool(re.fullmatch(r'\d+(?:\.\d+)?px', _wert))
    _def = _css_werte(':root', _v.group(1))
    _anderswo = [_s for _s, _d, _q, _bed in _stil_regeln
                 if _s.strip() != ':root' and re.search(r'(?<![\w-])' + re.escape(_v.group(1)) + r'\s*:', _d)]
    return not _anderswo and any(not _b for _, _b in _def) and all(
        re.fullmatch(r'\d+(?:\.\d+)?px', _w) for _w, _ in _def)

if _stil_regeln is not None:
    # §C2: Amazons Pflichtsatz im Footer bleibt zu sehen und zu lesen, auf dem Handy wie am Rechner. Hier steht, was erlaubt ist. Eine Liste
    # des Verbotenen uebersah den Absatz drumherum, genauere Selektoren und das Verschieben. Nicht gesehen: die Farbe und alles ueber dem Absatz
    _satz_css = {'.foot-affiliate': {'font-size', 'color', 'line-height', 'padding'},
                 '.foot-affiliate strong': {'display', 'margin-bottom', 'font-size', 'font-weight', 'color'}}
    _px = [_w for _w, _ in _css_werte('.foot-affiliate strong', 'font-size')]
    _klein = [_w for _w in _px if not re.fullmatch(r'\d+(?:\.\d+)?px', _w) or float(_w[:-2]) < 13]
    _fremd = [f'{_x.strip()} {{ {_n}: {_w.strip()} }}' for _s, _d, _q, _bed in _stil_regeln for _x in _s.split(',') if 'foot-affiliate' in _x
              for _n, _w in re.findall(r'([\w-]+)\s*:\s*([^;]+)', _d)
              if _n not in _satz_css.get(_x.strip(), ()) or _n == 'display' and _w.strip() != 'block']
    if not _px or _klein or _fremd:
        err(f"§C2: Amazons Pflichtsatz im Footer muss sichtbar und mindestens 13 px gross sein, erlaubt ist in style.css nur, was hier in verify.py steht. "
            f"Gefunden: {', '.join(_klein + _fremd) or '.foot-affiliate strong ohne font-size'}")
    for _sel in ('.trust-strip', '.header-main', '.nav-link'):
        _hoehen = _css_werte(_sel, 'height')
        if not any(not _b for _, _b in _hoehen) or not all(_feste_hoehe(_w) for _w, _ in _hoehen):
            err(f"§D: {_sel} traegt in style.css keine feste Hoehe (gelesen: "
                f"{', '.join(_w for _w, _ in _hoehen) or 'keine'}) — die statische Kopfzeile und die "
                f"von main.js gebaute werden wieder unterschiedlich hoch, jede Seite springt beim "
                f"Laden (gemessen am 21.12.2026: 30 px am Desktop, 57 px auf dem Handy)")
    if ([_w for _w, _ in _css_werte('.site-header', 'top')] != ['calc(-1 * var(--strip-h))']
            or [_w for _w, _ in _css_werte('.site-header', 'position')] != ['sticky']):
        err("§D: .site-header klebt nicht mehr mit position: sticky und top: calc(-1 * var(--strip-h)) — die "
            "Vertrauensleiste bleibt dann beim Scrollen stehen und die Kopfzeile verdeckt auf dem "
            "Handy wieder rund ein Drittel des Bildschirms")
    try:
        import sync_header as _sh2
        _n_aussagen = len(_sh2.trust_aus_mainjs())
    except (Exception, SystemExit) as _e:
        _n_aussagen = None
        err(f"§A2: Die Aussagen der Vertrauensleiste lassen sich nicht aus main.js lesen: {_e}")
    _dauer = [float(_x) for _w, _ in _css_werte('.trust-strip .ts', 'animation')
              for _x in re.findall(r'\btsWechsel ([\d.]+)s\b', _w)]
    _warte = {int(_m.group(1)): [_w for _w, _ in _css_werte(_m.group(0), 'animation-delay')]
              for _s, _d, _q, _bed in _stil_regeln for _x in _s.split(',')
              if (_m := re.fullmatch(r'\.trust-strip \.ts:nth-child\((\d+)\)', _x.strip()))}
    _warte_s = [float(_w[0][:-1]) for _n, _w in sorted(_warte.items())
                if len(_w) == 1 and re.fullmatch(r'-?(?:\d+|\d*\.\d+)s', _w[0])]
    if _n_aussagen and (not re.search(r'@keyframes\s+tsWechsel\s*\{', open('assets/css/style.css', encoding='utf-8').read())
                        or len(_dauer) != 1 or len(_warte_s) != _n_aussagen or any(
            abs(_b - _a - _dauer[0] / _n_aussagen) > 0.01 for _a, _b in zip(_warte_s, _warte_s[1:]))):
        err(f"§D: main.js fuehrt {_n_aussagen} Aussage(n) in der Vertrauensleiste, style.css "
            f"verzoegert den Wechsel um {[_w for _n, _w in sorted(_warte.items())]} bei "
            f"{_dauer} s Dauer — auf dem Handy liegen Aussagen uebereinander oder eine erscheint "
            f"nie. Jede .ts:nth-child(n) braucht genau eine animation-delay, jede um Dauer durch "
            f"Zahl der Aussagen spaeter als die vorige")

_SCROLL_EFFEKT = re.compile(r'(?i)\b(?:IntersectionObserver|(?:view|scroll|animation)-?timeline|'
                            r'(?:timeline|animation)-?trigger)\b')
_KEIN_ERZEUGTES = tuple('/assets/img/' + _x for _x in (
    'brand/', 'products/', 'products-real/', 'ratgeber/', 'zeichnung/', 'og-default.', 'autor-'))
_BREITEN = '480|640|800|1200'               # nur diese Zahlen am Namensende gelten als Breite
_ALT_OHNE_HINWEIS = {'black-friday/index.html'} | {f'blog/{_a}/index.html' for _a in (
    'controller-fuer-tablet finger-sleeves-sinnvoll '
    'gamesir-oder-backbone geschenke-fuer-mobile-gamer guenstige-handy-controller '
    'handy-kuehler-sinnvoll huellen-kompatibilitaet mobile-gaming-setup '
    'was-ist-ein-smartphone-controller was-kostet-ein-handy-controller').split()}
_ALT_MOTIVE = {f'/assets/img/{_a}' for _a in (
    'black-friday blog/controller-fuer-tablet '
    'blog/finger-sleeves-sinnvoll blog/gamesir-oder-backbone '
    'blog/geschenke-fuer-mobile-gamer blog/guenstige-handy-controller '
    'blog/handy-kuehler-sinnvoll blog/huellen-kompatibilitaet blog/mobile-gaming-setup '
    'blog/was-ist-ein-smartphone-controller blog/was-kostet-ein-handy-controller').split()}
_BILD_TAG = re.compile(r'<(?:img|source)\b(?:"[^"]*"|' + r"'[^']*'" + r'|[^>"' + r"'])*>", re.I)

def _erzeugt(_z):
    """Gilt die eigene Bilddatei _z als erzeugtes Foto?"""
    return not _z.lower().endswith('.svg') and not _z.startswith(_KEIN_ERZEUGTES)

# Ein Raster kleiner Karten teilt sich EINEN Hinweis (§A7), wenn er im selben Abschnitt darunter
# steht. Auf dem Handy sind die Karten rund 160 px breit, da waere mehr Schild als Motiv zu sehen.
_RASTER_MIT_HINWEIS = re.compile(r'<div class="(?:[^"]* )?(?:cat-raster|article-grid)(?: [^"]*)?"(?:(?!</section>).)*?'
                                 r'<p class="bild-hinweis">[^<]*\bKI\b[^<]*</p>', re.S)

def _braucht_schild(_f, _z):
    """Ist _z ein erzeugtes Foto, das auf Seite _f eine Beschriftung braucht?"""
    return _erzeugt(_z) and not (_f in _ALT_OHNE_HINWEIS and re.sub(
        r'(?:-(?:' + _BREITEN + r'))?\.\w+$', '', _z) in _ALT_MOTIVE)

def _bild_ziele(_markup, _seite):
    """Eigene Bildadressen aus src, srcset und url(), aufgeloest von _seite aus, in Reihenfolge."""
    _gelesen, _aus = [], []
    for _tag in _BILD_TAG.findall(_markup):
        _gelesen += [_tag_attr(_tag, 'src')] + [_t.split()[0] for _t in _tag_attr(_tag, 'srcset').split(',') if _t.strip()]
    _gelesen += re.findall(r'(?i)\burl\(\s*["' + r"']?([^\"')\s]+)", html.unescape(_markup))
    for _z in _gelesen:
        _z = re.sub(r'(?i)^(?:https?:)?//(?:www\.)?smartphone-controller\.com(?=/)', '', _z.strip())
        _z = _z.split('?')[0].split('#')[0]
        if not _z or re.match(r'(?i)//|[a-z][a-z0-9+.-]*:', _z):
            continue                          # leer, nur #anker, fremder Server, data:
        _aus.append(os.path.normpath(_z if _z.startswith('/') else
                                     '/' + os.path.join(os.path.dirname(_seite), _z)))
    return _aus

for _f in sorted(set(glob.glob('assets/**/*.js', recursive=True))
                 | set(glob.glob('assets/**/*.css', recursive=True))) + pages:
    try:
        _roh = open(_f, encoding='utf-8').read()
    except OSError:
        continue                              # dass die Datei fehlt, steht schon oben
    _m = _SCROLL_EFFEKT.search(_roh)
    if _m:
        err(f"§A7: {_f} benutzt {_m.group(0)} — Einblenden beim Scrollen ist bewusst "
            f"ausgeschlossen (Entscheidung vom 08.07.). Dient es etwas anderem, gehoert die "
            f"Ausnahme mit Begruendung an diese Stelle")
    if _f not in pages:
        continue
    _h = re.sub(r'<!--.*?-->', ' ', _roh, flags=re.S)
    for _z in sorted(set(_bild_ziele(_h, _f))):
        if not _datei_genau(_z.lstrip('/')):
            err(f"§B5: {_f} bindet das Bild {_z} ein, die Datei gibt es nicht (auch Gross- und "
                f"Kleinschreibung zaehlt)")
    # Erzeugte Fotos: beschriftet, und nie wo ein Leser ein Testfoto erwartet
    if (_f.startswith('produkte/') and _f != 'produkte/index.html') or '-review/' in _f:
        for _z in sorted({_z for _z in _bild_ziele(_h, _f) if _erzeugt(_z)}):
            err(f"§A7: {_f} zeigt das erzeugte Bild {_z} — auf Produkt- und Testseiten erwartet "
                f"ein Leser ein echtes Foto")
        continue
    _offen, _vorige = _RASTER_MIT_HINWEIS.sub(' ', _h), ''
    for _fig in re.findall(r'<figure\b.*?</figure>', _h, re.S | re.I):
        _offen = _offen.replace(_fig, ' ', 1)
        _text = _klartext(_fig)
        # Zwei Fotos nebeneinander duerfen sich eine Beschriftung in der Mehrzahl teilen.
        _fehlt = [_z for _z in _bild_ziele(_fig, _f) if _braucht_schild(_f, _z)]
        if _fehlt and not (
                'Symbolbild (KI-generiert)' in _text or 'Symbolbilder (KI-generiert)' in _text + _vorige):
            err(f"§A7: {_f}: Das erzeugte Foto {_fehlt[0]} ist nicht als "
                f"\"Symbolbild (KI-generiert)\" beschriftet")
        _vorige = _text
    for _z in sorted({_z for _z in _bild_ziele(_offen, _f) if _braucht_schild(_f, _z)}):
        err(f"§A7: {_f}: Das erzeugte Foto {_z} steht nicht in einem <figure> mit der Beschriftung "
            f"\"Symbolbild (KI-generiert)\" und nicht in einem Kartenraster mit dem Hinweis darunter "
            f"(bild-hinweis)")

if os.path.exists('index.html'):
    _start = re.sub(r'<!--.*?-->', ' ', open('index.html', encoding='utf-8').read(), flags=re.S)
    _hf = next((_x for _x in re.findall(r'<figure\b.*?</figure>', _start, re.S)
                if 'hero-photo' in _tag_attr(_x[:_x.index('>')], 'class').split()), '')
    _hi = re.search(r'<img\b[^>]*>', _hf)
    if not _hi:
        err("§D: index.html hat kein <figure class=\"hero-photo\"> mit <img> mehr — ob das groesste "
            "Bild im ersten Bildschirm mit Vorrang laedt, prueft hier dann niemand")
    elif _tag_attr(_hi.group(0), 'loading').lower() == 'lazy' or \
            _tag_attr(_hi.group(0), 'fetchpriority').lower() != 'high':
        err("§D: Das Foto im ersten Bildschirm der Startseite (hero-photo) muss "
            "fetchpriority=\"high\" tragen und darf nicht loading=\"lazy\" sein — es ist "
            "das groesste Element beim Laden")

# Startseite und Controller-Uebersicht nannten den Kishi V3 als Platz 2, /controller/beste/
# begruendet dort den X5 Lite. Die Rangfolge steht an EINER Stelle, gen_bestenliste.LISTEN.
# Verglichen werden die Folge der Karten, ihre Schilder mit #, data-rank (danach sortiert der
# Knopf "Empfehlung"), Namen und Folge in der ItemList und die Liste im ersten Bildschirm.
# WAS ES NICHT KANN: einen Platz im Fliesstext lesen, ein Schild ohne # oder merken, dass die
# ItemList ganz fehlt.
_rang = [_e[0] for _e in _B6_LISTEN[0]['ordnung']] if _B6_LISTEN else []
_nach_slug = {p.get('slug'): p for p in items if isinstance(p.get('slug'), str)}

def _name_passt(_gezeigt, p):
    """Jedes gezeigte Wort beginnt ein Wort aus Marke und Name ("8BitDo Ult. 2C")."""
    _w = re.findall(r'\w+', f"{p.get('brand')} {p.get('name')}".lower())
    _g = re.findall(r'\w+', _gezeigt.lower())
    return bool(_g) and all(any(_x.startswith(_y) for _x in _w) for _y in _g)

if _rang:
    for _f in ('index.html', 'controller/index.html'):
        if not os.path.isfile(_f):
            continue
        _h = re.sub(r'<!--.*?-->', ' ', open(_f, encoding='utf-8').read(), flags=re.S)
        _karten = [(_tag_attr(_k[:_k.index('>')], 'data-product'), re.search(r'pcard-badge[^>]*>\s*#(\d+)', _k))
                   for _k in re.findall(r'<article\b[^>]*\bpcard\b.*?</article>', _h, re.S)]
        _plaetze = [_rang.index(_s) + 1 for _s, _ in _karten if _s in _rang]
        if len(_plaetze) < 3 or _plaetze != sorted(_plaetze):
            err(f"§A1: {_f} zeigt die Controller in anderer Reihenfolge als /controller/beste/ "
                f"(Plaetze dort: {_plaetze}) — die Rangfolge steht in gen_bestenliste.LISTEN")
        for _s, _n in _karten:
            if _n and _s in _rang and int(_n.group(1)) != _rang.index(_s) + 1:
                err(f"§A1: {_f} nennt {_s} Platz {_n.group(1)}, /controller/beste/ Platz {_rang.index(_s) + 1}")
        _sort = [_tag_attr(_k, 'data-rank') for _k in re.findall(r'<article\b[^>]*\bpcard\b[^>]*>', _h)]
        if (any(_sort) or 'dataset.rank' in _h) and _sort != [str(_i) for _i in range(1, len(_sort) + 1)]:
            err(f"§A1: {_f} sortiert nach data-rank {_sort}, die Karten stehen aber in der Folge 1 bis "
                f"{len(_sort)} — der Knopf \"Empfehlung\" zeigt dann eine andere Reihenfolge")
        for _b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', _h, re.S):
            try:
                _d = json.loads(_b)
            except ValueError:
                continue                      # kaputtes JSON-LD meldet das Schema-Gate
            _graph = _d.get('@graph') if isinstance(_d, dict) else _d
            for _d in _graph if isinstance(_graph, list) else [_d]:
                if not isinstance(_d, dict) or _d.get('@type') != 'ItemList':
                    continue
                _ein = [(str(_i.get('name')), str(_i.get('url')).replace('https://smartphone-controller.com', ''))
                        for _i in _d.get('itemListElement') or [] if isinstance(_i, dict)]
                _soll_l = [_nach_slug.get(_s, {}) for _s in _rang[:len(_ein) or 5]]
                if [_u for _, _u in _ein] != [p.get('detail') for p in _soll_l] or not all(
                        _name_passt(_n, p) for (_n, _), p in zip(_ein, _soll_l)):
                    err(f"§A4: Die ItemList auf {_f} fuehrt {[_n for _n, _ in _ein]}, /controller/beste/ beginnt "
                        f"mit {[p.get('name') for p in _soll_l]} (Name, Ziel und Folge muessen passen)")
    if os.path.exists('index.html'):
        _liste = re.findall(r'<a class="hv-(?:winner|item)" href="([^"]*)">(.*?)</a>', _start, re.S)
        _soll = [_nach_slug.get(_s, {}) for _s in _rang[:5]]
        if [_z for _z, _ in _liste] != [p.get('detail') for p in _soll]:
            err(f"§A1: Die Rangliste im ersten Bildschirm der Startseite fuehrt {[_z for _z, _ in _liste]}, "
                f"/controller/beste/ beginnt mit {[p.get('detail') for p in _soll]}")
        for _i, ((_z, _t), p) in enumerate(zip(_liste, _soll), 1):
            _name = re.search(r'class="name">([^<]*)', _t)
            _platz = re.search(r'class="(?:rank|badge-winner)">\s*#?(\d+)', _t)
            if not _name or not _platz or int(_platz.group(1)) != _i or not _name_passt(html.unescape(_name.group(1)), p):
                err(f"§A1: Die Rangliste der Startseite zeigt auf Platz {_i} "
                    f"\"{_name.group(1) if _name else '?'}\" mit der Ziffer {_platz.group(1) if _platz else '?'}, "
                    f"der Verweis fuehrt aber zu {p.get('name')}")
            if str(p.get('price')) not in re.findall(r'\d+(?:,\d\d)? €', _klartext(_t)):
                err(f"§A1: Die Rangliste der Startseite nennt fuer {_z} nicht {p.get('price')} aus products.json")

# ---------- §A7/§B5 · Eigene Bilder: kleine Fassungen und Fotos im Seitenkopf (22.12.2026) ----------
# Die Blog-Uebersicht lud fuer 18 Vorschaubilder 2,8 MB. sync_bilder.py bindet kleine
# Fassungen ein, haelt die Groessengrenzen und setzt die Kopfbilder der Uebersichtsseiten.
if os.path.exists('scripts/sync_bilder.py'):
    _rbi = _gate('sync_bilder.py', '--check')
    if _rbi.returncode != 0:
        _zeilen = [z for z in _rbi.stdout.splitlines() if z.startswith(('FEHLER', 'WUERDE'))]
        err("§A7/§B5: scripts/sync_bilder.py --check schlaegt fehl — Fix: "
            "'python3 scripts/sync_bilder.py'. " + ' · '.join(_zeilen[:3] or [_rbi.stderr[-200:]]))
else:
    err("§B5: scripts/sync_bilder.py fehlt — dann prueft niemand, ob die Seiten kleine "
        "Bildfassungen laden")

# .faq-item steht nur in style.css. Bis zum 22.12.2026 trugen 48 Seiten eine aeltere Regel dafuer
# im eigenen <style>: 32 bis 36 px zu viel Luft je Karte, der letzten fehlte die Unterkante.
for _f in pages:
    for _st in re.findall(r'<style\b[^>]*>(.*?)</style>', open(_f, encoding='utf-8').read(), re.S | re.I):
        if re.search(r'\.faq-item(?![\w-])', re.sub(r'/\*.*?\*/', ' ', _st, flags=re.S)):
            err(f"§D: {_f} gestaltet .faq-item im eigenen <style> — die Karte gehoert allein "
                f"assets/css/style.css, sonst gelten zwei Fassungen zugleich")

# ---------- §A5/§A6 · Bauform des abxylute S8, Tablet-Zahl im Ratgeber (21.12.2026) ----------
# Die S8-Produktseite nannte ihn ein Gamepad "ohne Klemme" und fuehrte den fehlenden
# Handy-Halter als Schwaeche, im Fliesstext, in der FAQ und im FAQPage-Schema. Yasins
# Amazon-Abzug vom 08.07.2026 zeigt ausziehbare Griffe mit einem Geraet dazwischen und
# nennt Tablets bis 216 mm/8,8 Zoll. Eine erfundene Schwaeche ist genauso ein Verstoss
# gegen §A6 wie eine verschwiegene. Die Woerter sind an DIESE Seite gebunden und nicht
# repoweit verboten: Fuer ein echtes Gamepad ohne Halterung waeren sie richtig. Auf den
# uebrigen Seiten gelten zwei Regeln je Satz mit dem S8: kein "klassisches Gamepad" darin, und
# wenn eine Zollzahl darin steht, muss 8,8 dabei sein.
# WAS DIESES GATE NICHT KANN: eine falsche Bauform in anderen Worten erkennen ("das Handy
# steht daneben"), die Bauform der uebrigen Controller pruefen und eine zweite, falsche
# Zollzahl neben der richtigen sehen ("bis 9 Zoll, nicht nur 8,8 Zoll" bleibt gruen). Es meldet
# auch wahre Saetze: auf der S8-Seite jedes andere Mass in Zoll, mm oder cm (ausgeschriebene Zentimeter und das Zeichen "
# liest es nicht), auf den uebrigen Seiten einen Vergleich, der nur die Zollzahl des anderen
# Geraets nennt.
_s8_seite = 'produkte/abxylute-s8/index.html'
# „iPad Air 11 Zoll" ist der Name eines Geraets, das der S8 laut Angebot nicht nimmt, kein Mass des S8 (30.12.2026)
_ohne_ipad_air = lambda _t: re.sub(r'\biPad Air (?:mit )?11[ \u00a0-]Zoll', 'iPad Air', _t)
_s8 = next((p for p in items if p.get('slug') == 'abxylute-s8'), None)
if _s8 and os.path.exists(_s8_seite):
    # Nur <main>: Kopf- und Fusszeile nennen auf jeder Seite "Mini-Gamepads".
    _s8_text = open(_s8_seite, encoding='utf-8').read()
    _s8_text = _ohne_ipad_air(_text_und_metas(_s8_text[_s8_text.find('<main'):_s8_text.find('</main>')]))
    for _wort in sorted(set(re.findall(r'(?i)\w*(?:klemme|halter|ständer|gamepad)\w*', _s8_text))):
        err(f"§A6: {_s8_seite} schreibt \"{_wort}\" — der S8 hat ausziehbare Griffe "
            f"und haelt das Geraet selbst (Amazon-Abzug vom 08.07.2026, ASIN "
            f"B0FJ1GGMMZ). Ursache in scripts/gen_content.py beheben, dann "
            f"'python3 scripts/gen_pages.py --regen abxylute-s8'")
    # Seit 30.12.2026 steht dort auch, was fremde Tests schreiben (testlage.py): Die Zaehlung und die Faelle prueft testlage.py, ein Satz mit dem
    # Namen eines der Tests darf dessen Mass nennen, und die Kaufkarten gehoeren anderen Modellen. Alles andere ist unser Satz ueber den S8.
    _s8_roh = open(_s8_seite, encoding='utf-8').read()
    from artikelkarten import ohne_bloecke as _ohne_kaufkarten
    _s8_roh = _KARTE_BLOCK.sub(' ', _ohne_kaufkarten(_s8_roh[_s8_roh.find('<main'):_s8_roh.find('</main>')]))
    _s8_roh = re.sub(r'<div class="testlage">.*?</ul></div>\s*</div>|<ul class="tl-(?:tests|faelle)">.*?</ul>', ' ', _s8_roh, flags=re.S)
    # Getrennt wird auch am ¶ zwischen zwei Bloecken: Listenpunkte enden ohne Punkt, sonst gilt die ganze Liste als ein Satz und ein Testname darin nimmt sie aus.
    _s8_eigen = [_x for _x in re.split(r'(?<=[.!?])\s|\u00b6', _ohne_ipad_air(_text_und_metas(_s8_roh))) if not re.search(r'Pocket Tactics|XiaomiToday|EnosTech|console-portable\.fr', _x)]
    _masse = set(re.findall(r'(\d+(?:,\d+)?)[ \u00a0-]?(Zoll|mm|cm)\b', ' '.join(_s8_eigen)))
    if _masse != {('216', 'mm'), ('8,8', 'Zoll')}:
        err(f"§A5: {_s8_seite} nennt die Masse {sorted(_masse)}, das Listing nennt fuer "
            f"Tablets 216 mm und 8,8 Zoll (Amazon-Abzug vom 08.07.2026). Ein Mass aus einem fremden Test braucht dessen Namen im selben Satz")
    _s8_raus = dict(_spec_paare(_s8)).get('Nicht für', '')
    if 'Galaxy S25 Ultra' not in _s8_raus or 'Galaxy Z Fold7' not in _s8_raus:
        err("§A5: abxylute-s8: Im Feld „Nicht für\" fehlen das Galaxy S25 Ultra oder das Galaxy Z Fold7. Ein Bild im Angebot fuehrt "
            "beide unter „Unvereinbar\" (Beleg: 03-research/raw/amazon/2026-12-22-kaufkarten-belege.md)")
    if 'tablet' not in (_s8.get('worksOn') or []):
        err("§A1: abxylute-s8 fuehrt kein 'tablet' in worksOn, sein Listing nennt aber "
            "Tablets bis 216 mm/8,8 Zoll (Amazon-Abzug vom 08.07.2026). Ohne das Tag "
            "fehlt er auf /controller/tablet/")

# Dieselbe Regel fuer den 8BitDo Ultimate Mobile: Das Angebot nennt Handys von 100 bis 170 mm (Amazon-Abzug vom 08.07.2026, ASIN B0DK36N98Q). Auch hier wird jedes andere Mass
# rot, selbst ein wahres („das S25 Ultra misst 162,8 mm"): Handymasse stehen in den Handy-Artikeln.
_8b_seite = 'produkte/8bitdo-ultimate-mobile/index.html'
if os.path.exists(_8b_seite):
    from artikelkarten import ohne_bloecke as _ohne_kaufkarten
    _8b_roh = open(_8b_seite, encoding='utf-8').read()
    _8b_roh = _KARTE_BLOCK.sub(' ', _ohne_kaufkarten(_8b_roh[_8b_roh.find('<main'):_8b_roh.find('</main>')]))
    _8b_masse = set(re.findall(r'(?:(\d+(?:,\d+)?) (?:bis|und) )?(\d+(?:,\d+)?)[ \u00a0-]?(Zoll|mm|cm)\b', _text_und_metas(_8b_roh)))
    if not {('100', '170', 'mm')} <= _8b_masse <= {('100', '170', 'mm'), ('', '170', 'mm')}:
        err(f"§A5: {_8b_seite} nennt die Masse {sorted(_8b_masse)}, das Angebot nennt Handys von 100 bis 170 mm (Amazon-Abzug vom 08.07.2026)")

# Der Xbox Game Pass geht mit dem S8 laut XiaomiToday nur unter Android (30.12.2026). Der Cloud-Gaming-Artikel empfahl ihn genau dafuer am iPhone. Jeder Satz, der beide nennt, sagt
# die Grenze dazu, ebenso jeder Satz zum Game Pass auf seiner Seite und auf seinen Kaufkarten. Was es nicht sieht: ein „nicht", das zu etwas anderem im selben Satz gehoert.
# Ein Satz, der Android nennt und weder iPhone noch iPad, sagt die Grenze schon.
_GP_GRENZE = re.compile(r'(?i)\bnichts?\b|\bnur\b|\bohne Game Pass\b|\bkein\w*\b|\bstatt\b|\bausschließ\w*\b'
                        r'|\b(?:am Android-Handy|unter Android) (?:für den|mit dem) (?:Xbox )?Game Pass\b')
from artikelkarten import KAUFKARTE as _KAUFKARTE
for _f in pages:
    _roh = open(_f, encoding='utf-8').read()
    if 'Game Pass' not in _roh or not re.search(r'\bS8\b', _roh):
        continue
    _s8_karten = [_k for _k in _KAUFKARTE.findall(_roh) if 'data-asin="B0FJ1GGMMZ"' in _k]
    _rest = _KAUFKARTE.sub(' ', _roh)
    for _stueck, _nur_mit_name in [(_k, False) for _k in _s8_karten] + [(_rest, _f != _s8_seite)]:
        for _satz in re.split(r'(?<=[.!?])\s|\u00b6', _text_und_metas(_stueck)):
            if 'Game Pass' in _satz and (not _nur_mit_name or re.search(r'\bS8\b', _satz)) and not _GP_GRENZE.search(_satz) \
                    and ('Android' not in _satz or re.search(r'\biPhone|\biPad|\biOS\b', _satz)):
                err(f"§A5: {_f} nennt den abxylute S8 und den Xbox Game Pass ohne die Grenze: \"{_satz.strip()[:140]}\" — laut XiaomiToday geht das nur unter Android, nicht an iPhone und iPad")

for _f in pages:
    for _satz in re.split(r'(?<=[.!?])\s', _ohne_ipad_air(_text_und_metas(open(_f, encoding='utf-8').read()))):
        if (re.search(r'\bS8\b', _satz)
                and re.search(r'(?i)\bklassisch\w*\s+[\w-]*Gamepad', _satz)):
            err(f"§A5: {_f} nennt den abxylute S8 im selben Satz wie \"klassisches Gamepad\": "
                f"\"{_satz.strip()[:140]}\" — er ist kein klassisches Gamepad, er nimmt das "
                f"Geraet zwischen zwei Griffe. Saetze trennen oder berichtigen")
        _zoll = set(re.findall(r'(\d+(?:,\d+)?)[ \u00a0-]Zoll', _satz)) if re.search(r'\bS8\b', _satz) else set()
        if _zoll and '8,8' not in _zoll:
            err(f"§A5: {_f} nennt neben dem abxylute S8 nur {sorted(_zoll)} Zoll, das Listing "
                f"nennt 8,8 (Amazon-Abzug vom 08.07.2026): \"{_satz.strip()[:140]}\"")

# "Driftfreie Sticks und Tablet-Freigabe verbinden bei uns … Modelle" stand am 01.11.
# auf "genau ein Modell" (falsch, es waren zwei) und waere mit dem S8 erneut falsch
# geworden (es sind drei). Die Zahl wird deshalb gerechnet statt als Wortlaut verboten:
# Controller mit 'tablet' in worksOn, deren Stick-Feld Hall oder TMR nennt.
_ratgeber = 'blog/controller-fuer-tablet/index.html'
if os.path.exists(_ratgeber):
    _zahlwort = {'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'sechs': 6}
    _soll_n = sum(1 for p in items
                  if p.get('type') == 'controller' and 'tablet' in (p.get('worksOn') or [])
                  and any(k.lower().startswith('stick') and re.search(r'(?i)hall|tmr', v)
                          for k, v in _spec_paare(p)))
    _rt = _klartext(open(_ratgeber, encoding='utf-8').read())
    _treffer = re.findall(r'Tablet-Freigabe verbinde[nt] bei uns (?:genau )?(\w+) Modelle?', _rt)
    if not _treffer:
        err(f"§A1: {_ratgeber} nennt die Zahl der Modelle mit Hall- oder TMR-Sticks und "
            f"Tablet-Freigabe nicht mehr in der bekannten Form — das Gate dazu liefe "
            f"sonst leer. Satz wiederherstellen oder das Gate anpassen")
    for _w in _treffer:
        if _zahlwort.get(_w) != _soll_n:
            err(f"§A1: {_ratgeber} schreibt \"{_w} Modelle\" mit Hall- oder TMR-Sticks und "
                f"Tablet-Freigabe, products.json ergibt {_soll_n}")

# "In unserer Tablet-Uebersicht ist der abxylute S8 bei Amazon am besten bewertet"
# und "Am guenstigsten ist der GameSir X5 Lite" (FAQ im Tablet-Ratgeber, seit 22.12.2026).
# Bis dahin stand dort der G8 Plus als bester Tablet-Controller, begruendet mit einem
# Bluetooth, das er nicht hat. Die Aussagen werden gerechnet statt geglaubt, beide ohne
# Gleichstand, unter den Controllern mit 'tablet' in worksOn. Gerechnet wird der Datenkern:
# Einen dritten Satz, der jemand anderen den guenstigsten nennt, sieht diese Pruefung nicht.
# "In unserer Uebersicht" ist Absicht: Auch die Listings von HELLCOOL und Kishi V3 (4,4
# Sterne) werben mit "iPad mini", widersprechen sich aber in ihren eigenen Angaben.
if os.path.exists(_ratgeber):
    _tab_ctrl = [p for p in items
                 if p.get('type') == 'controller' and 'tablet' in (p.get('worksOn') or [])]
    if not (re.search(r'abxylute S8 bei Amazon am besten bewertet', _rt)
            and re.search(r'Am günstigsten ist der GameSir X5 Lite', _rt)):
        err(f"§A1: {_ratgeber} nennt den bestbewerteten oder den guenstigsten Tablet-Controller "
            f"nicht mehr in der bekannten Form — das Gate dazu liefe sonst leer. Satz "
            f"wiederherstellen oder das Gate anpassen")
    elif _nicht_leer(_tab_ctrl, "_tab_ctrl"):
        _nach_bew = sorted(_tab_ctrl, key=lambda p: -_bew(p)[0])
        _nach_preis = sorted(_tab_ctrl, key=_preis)
        _behauptung(
            _nach_bew[0]['slug'] == 'abxylute-s8' and len(_tab_ctrl) > 1
            and _bew(_nach_bew[0])[0] > _bew(_nach_bew[1])[0],
            '"in unserer Tablet-Uebersicht am besten bewertet" gilt nicht mehr fuer den '
            'abxylute S8 (blog/controller-fuer-tablet/, FAQ, Kurz gesagt und Weg 1)')
        _behauptung(
            _nach_preis[0]['slug'] == 'gamesir-x5-lite' and len(_tab_ctrl) > 1
            and _preis(_nach_preis[0]) < _preis(_nach_preis[1]),
            '"in unserer Tablet-Uebersicht am guenstigsten" gilt nicht mehr fuer den GameSir X5 Lite '
            '(blog/controller-fuer-tablet/, FAQ, Kurz gesagt und Weg 1; Karte "Preistipp" auf '
            '/controller/tablet/)')

# ---------- §A5 · Verbindung des GameSir G8 Plus (21.12.2026) ----------
# Der Datenkern fuehrte den G8 Plus mit "BT+USB-C" und dem claim "der kabelgebunden und
# kabellos kann". 17 Seiten haben das weitergetragen: Der Tablet-Ratgeber empfahl ihn
# als Bluetooth-Gamepad fuer grosse iPads, drei Duelle entschieden mit "kabellos kann nur
# er", die Markenseite schrieb "Wer Bluetooth braucht, nimmt den G8 Plus". Yasins
# Amazon-Abzug vom 08.07.2026 zu B0FYQ1SHHS zeigt die MFi-Variante: "CONNECTIVITY Type-C
# wired" in GameSirs eigener Vergleichstabelle, die Bluetooth-Variante ist ein anderes
# Listing mit eigener ASIN (brain/03-research/raw/amazon/2026-12-21-juli-abzuege.md, 5).
# Niemand hat es gemerkt, weil jedes Gate den Text gegen den Datenkern hielt und der
# Datenkern falsch war. Der Kaeufer, der Bluetooth wollte, haette ein Kabelgeraet bekommen.
#
# Das Gate ist an das LISTING gebunden, nicht an den Namen: Traegt der Eintrag eine andere
# ASIN als B0FYQ1SHHS, wird es laut, statt still weiter "kein Funk" zu verlangen. Wer die
# Bluetooth-Variante aufnehmen will, braucht deren ASIN und einen Beleg und passt das Gate
# dann bewusst an.
#
# Vier Pruefungen:
#   1 Datenkern: Das Verbindungsfeld nennt keinen Funk.
#   2 Eigene Seiten: Auf der Testseite und in jedem Duell, das "g8-plus" im Pfad traegt,
#     steht ein Funk-Wort nur in einem Satz, der es verneint ("kein Bluetooth"). Dort
#     braucht der Satz den Namen nicht: "<h2>G8 Plus</h2><p>... kabellos spielen kann von
#     den beiden nur er" nannte ihn im Absatz nie. Karten anderer Produkte sind ausgenommen.
#   3 Ueberall sonst: Ein Satz, der "G8 Plus" UND ein Funk-Wort nennt, muss es verneinen.
#     Geprueft werden sichtbarer Text, Attribute und JSON-LD-Werte aller Seiten.
#   4 Karten: Jede Produktkarte, die den Kauf-Button dieser ASIN traegt, auf jeder Seite.
#     Abzeichen, claim und Merkmal-Felder stehen dort ohne den Namen im Satz; das
#     Abzeichen "Bluetooth-Allrounder" hing so auf dem Tablet-Hub und in der Bestenliste.
# WAS DIESES GATE NICHT KANN:
#   - Die anderen elf Kabel-Controller pruefen. Dieselbe Satzregel traefe dort zu Recht
#     gebaute Gegenueberstellungen ("Der Backbone Pro laesst sich auch kabellos koppeln,
#     der Kishi V3 Pro verbindet sich ausschliesslich ueber USB-C"). Gemessen am
#     21.12.2026: Treffer bei zehn von zwoelf Kabel-Controllern, keiner davon falsch.
#   - Eine Funk-Aussage erkennen, die den Namen im Satz nicht nennt und auf einer
#     FREMDEN Seite im Fliesstext steht ("Er koppelt per Bluetooth" im Satz nach dem
#     Namen).
#   - Karten lesen, die erst JavaScript baut. Sie kommen aus demselben Datenkern wie
#     die statischen (Pruefung 1), ein eigenes Abzeichen im Skript saehe aber niemand.
#   - Ein Duell gegen ein Funk-Modell fuehren. Alle drei heutigen Gegner sind
#     Kabel-Controller; kaeme ein Funk-Modell dazu, meldete Pruefung 2 zu Recht gebaute
#     Saetze ueber den Gegner und muesste bewusst angepasst werden.
#   - Verneinung verstehen. Die Regel sucht ein Verneinungswort im selben Satz; "kann
#     Bluetooth und nicht nur Kabel" liefe durch.
#   - Funk ohne ein Funk-Wort erkennen: "spielt auch ohne Kabel" bleibt gruen.
#   - Pruefen, ob der Datenkern stimmt. Das kann nur ein Beleg.
# Zusammensetzungen gehoeren dazu: "bluetoothfaehig", "Funkverbindung", "2,4-GHz-Dongle"
# liefen durch die erste Fassung (Prueflauf vom 22.12.2026). "Funktion" ist kein Funk.
# "Low-Latency-Bluetooth", "2.4 GHz" und ein "G8\u2011Plus" mit geschuetztem Bindestrich liefen
# bis zum 22.12.2026 ebenfalls durch.
_G8P_FUNK = re.compile(r'(?i)(?<!\w)(?:bluetooth\w*|kabellos\w*|drahtlos\w*|wireless|'
                       r'dual[- ]mode|funk(?!tion)\w*|2[.,]4[-\u2011\s]?GHz|BT)(?![\w])|(?i:dongles?)(?![\w])')
_G8P_NEIN = re.compile(r'(?i)(?<![\w])(?:kein|keine|keinen|keinem|keiner|ohne|nicht|statt|weder)(?![\w])')
_G8P_NAME = re.compile(r'(?<![\w-])G8(?:[-\u2011\s]?Plus|\+)(?![\w-])')
# Seit dem 29.12.2026 darf eine Seite die ZWEITE Fassung nennen, die GameSir ohne Stecker baut (Beleg: Tabelle im Abzug B0FYQ1SHHS S. 3
# und GameSirs Anleitung, brain/03-research/raw/messwerte/2026-12-29-iphone.md). Dann muss der Satz sie als eigene Fassung nennen, die Seite
# muss sagen, dass wir die mit Stecker fuehren, und unser Kaufknopf darf dort nicht stehen: Sonst kauft jemand Funk und bekommt ein Kabel.
_G8P_ZWEITE = re.compile(r'G8[-\u2011\s]?Plus (?:in der Fassung )?mit Bluetooth')
_G8P_ERKLAERT = ('G8 Plus gibt es zweimal.', 'Wir führen die Fassung mit Stecker.')
_G8P_UNSER = re.compile(r'(?i)\bunser(?:e[mnrs]?)?\b[^.!?]{0,40}\bG8|\b(?:wir führen|führen wir|bei uns)\b')
_G8P_LINK = re.compile(r'(?s)<a\b[^>]*href="/controller/universal/gamesir-g8-plus-review/"[^>]*>(.*?)</a>([^<.!?]{0,40})')
# Satzgrenze: Punkt, Ausrufe- oder Fragezeichen, dann Leerraum, dann ein Grossbuchstabe,
# ein Anfuehrungszeichen, eine Klammer oder ein Listenzeichen. Nicht nach einer Zahl
# ("2. Gen", "ab dem 15. …") und nicht nach "ca.", "bzw.", "inkl.", "max.", "Nr.": Die
# erste Fassung trennte "G8 Plus (ca." von "72 €, Bluetooth und USB-C" und liess damit
# zwei der alten Saetze durch. Eine Ziffer am Ende eines Modellnamens ("MGP-BT2.",
# "abxylute S8.") ist dagegen ein Satzende: Die zweite Fassung hielt sie fuer eine Zahl
# und klebte zwei Saetze ueber verschiedene Geraete zusammen.
_G8P_SATZ = re.compile(r'(?<=[.!?])(?<![^A-Za-z]\d\.)(?<!\bca\.)(?<!\bbzw\.)(?<!\binkl\.)(?<!\bmax\.)'
                       r'(?<!\bNr\.)\s+(?=[A-ZÄÖÜ„"(✓✗])|\u00b6')
def _quellsaetze(_roh):
    """Quelltext (Generatoren, main.js, llms.txt) fuer die Satzregel: Tags raus, denn vor
    "<strong>Klassische" steht sonst kein Grossbuchstabe, und jede Zeile ist eine Grenze."""
    return re.sub(r'</?[a-zA-Z][^<>\n]*>', '', _roh).replace('\n', ' \u00b6 ')
_g8p = next((p for p in items if isinstance(p, dict) and p.get('slug') == 'gamesir-g8-plus'), None)
if _g8p is None:
    err("§A1: products.json kennt 'gamesir-g8-plus' nicht mehr — das Gate zur Verbindung "
        "des G8 Plus liefe leer (umbenannt oder entfernt?)")
else:
    if _pfeld(_g8p, 'asin') != 'B0FYQ1SHHS':
        err(f"§A5: gamesir-g8-plus traegt die ASIN \"{_pfeld(_g8p, 'asin')}\" statt "
            f"B0FYQ1SHHS. Das Gate zur Verbindung des G8 Plus ist an dieses Listing gebunden "
            f"(MFi-Variante, nur USB-C). Fuer ein anderes Listing: Beleg ablegen und das Gate "
            f"bewusst anpassen")
    if _G8P_FUNK.search(_spec(_g8p, 'Verb.')):
        err(f"§A5: gamesir-g8-plus fuehrt \"{_spec(_g8p, 'Verb.')}\" im Verbindungsfeld. Die "
            f"ASIN B0FYQ1SHHS ist die MFi-Variante und haengt nur per USB-C am Geraet "
            f"(Amazon-Abzug vom 08.07.2026). Die Bluetooth-Variante ist ein anderes Listing")
    _g8p_seite = _pfeld(_g8p, 'detail').strip('/') + '/index.html'
    for _f in _zu_pruefen:
        if not os.path.exists(_f):
            continue
        _roh = open(_f, encoding='utf-8').read()
        _eigen = (_f == _g8p_seite) or (_f.startswith('vergleich/') and 'g8-plus' in _f)
        if _f.endswith('.html'):
            _txt = _text_und_metas(_KARTE_BLOCK.sub(' \u00b6 ', _roh) if _eigen else _roh)
        else:
            _txt = _quellsaetze(_roh)
        _zweite_erklaert = (_f.endswith('.html') and not _eigen and 'data-asin="B0FYQ1SHHS"' not in _roh
                            and all(_x in _txt for _x in _G8P_ERKLAERT))
        for _satz in _G8P_SATZ.split(_txt):
            if not _G8P_FUNK.search(_satz) or _G8P_NEIN.search(_satz):
                continue
            if _zweite_erklaert and _G8P_ZWEITE.search(_satz) and not _G8P_UNSER.search(_satz):
                continue
            if _eigen or _G8P_NAME.search(_satz):
                err(f"§A5: {_f} schreibt dem G8 Plus Funk zu: \"{_satz.strip()[:140]}\" — "
                    f"unsere ASIN B0FYQ1SHHS haengt nur per USB-C am Geraet (Amazon-Abzug "
                    f"vom 08.07.2026). Aussage streichen oder verneinen")
        if not _f.endswith('.html'):
            continue
        for _innen, _danach in _G8P_LINK.findall(_roh):
            _name = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', _innen)).strip()
            if (_G8P_FUNK.search(_name) and not _G8P_NEIN.search(_name)) or re.match(r'\s*(?:in der Fassung )?mit Bluetooth', _danach):
                err(f'§A5: {_f} verlinkt "{(_name + _danach).strip()[:80]}" auf unseren G8 Plus. Der hat einen Stecker und kein Bluetooth')
        for _karte in _KARTE_BLOCK.findall(_roh):
            if 'data-asin="B0FYQ1SHHS"' not in _karte:
                continue
            for _satz in _G8P_SATZ.split(_text_und_metas(_karte)):
                if _G8P_FUNK.search(_satz) and not _G8P_NEIN.search(_satz):
                    err(f"§A5: {_f} schreibt dem G8 Plus auf seiner Karte Funk zu: "
                        f"\"{_satz.strip()[:140]}\" — unsere ASIN B0FYQ1SHHS haengt nur per "
                        f"USB-C am Geraet (Amazon-Abzug vom 08.07.2026)")

# ---------- §A5/§A6 · Halterung, Kabel und Switch 2 der Mars-Gaming-Gamepads (21.12.2026) ----------
# Drei Produktseiten beschrieben ihr Geraet anders als das Listing, auf das ihr Kauf-Button
# fuehrt (Yasins Amazon-Abzuege vom 08.07.2026, Belegdatei
# brain/03-research/raw/amazon/2026-12-21-juli-abzuege.md, Abschnitte 6 bis 8):
#   MGPX und MGPXPRO nehmen das Handy quer zwischen ihre beiden Haelften (Hauptbild). Unsere
#     Seiten nannten einen abnehmbaren Halter ueber dem Gamepad, beim MGPXPRO als Schwaeche
#     ("Kein Teleskop-Rahmen"). Eine erfundene Schwaeche ist derselbe Verstoss gegen §A6
#     wie eine verschwiegene.
#   MGP-BT2 ist ein klassisches Gamepad MIT abnehmbarer Halterung bis 7 Zoll. Unsere Seite
#     schrieb, fuers Smartphone brauche man einen Staender oder eine Aufsteck-Halterung. Sie
#     bejahte ausserdem die Switch 2 ohne das Firmware-Update, das das Listing verlangt,
#     und nannte einen Moduswechsel per Tastenkombination, den das Listing nicht nennt.
#   Der Datenkern fuehrte den MGPXPRO mit "BT 5.0 / USB-C". Titel, alle fuenf
#     Aufzaehlungspunkte und die Produktbeschreibung nennen nur Bluetooth 5.0.
# Wie beim G8 Plus ist das Gate an das LISTING gebunden: Traegt ein Eintrag eine andere
# ASIN, wird es laut, statt die Aussagen eines fremden Listings weiter zu verlangen.
#
# Je Produkt drei Listen:
#   pflicht  Muster, die im Text der eigenen Seite stehen MUESSEN: die belegte Bauform
#            samt Zoll-Grenze, beim MGPX und MGP-BT2 das Firmware-Update, beim MGP-BT2 die
#            Kabel-Einschraenkung. Ohne sie koennte die Seite alles Belegte weglassen und
#            bliebe gruen.
#   falsch   Woerter der ANDEREN Bauform. Ein Satz, der eines nennt und kein
#            Verneinungswort traegt, ist rot ("Einen ausziehbaren Rahmen ... hat der
#            MGP-BT2 nicht" bleibt erlaubt).
#   nie      Wendungen, die selbst eine Verneinung sind ("ohne integrierte Klemme", "Kein
#            Teleskop-Rahmen") und an der Satzregel deshalb vorbeiliefen. Jeder Treffer rot.
# Geprueft wird (1) die eigene Seite ohne die Karten anderer Produkte, mit Attributen und
# JSON-LD-Werten, also auch die FAQ im Schema, und (2) ueberall sonst jeder Satz, der das
# Modell beim Namen nennt. Dazu (3) eine Regel fuer die Marke: Wer "klassische Gamepads"
# und "Mars Gaming" in einem Satz nennt, muss den MGP-BT2 nennen, denn nur er ist eines.
# WAS DIESES GATE NICHT KANN:
#   - Einen Satz zuordnen, der zwei Mars-Modelle nennt ("Der MGP-BT2 ist ein klassisches
#     Gamepad, der MGPX nimmt das Handy zwischen die Haelften" waere richtig). Solche Saetze
#     ueberspringt Pruefung 2 ausserhalb der eigenen Seiten.
#   - Eine falsche Aussage erkennen, die das Modell im Satz nicht nennt und auf einer
#     FREMDEN Seite steht.
#   - Verneinung verstehen: Die Regel sucht ein Verneinungswort im selben Satz.
#   - Eine falsche Aussage NEBEN der richtigen bemerken, solange sie keines der Woerter aus
#     "falsch" oder "nie" traegt: "Am iPhone spielst du auch per Kabel" oder "Fuers Handy
#     brauchst du einen Staender" blieben gruen (Prueflauf vom 22.12.2026).
#   - Karten lesen, die erst JavaScript baut, und Bilder (ein Foto mit falscher Halterung).
#   - Pruefen, ob der Abzug noch stimmt: Er ist vom 08.07.2026.
#   - Die uebrigen Controller pruefen. Jede Zeile hier braucht einen eigenen Beleg.
_MARS_FORM = {
    'marsgaming-mgpx': dict(
        asin='B0D9HGJ1ZB', name=r'(?<![\w-])MGPX(?![\w-])',
        beleg='das Handy sitzt quer zwischen den beiden Haelften (Hauptbild), Halterung bis '
              '6.8 Zoll (Titel), Switch 2 erst nach Firmware-Update',
        pflicht=(r'zwischen (?:die|den|seine|seinen) beiden Hälften', r'bis 6,8 Zoll',
                 r'Firmware-Update'),
        falsch=r'(?i)abnehmbar\w*|aufgesteckt\w*|aufsteck\w*|klassische[nrs]? Gamepads?|'
               r'über dem Gamepad|Konsolen-Klemme|kopflastig',
        nie=()),
    'marsgaming-mgpxpro': dict(
        asin='B0G8JXCNB3', name=r'(?<![\w-])MGPX ?PRO(?![\w-])',
        beleg='das Handy sitzt quer zwischen den beiden Haelften (Hauptbild), integrierte '
              'Universalhalterung bis 7 Zoll',
        pflicht=(r'zwischen (?:die|den|seine|seinen) beiden Hälften', r'bis 7 Zoll'),
        falsch=r'(?i)abnehmbar\w*|aufgesteckt\w*|aufsteck\w*|klassische[nrs]? Gamepads?|'
               r'über dem Gamepad',
        nie=(r'(?i)kein\w* Teleskop',)),
    'marsgaming-mgp-bt2': dict(
        asin='B0F3P8L1B8', name=r'(?<![\w-])MGP-BT2(?![\w-])',
        beleg='klassisches Gamepad mit abnehmbarer Universalhalterung bis 7 Zoll, per '
              'USB-Kabel nicht mit Android/iOS kompatibel, Switch 2 erst nach Firmware-Update',
        pflicht=(r'[Aa]bnehmbare (?:Universal)?[Hh]alterung', r'bis 7 Zoll', r'Firmware-Update',
                 r'per USB-Kabel[^.\u00b6]*nicht[^.\u00b6]*kompatibel'),
        falsch=r'(?i)teleskop\w*|ausziehbar\w*|zwischen (?:die|den) (?:beiden )?'
               r'(?:Hälften|Griffe\w*)',
        nie=(r'(?i)(?<![\w-])(?:ohne|kein\w*) (?:\w+ )?(?:Handy-|Smartphone-)?'
             r'(?:Halter\w*|Klemme)(?![\w-])',
             r'(?i)Tastenkombination')),
}
# Kleine Karten anderer Produkte (aehnliche.py) tragen deren Namen, nicht unsere Aussage.
_KARTE_KLEIN = re.compile(r'<a href="[^"]*" class="related-card">.*?</a>', re.S)
_MARS_MODELL = re.compile(r'(?<![\w-])(?:MGPX ?PRO|MGPX|MGP-BT2)(?![\w-])')
for _slug, _m in _MARS_FORM.items():
    _p = next((p for p in items if isinstance(p, dict) and p.get('slug') == _slug), None)
    if _p is None:
        err(f"§A1: products.json kennt '{_slug}' nicht mehr — das Gate zur Halterung der "
            f"Mars-Gaming-Gamepads liefe fuer dieses Modell leer (umbenannt oder entfernt?)")
        continue
    if _pfeld(_p, 'asin') != _m['asin']:
        err(f"§A5: {_slug} traegt die ASIN \"{_pfeld(_p, 'asin')}\" statt {_m['asin']}. Das "
            f"Gate zur Halterung ist an dieses Listing gebunden ({_m['beleg']}). Fuer ein "
            f"anderes Listing: Beleg ablegen und das Gate bewusst anpassen")
        continue
    _seite = _pfeld(_p, 'detail').strip('/') + '/index.html'
    _name = re.compile(_m['name'])
    _falsch = re.compile(_m['falsch'])
    _nie = [re.compile(x) for x in _m['nie']]
    if not os.path.exists(_seite):
        err(f"§A1: {_seite} fehlt — das Gate zur Halterung von {_slug} liefe leer")
        continue
    _eigen_txt = _text_und_metas(_KARTE_KLEIN.sub(' \u00b6 ', _KARTE_BLOCK.sub(
        ' \u00b6 ', open(_seite, encoding='utf-8').read())))
    for _muster in _m['pflicht']:
        if not re.search(_muster, _eigen_txt):
            err(f"§A5: {_seite} nennt nicht mehr, was das Listing {_m['asin']} belegt "
                f"({_m['beleg']}): Muster \"{_muster}\" ohne Treffer. Ursache in "
                f"scripts/gen_content.py beheben, dann 'python3 scripts/gen_pages.py --regen'")
    for _f in _zu_pruefen:
        if not os.path.exists(_f):
            continue
        _eigen = (_f == _seite)
        if _eigen:
            _txt = _eigen_txt
        elif _f.endswith('.html'):
            _txt = _text_und_metas(open(_f, encoding='utf-8').read())
        else:
            _txt = _quellsaetze(open(_f, encoding='utf-8').read())
        for _satz in _G8P_SATZ.split(_txt):
            if not _eigen:
                _modelle = set(x.replace(' ', '') for x in _MARS_MODELL.findall(_satz))
                if not _name.search(_satz) or len(_modelle) != 1:
                    continue
            _t = _falsch.search(_satz)
            if _t and not _G8P_NEIN.search(_satz):
                err(f"§A6: {_f} beschreibt {_slug} mit \"{_t.group(0)}\": "
                    f"\"{_satz.strip()[:140]}\" — das Listing {_m['asin']} zeigt etwas "
                    f"anderes ({_m['beleg']}; Amazon-Abzug vom 08.07.2026)")
            for _n in _nie:
                _t = _n.search(_satz)
                if _t:
                    err(f"§A6: {_f} schreibt ueber {_slug} \"{_t.group(0)}\": "
                        f"\"{_satz.strip()[:140]}\" — das Listing {_m['asin']} belegt das "
                        f"nicht ({_m['beleg']}; Amazon-Abzug vom 08.07.2026)")
# (3) Die Marke: "klassische Gamepads (8BitDo, Mars Gaming) mit Handy-Halterung" stand auf
# dem Android-Hub. Klassisch gebaut ist von den drei Mars-Modellen nur der MGP-BT2.
_MARS_KLASSISCH = re.compile(r'(?i)klassische[nrs]? Gamepads?')
for _f in _zu_pruefen:
    if not os.path.exists(_f):
        continue
    _roh = open(_f, encoding='utf-8').read()
    _txt = _text_und_metas(_roh) if _f.endswith('.html') else _quellsaetze(_roh)
    for _satz in _G8P_SATZ.split(_txt):
        if (_MARS_KLASSISCH.search(_satz) and 'Mars Gaming' in _satz
                and 'MGP-BT2' not in _satz and not _G8P_NEIN.search(_satz)):
            err(f"§A6: {_f} nennt Mars Gaming unter den klassischen Gamepads, ohne das "
                f"Modell zu nennen: \"{_satz.strip()[:140]}\" — klassisch gebaut ist nur "
                f"der MGP-BT2, MGPX und MGPXPRO nehmen das Handy zwischen ihre Haelften "
                f"(Amazon-Abzuege vom 08.07.2026)")
# Datenkern: Das Verbindungsfeld des MGPXPRO nennt kein Kabel, solange kein Beleg eines
# nennt. Positiv geprueft wird "Bluetooth" im Feld, damit ein leeres Feld nicht durchlaeuft.
_mgpxpro = next((p for p in items if isinstance(p, dict) and p.get('slug') == 'marsgaming-mgpxpro'), None)
if _mgpxpro is not None and _pfeld(_mgpxpro, 'asin') == 'B0G8JXCNB3':
    _v = _spec(_mgpxpro, 'Verb.')
    if re.search(r'(?i)usb|kabel|lightning', _v) or not re.search(r'(?i)bluetooth|(?<![\w-])BT(?![\w])', _v):
        err(f"§A5: marsgaming-mgpxpro fuehrt \"{_v}\" im Verbindungsfeld. Das Listing "
            f"B0G8JXCNB3 nennt in Titel, Aufzaehlungspunkten und Produktbeschreibung nur "
            f"Bluetooth 5.0 (Amazon-Abzug vom 08.07.2026). Ein Kabelmodus braucht einen Beleg")

# ---------- §A1 · "guenstigster USB-C-Controller mit Hall-Effect-Sticks" (22.12.2026) ----------
# Drei Seiten nannten den X5 Lite den guenstigsten Hall-Controller im Teleskop-Format. Seit
# der MGPXPRO als das gefuehrt wird, was er ist (Handy zwischen den Haelften, Hall-Sticks,
# rund 36 Euro), traegt das nur noch mit dem Zusatz USB-C. Gerechnet ueber alle Controller
# mit USB-C-Stecker und Hall-Sticks, ohne Gleichstand. Der Datenkern hat kein Feld fuer die
# Bauform: Kaeme ein guenstigeres klassisches Gamepad mit USB-C und Hall-Sticks dazu, wird
# die Pruefung zu Unrecht rot, nie zu Unrecht gruen.
_uc_hall = sorted((p for p in items if p.get('type') == 'controller'
                   and 'USB-C' in _spec(p, 'Verb.') and 'Hall' in _spec(p, 'Sticks')), key=_preis)
if _nicht_leer(_uc_hall, '_uc_hall'):
    _behauptung(_uc_hall[0]['slug'] == 'gamesir-x5-lite' and len(_uc_hall) > 1
                and _preis(_uc_hall[0]) < _preis(_uc_hall[1]),
                '"guenstigster USB-C-Controller mit Hall-Effect-Sticks im Teleskop-Format" gilt nicht '
                'mehr fuer den GameSir X5 Lite (Testseite, blog/guenstige-handy-controller/, '
                'blog/gamesir-oder-backbone/)')

# ---------- §A5/§A6 · Laden, Klinke, Huelle, Ruecktasten und Abo (22.12.2026) ----------
# Sechs Testseiten fuehrten "Kein Pass-Through-Charging" als Nachteil. Bei vieren (Kishi V3,
# V3 Pro, Backbone One, ROG Tessen) nennt Yasins Amazon-Abzug vom Juli 2026 das Laden beim
# Spielen ausdruecklich, bei zweien (Backbone Pro, PlayStation Edition) belegt den Nachteil
# kein Abzug. Dazu kamen "Cloud-Gaming nur mit Backbone+", "braucht das nackte
# Handy ohne Huelle" beim Backbone Pro und "Kein 3,5-mm-Anschluss" beim X5 Lite, alles ohne
# Beleg. Umgekehrt fuehrte der Datenkern den Kishi V3 mit vier Zusatztasten, er hat zwei.
# Duelle, Ratgeber und Karten haben das weitergetragen, Kaufurteile hingen daran. Belege mit
# Seite und Fundstelle: brain/03-research/raw/amazon/2026-12-22-laden-huelle-ruecktasten.md.
#
# Je Produkt, gebunden an die ASIN:
#   pflicht    Muster, die auf der eigenen Testseite stehen muessen (die belegten Merkmale).
#   nie        Wendungen ohne Beleg im Listing. Rot auf der eigenen Testseite, auf jeder Karte
#              mit dem Kauf-Button dieser ASIN und in jedem Satz anderswo, der das Modell nennt
#              und kein zweites aus dieser Liste.
#   nie_eigen  wie `nie`, aber nur auf der eigenen Testseite und den Karten: "Turbo" steht
#              anderswo zu Recht neben dem X5 Lite, weil der Satz ein anderes Modell meint.
# Fuer alle acht zusammen gilt:
#   Laden und Klinke: Kein Abzug verneint eines von beiden. "Kein Pass-Through", "laedt beim
#     Spielen nicht" oder "Kein 3,5-mm-Anschluss" ist deshalb rot, sobald der Satz eines der
#     acht nennt oder auf einer ihrer Testseiten steht.
#   Duelle: Auf /vergleich/<a>-vs-<b>/ ist dieselbe Verneinung auch ohne Namen im Satz rot.
#     Heute steht dort kein Modell, dessen Listing Laden oder Klinke ausschliesst.
#   Backbone+: Ein Satz, der "Cloud" und "Backbone+" nennt, muss den Zusammenhang verneinen.
# Huellen-Tabelle in blog/huellen-kompatibilitaet/: Zeile, ASIN und Einstufung (gruen, gelb,
#   rot) muessen zu _HUELLE passen, jede Zeile braucht dort einen Beleg, keine darf fehlen.
# WAS DIESES GATE NICHT KANN:
#   - Eine Aussage finden, die anders formuliert ist ("Akku geht beim Spielen zur Neige", "Eine
#     Klinke hat er nicht") oder die das Modell nicht nennt und auf einer fremden Seite steht.
#   - Einen Satz ueber zwei Modelle der Liste zuordnen, wenn es um etwas anderes als Laden und
#     Klinke geht ("Der V3 hat zwei, der V3 Pro vier Zusatztasten" ist richtig).
#   - Verneinung verstehen. Es sucht Woerter im selben Satz. "Dem S8 fehlt das Durchladen, das
#     der Kishi V3 hat" waere richtig und wird trotzdem rot: dann in zwei Saetze trennen.
#   - Die uebrigen Controller pruefen. Jede Zeile braucht einen eigenen Beleg.
#   - Pruefen, ob ein Abzug noch stimmt. Er ist vom Juli 2026.
#   - Karten lesen, die erst JavaScript baut.
_K1_VERNEINT = (
    re.compile(r'(?i)(?:kein\w*|ohne) (?:[\w-]+ ){0,2}(?:pass-?through|durchlad)'
               r'|fehl\w*[^.\u00b6]{0,90}(?:pass-?through|durchlad)'
               r'|(?:pass-?through|durchlad)[^.\u00b6]{0,120}(?:fehl\w*|gibt es nicht|hat er nicht)'
               r'|(?:lädt|laden)(?: [^.\u00b6]{0,40})? (?:beim|während des) Spielens?[^.\u00b6]{0,15}\bnicht\b'
               r'|(?:lädt|laden) [^.\u00b6]{0,40}\bnicht (?:durch|weiter)\b'),
    re.compile(r'(?i)(?:kein\w*|ohne) (?:[\w-]+ ){0,1}(?:3,5|Klinke|Kopfhörer-?(?:anschluss|buchse|ausgang))'
               r'|\bfehl\w* (?:ihm |dort |hier |auch )?(?:die|der|eine|ein) (?:3,5-mm-)?'
               r'(?:Klinke|Klinkenbuchse|Kopfhörer-?(?:anschluss|buchse|ausgang))'),
)
_K1_ABO = r'(?i)(?<!kein )(?<!ohne )Abo (?:für Cloud|nötig|Pflicht)|(?<!kein )nackte\w* Handy'
_K1_OHNE_NICHT = re.compile(r'(?i)ohne (?:[\w-]+ ){0,2}Backbone\+[^.!?\u00b6]{0,80}\b(?:nicht|kein\w*)\b'
                            r'|\b(?:nicht|kein\w*)\b[^.!?\u00b6]{0,80}\bohne (?:[\w-]+ ){0,2}Backbone\+')
# Mehrere Modelle in einem Satz, nur ueber die Marke genannt (Prueferbefund vom 22.12.2026):
# "Beide Kishi haben kein Pass-Through" lief gruen durch, weil kein Modellname vorkam.
_K1_GRUPPE = {re.compile(r'(?i)\b(?:beide|alle)\w* (?:Razer )?Kishi\b'): ('razer-kishi-v3', 'razer-kishi-v3-pro'),
              re.compile(r'(?i)\b(?:beide|alle)\w* Backbone\b'): ('backbone-one-2', 'backbone-pro')}
_K1_FAKTEN = {
    'razer-kishi-v3': dict(
        asin='B0F2JFWSJ5', name=r'(?<![\w-])Kishi V3(?![\w-])(?! Pro)',
        beleg='zwei programmierbare Ruecktasten (M1/M2), zweite USB-C-Buchse nur zum Laden',
        pflicht=(r'2 programmierbare Rücktasten', r'Pass-Through-Charging: Das Handy lädt beim Spielen',
                 r'zweite USB-C-Buchse'),
        nie=(r'(?i)(?<!keine )(?<!\w)(?:4|vier) (?:(?:[\w-]+ ){0,3}(?:Rück|Rückseiten|Zusatz)tasten|zusätzliche\w* Tasten)',)),
    'razer-kishi-v3-pro': dict(
        asin='B0F2JGV9NK', name=r'(?<![\w-])(?:Kishi )?V3 Pro(?![\w-])',
        beleg='zweite USB-C-Buchse nur zum Laden, Handy samt Huelle und Kamera bis 13,5 mm, '
              'Haptik nur ab Android 12 und unter Windows 11',
        pflicht=(r'4 frei belegbare Zusatztasten', r'Pass-Through-Charging: Das Gerät lädt beim Spielen',
                 r'13,5 mm', r'Haptik läuft nicht am iPhone'),
        nie=()),
    'backbone-one-2': dict(
        asin='B0CTJ45GLG', name=r'(?<![\w-])Backbone One(?! ?[–-]? ?(?:PlayStation|PS))(?![\w-])',
        beleg='Pass-Through-Laden in der Produktbeschreibung',
        pflicht=(r'Pass-Through-Charging: Das Handy lädt beim Spielen', r'ohne Backbone\+'),
        nie=(_K1_ABO, r'(?i)ALPS|Potentiometer|(?:kein\w*|ohne) Hall(?!-Angabe)')),
    'backbone-pro': dict(
        asin='B0DQM23MLZ', name=r'(?<![\w-])Backbone Pro(?![\w-])',
        beleg='3,5-mm-Klinke, belegbare Ruecktasten, magnetische Adapter fuer Handys mit Huelle, '
              'nutzbar ohne Backbone+',
        pflicht=(r'3,5-mm-Klinke', r'Belegbare Rücktasten', r'[Mm]agnetische Adapter für Handys mit Hülle',
                 r'ohne Backbone\+-Abo'),
        nie=(_K1_ABO, r'(?i)kein\w* (?:Rück|Zusatz)tast')),
    'backbone-one-ps': dict(
        asin='B0BHH8DT37', name=r'(?<![\w-])(?:Backbone One [–-] )?PlayStation Edition(?![\w-])',
        beleg='fuer diese ASIN liegt kein Abzug vor, also auch kein Beleg fuer eine Schwaeche',
        quelle='in SPC-Gaming-Visuals/PDF/ gesucht am 22.12.2026', pflicht=(r'Lightning',), nie=(_K1_ABO,)),
    'asus-rog-tessen': dict(
        asin='B0BRYX6RQR', name=r'(?<![\w-])(?:ROG )?Tessen(?![\w-])',
        beleg='18-Watt-Pass-Through, zwei programmierbare Rueckhebel, Huelle kann dranbleiben',
        pflicht=(r'Pass-Through mit 18 Watt', r'Zwei programmierbare Rückhebel', r'Handyhülle kann laut Asus dranbleiben'),
        nie=(r'(?i)kein\w* (?:Rück|Zusatz)(?:tast|hebel)|(?<!kein )nackte\w* Handy',)),
    'gamesir-g8-galileo': dict(
        asin='B0CXHVCTW9', name=r'(?<![\w-])G8 Galileo(?![\w-])',
        beleg='belegbare Ruecktasten; laut einer Rezension passt er mit 2 bis 3 mm dicker Huelle nicht; '
              'als Gewicht nennt das Listing nur 520 g zu 1 x 1 x 1 cm',
        pflicht=(r'Pass-Through', r'Belegbare Rücktasten', r'2 bis 3 mm'),
        nie=(r'(?i)kein\w* (?:Rück|Zusatz)tast|(?<!\w)etwas schwer(?!\w)',)),
    'gamesir-x5-lite': dict(
        asin='B0DXPMVCWC', name=r'(?<![\w-])X5 Lite(?![\w-])',
        beleg='Pass-Through Charging in den Aufzaehlungspunkten; einen Turbo nennt das Listing nicht',
        pflicht=(r'Pass-Through-Charging: Das Handy lädt beim Spielen',), nie=(),
        nie_eigen=(r'(?i)(?<![\w-])Turbo',)),
}
_k1_namen = {k: re.compile(v['name']) for k, v in _K1_FAKTEN.items()}
_k1_asin_ok = {}
_k1_seiten = {}
for _slug, _m in _K1_FAKTEN.items():
    _p = next((p for p in items if isinstance(p, dict) and p.get('slug') == _slug), None)
    if _p is None:
        err(f"§A1: products.json kennt '{_slug}' nicht mehr — das Gate zu Laden, Huelle und Tasten "
            f"liefe fuer dieses Modell leer (umbenannt oder entfernt?)")
        continue
    if _pfeld(_p, 'asin') != _m['asin']:
        err(f"§A5: {_slug} traegt die ASIN \"{_pfeld(_p, 'asin')}\" statt {_m['asin']}. Das Gate zu Laden, "
            f"Huelle und Tasten ist an dieses Listing gebunden ({_m['beleg']}). Fuer ein anderes Listing: "
            f"Beleg ablegen und das Gate bewusst anpassen")
        continue
    _k1_asin_ok[_slug] = _m
    _seite = _pfeld(_p, 'detail').strip('/') + '/index.html'
    if not os.path.exists(_seite):
        err(f"§A1: {_seite} fehlt — das Gate zu Laden, Huelle und Tasten von {_slug} liefe leer")
        continue
    _k1_seiten[_seite] = _slug
    _eigen_txt = _text_und_metas(_KARTE_KLEIN.sub(' \u00b6 ', _KARTE_BLOCK.sub(
        ' \u00b6 ', open(_seite, encoding='utf-8').read())))
    for _muster in _m['pflicht']:
        if not re.search(_muster, _eigen_txt):
            err(f"§A5: {_seite} nennt nicht mehr, was das Listing {_m['asin']} belegt ({_m['beleg']}): "
                f"Muster \"{_muster}\" ohne Treffer")

def _k1_melde(_f, _slug, _treffer, _satz):
    err(f"§A6: {_f} schreibt ueber {_slug} \"{_treffer}\": \"{_satz.strip()[:140]}\" — das Listing "
        f"{_K1_FAKTEN[_slug]['asin']} belegt das nicht ({_K1_FAKTEN[_slug]['beleg']}; "
        f"{_K1_FAKTEN[_slug].get('quelle', 'Amazon-Abzug vom Juli 2026')})")

for _f in _zu_pruefen:
    if not os.path.exists(_f):
        continue
    _roh = open(_f, encoding='utf-8').read()
    _html = _f.endswith('.html')
    _duell = bool(re.match(r'vergleich/[^/]+-vs-[^/]+/', _f))
    _eigen = _k1_seiten.get(_f)
    _basis = _KARTE_BLOCK.sub(' \u00b6 ', _roh) if _html else _roh
    for _satz in _G8P_SATZ.split(_text_und_metas(_basis) if _html else _quellsaetze(_roh)):
        _genannt = [k for k in _k1_asin_ok if _k1_namen[k].search(_satz)]
        for _gruppe, _modelle in _K1_GRUPPE.items():
            if not _genannt and _gruppe.search(_satz):
                _genannt = [k for k in _modelle if k in _k1_asin_ok]
        for _n in _K1_VERNEINT:
            _t = _n.search(_satz)
            if _t and (_genannt or _eigen):
                _k1_melde(_f, (_genannt or [_eigen])[0], _t.group(0), _satz)
            elif _t and _duell:
                err(f"§A6: {_f} verneint Laden oder Klinke mit \"{_t.group(0)}\": \"{_satz.strip()[:140]}\" — "
                    f"kein Listing der Modelle in unseren Duellen schliesst eines von beiden aus "
                    f"(Amazon-Abzuege vom Juli 2026)")
        _wer = [_eigen] if _eigen and not _genannt else (_genannt if len(_genannt) == 1 else [])
        for _slug in _wer:
            for _n in _K1_FAKTEN[_slug]['nie'] + (_K1_FAKTEN[_slug].get('nie_eigen', ()) if _eigen == _slug else ()):
                _t = re.search(_n, _satz)
                if _t:
                    _k1_melde(_f, _slug, _t.group(0), _satz)
        # "Ohne Backbone+ funktioniert Cloud-Gaming nicht" verneint zweimal und behauptet damit
        # den Zusammenhang. "nichts zu tun" und "unabhaengig" verneinen ihn (Pruefer, 22.12.2026).
        if (re.search(r'(?i)cloud', _satz) and 'Backbone+' in _satz
                and (_K1_OHNE_NICHT.search(_satz)
                     or not (_G8P_NEIN.search(_satz) or re.search(r'(?i)\bnichts\b|\bunabhängig', _satz)))):
            err(f"§A5: {_f} verbindet Cloud-Gaming mit Backbone+: \"{_satz.strip()[:140]}\" — das Abo schaltet "
                f"nur Zusatzfunktionen der App frei, Cloud-Gaming laeuft ohne (xbox.com/play im Browser)")
    if not _html:
        continue
    for _karte in _KARTE_BLOCK.findall(_roh):
        for _slug, _m in _k1_asin_ok.items():
            if f'data-asin="{_m["asin"]}"' not in _karte:
                continue
            for _satz in _G8P_SATZ.split(_text_und_metas(_karte)):
                for _n in _K1_VERNEINT + tuple(re.compile(x) for x in _m['nie'] + _m.get('nie_eigen', ())):
                    _t = _n.search(_satz)
                    if _t:
                        _k1_melde(_f + ' (Karte)', _slug, _t.group(0), _satz)

# Die Tabelle im Huellen-Artikel: slug -> (ASIN des Abzugs, Einstufung, Muster in der Zeile).
_HUELLE_SEITE = 'blog/huellen-kompatibilitaet/index.html'
_HUELLE = {
    'razer-kishi-v3': ('B0F2JFWSJ5', 'hk-ja', r'Laut Razer'),
    'razer-kishi-v3-pro': ('B0F2JGV9NK', 'hk-ja', r'13,5 mm'),
    'asus-rog-tessen': ('B0BRYX6RQR', 'hk-ja', r'Das sagt Asus'),
    # Beleg: brain/03-research/raw/messwerte/2026-12-23-scuf-nomad-tests.md, Zeile „Hülle"
    'scuf-nomad': ('B0D7D83HBN', 'hk-ja', r'Das sagt Scuf, und sechs von zehn Tests.*Android Central.*GamingTrend.*nur fürs iPhone'),
    'backbone-pro': ('B0DQM23MLZ', 'hk-ja', r'magnetische Adapter'),
    'turtle-beach-atom': ('B0BDXSWZMF', 'hk-ja', r'Laut Hersteller.*67 bis 92 mm'),
    'shanwan-bt-white': ('B0BR7LGZ8W', 'hk-ja', r'Laut Hersteller'),
    'trust-gxt-rgb': ('B0DVLTX8SX', 'hk-ja', r'Laut Rezensionen'),
    '8bitdo-ultimate-mobile': ('B0DK36N98Q', 'hk-ja', r'Laut einer Rezension'),
    'abxylute-m4-snapon': ('B0FWBYDF8Y', 'hk-ja', r'MagSafe'),
    'viture-8bitdo': ('B0F5WRZ3LJ', 'hk-ein', r'Laut einer Rezension'),
    'gamesir-x2s': ('B0D5GTM2PL', 'hk-ein', r'Nur bis 1 mm'),
    'gamesir-g8-galileo': ('B0CXHVCTW9', 'hk-ein', r'2 bis 3 mm.*Rezension'),
    'easysmx-m15': ('B0D97VQGFT', 'hk-nein', r'Hersteller empfiehlt'),
}
_HK_ZEICHEN = {'hk-ja': '✓', 'hk-ein': '⚠', 'hk-nein': '✗'}
if not os.path.exists(_HUELLE_SEITE):
    err(f"§A1: {_HUELLE_SEITE} fehlt — das Gate zur Huellen-Tabelle liefe leer")
else:
    _zeilen = re.findall(r'<tr><td><a href="([^"]+)">[^<]*</a></td><td><strong class="([^"]*)">(.*?)</td></tr>',
                         open(_HUELLE_SEITE, encoding='utf-8').read(), re.S)
    _nach_pfad = {_pfeld(p, 'detail'): p for p in items if isinstance(p, dict)}
    _gesehen = []
    for _pfad, _klasse, _rest in _zeilen:
        _p = _nach_pfad.get(_pfad)
        _slug = _p.get('slug') if _p else None
        if _slug not in _HUELLE:
            err(f"§A5: {_HUELLE_SEITE} fuehrt eine Zeile zu {_pfad}, zu der _HUELLE keinen Beleg kennt. "
                f"Beleg ablegen und hier eintragen, oder die Zeile streichen")
            continue
        _gesehen.append(_slug)
        _asin, _soll, _muster = _HUELLE[_slug]
        _text = re.sub(r'<[^>]+>', ' ', _rest)
        if _pfeld(_p, 'asin') != _asin:
            err(f"§A5: {_HUELLE_SEITE}, Zeile {_slug}: products.json fuehrt \"{_pfeld(_p, 'asin')}\", der Beleg zur "
                f"Huelle gehoert zu {_asin}. Fuer ein anderes Listing einen neuen Beleg ablegen")
        if _klasse != _soll or not _text.strip().startswith(_HK_ZEICHEN[_soll]):
            err(f"§A5: {_HUELLE_SEITE}, Zeile {_slug}: Einstufung \"{_klasse}\" mit \"{_text.strip()[:40]}\", "
                f"belegt ist {_soll} ({_HK_ZEICHEN[_soll]})")
        if not re.search(_muster, _text, re.S):
            err(f"§A5: {_HUELLE_SEITE}, Zeile {_slug}: Muster \"{_muster}\" fehlt, die Zeile nennt ihre Quelle "
                f"oder ihre Grenze nicht mehr")
    if sorted(_gesehen) != sorted(_HUELLE):
        err(f"§A5: {_HUELLE_SEITE}: Zeilen und Belege decken sich nicht. Fehlend: "
            f"{sorted(set(_HUELLE) - set(_gesehen)) or 'keine'}, doppelt: "
            f"{sorted({x for x in _gesehen if _gesehen.count(x) > 1}) or 'keine'}")

# ---------- Datenkern gegen das Listing: Plattform, Handylaenge, Gewicht (§A5, seit 22.12.2026) ----------
# Fuenf reine Android-Controller standen im Datenkern unter "universal", zwei davon auch fuers
# iPhone. Der Finder empfahl den 8BitDo Ultimate Mobile iPhone-Nutzern, und jedes Gate war gruen:
# Sie alle halten die Seiten gegen products.json, keines hielt products.json gegen die Quelle.
# Belege mit Seite und Fundstelle: brain/03-research/raw/amazon/2026-12-22-controller-gegen-listing.md
#
# Je Produkt: ASIN des Abzugs, "android" wenn das Listing nur Android nennt, die Handylaenge und
# das Gewicht, wie sie im Datenkern stehen muessen. None heisst: Der Abzug nennt keinen Wert,
# den wir uebernehmen (nichts, einen Platzhalter, nur die Verpackung), und der
# Datenkern darf dann auch nichts sagen.
# WAS DIESES GATE NICHT KANN: pruefen, ob das Listing noch so lautet (Stand der Abzuege: Juli
# 2026), und Produkte pruefen, die hier fehlen. Wer Laenge oder Gewicht nachtraegt, traegt den
# Beleg ein, sonst wird es rot.
_LISTING = {
    # Slug                    ASIN          nur Android  Handylaenge         Gewicht
    '8bitdo-ultimate-mobile': ('B0DK36N98Q', True, '100 bis 170 mm', None),
    'asus-rog-tessen':        ('B0BRYX6RQR', True, None, None),
    'viture-8bitdo':          ('B0F5WRZ3LJ', True, '100 bis 170 mm', None),
    'gamesir-x3-pro':         ('B0DCVZWNMY', True, None, None),
    'turtle-beach-atom':      ('B0BDXSWZMF', True, None, '181 g'),
    'shanwan-bt-white':       ('B0BR7LGZ8W', False, '130 bis 170 mm', None),
    'shanwan-teleskop-black': ('B0C9J45XCV', False, '130 bis 180 mm', None),
    'shanwan-metallic':       ('B0D1KFNLLM', False, '130 bis 180 mm', None),
    'hellcool-controller':    ('B0F4JPSWDT', False, '100 bis 175 mm', None),
    'easysmx-m15':            ('B0D97VQGFT', False, '102 bis 176 mm', None),
    'gamesir-x2s':            ('B0D5GTM2PL', False, '110 bis 168 mm', None),
    'gamesir-g8-galileo':     ('B0CXHVCTW9', False, '110 bis 185 mm', None),
    'gamesir-g8-plus':        ('B0FYQ1SHHS', False, '125 bis 215 mm', '304 g'),
    'gamesir-x5-lite':        ('B0DXPMVCWC', False, '105 bis 213 mm', '135 g'),
    'abxylute-s8':            ('B0FJ1GGMMZ', False, 'bis 216 mm', '256 g'),
    'abxylute-m4-snapon':     ('B0FWBYDF8Y', False, None, '56 g'),
    'backbone-one-2':         ('B0CTJ45GLG', False, None, '138 g'),
    'razer-kishi-v3':         ('B0F2JFWSJ5', False, None, '175 g'),
    'razer-kishi-v3-pro':     ('B0F2JGV9NK', False, 'bis 210 mm', '266 g'),
}
_LISTING_BELEG = 'brain/03-research/raw/amazon/2026-12-22-controller-gegen-listing.md'
for _slug, (_asin, _nur_android, _laenge, _gewicht) in _LISTING.items():
    _p = next((p for p in items if isinstance(p, dict) and p.get('slug') == _slug), None)
    if _p is None:
        err(f"§A1: products.json kennt '{_slug}' nicht mehr — das Gate zum Listing liefe fuer dieses "
            f"Modell leer (umbenannt oder entfernt?)")
        continue
    if _pfeld(_p, 'asin') != _asin:
        err(f"§A5: {_slug} traegt die ASIN \"{_pfeld(_p, 'asin')}\" statt {_asin}. Plattform, Handylaenge und "
            f"Gewicht sind an dieses Listing gebunden. Fuer ein anderes Listing: Beleg ablegen und "
            f"_LISTING bewusst anpassen")
        continue
    _plattform = set(_pliste(_p, 'worksOn'))
    if _nur_android and _plattform != {'android'}:
        err(f"§A5: {_slug} steht in products.json fuer {', '.join(sorted(_plattform)) or 'nichts'}, das Listing "
            f"{_asin} nennt nur Android ({_LISTING_BELEG})")
    for _feld, _soll in (('Handylänge', _laenge), ('Gew.', _gewicht)):
        if _spec(_p, _feld) != (_soll or ''):
            err(f"§A5: {_slug} fuehrt {_feld} \"{_spec(_p, _feld)}\", belegt ist "
                f"{_soll or 'nichts'} fuer {_asin} ({_LISTING_BELEG})")
for _p in items:
    if not isinstance(_p, dict) or _p.get('type') != 'controller':
        continue
    _slug, _plattform = _pfeld(_p, 'slug'), set(_pliste(_p, 'worksOn'))
    for _feld in ('Handylänge', 'Gew.'):
        if _spec(_p, _feld) and _slug not in _LISTING:
            err(f"§A5: {_slug} fuehrt {_feld} \"{_spec(_p, _feld)}\", _LISTING kennt dazu keinen Beleg. "
                f"Beleg ablegen und das Modell dort eintragen")
    # "universal" heisst: mindestens zwei Plattformen. Android und iPhone, oder der Datenkern
    # nennt die zweite im Feld Multi (der 8BitDo Ultimate 2C: "PC + Android").
    if 'universal' in _plattform and not {'android', 'ios'} <= _plattform and not _spec(_p, 'Multi'):
        err(f"§A5: {_slug} steht unter \"universal\", products.json fuehrt aber nur "
            f"{', '.join(sorted(_plattform - {'universal'})) or 'keine Plattform'}")

# Und die Prosa: Ein Satz, der eines der fuenf Android-Modelle und das iPhone nennt, muss den
# Zusammenhang verneinen oder eine Frage sein. WAS DAS NICHT KANN: Verneinung verstehen. "Der
# Tessen ist nichts fuer dich, der X5 Lite passt ans iPhone" ist richtig und hat ein "nichts",
# "Fuer Android der Tessen, fuers iPhone der X5 Lite" ist richtig und wird rot: zwei Saetze daraus
# machen. Und ein Satz ohne Modellnamen ("Er passt auch ans iPhone") faellt nur auf der eigenen
# Produktseite auf.
_ANDROID_NAME = {
    '8bitdo-ultimate-mobile': re.compile(r'(?<![\w-])Ultimate Mobile(?![\w-])'),
    'asus-rog-tessen': re.compile(r'(?<![\w-])Tessen(?![\w-])'),
    # "VITURE-Edition" zaehlt mit, die Brille der Marke nicht.
    'viture-8bitdo': re.compile(r'(?<![\w-])VITURE(?!\w|-(?:XR-)?Brille)'),
    'gamesir-x3-pro': re.compile(r'(?<![\w-])X3 Pro(?![\w-])'),
    'turtle-beach-atom': re.compile(r'(?<![\w-])Turtle Beach Atom(?![\w-])'),
}
_IPHONE = re.compile(r'(?<![\w-])(?:iPhones?|iOS|iPads?)(?![\w])')
_IPHONE_NEIN = re.compile(r'(?i)\b(?:kein\w*|nicht|ohne|weder|nichts|statt|nur (?:für |mit |an )?Android|'
                          r'ausschließlich|nur mit Android)\b')
# Beim 8BitDo Ultimate Mobile sagt nur das Angebot bei Amazon „Android". 8BitDo fuehrt ihn seit 2026 auch fuer Apple-Geraete, GameStar hatte ihn an einem
# iPhone. „Nur für Android gebaut" und „vom Hersteller nicht vorgesehen" sind damit falsch, „laut Angebot" ist richtig (gelesen am 30.12.2026, Beleg:
# brain/03-research/raw/messwerte/2026-12-30-8bitdo-ultimate-mobile-tests.md). Nicht gesehen wird ein Satz ohne den Namen des Modells.
# Steht im selben Satz ein zweites Geraet, das wirklich nur mit Android laeuft (ROG Tessen, VITURE-Edition, Ultimate 2C), meldet die Regel auch wahre Saetze: Satz teilen.
_NUR_ANDROID_BEHAUPTET = re.compile(r'(?i)\b(?:nur|ausschließlich|allein)\b[^.?]{0,20}\bAndroid|\breine[rsn]?\b[^.?]{0,12}\bAndroid|vom Hersteller nicht|'
                                    r'\b(?:nicht|kein\w*|nichts)\b[^.?]{0,40}\b(?:iPhone|iOS)|\b(?:iPhone|iOS)\b[^.?]{0,60}\b(?:nicht|kein\w*|nichts)\b')
_NACH_WEM = re.compile(r'(?i)\b(?:Angebot\w*|Listings?|laut|nenn\w+|Magazin\w*|GameStar|TechRadar|Retro Handhelds|Pocket Gamer|Pocket Tactics|Loot Level Chill)\b|'
                       r'\bTests? (?:schreib|sag|schließ)')
_android_seiten = {}
for _slug in _ANDROID_NAME:
    _p = next((p for p in items if isinstance(p, dict) and p.get('slug') == _slug), None)
    if _p is not None and _LISTING[_slug][0] == _pfeld(_p, 'asin'):
        _android_seiten[_pfeld(_p, 'detail').strip('/') + '/index.html'] = _slug
for _f in _zu_pruefen:
    if not os.path.exists(_f):
        continue
    _roh = open(_f, encoding='utf-8').read()
    _html = _f.endswith('.html')
    # Karten zaehlen einzeln: Ihre Texte stehen nebeneinander, gehoeren aber nicht zusammen.
    _teile = [(_KARTE_BLOCK.sub(' \u00b6 ', _roh) if _html else _roh, _android_seiten.get(_f))]
    if _html:
        _teile += [(_k, None) for _k in _KARTE_BLOCK.findall(_roh)]
    for _teil, _eigen in _teile:
        for _satz in _G8P_SATZ.split(_text_und_metas(_teil) if _html else _quellsaetze(_teil)):
            for _stueck in _satz.split('\u00b6'):
                if (_ANDROID_NAME['8bitdo-ultimate-mobile'].search(_stueck) and _NUR_ANDROID_BEHAUPTET.search(_stueck)
                        and not _NACH_WEM.search(_stueck) and not _stueck.strip().endswith('?')):
                    err(f"§A5: {_f} schreibt den 8BitDo Ultimate Mobile fest auf Android: \"{_stueck.strip()[:140]}\" — das sagt nur das Angebot bei Amazon, "
                        f"8BitDo selbst nennt inzwischen auch das iPhone. Schreib dazu, wer es sagt")
                if not _IPHONE.search(_stueck) or _IPHONE_NEIN.search(_stueck) or _stueck.strip().endswith('?'):
                    continue
                _wer = next((k for k, m in _ANDROID_NAME.items() if m.search(_stueck)), None)
                if _wer is None and _eigen and re.search(r'(?i)(?<!\w)(?:er|der controller|das gamepad) ', _stueck):
                    _wer = _eigen
                if _wer:
                    err(f"§A5: {_f} bringt {_wer} mit dem iPhone zusammen: \"{_stueck.strip()[:140]}\" — das "
                        f"Listing {_LISTING[_wer][0]} nennt nur Android ({_LISTING_BELEG})")

# Die Gewichtstabelle auf dem Mini-Hub, ein zweites Mal gerechnet. gen_mini_hub.py --check beweist
# nur, dass die Seite zum Generator passt, nicht dass der Generator richtig rechnet. Hier zaehlt,
# was dasteht: Zeilen, Reihenfolge, Zahl, Balken, Verbindung, Preis und wer fehlt.
_GEW_SEITE = 'controller/mini-gamepad/index.html'
_gew_html = open(_GEW_SEITE, encoding='utf-8').read() if os.path.exists(_GEW_SEITE) else ''
_gew_block = re.search(r'<table class="gew-table">(.*?)</table>', _gew_html, re.S)
if not _gew_block:
    err(f"§A1: {_GEW_SEITE} zeigt keine Gewichtstabelle — 'python3 scripts/gen_mini_hub.py' laufen lassen")
else:
    _gew_zeilen = re.findall(r'<tr><td class="gew-name"><a href="([^"]+)">[^<]*</a><small>([^<]*)</small></td>'
                             r'<td><div class="gew-zelle"><span class="gew-balken" style="--g:(\d(?:\.\d+)?)"[^>]*></span>'
                             r'<span class="gew-zahl">(\d+) g</span></div></td></tr>', _gew_block.group(1))
    _gew_ist = [(_pf, int(_g)) for _pf, _t, _b, _g in _gew_zeilen]
    _gew_soll = []
    for _p in items:
        if not isinstance(_p, dict) or _p.get('type') != 'controller' or not _spec(_p, 'Gew.'):
            continue
        if (_bew(_p)[0] or 0) >= 3.8 and _stock(_p) == 'ja':
            _gz = re.fullmatch(r'(\d+) g', _spec(_p, 'Gew.'))
            if not _gz:
                err(f"§A5: {_pfeld(_p, 'slug')} fuehrt \"{_spec(_p, 'Gew.')}\" als Gewicht, erwartet wird \"123 g\"")
                continue
            _gew_soll.append((_pfeld(_p, 'detail'), int(_gz.group(1))))
    _gew_soll.sort(key=lambda _z: _z[1])
    if _gew_ist != _gew_soll:
        err(f"§A5: Gewichtstabelle auf {_GEW_SEITE} zeigt {_gew_ist}, products.json ergibt {_gew_soll}")
    _gew_max = max((_g for _pf, _g in _gew_soll), default=0)
    for _pf, _t, _b, _g in _gew_zeilen:
        _p = next((p for p in items if isinstance(p, dict) and _pfeld(p, 'detail') == _pf), None)
        if _p is None:
            continue
        if _gew_max and abs(float(_b) - int(_g) / _gew_max) > 0.002:
            err(f"§A5: {_GEW_SEITE}: Balken von {_pfeld(_p, 'slug')} ist {_b}, {_g} von {_gew_max} Gramm sind "
                f"{int(_g) / _gew_max:.3f}")
        _t = html.unescape(_t).replace(chr(160), ' ')   # "50 €" steht mit geschuetztem Leerzeichen da
        if _t != f"{_spec(_p, 'Verb.')} · {_pfeld(_p, 'price').replace(' €', '')} €":
            err(f"§A5: {_GEW_SEITE}: Zeile {_pfeld(_p, 'slug')} nennt \"{_t}\", products.json fuehrt "
                f"\"{_spec(_p, 'Verb.')}\" und \"{_pfeld(_p, 'price')}\"")

# ---------- §A6 · Regeln fremder Spiele brauchen ihre Quelle (22.12.2026) ----------
# Bis zum 22.12.2026 standen auf 15 Seiten Aussagen ueber die Regeln von PUBG Mobile und CoD Mobile ohne
# Quelle: Trigger seien erlaubt, Controller wuerden gesperrt. Ein Satz, der fuer ein Spiel oder Turnier etwas
# erlaubt, verbietet oder eine Sperre ankuendigt, nennt jetzt seine Quelle oder sagt, dass wir keine Regel
# gefunden haben. Wortlisten, Falltabelle und Grenzen: scripts/spielregeln.py. Belege:
# brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md.
_SR_SEITE = 'blog/trigger-erlaubt-pubg/index.html'
# Die Quellen, auf denen alle anderen Seiten aufbauen. Faellt hier ein Link weg, haengen sie in der Luft.
_SR_QUELLEN = ('Competition_Rulebook_PUBGM_-_Version_1.7.0.pdf', 'PUBG_Mobile_EFC_Series_Season_1_Ruleset_(EN).pdf',
               '2025_PMNC_Qatar_Rulebook.pdf', 'esports.pubgmobile.kr/en/policy/terms/', 'callofduty.com/mobile/esports/rules',
               '86-what-kind-of-controllers-are-supported', '88-how-does-matchmaking-work',
               'apps.apple.com/de/app/pubg-mobile/', 'apps.apple.com/de/app/call-of-duty-mobile/',
               'alphr.com/pubg-mobile-play-with-controller')


def _spielregeln():
    import spielregeln as sr
    for fall in sr.falsche_faelle():
        err(f'§A6: Falltabelle von scripts/spielregeln.py stimmt nicht: {fall}')
    for datei in [*_zu_pruefen, 'assets/data/products.json']:
        with open(datei, encoding='utf-8', errors='replace') as offen:
            roh = offen.read()
        gesehen = set()
        for satz in _G8P_SATZ.split(_text_und_metas(roh) if datei.endswith('.html') else _quellsaetze(roh)):
            satz = re.sub(r'\s+', ' ', satz).strip()
            wort = sr.befund(satz)
            if wort and satz not in gesehen:
                gesehen.add(satz)
                err(f'§A6: {datei} behauptet eine Spielregel ohne Quelle („{wort}"): „{satz[:150]}" — nenn das '
                    f'Regelwerk oder den Herausgeber im selben Satz, oder schreib, dass wir keine Regel gefunden haben')
    if not os.path.exists(_SR_SEITE):
        err(f'§A6: {_SR_SEITE} fehlt. Dort stehen die Quellen zu allen Aussagen über PUBG und CoD Mobile')
        return
    with open(_SR_SEITE, encoding='utf-8', errors='replace') as offen:
        ziele = html.unescape(' '.join(re.findall(r'<a\b[^>]*\bhref="([^"]*)"', offen.read())))
    for quelle in _SR_QUELLEN:
        if quelle not in ziele:
            err(f'§A6: {_SR_SEITE} verlinkt die Quelle „{quelle}" nicht mehr, die Aussagen dort und auf den '
                f'anderen Seiten stützen sich darauf')


try:
    _spielregeln()
except Exception as _e:                                       # pragma: no cover
    err(f'§A6: scripts/spielregeln.py brach ab, Aussagen über Spielregeln sind UNGEPRUEFT: {type(_e).__name__}: {_e}')

# ---------- §A5/§A6 · Zubehoer gegen sein Listing und gegen die fertige Seite (22.12.2026) ----------
# Zwei Trigger zeigten seit ihrer Aufnahme das Foto des anderen, ein Kuehler hatte bei uns eine Klammer, die es
# nicht gibt, und die Seite des Tablet-Griffs empfahl als Ersatz einen Griff fuers Handy. ASIN, Foto, Geraete und
# Merkmale der 14 Teile sind jetzt an ihren Abzug gebunden, die drei Grafiken und die Karten der Kategorieseiten
# werden ein zweites Mal gerechnet. Regeln, Vergleiche und Grenzen: scripts/zubehoer_pruefung.py. Belege:
# brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md.
try:
    import zubehoer_pruefung as _zp
    for _befund in _zp.befunde():
        err(f'§A5/§A6: {_befund}')
except (Exception, SystemExit) as _e:                                       # pragma: no cover
    err(f'§A5/§A6: scripts/zubehoer_pruefung.py brach ab, das Zubehör ist UNGEPRUEFT: {type(_e).__name__}: {_e}')

# ---------- §A5/§A6 · Messwerte zu Handy-Kuehlern (22.12.2026) ----------
# Der Ratgeber behauptete "5 bis 10 Grad" und "Einbruch nach 20 bis 30 Minuten", ohne Quelle. Jetzt stehen dort die
# Werte aus sechs Tests, zwei davon als Grafik. Grafiken und Kacheln werden an der fertigen Seite geprueft, und eine Zahl
# in Ziffern zur Kuehlwirkung braucht im selben Absatz einen Namen. Regeln und Grenzen: scripts/messwerte.py. Belege: brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md.
try:
    import messwerte as _mw
    for _befund in _mw.befunde():
        err(f'§A5/§A6: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A5/§A6: scripts/messwerte.py brach ab, die Messwerte sind UNGEPRUEFT: {type(_e).__name__}: {_e}')

# ---------- §A1/§A6 · Produktkarten in Artikeln (22.12.2026) ----------
# In keinem der 19 Artikel stand ein Kaufknopf. Seitdem setzt sync_artikelkarten.py Karten mit Foto, Preis und Knopf in den
# Text. Geprueft wird an der fertigen Seite: Preis, Bewertung und ASIN wie im Datenkern, zum Kauf empfohlen nur ab 3,8
# Sternen und lieferbar, kein Knopf von Hand. Jeder Artikel hat Karten oder einen Grund, warum nicht. Fehlt auf der
# Karte eine Einschraenkung zum Handy (worksOn, Verb.), wird es rot. Tabelle und Grenzen: scripts/artikelkarten.py.
# Seit dem 23.12.2026 zaehlt auch der Weg zum ersten Kaufknopf (P-28): im Artikel hoechstens artikelkarten.HOECHSTENS Woerter, auf der
# Startseite und auf /zubehoer/ 200. Auf der Startseite waren es 513, am Handy 5.134 Pixel, /zubehoer/ hatte keinen. Gezaehlt wird der Text
# im HTML, nicht, was CSS daraus macht.
try:
    import artikelkarten as _ak
    for _befund in _ak.befunde():
        err(f'§A1/§A6: {_befund}')
    for _pf, _wo in (('vergleich/index.html', 'der Vergleichs-Uebersicht'), ('black-friday/index.html', 'der Black-Friday-Seite'),
                     ('index.html', 'der Startseite'), ('zubehoer/index.html', 'der Zubehoer-Uebersicht')):       # /zubehoer/ zuletzt, _st wird unten gebraucht
        _st = re.sub(r'<!--.*?-->', ' ', open(_pf, encoding='utf-8').read(), flags=re.S)
        _sk = re.search(r'<a\b[^>]*\bdata-asin=', _st)
        _sw = _ak.woerter_davor(_st, _sk.start()) if _sk else None
        if _sw is None or _sw > 200:
            err(f'P-28: Auf {_wo} stehen {"keine Kaufknoepfe" if _sw is None else f"{_sw} Woerter vor dem ersten Kaufknopf"}, '
                f'hoechstens 200 sind erlaubt. Die Produkte gehoeren nach oben')
    # /zubehoer/ zeigt von jeder Kachel die erste Karte, sofern sie dort „Kaufen" sagt. Gelesen werden die fertigen Seiten.
    _karte = re.compile(r'<article class="pcard[^"]*" data-product="([^"]+)".*?</article>', re.S)
    _soll = []
    for _k in re.findall(r'<a href="/([^"]+/)" class="cat-card', _st):
        _erste = _karte.search(open(_k + 'index.html', encoding='utf-8').read())
        if _erste and 'class="btn-amazon"' in _erste.group(0):
            _soll.append(_erste.group(1))
    _ist = [m.group(1) for m in _karte.finditer(_st)]
    if _ist != _soll or not _soll:
        err(f'P-28: /zubehoer/ zeigt {_ist}, die ersten Karten der verlinkten Seiten sind {_soll}. gen_zubehoer_sections.py laufen lassen')
except Exception as _e:                                       # pragma: no cover
    err(f'§A1/§A6: scripts/artikelkarten.py brach ab, die Kaufkarten in den Artikeln sind UNGEPRUEFT: '
        f'{type(_e).__name__}: {_e}')

# Zehn Artikel und die Seiten zum Scuf Nomad und zum Kishi Ultra leben von fremden Angaben: Activision, Sony, Microsoft, NVIDIA, Apple, Samsung, iFixit,
# Magazine.
# Faellt ein Link weg, haengen die Aussagen dort und auf den Uebersichten in der Luft. Steht dieselbe Quelle zweimal auf der
# Seite, im Text und unten bei den Quellen, faellt ein fehlender Link erst auf, wenn beide weg sind. Belege: brain/03-research/raw/spielregeln/2026-12-22-cod-mobile-controller.md
# und brain/03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md, zu Sticks und Koppeln in
# brain/03-research/raw/messwerte/. Die Messseiten von Gamepadla prueft scripts/verzoegerung.py.
_QUELLEN_JE_SEITE = {
    # brain/03-research/raw/messwerte/2026-12-29-gaming-handys.md
    'gaming-phones/index.html': (
        'gamestar.de/artikel/redmagic-11s-pro-test,3454580', 'smartzone.de/redmagic-11s-pro-test/', 'deskmodder.de/blog/2026/09/28/redmagic-11s-pro',
        'heise.de/-11129296', 'techradar.com/pro/asus-will-no-longer-add-new-mobile-phone-models'),
    # brain/03-research/raw/messwerte/2026-12-23-razer-kishi-ultra-tests.md
    'produkte/razer-kishi-ultra/index.html': (
        'macwelt.de/article/2318113/', 'pockettactics.com/razer-kishi-ultra-review', 'techradar.com/gaming/razer-kishi-ultra-review',
        'gamereactor.eu/razer-kishi-ultra-1382623/', 'playstationlifestyle.net/?p=903678', 'gizmodo.com/razer-kishi-ultra-review',
        'shacknews.com/article/139513/'),
    # brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md
    'blog/ps5-auf-dem-handy-spielen/index.html': (
        'support/games/playstation-remote-play-on-mobile-devices/', 'playstation.com/de-de/remote-play/', 'ps4-remote-play-connection-troubleshooting/',
        'accessories/playstation-portal-remote-player/', 'backbone-one-playstation-edition-iphone/', 'app/ps-remote-play/id1436192460',
        'support/hardware/backbone-one-playstation-android/', 'support/hardware/dualsense-edge-other-devices/', 'playstation.com/de-de/ps-plus/',
        'giga.de/games/ps-portal-ohne-eine-ps5', 'pcgames.de/PlayStation-Portal-Hardware-280051/', 'engadget.com/2323793/', 'playstationlifestyle.net/?p=903678',
        'gamereactor.eu/razer-kishi-ultra-1382623/',
        'videogamer.com/tech/we-made-our-own-playstation-portal', 'techradar.com/ps5/playstation-portal-vs-backbone-one',
        'backbone-one-playstation-edition-im-test', 'insider.razer.com/razer-support-45/', 'gamingbible.com/reviews/scuf-nomad-controller-review',
        'streamingdv.github.io/pxplay', 'pushsquare.com/news/2023/03/', 'gizmodo.com/backbone-neo-review', 'Neuer-PlayStation-Mobile-Controller',
        'gamesradar.com/gamesir-g8-galileo-review/', 'cgmagonline.com/review/hardware/gamesir-g8-galileo-review/', '9to5google.com/2024/01/25/review-gamesir-g8-galileo',
        'ggrecon.com/reviews/gamesir-g8-galileo-review/', 'xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review', 'tomsguide.com/gaming/gaming-peripherals/i-already-spend-way-too-much-time',
        'pocketgamer.com/hardware-reviews/gamesir-x5-lite-controller/', 'gadgetmatch.com/gamesir-x5-lite-review', 'gamesradar.com/hardware/gaming-controllers/razer-kishi-v3-pro-review/',
        'showmetech.com.br/review-controle-portatil-razer-kishi-v3-pro'),
    # Die 22 Samsung-Seiten mit den Massen prueft scripts/galaxy.py, hier steht der Rest (brain/03-research/raw/messwerte/2026-12-23-samsung-galaxy.md)
    'blog/controller-samsung-galaxy/index.html': (
        'schutze-dein-galaxy-gerat-mit-der-neuen-automatischen-sperrfunktion/', 'support/answer/ANS10003429/', 'support/answer/ANS10003636/',
        'galaxy-buds-konfigurieren-und-koppeln/', 'giga.de/tech/update-fuer-samsung-smartphones',
        'androidcentral.com/phones/samsung-galaxy/color-me-shocked', 'support/hardware/pair-dualsense-controller-bluetooth/'),
    # Die Apple-Seiten mit den Massen prueft scripts/iphone.py, hier steht der Rest (brain/03-research/raw/messwerte/2026-12-29-iphone.md)
    'blog/controller-iphone-15-16-usb-c/index.html': (
        'apple.com/de/shop/product/hrdg2zm/a/backbone-one-mobile-gaming-controller',),
    'blog/controller-iphone-duo/index.html': (
        'apple.com/de/iphone-duo/', 'support.apple.com/de-de/149898', 'newsroom/2026/09/apple-unveils-iphone-duo/', 'hsg32z/a/dualsense-wireless-controller',
        'hs4g2zm/a/backbone-pro-mobile-gaming-controller', 'hrdg2zm/a/backbone-one-mobile-gaming-controller', 'apple-iphone/apple-iphone-duo-review',
        'eloesports.com/blogs/general/best-mobile-gaming-controller-for-iphone-duo', 'support/manuals/g8plus-bluetooth-mobile-controller',
        'techradar.com/gaming/gamesir-g8-plus-bluetooth-review', 'mobile-controllers/razer-prio', 'ithinkdiff.com/best-iphone-duo-game-controllers-2026/',
        'worksonduo.com/guides/iphone-duo-games', 'worksonduo.com/guides/genshin-impact-iphone-duo'),
    # Beide Hilfe-Artikel: brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md
    'blog/controller-verbindet-nicht/index.html': (
        'schutze-dein-galaxy-gerat-mit-der-neuen-automatischen-sperrfunktion/', 'support/hardware/pair-dualsense-controller-bluetooth/',
        'support/hardware/ps4-pair-dualshock-4-wireless-with-sony-xperia-and-android/', 'support/hardware/troubleshoot-dualsense/',
        'support/hardware/troubleshoot-dualshock-4/', 'support.apple.com/de-de/111099', 'support.apple.com/de-de/102319',
        'support.apple.com/de-de/111806', 'support.apple.com/de-de/109065', 'support.google.com/android/answer/9769184',
        'support.google.com/android/answer/7680439', 'asus.com/support/FAQ/1054330', 'esports.pubgmobile.kr/en/policy/terms/',
        'androidpolice.com/how-to-use-nintendo-switch-pro-controller', 'game-controller-smartphone-android-198195',
        'macrumors.com/how-to/pair-nintendo-joy-con', 'behebe-bluetooth-verbindungsprobleme-samsung-galaxy-smartphone-tablet/'),
    'blog/hall-effect-erklaert/index.html': (
        'ifixit.com/News/48944', 'ifixit.com/Wiki/Hall-Effect_Joysticks', 'ifixit.com/News/115707/',
        'ifixit.com/WIKI/DualSense_Controller_Stick_Drift', 'pcgames.de/Sony-Firma-15716/'),
    'blog/hall-effect-vs-tmr/index.html': (
        'ifixit.com/News/115707/', 'ifixit.com/Wiki/Hall-Effect_Joysticks', 'ifixit.com/News/48944',
        'gameswelt.de/gaming-controller/special/tmr-und-hall-effekt'),
    'blog/usb-c-vs-bluetooth/index.html': ('geforce-now/system-reqs.md', '8bitdo.com/apple/'),
    'blog/controller-mit-handy-verbinden/index.html': (
        'support/hardware/pair-dualsense-controller-bluetooth/', 'support/hardware/ps4-pair-dualshock-4-wireless-with-sony-xperia-and-android/',
        'support/hardware/troubleshoot-dualsense/', 'support/hardware/troubleshoot-dualshock-4/', 'blog.de.playstation.com/2019/11/01/',
        'blog.playstation.com/2025/07/23/new-ps5-system-update-beta-previews-dualsense', 'support.apple.com/de-de/111099',
        'support.apple.com/de-de/111100', 'support.apple.com/de-de/111101', 'support.google.com/android/answer/17149243',
        'support/answer/ANS10003429/', 'galaxy-buds-konfigurieren-und-koppeln/', 'news.xbox.com/en-us/2021/09/08/', 'howtogeek.com/707503/',
        'ifixit.com/Device/Xbox_One_Wireless_Controller_Model_1708', 'wikipedia.org/wiki/Xbox_Wireless_Controller', 'bgr.com/2252463/',
        'bgr.com/2147924/', 'giga.de/apps/android/tipps/android-xbox-one-xbox-360-controller-verbinden-so-gehts/',
        'switch-pro-controller-und-joy-cons-am-pc-smartphone-nutzen-so-gehts/', 'ps3-controller-unter-android-verwenden-anleitung/',
        'androidpolice.com/how-to-use-nintendo-switch-pro-controller', 'macrumors.com/how-to/pair-nintendo-joy-con',
        'game-controller-smartphone-android-198195', 'Nintendo-Switch-Pro-Controller-synchronisieren-1497998',
        'Synchronisieren-von-Joy-Con-Controllern-1497997', 'Switch-2-synchronisiert-werden-2908898', 'zum-Joy-Con-2-2892693',
        'gamepadla.com/sony-dualsense.html', 'support.google.com/android/answer/9769184', 'support.apple.com/de-de/102319',
        'asus.com/support/FAQ/1054330', 'gizmodo.com/nintendo-switch-tips-1851401203/', 'androidauthority.com/android-17-controller-remapping',
        'nintendo-switch-pro-controller-mit-android-handy-verbinden-82078',
        'ps5-controller-dualsense-mit-android-ios-handy-tablet-verbinden,3417515',
        'behebe-bluetooth-verbindungsprobleme-samsung-galaxy-smartphone-tablet/'),
    'blog/controller-fuer-call-of-duty-mobile/index.html': (
        '86-what-kind-of-controllers-are-supported', '85-how-do-i-use-a-controller', '87-how-do-i-pair-my-controller',
        '88-how-does-matchmaking-work', 'callofduty.com/mobile/esports/rules', 'warzone-mobile-service-changes',
        'sonyinteractive.com/en/press-releases/2016/'),
    'blog/gta-6-auf-dem-handy/index.html': (
        'playstation.com/de-de/games/grand-theft-auto-vi/', 'playstation.com/de-de/remote-play/',
        'support/games/playstation-remote-play-on-mobile-devices/', 'apps.apple.com/de/app/ps-remote-play/',
        'xbox.com/de-DE/consoles/remote-play', '2026/11/23/grand-theft-auto-vi-xbox-cloud-and-remote-play/',
        'xbox.com/en-US/games/grand-theft-auto-vi', 'apps.apple.com/de/developer/id330049731',
        'malwarebytes.com/blog/scams/2026/11/', 'support/games/ps4-remote-play-connection-troubleshooting/',
        'digitaltrends.com/gaming/how-to-use-remote-play-xbox-series-x/', 'gamesradar.com/gamesir-g8-galileo-review/',
        'ggrecon.com/reviews/gamesir-g8-galileo-review/', 'xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review'),
    'blog/cloud-gaming-smartphone/index.html': (
        'xbox.com/de-DE/xbox-game-pass/compare', '2026/09/03/xbox-cloud-gaming-changes/',
        '2025/12/19/getting-started-with-xbox-cloud-gaming/', 'stundenweise-spielen-Kosten-fuer-neue-Pakete',
        'geforce-now/system-reqs.md', 'geforce-now/faq.md', 'playstation.com/de-de/ps-plus/',
        'playstation.com/de-de/remote-play/', 'xbox.com/de-DE/cloud-gaming', 'xbox.com/de-DE/consoles/remote-play',
        'support/games/ps4-remote-play-connection-troubleshooting/', 'xbox.com/en-US/xbox-on-mobile',
        'nvidia.com/de-de/geforce-now/', 'support/games/playstation-remote-play-on-mobile-devices/',
        '2026/04/21/xbox-game-pass-ultimate-preisupdate/', 'xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review',
        'gamesradar.com/gamesir-g8-galileo-review/'),
    # Game Pass mit dem abxylute S8 am iPad (brain/03-research/raw/messwerte/2026-12-30-abxylute-s8-tests.md)
    'blog/controller-fuer-tablet/index.html': ('xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review',),
    'produkte/scuf-nomad/index.html': (
        'gamestar.de/artikel/scuf-nomad-test', 'gamingtrend.com/reviews/scuf-nomad-mobile-gaming-controller-review', 'macwelt.de/article/2446991/',
        'gameswelt.de/scuf-nomad/test/', 'techradar.com/gaming/scuf-nomad-review', 'androidcentral.com/accessories/scuf-nomad-review',
        'kitguru.net/peripherals/mat-mynett/scuf-nomad', 'cultofmac.com/?p=863724', 'gamereactor.eu/scuf-nomad-1419583/',
        'gamingbible.com/reviews/scuf-nomad-controller-review'),
}
for _seite, _quellen in _QUELLEN_JE_SEITE.items():
    if not os.path.exists(_seite):
        err(f'§A6: {_seite} fehlt. Dort stehen Quellen, auf die sich auch andere Seiten stuetzen')
        continue
    with open(_seite, encoding='utf-8', errors='replace') as _offen:
        _ziele = html.unescape(' '.join(re.findall(
            r'<a\b[^>]*\bhref="([^"]*)"', re.sub(r'<!--.*?-->', '', _offen.read(), flags=re.S))))
    for _quelle in _quellen:
        if _quelle not in _ziele:
            err(f'§A6: {_seite} verlinkt die Quelle „{_quelle}" nicht mehr, die Aussagen dort stützen sich darauf')

# ---------- §A1/§A6 · Gaming-Handy kaufen oder nachruesten (29.12.2026) ----------
try:
    with open(_gaminghandy.SEITE, encoding='utf-8') as _offen, open('assets/data/products.json', encoding='utf-8') as _kern:
        for _satz in _gaminghandy.befunde(_offen.read(), json.load(_kern)):
            err('§A1: ' + _satz)
except Exception as _e:
    err(f'§A1: scripts/gaminghandy.py brach ab, /gaming-phones/ ist UNGEPRUEFT: {type(_e).__name__}: {_e}')

# ---------- §A6 · Welche Spiele laufen mit Controller (23.12.2026) ----------
# Bis zum 23.12.2026 stand auf der Liste, Genshin Impact gehe unter Android nur mit Zusatz-App und Fortnite am iPhone nur
# aus der Cloud. Beides stimmte seit Monaten nicht mehr, eine Quelle stand nicht dabei. Seitdem hat jedes Spiel eine
# Angabe fuer iPhone, eine fuer Android und eine Quelle. Tabelle, Regel und Grenzen: scripts/spiele.py.
try:
    import spiele as _sp
    for _befund in _sp.befunde():
        err(f'§A6: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A6: scripts/spiele.py brach ab, die Spieleliste ist UNGEPRUEFT: {type(_e).__name__}: {_e}')

# Noch einmal am fertigen HTML und ohne spiele.py, sonst bestaetigt sich ein Fehler dort selbst.
_SPIELE_SEITE = 'blog/welche-spiele-controller/index.html'
_spiel_html = open(_SPIELE_SEITE, encoding='utf-8').read() if os.path.exists(_SPIELE_SEITE) else ''
_spiel_karten = [_k for _u in re.findall(r'<ul class="spiele">(.*?)</ul>', _spiel_html, re.S)
                 for _k in re.findall(r'<li\b.*?</li>', _u, re.S)]
if not _spiel_karten:
    err(f'§A6: {_SPIELE_SEITE} zeigt kein einziges Spiel, die Liste laesst sich nicht pruefen')
for _k in _spiel_karten:
    _wer = re.search(r'<h3>(.*?)</h3>', _k, re.S)
    _wer = html.unescape(_wer.group(1)) if _wer else 'ein Spiel ohne Namen'
    for _geraet in ('iPhone', 'Android'):
        if not re.search(r'<span class="s-\w+">' + _geraet + r' <b>[^<]+</b></span>', _k):
            err(f'§A6: {_SPIELE_SEITE}: {_wer} hat keine Angabe fuer {_geraet}')
    if not re.search(r'<small>.*?<a\b[^>]*\bhref="https://(?!smartphone-controller\.com)[^"]+".*?</small>', _k, re.S):
        err(f'§A6: {_SPIELE_SEITE}: {_wer} nennt keine fremde Quelle')

# ---------- §A4 · Was im FAQ-Schema steht, steht auch auf der Seite (23.12.2026) ----------
# Frage und Antwort stehen je Seite zweimal: sichtbar und im Schema fuer Google. Geprueft hat den Vergleich bis zum
# 23.12.2026 niemand. Leerraum zaehlt nicht mit (&nbsp;, Umbrueche), Tags auch nicht. Was das nicht sieht: eine Antwort,
# die per CSS verborgen ist, und sichtbare Fragen, die im Schema fehlen (die sind erlaubt).
def _nackt(_t):
    """Nur die Zeichen, die jemand liest: ohne Kommentare, Tags und Leerraum, Entities aufgeloest."""
    _t = re.sub(r'<!--.*?-->|<(script|style|template|noscript)\b.*?</\1>', '', _t, flags=re.S | re.I)
    return re.sub(r'\s+', '', html.unescape(re.sub(r'<[^>]+>', '', _t)))

for _f in pages:
    with open(_f, encoding='utf-8', errors='replace') as _offen:
        _h = _offen.read()
    _lesbar = None
    for _sm in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', _h, re.S):
        try:
            _d = json.loads(_sm.group(1))
        except ValueError:
            continue                                          # kaputtes JSON meldet die Schema-Pruefung oben
        for _obj in (_d.get('@graph', [_d]) if isinstance(_d, dict) else _d if isinstance(_d, list) else []):
            if not isinstance(_obj, dict) or 'FAQPage' not in _typen_von(_obj):
                continue
            if _lesbar is None:
                _lesbar = _nackt(re.sub(r'(?is)^.*?<body\b[^>]*>', '', _h))
            _fragen = _obj.get('mainEntity')
            _fragen = [_fragen] if isinstance(_fragen, dict) else _fragen if isinstance(_fragen, list) else []
            if not _fragen:
                err(f'§A4: {_f} hat ein FAQ-Schema ohne lesbare Fragen')
            for _q in _fragen:
                _q = _q if isinstance(_q, dict) else {}
                _a = _q.get('acceptedAnswer')
                for _art, _t in (('Frage', _q.get('name')), ('Antwort', _a.get('text') if isinstance(_a, dict) else None)):
                    if not isinstance(_t, str) or not _nackt(_t):
                        err(f'§A4: {_f}: im FAQ-Schema steht eine {_art} ohne Text')
                    elif _nackt(_t) not in _lesbar:
                        err(f'§A4: {_f}: die {_art} „{_t[:70]}" steht im FAQ-Schema, aber so nicht auf der Seite')

# ---------- §A5 · Steht ein Tag unter der Ueberschrift, ist es der aus dem Schema (23.12.2026) ----------
# Die uebrigen Artikel nennen dort den Datenstand der Preise. Unter einem Artikel zu GTA 6 stand damit "Stand Oktober
# 2026", das Spiel kam im November heraus. Wo es auf den Tag der Recherche ankommt, steht deshalb der Tag.
_MONATE = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
with open('sitemap.xml', encoding='utf-8') as _offen:
    _GEAENDERT = {_a[34:] + 'index.html': _t for _a, _t in re.findall(r'<loc>\s*([^<\s]*)\s*</loc>(?:\s*<lastmod>(\d{4}-\d\d-\d\d)</lastmod>)?', _offen.read())}
for _f, _t in _GEAENDERT.items():
    if not _t:
        err(f'§A5: sitemap.xml nennt zu {_f} keinen Tag. Die Zeile <lastmod>JJJJ-MM-TT</lastmod> gehoert direkt unter <loc>')
# GitHub prueft nach Weltzeit, dort ist nach Mitternacht noch gestern
_MORGEN = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
for _f in pages:
    with open(_f, encoding='utf-8', errors='replace') as _offen:
        _h = _offen.read()
    # Erschienen vor geaendert, und die Sitemap nennt keinen aelteren Tag als die Seite (30.12.2026)
    _neu, _geaendert = (max(re.findall(rf'"{_feld}":\s*"(\d{{4}}-\d{{2}}-\d{{2}})', _h), default='') for _feld in ('datePublished', 'dateModified'))
    if _neu and _geaendert and _neu > _geaendert:
        err(f'§A5: {_f} ist laut Schema am {_neu} erschienen, aber schon am {_geaendert} geaendert worden')
    if _geaendert > (_GEAENDERT.get(_f) or '9'):
        err(f'§A5: sitemap.xml nennt zu {_f} den {_GEAENDERT[_f]}, im Schema steht dateModified {_geaendert}')
    if max(_geaendert, _neu, _GEAENDERT.get(_f) or '') > _MORGEN:
        err(f'§A5: {_f} traegt im Schema oder in sitemap.xml einen Tag, der noch nicht da war')
    _zeile = re.search(r'class="article-byline"[^>]*>(.*?)</div>', _h, re.S)
    _tag = _zeile and re.search(r'(\d{1,2})\.\s+(' + '|'.join(_MONATE) + r')\s+(\d{4})',
                                html.unescape(re.sub(r'<[^>]+>', '', _zeile.group(1))))
    if _tag:
        _iso = f'{_tag.group(3)}-{_MONATE.index(_tag.group(2)) + 1:02d}-{int(_tag.group(1)):02d}'
        _im_schema = re.findall(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', _h)
        if _im_schema != [_iso]:
            err(f'§A5: {_f} nennt unter der Ueberschrift den {_tag.group(0)}, im Schema steht dateModified {_im_schema}. '
                f'Beide auf den Tag der letzten Aenderung setzen')

# ---------- §A6 · Verzögerung, Stick-Drift, Hall-Liste (23.12.2026) ----------
# „Rund eine Millisekunde am Kabel, 8 bis 15 per Bluetooth" stand ohne Quelle auf der Site, verwechselt mit der Abfragerate.
# „Driftfrei" und „verhindert Drift dauerhaft" stand auf 50 Seiten, belegt ist nur, dass der Magnet vorbeugt.
# Regeln, Falltabellen und was sie nicht sehen: scripts/verzoegerung.py, scripts/stickdrift.py, scripts/sync_hall_liste.py.
# Belege: brain/03-research/raw/messwerte/
for _modul, _was in (('verzoegerung', 'die Angaben zur Verzoegerung'), ('stickdrift', 'die Saetze ueber Stick-Drift'),
                     ('sync_hall_liste', 'die Liste der Hall-Controller')):
    try:
        for _befund in __import__(_modul).befunde():
            err(f'§A6: {_befund}')
    except Exception as _e:                                   # pragma: no cover
        err(f'§A6: scripts/{_modul}.py brach ab. UNGEPRUEFT: {_was} ({type(_e).__name__}: {_e})')

# ---------- §A5 · Samsung Galaxy: Masse der Handys gegen Klemmweiten (23.12.2026) ----------
# 49 Zeilen mit Massen sind von Hand abgeschrieben. Ein Zahlendreher faellt niemandem auf und schickt Leser zum falschen Controller.
# Regeln, Falltabelle und was das Modul nicht sieht: scripts/galaxy.py. Belege: brain/03-research/raw/messwerte/2026-12-23-samsung-galaxy.md
try:
    import galaxy as _galaxy
    for _befund in _galaxy.befunde():
        err(f'§A5: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A5: scripts/galaxy.py brach ab. UNGEPRUEFT: die Masse der Galaxy-Handys ({type(_e).__name__}: {_e})')

# ---------- §A5 · iPhone: Masse der 16 Modelle und des Duo gegen Klemmweiten (29.12.2026) ----------
# Zwei Seiten rechnen mit Apples Millimetern: Artikel und Duo-Artikel, dazu Zeichnungen im selben Massstab. Regeln, Falltabelle und was das
# Modul nicht sieht: scripts/iphone.py. Belege: brain/03-research/raw/messwerte/2026-12-29-iphone.md
try:
    import iphone as _iphone
    for _befund in _iphone.befunde():
        err(f'§A5: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A5: scripts/iphone.py brach ab. UNGEPRUEFT: die Masse der iPhones ({type(_e).__name__}: {_e})')

# ---------- §A6 · Konsolen-Controller am Handy (23.12.2026) ----------
# „Als Faustregel gelten Android 10 bis 12 und iOS 14.5": Belegt ist je Controller eine andere Zahl. Regeln, Falltabelle und was das
# Modul nicht sieht: scripts/konsolen.py. Belege: brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md
try:
    import konsolen as _konsolen
    for _befund in _konsolen.befunde():
        err(f'§A6: {_befund}')
except Exception as _e:                                       # pragma: no cover
    err(f'§A6: scripts/konsolen.py brach ab. UNGEPRUEFT: ab welcher Version ein Controller laeuft ({type(_e).__name__}: {_e})')

# ---------- §B5 · Sprungziele (23.12.2026) ----------
# Zwei Hilfe-Artikel fuehren ueber Kacheln zum richtigen Abschnitt. Fehlt dort die id, tut der Klick nichts, und niemand merkt es. Geprueft
# wird jeder Link mit # auf unsere eigenen Seiten. Kaufknoepfe tragen nur "#" und zaehlen nicht. WAS ES NICHT SIEHT: ob der Abschnitt passt.
from urllib.parse import unquote as _unquote, urlsplit as _urlsplit
_marken, _sprung = {}, {}
def _lies_marken(_ziel):
    if _ziel not in _marken:
        try:
            with open(_ziel, encoding='utf-8', errors='replace') as _offen:
                _marken[_ziel] = re.findall(r'(?<![\w-])id\s*=\s*["\']([^"\']+)["\']', re.sub(
                    r'<!--.*?-->|<(script|style|template)\b.*?</\1>', ' ', _offen.read(), flags=re.S))
        except OSError:
            _marken[_ziel] = None
    return _marken[_ziel]
for _f in pages:
    with open(_f, encoding='utf-8', errors='replace') as _offen:
        _roh = re.sub(r'<!--.*?-->|<(script|style)\b.*?</\1>', ' ', _offen.read(), flags=re.S)
    for _link in sorted(set(re.findall(r'<a\b[^>]*\bhref\s*=\s*["\']([^"\']*#[^"\']+)["\']', _roh))):
        try:
            _u = _urlsplit(html.unescape(_link))
        except ValueError:
            continue
        if _u.scheme not in ('', 'http', 'https') or _u.netloc not in ('', 'smartphone-controller.com', 'www.smartphone-controller.com'):
            continue
        _ziel = os.path.normpath(_u.path.lstrip('/') if _u.path.startswith('/') else os.path.join(os.path.dirname(_f), _u.path)) if _u.path else _f
        if _u.path and not _ziel.endswith('.html'):
            _ziel = os.path.normpath(os.path.join(_ziel, 'index.html'))
        _da = _lies_marken(_ziel)
        if _da is None or _da.count(_unquote(_u.fragment)) != 1:
            err(f'§B5: {_f}: Der Link {_link} springt ins Leere, '
                + (f'{_ziel} gibt es nicht' if _da is None else f'die id steht {_da.count(_unquote(_u.fragment))}-mal in {_ziel}'))
        else:
            _sprung.setdefault((_ziel, _unquote(_u.fragment)), _f)

# Die Kopfzeile klebt oben und reicht 47 px unter --head-h. Ohne Abstand landet das Ziel darunter, und wer geklickt hat, sieht die Überschrift
# nicht. Am 29.12.2026 traf das drei Ziele, eins davon war seit Tagen live. WAS ES NICHT SIEHT: ob der Vorfahr im Selektor passt.
from css_kaskade import regeln as _abstand_regeln, selektor as _abstand_trifft
def _abstaende(_css, _wo):
    return [(_s, _w[-1], _bed) for _sel, _dekl, _, _bed in _abstand_regeln(re.sub(r'/\*.*?\*/', ' ', _css, flags=re.S), _wo)
            for _w in [re.findall(r'(?:^|;)\s*scroll-margin(?:-top)?\s*:\s*([^;]+)', _dekl)] if _w for _s in _sel_teile(_sel)]
def _sel_teile(_sel):
    """Am Komma trennen, aber nicht in :is(h2, h3)."""
    _aus, _tiefe = [''], 0
    for _z in _sel:
        _tiefe += (_z == '(') - (_z == ')')
        if _z == ',' and not _tiefe:
            _aus.append('')
        else:
            _aus[-1] += _z
    return [_s.strip() for _s in _aus if _s.strip()]
with open('assets/css/style.css', encoding='utf-8') as _offen:
    _abstand_global = _abstaende(_offen.read(), 'style.css')
for (_ziel, _id), _von in sorted(_sprung.items()):
    with open(_ziel, encoding='utf-8', errors='replace') as _offen:
        _roh = re.sub(r'<!--.*?-->|<script\b.*?</script>', ' ', _offen.read(), flags=re.S)
    _tag = re.search(rf'<([a-zA-Z][\w-]*)\b([^>]*?(?<![\w-])id\s*=\s*["\']{re.escape(html.escape(_id))}["\'][^>]*)>', _roh)
    _attr = dict((_k.lower(), _v) for _k, _, _v in re.findall(r'([\w-]+)\s*=\s*(["\'])(.*?)\2', _tag.group(2), re.S)) if _tag else {}
    _el = {'c': _attr.get('class', '').split(), 'id': _id, 'tag': _tag.group(1).lower() if _tag else '', 'a': _attr}
    _gilt = [(_w, _bed) for _s, _w, _bed in _abstand_global + _abstaende(' '.join(re.findall(r'<style\b[^>]*>(.*?)</style>', _roh, re.S)), _ziel)
             if _abstand_trifft(_s, _el)[0]]
    _reicht = lambda _w: (lambda _m: bool(_m) and int(_m.group(1)) >= 48)(re.match(r'calc\(\s*var\(--head-h\)\s*\+\s*(\d+)px\s*\)', _w.strip()))
    if not any(not _bed for _, _bed in _gilt) or not all(_reicht(_w) for _w, _ in _gilt):
        err(f'§B5: {_ziel}: Das Sprungziel #{_id} (Link auf {_von}) landet unter der Kopfzeile. Es braucht scroll-margin-top: '
            f'calc(var(--head-h) + 62px), gefunden: {sorted({_w for _w, _ in _gilt}) or "nichts"}')

# ---------- §A6 · „Am haeufigsten" ist eine Zahl (23.12.2026) ----------
# „Die haeufigste Ursache", „in den allermeisten Faellen kein Defekt": Das stand auf sechs Seiten, gezaehlt hatte es niemand. Erlaubt ist es nur
# mit „laut" im selben Satz. Dasselbe gilt fuer „die Mehrheit", „praktisch jeder" und „in 9 von 10 Faellen". WAS ES NICHT SIEHT: „meist", „oft",
# „haeufig" und jede andere Umschreibung.
_HAEUFIGST = re.compile(r'\b(?:am\s+)?häufigste[nmrs]?\b|\ballermeisten\b|\b(?:fast|praktisch|so\s+gut\s+wie)\s+(?:immer|jede[nmrs]?)\b|\bmehrheit\b'
                        r'|\bhauptursachen?\b|\bin\s+(?:den\s+meisten|\w+\s+von\s+(?:zehn|hundert|\d+))\s+Fällen\b|\b\d+\s*(?:%|Prozent)\s+(?:der|aller)\s+(?:Fehler|Fälle|Probleme|Defekte|Ausfälle)\b|\b(?:Ursache|Fehler|Grund)\s+(?:Nummer|Nr\.?)\s*(?:1|eins)\b', re.I)
for _f in pages + ['llms.txt']:
    with open(_f, encoding='utf-8', errors='replace') as _offen:
        for _satz in re.split(r'(?<=[.!?])(?<!Nr\.)\s+|¶|\n', _text_und_metas(_offen.read())):
            # „Der Lüfter ist laut, das ist der häufigste Mangel" nennt keine Quelle, „laut iFixit" schon
            if _HAEUFIGST.search(_satz) and not re.search(r'\b[Ll]aut\s+(?:[„»"]?\w*[A-ZÄÖÜ]|[„»"]?(?:heise|t3n)\b|\w+\.[a-z]{2,}\b|(?:de[rmn]|diese[rmn]|eine[rmn]?|eigene[rmn]|mehrere[rn]|offizielle[rmn]|seine[rmn]?|ihre[rmn]?|unsere[rmn]?|zwei|drei|vier)\b)', _satz):
                err(f'§A6: {_f} behauptet eine Haeufigkeit ohne Quelle: „{" ".join(_satz.split())[:110]}"')

# ---------- §A1 + §A2 + §A6 · Eine Vorlage fuer die grosse Produktkarte (23.12.2026) ----------
# Bis dahin gab es die Karte fuenfmal, dreimal davon in JavaScript. Das Foto kam ueberall erst mit JavaScript, die Bewertung fehlte
# auf vielen Karten, und ein Modell mit 3,5 Sternen trug auf den Uebersichten den Knopf "Kaufen". Jetzt baut sie nur
# scripts/produktkarte.py. Geprueft wird die fertige Seite, ohne die Vorlage zu fragen: Foto, Sterne mit Anzahl, "Laeuft mit", Warnung
# unter 3,8, Knopf nach Lieferbarkeit (auf der Karte und an jedem anderen Link zu Amazon), die ItemList fuer Google gegen die Karten,
# Gruppen und Folge auf den Uebersichten (anschluss.py) und auf /produkte/ (sortiment.py), dass der Filter jede Art kennt und dass kein Skript
# wieder selbst Karten baut. Gegen den Generator verglichen werden die Kacheln, Saetze und Schilder der Uebersichten und von /produkte/.
# Den Zeichenvergleich der Karten mit der Vorlage macht `sync_product_values.py --audit`.
# WAS ES NICHT KANN: sehen, ob das Foto laedt, ob die Saetze in anschluss.py und sortiment.py stimmen und ob Plus und Minus auf einer Karte wahr sind.
# Eine Karte ohne die Klasse `pcard` erkennt es nicht als Karte.
def _grosse_karten():
    import anschluss as _an
    import produktkarte as _pk
    import sortiment as _so
    _nach = {_p['slug']: _p for _p in items if isinstance(_p, dict) and isinstance(_p.get('slug'), str)}
    for _b in _an.datenkern_befunde(_nach.values()):
        err(f'§A1: {_b}')
    for _f in pages:
        with open(_f, encoding='utf-8') as _datei:
            _h = re.sub(r'<!--.*?-->', ' ', _datei.read(), flags=re.S)
        for _b in [*_pk.karten_befunde(_f, _h, _nach), *_pk.kopf_befunde(_f, _h, _nach.values()), *_pk.knopf_befunde(_f, _h, _nach.values()), *_pk.listen_befunde(_f, _h, _nach),
                   *_an.befunde(_f, _h, _nach), *_so.befunde(_f, _h, _nach)]:
            err(f'Produktkarte: {_b}')
        for _i, _skript in enumerate(re.findall(r'<script(?![^>]*ld\+json)[^>]*>(.*?)</script>', _h, re.S)):
            for _b in _pk.skript_befunde(f'{_f}, Skript {_i + 1} in der Seite', _ohne_kommentare(_skript, True)):
                err(f'§A2: {_b}')
    # Kacheln, Saetze und Schilder der Uebersichten gegen den Generator (gen_hubs.py kennt kein --check): Eine Kachel "iPhone 14 und
    # aelter", die zu USB-C springt, sieht sonst niemand. Dazu /produkte/: Seit kein Skript mehr Karten baut, fehlt ein Modell ohne
    # Karte dort auch im Filter und in der Suche. SystemExit gehoert dazu, so meldet der Generator einen kaputten Datenkern.
    try:
        import gen_hubs as _gh
        for _pl in ('ios', 'android', 'universal'):
            _soll = _pk.glatt(_an.html(_pl, _gh.hub_list(_pl), *_gh.bestenliste(_pl)))
            with open(f'controller/{_pl}/index.html', encoding='utf-8') as _datei:
                if _soll not in _pk.glatt(_datei.read()):
                    err(f"§A1: controller/{_pl}/index.html weicht vom Generator ab. Fix: 'python3 scripts/gen_hubs.py', die Ursache in scripts/anschluss.py beheben")
        _sortiment, _erste = list(_nach.values()), _gh.bestenliste('')[0]
        with open('produkte/index.html', encoding='utf-8') as _datei:
            _h = re.sub(r'<!--.*?-->', ' ', _datei.read(), flags=re.S)
        _soll = [_p['slug'] for _art, _g in _so.gruppiert(_sortiment, _erste) for _p in _g]
        _da = [_s for _s, *_ in _pk.karten(_h)]
        if _da != _soll:
            err(f"§A1: produkte/index.html zeigt nicht jedes Modell einmal in der Folge „Unsere Empfehlung“ "
                f"({', '.join(sorted(set(_soll) ^ set(_da))) or 'Anzahl oder Folge'}). Fix: 'python3 scripts/gen_hubs.py'")
        elif any(_pk.glatt(_teil) not in _pk.glatt(_h) for _teil in (_so.kacheln(_sortiment, _erste), _so.liste(_sortiment, _erste))):
            err("§A1: Kacheln, Ueberschriften oder Schilder auf produkte/index.html weichen vom Generator ab. Fix: 'python3 scripts/gen_hubs.py', "
                "die Ursache in scripts/sortiment.py beheben")
    except (Exception, SystemExit) as _e:
        err(f'§A1: Die Uebersichten lassen sich aus dem Datenkern nicht nachbauen. UNGEPRUEFT: Kacheln, Saetze, Schilder und Vollzaehligkeit '
            f'({type(_e).__name__}: {_e})')
    with open('controller-finder/index.html', encoding='utf-8') as _datei:
        for _s in dict.fromkeys(_k[0] for _k in _pk.karten(re.sub(r'<!--.*?-->', ' ', _datei.read(), flags=re.S))):
            _p = _nach.get(_s, {})
            if _p.get('stock') != 'ja' or (_pk.bewertung(_p)[0] or 0) < 3.8:
                err(f'§A6: Der Controller-Finder empfiehlt {_s}. Das Modell gibt es nicht regulaer, oder es liegt unter 3,8 Sternen '
                    f'(assets/js/finder.js, danach python3 scripts/gen_finder.py)')
    with open('assets/js/produkte.js', encoding='utf-8') as _datei, open('produkte/index.html', encoding='utf-8') as _seite:
        _js, _h = _ohne_kommentare(_datei.read(), True), re.sub(r'<!--.*?-->', ' ', _seite.read(), flags=re.S)
        for _b in [*_pk.filter_befunde(_js, _nach.values()), *_so.skript_befunde(_js, _h)]:
            err(f'§A1: {_b}')
    # Der Filter blendet Karten mit `hidden` aus. Jede eigene display-Regel (.pcard ist flex) hebt das auf.
    with open('assets/css/style.css', encoding='utf-8') as _datei:
        if not re.search(r'(?:^|[}\s])\[hidden\]\s*\{\s*display\s*:\s*none\s*!important', re.sub(r'/\*.*?\*/', ' ', _datei.read(), flags=re.S)):
            err('§A7: In style.css fehlt `[hidden] { display: none !important; }`. Der Filter auf /produkte/ blendet dann nichts mehr aus')
    for _f in sorted(glob.glob('assets/js/*.js')):
        with open(_f, encoding='utf-8') as _datei:
            for _b in _pk.skript_befunde(_f, _ohne_kommentare(_datei.read(), True)):
                err(f'§A2: {_b}')


try:
    _grosse_karten()
except Exception as _e:                                       # pragma: no cover
    err(f'Produktkarte: Die Pruefung brach ab. UNGEPRUEFT: Foto, Sterne, Warnung und Knopf auf den Karten ({type(_e).__name__}: {_e})')

# ---------- Preis und Knopf im ersten Bild jeder Produktseite (P-26, seit 23.12.2026) ----------
# scripts/kaufbox.py baut Foto, Knoepfe und die Leiste fuers Handy. Geprueft wird die fertige Seite, ohne die Bausteine zu fragen: die
# Reihenfolge in <main>, Preis und Bewertung aus products.json, wohin der Knopf fuehrt (§A6), der Aufbau nur an einer Stelle.
try:
    import kaufbox as _kb
    from fotokarte import ziel as _kb_ziel
    _kb_seiten = {_kb_ziel(_p).strip('/') + '/index.html': _p for _p in items}
    for _x in json.load(open('assets/data/longtail.json', encoding='utf-8')):
        _kb_seiten.setdefault(f'produkte/{_x["slug"]}/index.html', None)
    for _f, _p in sorted(_kb_seiten.items()):
        if not os.path.exists(_f):
            err(f'P-26: {_f} fehlt, ist aber die Seite eines Modells aus dem Datenkern')
            continue
        for _b in _kb.befunde(_f, open(_f, encoding='utf-8').read(), _p, items):
            err(f'P-26: {_b}')
    for _b in _kb.stil_befunde(open('assets/css/style.css', encoding='utf-8').read()):
        err(f'P-26: {_b}')
    _rkb = _gate('sync_kaufbox.py', '--check')
    if _rkb.returncode != 0:
        err("P-26: Kaufbox oder Kaufleiste einer Testseite passt nicht zum Datenkern. Fix: 'python3 scripts/sync_kaufbox.py'. "
            + ' '.join((_rkb.stdout + _rkb.stderr).split())[:200])
except Exception as _e:
    err(f'P-26: Die Pruefung der Kaufbox brach ab. UNGEPRUEFT: Preis und Knopf im ersten Bild der Produktseiten ({type(_e).__name__}: {_e})')

# ---------- Was fremde Tests schreiben (§A6, seit 23.12.2026) ----------
# Die Seite zeigt „8 von 10" mit Punkten und Namen. Gerechnet wird an der fertigen Seite gegen die Belegdatei, nicht gegen testlage.py.
try:
    import testlage as _tl
    for _b in _tl.befunde():
        err(f'§A6: {_b}')
except Exception as _e:
    err(f'§A6: Die Pruefung der Testlage brach ab. UNGEPRUEFT: Zahlen und Namen aus fremden Tests ({type(_e).__name__}: {_e})')

# ---------- §A6 · PS Remote Play: welcher Controller mitmacht (23.12.2026) ----------
# Sony nennt vier Controller, Haendler werben mit vielen, und unter Android gehen mehrere nicht. Wer hier „geht" schreibt, braucht eine Quelle,
# sonst kauft jemand den falschen. Regeln, Falltabelle und was das Modul nicht sieht: scripts/remoteplay.py. Belege: brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md
try:
    import remoteplay as _remoteplay
    for _befund in _remoteplay.befunde():
        err(f'§A6: {_befund}')
except (Exception, SystemExit) as _e:                                       # pragma: no cover
    err(f'§A6: scripts/remoteplay.py brach ab. UNGEPRUEFT: die Controller an PS Remote Play ({type(_e).__name__}: {_e})')

# ---------- §A1 · Nach einer Preisänderung läuft jedes Skript mit (23.12.2026) ----------
# Fehlt eines in der Reihenfolge, steht auf seinen Seiten weiter der alte Preis. Liste, Ausnahmen und Grenzen: scripts/nachziehen.py
try:
    import nachziehen as _nachziehen
    for _befund in _nachziehen.befunde():
        err(f'§A1: {_befund}')
except (Exception, SystemExit) as _e:                                       # pragma: no cover
    err(f'§A1: scripts/nachziehen.py brach ab. UNGEPRUEFT: ob nach einer Preisänderung alle Skripte mitlaufen ({type(_e).__name__}: {_e})')

# ---------- §A4 · Unter `review` steht unser Test, ohne Note (23.12.2026) ----------
# Neun Testseiten gaben die Sterne von Amazon im Schema als unsere aus. Was geprüft wird und was nicht: scripts/testschema.py
try:
    import testschema as _testschema
    for _befund in _testschema.befunde():
        err(f'§A4: {_befund}')
except (Exception, SystemExit) as _e:                                       # pragma: no cover
    err(f'§A4: scripts/testschema.py brach ab. UNGEPRUEFT: das Schema der Testseiten ({type(_e).__name__}: {_e})')

# ---------- Darstellung: lesbare Schrift, Bausteine gewinnen (§A7, seit 22.12.2026) ----------
# In 18 Artikeln stand der blaue Hauptknopf mit blauer Schrift, in den ersten acht seit dem
# 09.07.2026: Die Regel fuer Links im Artikel wog mehr als .btn-primary. Drei Fragen an jede
# Seite: Hat jeder Text 4,5:1 gegen seinen Grund, auch mit der Maus darauf? Verliert eine
# Klasse gegen eine Regel, die das Element nur ueber Tag, Attribut oder Ort kennt? Und ist
# jeder Link, der in einem Satz steht, unterstrichen? Rechnung, Falltabelle und die bekannten
# Grenzen: scripts/stil_pruefung.py.
def _darstellung():
    import stil_pruefung as pr
    for fall in pr.selbsttest():
        err(f'§A7: Falltabelle von scripts/stil_pruefung.py stimmt nicht: {fall}')
    with open('assets/css/style.css', encoding='utf-8') as datei:
        css = datei.read()
    zahl, blass, verloren, strichlos = pr.bestand(pages + ['404.html'] * os.path.exists('404.html'), css)
    if not zahl:
        err('§A7: scripts/stil_pruefung.py hat keinen einzigen Text gemessen')
    for (maus, regel, vorn, hinten), (k, wo, text) in blass.items():
        ort = f'„{text[:60]}" in {wo[0]}' + (f' und {len(wo) - 1} weiteren' if len(wo) > 1 else '')
        if k is None:
            err(f'§A7: {ort} steht auf einem Bild oder einer Farbe, die sich nicht nachrechnen laesst '
                f'(Regel der Schrift: {regel}) — gib der Schrift einen eigenen Grund in fester Farbe')
        else:
            err(f'§A7: {ort} ist {"mit der Maus darauf " if maus else ""}kaum zu lesen: {k:.2f}:1 statt 4,5:1 '
                f'(Schrift {pr.als_text(vorn)} auf {pr.als_text(hinten)}, Regel: {regel})')
    for (regel, staerker), (eig, wo) in verloren.items():
        err(f'§A7: {pr.satz_verloren(regel, staerker, eig)} — auf {len(wo)} Seiten, zuerst {wo[0]}. '
            'Die staerkere Regel kennt das Element nur ueber seinen Ort: Setz den Ort in :where()')
    for seite, text in strichlos:
        err(f'§A7: Link „{text[:60]}" in {seite} steht in einem Satz und ist nicht unterstrichen: Man '
            'erkennt ihn nicht als Link')
    # Die Farbtabelle selbst: JavaScript baut Karten und Finder aus denselben Farben, und was
    # es baut, sieht die Seitenpruefung nicht.
    tafel, hell = pr.Stil((css,)).variablen, ('--bg', '--surface', '--surface-2', '--blue-bg')
    for vorn, gruende in (*((f, hell) for f in ('--ink', '--ink-soft', '--ink-dim', '--blue', '--good', '--amber', '--red')),
                          ('--good', ('--good-bg',)), ('--amber', ('--amber-bg',)), ('--red', ('--red-bg',)),
                          ('#fff', ('--navy', '--blue', '--blue-light', '--good'))):
        for grund in gruende:
            f1, f2 = (pr.farbe(f'var({x})' if x.startswith('--') else x, tafel) for x in (vorn, grund))
            if not (f1 and f2):
                err(f'§A7: {vorn} oder {grund} fehlt in :root oder ist keine Farbe')
            elif pr.kontrast(f1, f2) < pr.GRENZE:
                err(f'§A7: {vorn} auf {grund} hat {pr.kontrast(f1, f2):.2f}:1 statt 4,5:1 (:root in style.css)')


try:
    _darstellung()
except Exception as _e:                                       # pragma: no cover
    err(f'§A7: scripts/stil_pruefung.py brach ab, Kontrast und Kaskade sind UNGEPRUEFT: {type(_e).__name__}: {_e}')

# "UVP" stand bis zum 22.12.2026 neben 39 Preisen. 38 davon sind Amazon-Preise (§A5), der 39.
# (ROG Phone 9 Pro auf /gaming-phones/, seit dem 29.12.2026 weg) hatte keine Quelle. Eine Preisempfehlung des Herstellers
# haben wir nie erhoben.
for _p in [*_zu_pruefen, *(p for p in ('404.html', 'assets/data/products.json') if os.path.exists(p))]:
    with open(_p, encoding='utf-8', errors='replace') as _datei:
        if re.search(r'(?<![\w+/])UVP(?![\w+/])', _datei.read()):
            err(f'§A5: "UVP" steht in {_p} — unsere Preise sind Amazon-Preise, keine Preisempfehlung des Herstellers')

# ---------- §B7 + §A6 · Karten mit Produktfoto (22.12.2026) ----------
# Drei Bausteine zeigen Produkte als kleine Karte mit Foto, Preis und Bewertung: die Duelle
# (duelle.py), der Kopf der Duell-Seiten (gen_vergleich.kopf) und "Aehnliche Modelle"
# (aehnliche.py). Gemessen vor dem Umbau: 8 von 14 Produktseiten- und 5 von 12 Hub-Links auf
# Duelle vorhanden; unter 87 Karten auf /produkte/ 7 Modelle unter der Empfehlungsschwelle und
# 12 nicht lieferbare, ohne Hinweis; auf keiner der sieben Duell-Seiten ein Foto.
#
# Geprueft wird zweierlei. Erstens der Stand gegen seinen Generator (`--check`). Zweitens die
# EIGENSCHAFT am ausgelieferten HTML, unabhaengig vom Generator: Zeigt er selbst das Falsche,
# faende `--check` nichts.
# WAS DIESES GATE NICHT KANN: Es sieht nicht, ob der Bildserver das Foto ausliefert, und nicht,
# ob eine Karte gut aussieht. Es kennt nur Duelle aus gen_vergleich.VERGLEICHE.
def _foto_karten():
    import aehnliche as _ae
    import duelle as _du
    from kompat import ausschluss_kurz as _raus, kompat as _passt_an, laeuft_mit as _laeuft
    import produktdaten as _pd
    from gen_vergleich import VERGLEICHE as _alle_duelle
    from hublinks import _rumpf as _du_rumpf, ist_stub as _ist_stub

    _d = _du.lade()
    for _b in _d['befunde']:
        err(f'§B7: {_b}')
    for _skript in ('sync_duelle.py', 'sync_aehnliche.py'):
        if not os.path.exists(f'scripts/{_skript}'):
            err(f'scripts/{_skript} fehlt — seine Karten sind dann ungegatet')
            continue
        _r = _gate(_skript, '--check')
        if _r.returncode != 0:
            # Die letzte Zeile des Skripts ist seine eigene Fix-Anweisung; gemeldet wird
            # die Zeile davor, die sagt, WAS abweicht.
            _z = [_x for _x in (_r.stdout + _r.stderr).strip().splitlines()
                  if _x.strip() and not _x.strip().startswith('Fix:')]
            err(f"§B7: scripts/{_skript} --check schlaegt fehl. Fix: "
                f"'python3 scripts/{_skript}'. {_z[-1][:160] if _z else ''}")

    # Jede verlangte Verlinkung steht im Inhaltsbereich der Seite.
    _gelesen = {}
    for _datei, _url, _art in _du.soll_links(_d['duelle'], _d['produkte'], _d['karte']):
        if not os.path.exists(_datei):
            continue
        if _datei not in _gelesen:
            _gelesen[_datei] = {
                _m.group(1).split('?')[0].split('#')[0].rstrip('/')
                for _m in re.finditer(r'href="(/[^"]*)"',
                                      _du_rumpf(open(_datei, encoding='utf-8').read()))}
        if _url.rstrip('/') not in _gelesen[_datei]:
            err(f"§B7: {_datei} ({_art}) verlinkt das Duell {_url} nicht — "
                f"'python3 scripts/sync_duelle.py' bzw. 'gen_pages.py --regen'")

    _nach_seite = {str(_p.get('detail') or f"/produkte/{_p.get('slug')}/"): _p for _p in items}
    _nach_url = {_x['url']: _x for _x in _d['duelle']}
    # Ob duelle.py alle Duelle kennt, sagt nicht duelle.py, sondern die Liste selbst.
    for _v in _alle_duelle:
        _u = '/' + _v['datei'].rsplit('/', 1)[0] + '/'
        if (_u not in _nach_url and os.path.exists(_v['datei'])
                and not _ist_stub(open(_v['datei'], encoding='utf-8').read())):
            err(f"§B7: duelle.py uebersieht {_u}, obwohl es in gen_vergleich.VERGLEICHE steht — "
                f"keine Karte fuehrt dann dorthin")
    # Bewertung, Name und Lieferstatus direkt aus dem Datenkern, nicht ueber fotokarte.py: Irrt
    # sich dieses Modul, irren sich sonst Seite und `--check` gemeinsam.
    _zahlen = lambda _t: re.findall(r'\d[\d.,]*', html.unescape(_t))
    _bew = lambda _p: _zahlen(str(_pd.spec(_p, 'Bew.') or ''))
    _voll = lambda _p: (str(_p.get('name')) if str(_p.get('brand')).lower() in str(_p.get('name')).lower()
                        else f"{_p.get('brand')} {_p.get('name')}")
    _foto = lambda _teil: [html.unescape(_x) for _x in
                           re.findall(r'<img class="karten-foto" src="([^"]*)"', _teil)]
    _soll_foto = lambda _slugs: [_pd.kartenbild(_d['by'][_s]) for _s in _slugs if _s in _d['by']]
    for _f in pages:
        _h = open(_f, encoding='utf-8').read()

        # Duell-Karten: Fotos und Preise gehoeren den zwei Kontrahenten, in dieser Reihenfolge.
        for _m in re.finditer(r'<a class="duell-karte(?: duell-vorn)?" href="([^"]*)">(.*?)</a>', _h, re.S):
            _x = _nach_url.get(html.unescape(_m.group(1)))
            if _x is None:
                err(f"§B7: {_f} fuehrt eine Duell-Karte nach {_m.group(1)}, das ist kein "
                    f"Duell aus gen_vergleich.VERGLEICHE")
                continue
            _paar = (_x['a'], _x['b'])
            if _foto(_m.group(2)) != _soll_foto(_paar):
                err(f"§A1: {_f} zeigt in der Duell-Karte nach {_x['url']} nicht die Fotos der "
                    f"beiden Kontrahenten ({_paar[0]}, {_paar[1]})")
            _krone = [_i for _i, _t in enumerate(_m.group(2).split('<span class="duell-seite">')[1:])
                      if 'duell-krone' in _t]
            if _krone != [_paar.index(_x['sieger'])] and (_krone or _f == _du.UEBERSICHT):
                err(f"§A6: {_f} zeigt in der Duell-Karte nach {_x['url']} den Sieger nicht dort, "
                    f"wo er steht: Gewonnen hat {_x['sieger']}")
            _preise = [html.unescape(_y) for _y in re.findall(r'<b>([^<]*)</b>', _m.group(2))]
            if _preise != [str(_d['by'][_s].get('price') or '') for _s in _paar if _s in _d['by']]:
                err(f"§A1: {_f} nennt in der Duell-Karte nach {_x['url']} die Preise {_preise}, "
                    f"in products.json stehen andere")
            _seiten = _m.group(2).split('<span class="duell-seite">')[1:]
            if ([_zahlen(_y) for _y in re.findall(r'<small>([^<]*)</small>', _m.group(2))]
                    != [_bew(_d['by'][_s]) for _s in _paar if _s in _d['by']]):
                err(f"§A1: {_f} nennt in der Duell-Karte nach {_x['url']} andere Bewertungen als "
                    f"products.json")
            if (['duell-weg' in _t for _t in _seiten]
                    != [_stock(_d['by'][_s]) != 'ja' for _s in _paar if _s in _d['by']]):
                err(f"§A5: {_f} zeigt in der Duell-Karte nach {_x['url']} den Lieferstatus nicht so, "
                    f"wie er im Datenkern steht")

        # Uebersicht: Unter jedem Duell steht der Kaufknopf des Siegers, mit Preis und Handys, sofern wir ihn empfehlen (P-24, 30.12.2026).
        _paare = re.split(r'<div class="duell-paar\b[^"]*">', _h)[1:]
        if _f == _du.UEBERSICHT and len(_paare) != len(_d['duelle']):
            err(f"P-24: {_f} zeigt {len(_paare)} Duelle mit Kaufbereich, es gibt {len(_d['duelle'])}")
        for _t in _paare:
            _ziel = re.search(r'<a class="duell-karte[^"]*" href="([^"]*)"', _t)
            _x = _nach_url.get(html.unescape(_ziel.group(1))) if _ziel else None
            _s = _d['by'].get(_x['sieger']) if _x else None
            if _s is None:
                err(f"P-24: {_f} hat einen Kaufbereich ohne Duell aus gen_vergleich.VERGLEICHE")
                continue
            _ein = _t.partition('<div class="duell-kauf">')[2].partition('</div>')[0]
            _text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', _ein))).replace('\xa0', ' ').strip()
            _knoepfe = re.findall(r'<a\b[^>]*\bdata-asin="([^"]*)"', _t.partition('<div class="duell-paar')[0])
            if not _ae.empfehlbar(_s):
                if _knoepfe or _ein:
                    err(f"§A6: {_f} bietet unter {_x['url']} {_s['slug']} zum Kauf an, wir empfehlen es gerade nicht")
                continue
            if _knoepfe != [_s.get('asin')]:
                err(f"P-24: {_f} fuehrt unter {_x['url']} zu den ASINs {_knoepfe}, der Sieger {_s['slug']} hat {_s.get('asin')}")
            # Der ganze Text, nicht nur die Woerter: „iPhone, Android“ statt „iPhone ab 15, Android“ schickt Besitzer eines iPhone 14 zum falschen Geraet.
            _soll = ' · '.join(_y for _y in (f'Läuft mit {_laeuft(_s)}', _raus(_s)) if _y) + f" Affiliate-Link zu Amazon {_s.get('name')} für {_s.get('price')} kaufen"
            if _text != _soll:
                err(f"P-24: {_f} sagt unter {_x['url']} „{_text}“, richtig ist „{_soll}“")

        # Podest: Die ersten drei Plaetze stehen in der ItemList der verlinkten Bestenliste.
        for _m in re.finditer(r'<a class="duell-karte podest-karte" href="/([^"]*)">(.*?)</a>', _h, re.S):
            _z = os.path.join(_m.group(1), 'index.html')
            _ab = (open(_z, encoding='utf-8').read() if os.path.isfile(_z) else '').partition('"ItemList"')[2]
            _plaetze = [_nach_seite.get(_u) for _u in re.findall(
                r'"url":\s*"https://smartphone-controller\.com(/[^"]*)"', _ab)[:3]]
            if (not _plaetze or None in _plaetze
                    or _foto(_m.group(2)) != [_pd.kartenbild(_p) for _p in _plaetze]
                    or f'Platz 1: {_voll(_plaetze[0])},' not in html.unescape(_m.group(2))):
                err(f"§A6: {_f} zeigt auf dem Podest nach /{_m.group(1)} nicht die ersten drei "
                    f"Plaetze dieser Bestenliste in ihrer Reihenfolge")

        # Duell-Seite: Der Kopf zeigt beide Geraete, und ein Kaufknopf haengt nur an einem, das
        # es zu kaufen gibt.
        _duell = _nach_url.get('/' + _f.rsplit('/', 1)[0] + '/') if '/' in _f else None
        if _duell:
            _ring = re.search(r'<!-- VS-KOPF:START -->(.*?)<!-- VS-KOPF:END -->', _h, re.S)
            if not _ring or _foto(_ring.group(1)) != _soll_foto((_duell['a'], _duell['b'])):
                err(f"§A1: {_f} zeigt im Seitenkopf nicht die Fotos beider Geraete — "
                    f"'python3 scripts/gen_vergleich.py'")
            _krone = [_i for _i, _t in enumerate((_ring.group(1) if _ring else '').split(
                '<div class="ring-ecke">')[1:]) if 'duell-krone' in _t]
            if _krone != [(_duell['a'], _duell['b']).index(_duell['sieger'])]:
                err(f"§A6: {_f} zeigt im Seitenkopf den Sieger nicht dort, wo er steht: Gewonnen "
                    f"hat {_duell['sieger']}")
            for _s, _t in zip((_duell['a'], _duell['b']), (_ring.group(1) if _ring else '').split(
                    '<div class="ring-ecke">')[1:]):
                _p, _w = _d['by'].get(_s), re.search(r'class="ring-wertung">([^<]*)<', _t)
                if _p and (not _w or _zahlen(_w.group(1)) != _bew(_p)
                           or ('duell-weg' in _t) != (_stock(_p) != 'ja')):
                    err(f"§A1/§A5: {_f} nennt im Seitenkopf zu {_s} eine andere Bewertung oder einen "
                        f"anderen Lieferstatus als products.json")
            for _k in re.finditer(r'<a class="btn[^"]*"[^>]*data-product="([^"]+)"[^>]*>([^<]*)</a>', _h):
                _p = _d['by'].get(_k.group(1))
                if _p and _stock(_p) != 'ja' and 'kaufen' in _k.group(2).lower():
                    err(f"§A5: {_f} fordert mit „{_k.group(2)}\" zum Kauf auf, {_p['slug']} ist laut "
                        f"Datenkern aber {_STOCK_LABEL.get(_stock(_p), 'nicht belegt').lower()}")

        # Aehnliche Modelle: Foto, Name und Bewertung gehoeren zum verlinkten Produkt. Den Preis
        # vergleicht sync_product_values.py --audit.
        _block = _ae.BLOCK.search(_h)
        for _m in re.finditer(r'<a href="([^"]*)" class="related-card">(.*?)</a>', _h, re.S):
            _p = _nach_seite.get(html.unescape(_m.group(1)))
            if _p is None:
                err(f"§B7: {_f} fuehrt eine Produktkarte nach {_m.group(1)}, dort steht kein "
                    f"Produkt aus products.json")
                continue
            if _foto(_m.group(2)) != _soll_foto((_p['slug'],)):
                err(f"§A1: {_f} zeigt auf der Karte von {_p['slug']} nicht dessen Produktfoto")
            _name = re.search(r'<div class="rc-name">(.*?)</div>', _m.group(2), re.S)
            if not _name or html.unescape(_name.group(1)) != _voll(_p):
                err(f"§A1: {_f} beschriftet die Karte nach {_m.group(1)} nicht mit dem Namen des "
                    f"Produkts ({_voll(_p)})")
            _wert = re.search(r'<div class="rc-stern">([^<]*)</div>', _m.group(2))
            if (_zahlen(_wert.group(1)) if _wert else []) != _bew(_p):
                err(f"§A1: {_f} nennt auf der Karte von {_p['slug']} eine andere Bewertung als "
                    f"products.json")

        # §A6: Eine Karte unter "Aehnliche Modelle" ist ein Vorschlag. Also lieferbar, nicht
        # unter der Schwelle, und passend zu den Handys, um die es auf der Seite geht.
        _prod = _nach_seite.get('/' + _f.rsplit('/', 1)[0] + '/') if '/' in _f else None
        if _prod is None:
            continue
        if not _block:
            err(f"§B7: {_f} hat keinen Block „Ähnliche Modelle\" — 'python3 "
                f"scripts/sync_aehnliche.py' bzw. 'gen_pages.py --regen'")
            continue
        _ziele = [html.unescape(_x) for _x in
                  re.findall(r'<a href="([^"]*)" class="related-card">', _block.group(0))]
        if not _ziele or len(_ziele) != len(set(_ziele)):
            err(f"§B7: {_f} zeigt unter „Ähnliche Modelle\" {len(_ziele)} Karten, "
                f"{len(set(_ziele))} verschiedene")
        for _z in _ziele:
            _p = _nach_seite.get(_z)
            if _p is None:
                continue
            _wert = _pd.bewertung(_p)[0]
            if _p is _prod:
                err(f"§B7: {_f} schlaegt sich selbst als aehnliches Modell vor")
            if _stock(_p) != 'ja':
                err(f"§A6: {_f} schlaegt {_p['slug']} vor, laut Datenkern "
                    f"{_STOCK_LABEL.get(_stock(_p), 'ohne belegte Verfuegbarkeit').lower()}")
            if _wert is None or _wert < _pd.A6_SCHWELLE:
                err(f"§A6: {_f} schlaegt {_p['slug']} vor, Bewertung {_wert}, die "
                    f"Empfehlungsschwelle liegt bei {_pd.A6_SCHWELLE}")
            if _prod.get('type') == 'controller':
                _fehlt = [_g for _g in ('ios', 'android')
                          if _g in _pd.liste(_prod, 'worksOn') and _g not in _pd.liste(_p, 'worksOn')]
                if _fehlt or _p.get('type') != 'controller':
                    err(f"§A6: {_f} schlaegt {_p['slug']} vor, das passt nicht zu den Geraeten "
                        f"des Produkts dieser Seite ({', '.join(_fehlt) or 'kein Controller'})")
                # `ios` sagt nicht, welches iPhone: Lightning passt bis zum 14, USB-C ab dem 15.
                _hier, _dort = (' '.join((_passt_an(_q) or ([], [], None))[0]) for _q in (_prod, _p))
                for _gen, _nur in (('iPhone 14 und aelter', 'iPhone ab 15'),
                                   ('iPhone 15 und neuer', 'iPhone bis 14')):
                    if 'iPhone' in _hier and _nur not in _hier and _nur in _dort:
                        err(f"§A6: {_f} schlaegt {_p['slug']} vor, das passt nicht ans {_gen}, das "
                            f"Geraet der Seite schon")
            elif _pd.liste(_prod, 'worksOn') == ['tablet'] and 'tablet' not in _pd.liste(_p, 'worksOn'):
                err(f"§A6: {_f} gehoert zu einem Tablet-Zubehoer und schlaegt {_p['slug']} vor, "
                    f"das ans Handy gehoert")


# Die Kopftexte der Bestenlisten (Titel, Suchtext, Einleitung) pflegt eine Person, die Liste
# darunter ein Generator. Beides lief auseinander: Die Android-Liste versprach "Bluetooth-Gamepads
# von GameSir, Razer & 8BitDo", darin stand kein Razer und kein Geraet mit Bluetooth. Die
# Budget-Liste versprach ShanWan, das in keiner Position vorkam.
# WAS DIESES GATE NICHT KANN: Es kennt nur Marken aus products.json und die beiden Aussagen zum
# Anschluss. Ob "guenstig und trotzdem gut" stimmt, liest es nicht.
def _listen_texte():
    import gen_bestenliste as _bl
    _by = {_p.get('slug'): _p for _p in items if isinstance(_p, dict)}
    _marken = sorted({str(_p.get('brand') or '') for _p in _by.values()} - {''})
    for _l in _bl.LISTEN:
        _f = _l['datei']
        if not os.path.exists(_f):
            err(f"§B7: {_f} fehlt — das Gate zu den Kopftexten der Bestenlisten liefe leer")
            continue
        _h = open(_f, encoding='utf-8').read()
        _kopf = [_x for _t in re.findall(
            r'<title>([^<]*)</title>|<meta (?:name|property)="(?:og:|twitter:)?(?:title|description)" '
            r'content="([^"]*)"|<p class="lead">(.*?)</p>', _h, re.S) for _x in _t if _x]
        if len(_kopf) != 7:
            err(f"§B7: {_f} hat {len(_kopf)} Kopftexte (Titel, Suchtext, Einleitung), erwartet 7 — "
                f"das Gate liest sie sonst nicht alle")
        _kopf = ' ¶ '.join(html.unescape(re.sub(r'<[^>]+>', '', _x)) for _x in _kopf)
        _geraete = [_by[_e[0]] for _e in _l['ordnung'] if _e[0] in _by]
        _drin = {str(_p.get('brand') or '').lower() for _p in _geraete}
        for _m in _marken:
            if (_m.lower() not in _drin
                    and re.search(r'(?<!\w)' + re.escape(_m) + r'(?!\w)', _kopf, re.I)):
                err(f"§A6: {_f} verspricht in Titel, Suchtext oder Einleitung {_m}, in der Liste "
                    f"steht kein Geraet dieser Marke")
        _verb = [str(dict(_s for _s in _p.get('specs', []) if len(_s) == 2).get('Verb.', ''))
                 for _p in _geraete]
        if re.search(r'(?i)bluetooth|kabellos|wireless', _kopf) and not any(
                re.search(r'Bluetooth|BT', _v) for _v in _verb):
            err(f"§A6: {_f} verspricht Bluetooth, in der Liste steht kein Geraet damit")
        _alle = re.search(r'(?i)\balle (?:\w+ )?(?:per|mit) USB(-C)?', _kopf)
        if _alle and not all((_alle.group(1) and 'USB-C' in _v) or (not _alle.group(1) and 'USB' in _v)
                             for _v in _verb):
            err(f"§A6: {_f} sagt „{_alle.group(0)}\", das gilt nicht fuer jedes Geraet der Liste "
                f"({', '.join(_verb)})")


for _name, _pruefe in (('Karten mit Produktfoto', _foto_karten), ('Kopftexte der Bestenlisten', _listen_texte)):
    try:
        _pruefe()
    except Exception as _e:                                   # pragma: no cover
        err(f'§B7: {_name} sind UNGEPRUEFT, das Gate ist abgebrochen '
            f'({type(_e).__name__}: {str(_e)[:120]})')

# ---------- Ergebnis ----------
print(f"Geprüft: {len(pages)} Seiten · {schema_count} JSON-LD-Blöcke · {len(items)} Produkte")
for w in WARN: print(f"  WARN  {w}")
if ERRORS:
    for e in ERRORS: print(f"  FEHLER {e}")
    print(f"\n❌ ROT — {len(ERRORS)} Fehler, {len(WARN)} Warnungen")
    sys.exit(1)
print(f"\n✅ GRÜN — 0 Fehler, {len(WARN)} Warnungen")
sys.exit(0)

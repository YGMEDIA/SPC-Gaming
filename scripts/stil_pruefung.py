#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Drei Fragen an Stylesheet und Seiten, beantwortet durch Nachrechnen, welche Regel GEWINNT.

1. Ist jede Schrift lesbar? Kontrast gegen den Grund, mindestens 4,5:1 (WCAG AA).
2. Verliert eine Klasse gegen eine Regel, die ihr Element nur ueber Tag, Attribut oder Ort kennt?
3. Erkennt man einen Link, der in einem Satz steht? Er muss unterstrichen sein.

Anlass (22.12.2026): Die Regeln fuer den Artikeltext (`main .container h2`, `main .container[…] a`)
wogen mehr als `.btn-primary`, `.pcard-name` und `.emo-navy h2`. In 18 Artikeln war der blaue
Hauptknopf blau beschriftet, auf der Startseite standen 46-px-Ueberschriften mit 23 px. Kein Gate
sah hin, weil jede Regel fuer sich richtig war. Gerechnet wird mit allen Vorfahren, den
<style>-Bloecken der Seite und dem style-Attribut.

Frage 3 kam am selben Tag dazu: `a { color: inherit; text-decoration: none; }` galt ueberall, nur der
Artikeltext hatte eine Gegenregel. Auf den Uebersichten, Marken- und Testseiten war ein Link im Satz
von den Woertern daneben nicht zu unterscheiden.

Es gilt je Eigenschaft die staerkste Deklaration (`!important`, dann Gewicht, dann Reihenfolge).
Setzt keine Regel eine Schriftfarbe, gilt die des Elternelements. Beim Grund zaehlt die erste
deckende Farbe nach oben, halbdurchsichtige werden darueber gemischt, bei Verlaeufen zaehlt die
unguenstigste Farbe, die im Verlauf vorkommt.

WAS ES NICHT KANN, soweit bekannt:
  · Von den Pseudoklassen liest es `:hover`, `:first-child`, `:last-child` und `:nth-child()`,
    aber nicht innerhalb von `:not()` oder `:is()`. Alle anderen (`:focus`, `:checked`) gelten
    als nicht treffend. Texte aus `::before`, `::after` und `::placeholder` kommen nicht vor.
  · Regeln unter `@media`, `@supports` und Verwandten werden uebersprungen. Eine Farbe, die nur
    auf dem Handy gilt, faellt hier nicht auf. Ausnahme: Variablen aus `:root` uebernimmt es auch
    von dort, so als stuenden sie ohne Bedingung da.
  · Geschwister-Selektoren (`+`, `~`) und `:has()` gelten als nicht treffend.
  · Als Grund kennt es nur die Elemente, die den Text umgeben. `background: url()` meldet es als
    nicht berechenbar. Liegt die Schrift auf einem `<img>` (heute 16 Bildunterschriften), auf
    `background-image` oder auf einem daruntergeschobenen Element, rechnet es ohne Meldung mit der
    Farbe dahinter.
  · Farbnamen, `transparent` und `#rrggbbaa` mitten in einem Verlauf uebergeht es.
  · Von den Texten ganz ohne Buchstaben und Ziffern misst es nur `→`, nicht `★`, `✓` oder `›`.
    Text in `<option>` und `<svg>` misst es auch nicht.
  · `<button>` ohne eigene Farbe zeigt der Browser schwarz, hier gilt die des Elternelements.
  · `opacity` wird nicht gelesen.
  · Alles, was erst JavaScript baut, sieht es nicht.
  · Es verlangt 4,5:1 auch von grosser Schrift, fuer die 3:1 genuegten.
  · Frage 2 sieht nur Klassen am Element selbst, und nur ohne Maus. Ein Baustein, der seine
    Ueberschrift ueber den Ort gestaltet (`.emo-navy h2`), kann unbemerkt verlieren. Gewinnt eine
    Ortsregel mit `!important`, gilt das als Absicht.
  · Frage 2 vergleicht nur, wo BEIDE Regeln dieselbe Eigenschaft setzen. Der Abstand, den die
    Artikel-Regel ueber 205 Produktnamen legte, faellt nicht darunter: Die Karte hatte keinen
    eigenen Wert. `margin` und `padding` werden in ihre Seiten zerlegt, andere Kurzformen nicht.
  · Frage 3 gilt fuer Links in <main>, deren Block auch Woerter ausserhalb von Links hat. Eine reine
    Linkliste, Brotkrumen und andere <nav>, Knoepfe (`.btn`) und Karten, die einen Block umschliessen,
    prueft sie nicht. Ein Strich aus `border-bottom` zaehlt nicht als unterstrichen.

Aufruf:  python3 scripts/stil_pruefung.py [baum]     (Falltabelle, dann Bestand; Exit 1 bei Befund)
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

from css_kaskade import gruppe, regeln, selektor

GRENZE = 4.5
_LEER = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta',
         'param', 'source', 'track', 'wbr'}
_STUMM = {'script', 'style', 'noscript', 'template', 'title', 'option', 'svg'}
_NAMEN = {'white': '#ffffff', 'black': '#000000'}
_IM_SATZ = {'a', 'abbr', 'b', 'bdi', 'bdo', 'cite', 'code', 'data', 'del', 'dfn', 'em', 'i', 'ins', 'kbd', 'mark',
            'q', 's', 'samp', 'small', 'span', 'strong', 'sub', 'sup', 'time', 'u', 'var'}


def kontrast(a, b):
    """Kontrast zweier deckender Farben (r, g, b), 1 bis 21."""
    def hell(f):
        t = [(x / 255) / 12.92 if x / 255 <= .03928 else ((x / 255 + .055) / 1.055) ** 2.4 for x in f[:3]]
        return .2126 * t[0] + .7152 * t[1] + .0722 * t[2]
    x, y = hell(a), hell(b)
    return (max(x, y) + .05) / (min(x, y) + .05)


def _mische(oben, unten):
    d = oben[3]
    return tuple(oben[i] * d + unten[i] * (1 - d) for i in range(3)) + (1.0,)


def farbe(w, variablen):
    """(r, g, b, deckung) aus #rgb, #rrggbb, rgb(), rgba(), var() oder einem der zwei Namen."""
    w = w.strip()
    for _ in range(5):
        m = re.fullmatch(r'var\(\s*(--[\w-]+)\s*\)', w)
        if not m:
            break
        w = variablen.get(m.group(1), '').strip()
    w = _NAMEN.get(w.lower(), w)
    m = re.fullmatch(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})', w)
    if m:
        h = m.group(1)
        h = ''.join(c * 2 for c in h) if len(h) == 3 else h
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (1.0,)
    m = re.fullmatch(r'rgba?\(([^)]*)\)', w)
    if m:
        z = [x for x in re.split(r'[\s,/]+', m.group(1).strip()) if x]
        try:
            z = [float(x) for x in z]
        except ValueError:
            return None
        return tuple(z[:3]) + (z[3] if len(z) > 3 else 1.0,) if len(z) in (3, 4) else None
    return None


def _deklarationen(text):
    """[(Name, Wert, wichtig)], getrennt an Semikolons ausserhalb von Klammern."""
    aus, buf, tiefe = [], '', 0
    for ch in text + ';':
        tiefe += (ch == '(') - (ch == ')')
        if ch == ';' and tiefe <= 0:
            if ':' in buf:
                n, w = buf.split(':', 1)
                m = re.search(r'\s*!\s*important\s*$', w, re.I)
                aus.append((n.strip().lower(), (w[:m.start()] if m else w).strip(), bool(m)))
            buf = ''
        else:
            buf += ch
    return aus


_KURZ = {'background-color': 'background', 'text-decoration-line': 'text-decoration'}


def _eigenschaften(text):
    """[(Name, Wert, wichtig, Stelle)]: `background-color` als `background`, `text-decoration-line`
    als `text-decoration`, `margin` und `padding` in ihre vier Seiten zerlegt. Eigene Variablen fehlen."""
    aus = []
    for i, (n, w, wichtig) in enumerate(_deklarationen(text)):
        if n.startswith('--'):
            continue
        teile = w.split() if n in ('margin', 'padding') and '(' not in w else []
        if 1 <= len(teile) <= 4:
            o, r, u, l = (teile * 4)[:4] if len(teile) == 1 else (teile * 2)[:4] if len(teile) == 2 \
                else (teile + teile[1:2])[:4]
            aus += [(f'{n}-{s}', x, wichtig, i) for s, x in zip(('top', 'right', 'bottom', 'left'), (o, r, u, l))]
        else:
            aus.append((_KURZ.get(n, n), w, wichtig, i))
    return aus


def _ablage(gr):
    """Wonach sich eine Regel ablegen laesst: Klasse, sonst ID, sonst Tag, sonst '*'."""
    vorher = None
    while vorher != gr:
        vorher, gr = gr, re.sub(r':[\w-]+\([^()]*\)', '', gr)
    gr = re.sub(r'\[[^\]]*\]', '', gr)
    for muster in (r'\.[\w-]+', r'#[\w-]+', r'^[a-zA-Z][\w-]*'):
        m = re.search(muster, gr)
        if m:
            return m.group(0).lower() if muster[0] == '^' else m.group(0)
    return '*'


def glieder(sel):
    """[(Kombinator davor, Gruppe), …] von links nach rechts."""
    aus, buf, tiefe, komb = [], '', 0, ''
    for ch in sel.strip():
        if ch in '[(':
            tiefe += 1
        elif ch in '])':
            tiefe -= 1
        if tiefe == 0 and ch in ' \t\n>+~':
            if buf:
                aus.append((komb, buf))
                buf, komb = '', ''
            if ch in '>+~':
                komb = ch
            continue
        buf += ch
    if buf:
        aus.append((komb, buf))
    return aus


def _zerlege(gr):
    """(Gruppe ohne lesbare Pseudoklassen, [diese Pseudoklassen]), nur ausserhalb von Klammern."""
    aus, z, i, tiefe = '', [], 0, 0
    while i < len(gr):
        m = tiefe == 0 and re.match(r':(?:hover|first-child|last-child|nth-child\([^)]*\))(?![\w-])', gr[i:])
        if m:
            z.append(m.group(0).lower())
            i += m.end()
            continue
        tiefe += (gr[i] in '([') - (gr[i] in ')]')
        aus += gr[i]
        i += 1
    return aus or '*', z


def _gilt(pseudo, e, maus):
    """Trifft die Pseudoklasse zu? `:hover` gilt fuer die ganze Kette, denn wer mit der Maus auf
    einem Text steht, steht auch auf allem, was ihn umgibt."""
    if pseudo == ':hover':
        return maus
    if pseudo == ':first-child':
        return e['nr'] == 1
    if pseudo == ':last-child':
        return bool(e.get('letztes'))
    w = pseudo[len(':nth-child('):-1].replace(' ', '')
    w = {'odd': '2n+1', 'even': '2n'}.get(w, w)
    if re.fullmatch(r'\d+', w):
        return e['nr'] == int(w)
    m = re.fullmatch(r'(-?\d*)n([+-]\d+)?', w)
    if not m:
        return False
    a = int(m.group(1) + ('1' if m.group(1) in ('', '-') else ''))
    b = int(m.group(2) or 0)
    return (e['nr'] - b) % a == 0 and (e['nr'] - b) // a >= 0 if a else e['nr'] == b


class Stil:
    """Die Regeln eines Stylesheets plus der <style>-Bloecke einer Seite."""

    def __init__(self, quellen, maus=False):
        self.variablen, self.liste, self.ablage, self.maus = {}, [], {}, maus
        self._treffer, self._werte, self._stellen = {}, {}, {}
        lauf = 0
        for text in quellen:
            text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
            for sel_text, dekl, _q, bedingung in regeln(text, ''):
                if sel_text.strip() == ':root':
                    self.variablen.update((n, w) for n, w, _ in _deklarationen(dekl) if n.startswith('--'))
                f = _eigenschaften(dekl)
                if bedingung or not f:
                    continue
                lauf += 1
                for sel in re.split(r',(?![^(\[]*[)\]])', sel_text):
                    gl = [(k, *_zerlege(g)) for k, g in glieder(sel)]
                    if gl:
                        self.ablage.setdefault(_ablage(gl[-1][1]), []).append(len(self.liste))
                        self.liste.append((sel.strip(), gl, selektor(sel, {})[1], f, lauf))
        # Nur wonach ein Selektor fragt, unterscheidet zwei Elemente. Danach wird gemerkt.
        gruppen = {(rest, tuple(ps)) for z in self.liste for _, rest, ps in z[1]}
        self.attribute = sorted({'style'} | {a for rest, _ in gruppen for a in re.findall(r'\[\s*([\w-]+)', rest)})
        self.mit_stelle = [(rest, p) for rest, ps in gruppen for p in ps if p != ':hover']

    def merkmal(self, e):
        if 'merkmal' not in e:
            g = (e['tag'], e['id'], tuple(e['c']), tuple(e['a'].get(a) for a in self.attribute))
            if g not in self._stellen:
                self._stellen[g] = sorted({p for rest, p in self.mit_stelle if gruppe(rest, e)[0]})
            e['merkmal'] = g + tuple(_gilt(p, e, self.maus) for p in self._stellen[g])
        return e['merkmal']

    def _passt(self, glied, e):
        _, rest, ps = glied
        s = (rest, *ps, self.merkmal(e))
        if s not in self._treffer:
            self._treffer[s] = all(_gilt(p, e, self.maus) for p in ps) and gruppe(rest, e)[0] is True
        return self._treffer[s]

    def _trifft(self, gl, kette, i, j):
        if not self._passt(gl[i], kette[j]):
            return False
        if i == 0:
            return True
        k = gl[i][0]
        if k == '>':
            return j > 0 and self._trifft(gl, kette, i - 1, j - 1)
        if k:
            return False
        return any(self._trifft(gl, kette, i - 1, x) for x in range(j - 1, -1, -1))

    def rang(self, kette):
        """{Eigenschaft: [(Rang, Wert, Regel, letztes Glied)], schwach nach stark} fuer das letzte
        Element der Kette, ohne sein style-Attribut."""
        s = tuple(self.merkmal(e) for e in kette)
        if s in self._werte:
            return self._werte[s]
        e, aus = kette[-1], {}
        for fach in {'*', e['tag'], f'#{e["id"]}', *('.' + c for c in e['c'])}:
            for nr in self.ablage.get(fach, ()):
                sel, gl, spez, f, lauf = self.liste[nr]
                if self._passt(gl[-1], e) and self._trifft(gl, kette, len(gl) - 1, len(kette) - 1):
                    for n, w, wichtig, pos in f:
                        aus.setdefault(n, []).append(((wichtig, spez, lauf, pos), w, sel, gl[-1][1]))
        self._werte[s] = {n: sorted(z) for n, z in aus.items()}
        return self._werte[s]

    def wert(self, kette, name):
        """(Wert, Regel), der fuer das letzte Element gewinnt, oder None."""
        z = [(k, w, sel) for k, w, sel, _ in self.rang(kette).get(name, [])[-1:]]
        for n, w, wichtig, pos in _eigenschaften(kette[-1]['a'].get('style') or ''):
            if n == name:
                z.append(((wichtig, (9, 9, 9), 0, pos), w, 'style-Attribut'))
        return max(z)[1:] if z else None

    def ueberstimmt(self, kette):
        """[(Regel, Eigenschaft, Wert, staerkere Regel, deren Wert)]: Die Regel nennt eine Klasse
        des letzten Elements und verliert gegen eine, die keine seiner Klassen nennt. Was mit
        !important gewinnt, ist Absicht und zaehlt nicht."""
        eigen = [re.compile(r'\.' + re.escape(c) + r'(?![\w-])') for c in kette[-1]['c']]
        aus = []
        for name, z in self.rang(kette).items():
            (wichtig, *_), w, sel, glied = z[-1]
            if wichtig or any(m.search(glied) for m in eigen):
                continue
            for _, w2, sel2, glied2 in reversed(z[:-1]):
                if any(m.search(glied2) for m in eigen):
                    if w2 != w:
                        aus.append((sel2, name, w2, sel, w))
                    break
        return aus


class _Leser(HTMLParser):
    """Sammelt zu jedem Text und zu jedem Element mit Klasse die Kette seiner Elemente, dazu
    die <style>-Bloecke."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.kette, self.texte, self.stile, self.elemente, self._im_stil = [], [], [], [], False
        self._kinder = {'letztes': None, 'zahl': 0}      # oberste Ebene

    def handle_starttag(self, tag, attrs):
        a = {n: (v or '') for n, v in attrs}
        eltern = self.kette[-1]['kinder'] if self.kette else self._kinder
        eltern['zahl'] += 1
        if eltern['letztes']:
            eltern['letztes']['letztes'] = False
        e = {'tag': tag, 'id': a.get('id'), 'c': a.get('class', '').split(), 'a': a,
             'nr': eltern['zahl'], 'letztes': True, 'kinder': {'letztes': None, 'zahl': 0}}
        eltern['letztes'] = e
        if e['c'] and tag not in _STUMM and not any(x['tag'] in _STUMM for x in self.kette):
            self.elemente.append((*self.kette, e))
        if tag not in _LEER:
            self.kette.append(e)
            self._im_stil = tag == 'style'

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in _LEER:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.kette) - 1, -1, -1):
            if self.kette[i]['tag'] == tag:
                del self.kette[i:]
                break
        self._im_stil = False

    def handle_data(self, text):
        if self._im_stil:
            self.stile.append(text)
        elif re.search(r'\w|→', text) and self.kette and not any(e['tag'] in _STUMM for e in self.kette):
            self.texte.append((tuple(self.kette), ' '.join(text.split())))


def _farben_des_grundes(w, variablen):
    """Liste deckender oder halbdeckender Farben; [] = durchsichtig, None = nicht lesbar."""
    w = w.strip()
    if w.lower() in ('none', 'transparent', 'inherit', 'initial', 'unset'):
        return []
    f = farbe(w, variablen)
    if f:
        return [f]
    if 'gradient(' in w and 'url(' not in w and w.count('gradient(') == 1:
        return _verlauf(w, variablen)
    return None


def _verlauf(w, variablen):
    """Die Farben eines Verlaufs, soweit sie zu sehen sind: Haltepunkte von 0 bis 100 % und
    die Mischung an den beiden Enden. `navy 0%, blau 135%` erreicht das Blau nie."""
    p = [(farbe(m.group(1), variablen), m.group(2)) for m in re.finditer(
        r'(var\([^)]*\)|rgba?\([^)]*\)|#[0-9a-fA-F]{3,6}\b)\s*(-?[\d.]+%)?', w)]
    if len(p) < 2 or not all(f for f, _ in p):
        return None
    if not all(o for _, o in p):            # ohne Angaben: gleichmaessig verteilt
        if any(o for _, o in p):
            return [f for f, _ in p]        # gemischte Angaben: alle Farben, das ist strenger
        p = [(f, i * 100 / (len(p) - 1)) for i, (f, _) in enumerate(p)]
    else:
        p = [(f, float(o[:-1])) for f, o in p]

    def bei(x):
        for (f1, a), (f2, b) in zip(p, p[1:]):
            if a <= x <= b and b > a:
                return tuple(f1[i] + (f2[i] - f1[i]) * (x - a) / (b - a) for i in range(4))
        return p[0][0] if x < p[0][1] else p[-1][0]
    return [bei(0), bei(100)] + [f for f, o in p if 0 <= o <= 100]


_STILE = {}         # Seiten mit gleichen <style>-Bloecken teilen sich die Auswertung


def _lies(html_text, css_text, maus=False):
    leser = _Leser()
    leser.feed(html_text)
    s = ((css_text, *leser.stile), maus)
    if s not in _STILE:
        _STILE[s] = Stil(*s)
    return leser, _STILE[s]


def verliert(html_text, css_text):
    """[(Regel, Eigenschaft, Wert, staerkere Regel, deren Wert)] fuer jedes Element mit Klasse."""
    leser, stil = _lies(html_text, css_text)
    return [x for kette in leser.elemente for x in stil.ueberstimmt(kette)]


def ohne_strich(html_text, css_text):
    """[Linktext] fuer jeden Link in <main>, der in einem Satz steht und nicht unterstrichen ist."""
    leser, stil = _lies(html_text, css_text)
    satz, links = set(), {}
    for kette, text in leser.texte:
        if not any(e['tag'] == 'main' for e in kette) or any(e['tag'] == 'nav' for e in kette):
            continue
        n = max(i for i, e in enumerate(kette) if e['tag'] not in _IM_SATZ)     # der Block um den Text
        a = next((i for i in range(n + 1, len(kette)) if kette[i]['tag'] == 'a'), None)
        if a is not None:
            links.setdefault(id(kette[a]), (id(kette[n]), kette[:a + 1], text))
        elif re.search(r'\w\w', text):
            satz.add(id(kette[n]))
    aus = []
    for block, kette, text in links.values():
        if block in satz and 'btn' not in kette[-1]['c']:
            w = stil.wert(kette, 'text-decoration')
            if not w or 'underline' not in w[0]:
                aus.append(text)
    return aus


def messe(html_text, css_text, maus=False):
    """[(Kontrast oder None, Text, Schrift, Grund, Regel der Schrift)] fuer jeden Text der Seite.
    Mit maus=True so, als stuende der Mauszeiger auf dem Text."""
    leser, stil = _lies(html_text, css_text, maus)
    aus, merke = [], {}
    for kette, text in leser.texte:
        s = tuple(id(e) for e in kette)
        if s not in merke:
            schrift, regel = None, None
            for n in range(len(kette), 0, -1):
                w = stil.wert(kette[:n], 'color')
                if w and w[0].strip().lower() not in ('inherit', 'unset', 'currentcolor'):
                    schrift, regel = farbe(w[0], stil.variablen), w[1]
                    break
            schichten, lesbar = [], True
            for n in range(len(kette), 0, -1):
                w = stil.wert(kette[:n], 'background')
                f = _farben_des_grundes(w[0], stil.variablen) if w else []
                if f is None:
                    lesbar = False
                    break
                if f:
                    schichten.append(f)
                    if all(x[3] == 1 for x in f):
                        break
            gruende = [(255, 255, 255, 1.0)]
            for f in reversed(schichten):
                gruende = [_mische(x, g) for x in f for g in gruende]
            if schrift is None or not lesbar:
                merke[s] = (None, None, None, regel)
            else:
                merke[s] = min((kontrast(_mische(schrift, g), g), schrift, g, regel) for g in gruende)
        aus.append((merke[s][0], text) + merke[s][1:])
    return aus


# (Fall, CSS, HTML um den Text T, Maus darauf?, erwarteter Kontrast oder None)
_FAELLE = [
    ('Der Fehler vom 09.07.2026: Artikel-Regel faerbt den Knopf',
     ':root{--b:#0a6ed1}.btn-primary{background:var(--b);color:#fff}main .c[style*="760px"] a{color:var(--b)}',
     '<main><div class="c" style="max-width:760px"><a class="btn btn-primary">T</a></div></main>', False, 1.0),
    ('Dieselbe Regel nimmt Knoepfe aus',
     ':root{--b:#0a6ed1}.btn-primary{background:var(--b);color:#fff}main .c[style*="760px"] a:where(:not(.btn)){color:var(--b)}',
     '<main><div class="c" style="max-width:760px"><a class="btn btn-primary">T</a></div></main>', False, 5.04),
    ('Gleiches Gewicht: die spaetere Regel gilt', '.a{color:#fff}.b{color:#000}', '<p class="b a">T</p>', False, 21.0),
    ('Mehr Gewicht schlaegt die spaetere Regel', 'p.a{color:#000}.a{color:#fff}', '<p class="a">T</p>', False, 21.0),
    ('!important schlaegt mehr Gewicht', '.a{color:#000!important}div p.a{color:#fff}', '<div><p class="a">T</p></div>', False, 21.0),
    ('!important schlaegt das style-Attribut', 'p{color:#000!important}', '<p style="color:#fff">T</p>', False, 21.0),
    ('Das style-Attribut schlaegt die Regel', '#x{color:#fff}', '<p id="x" style="color:#000">T</p>', False, 21.0),
    ('Farbe kommt vom Elternelement', 'div{color:#000}', '<div><p><b>T</b></p></div>', False, 21.0),
    ('inherit kommt vom Elternelement', 'div{color:#000}a{color:inherit}', '<div><a>T</a></div>', False, 21.0),
    ('> trifft nur das Kind', 'body{color:#000}.a>b{color:#fff}', '<body><div class="a"><p><b>T</b></p></div></body>', False, 21.0),
    ('Falscher Vorfahr trifft nicht', 'body{color:#000}.x p{color:#fff}', '<body><div class="a"><p>T</p></div></body>', False, 21.0),
    ('Grund vom Vorfahren', '.n{background:#000}p{color:#fff}', '<div class="n"><div><p>T</p></div></div>', False, 21.0),
    ('background:none laesst den Vorfahren durch', '.n{background:#000}p{color:#fff;background:#fff}div p{background:none}',
     '<div class="n"><p>T</p></div>', False, 21.0),
    ('Halbdurchsichtiger Grund wird gemischt', '.n{background:#000}p{color:#fff;background:rgba(255,255,255,.5)}',
     '<div class="n"><p>T</p></div>', False, 3.98),
    ('Halbdurchsichtige Schrift wird gemischt', 'p{color:rgba(0,0,0,.5)}', '<p>T</p>', False, 3.98),
    ('Verlauf: die unguenstigste Farbe zaehlt', 'p{color:#fff;background:linear-gradient(90deg,#000,#fff)}', '<p>T</p>', False, 1.0),
    ('Verlauf: ein Haltepunkt hinter 100 % ist nicht zu sehen',
     'p{color:#fff;background:linear-gradient(90deg,#000 0%,#fff 200%)}', '<p>T</p>', False, 3.98),
    ('Erste Spalte', 'td{color:#000}td:first-child{color:#fff}', '<table><tr><td>T</td><td>x</td></tr></table>', False, 1.0),
    ('Nicht die erste Spalte', 'td{color:#000}td:first-child{color:#fff}', '<table><tr><td>x</td><td>T</td></tr></table>', False, 21.0),
    ('Jede zweite Zeile', 'td{color:#fff}tr:nth-child(even) td{background:#000}',
     '<table><tr><td>x</td></tr><tr><td>T</td></tr></table>', False, 21.0),
    ('Letztes Kind', 'li{color:#000}li:last-child{color:#fff}', '<ul><li>x</li><li>T</li></ul>', False, 1.0),
    (':hover zaehlt ohne Maus nicht', 'a{color:#000}a:hover{color:#fff}', '<a>T</a>', False, 21.0),
    (':hover zaehlt mit Maus', 'a{color:#000}a:hover{color:#fff}', '<a>T</a>', True, 1.0),
    (':hover am Vorfahren zaehlt mit Maus', 'b{color:#000}.k:hover b{color:#fff}', '<div class="k"><b>T</b></div>', True, 1.0),
    ('Variable zeigt auf Variable', ':root{--a:var(--b);--b:#000}p{color:var(--a)}', '<p>T</p>', False, 21.0),
    ('<style> der Seite zaehlt mit', 'p{color:#fff}', '<style>div p{color:#000}</style><div><p>T</p></div>', False, 21.0),
    ('Schrift auf einem Bild ist nicht zu beurteilen', 'div{background:url(x.jpg)}p{color:#fff}', '<div><p>T</p></div>', False, None),
    ('Eigener Grund auf dem Bild reicht', 'div{background:url(x.jpg)}p{color:#fff;background:#000}', '<div><p>T</p></div>', False, 21.0),
]


# (Fall, CSS, HTML, erwartete Regeln, die verlieren)
_FAELLE_KLASSE = [
    ('Artikel-Regel schlaegt den Knopf', '.btn{color:#fff}main .c a{color:#00f}', '<main><div class="c"><a class="btn">T</a></div></main>', ['.btn']),
    ('Ort in :where() laesst den Knopf gewinnen', '.btn{color:#fff}:where(main) :where(.c) a{color:#00f}',
     '<main><div class="c"><a class="btn">T</a></div></main>', []),
    ('Der Ort darf die Klasse uebersteuern, wenn er sie nennt', '.btn{color:#fff}main .c .btn{color:#00f}',
     '<main><div class="c"><a class="btn">T</a></div></main>', []),
    ('Gleicher Wert ist kein Verlust', '.btn{color:#fff}main .c a{color:#fff}', '<main><div class="c"><a class="btn">T</a></div></main>', []),
    ('Andere Eigenschaft ist kein Verlust', '.btn{color:#fff}main .c a{font-size:9px}', '<main><div class="c"><a class="btn">T</a></div></main>', []),
    ('!important ist Absicht', '.btn{color:#fff}a{color:#00f!important}', '<a class="btn">T</a>', []),
    ('Ein Element ohne Klasse kann nicht verlieren', '.c a{color:#fff}main .c a[href]{color:#00f}', '<main><div class="c"><a href="#">T</a></div></main>', []),
    ('Kurzform gegen Seite', '.q{margin:8px 0 22px}main .c h2{margin-top:32px}', '<main><div class="c"><h2 class="q">T</h2></div></main>', ['.q']),
    ('Zebra schlaegt die Gewinner-Zelle', '.t .win{background:#0f0}.t tr:nth-child(even) td{background:#eee}',
     '<table class="t"><tr><td class="win">x</td></tr><tr><td class="win">T</td></tr></table>', ['.t .win']),
    ('Klassenname als Wortteil zaehlt nicht', '.btn-x{color:#000}.btn{color:#fff}main .c a{color:#00f}',
     '<main><div class="c"><a class="btn">T</a></div></main>', ['.btn']),
]


_A = 'a{color:inherit;text-decoration:none}'
# (Fall, CSS, HTML, erwartete Links ohne Strich)
_FAELLE_LINK = [
    ('Der Fehler vom 22.12.2026: Link im Satz sieht aus wie der Satz', _A, '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', ['L']),
    ('Farbe allein reicht nicht', _A + 'p a{color:#00f}', '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', ['L']),
    ('Unterstrichen reicht', _A + 'p a{text-decoration:underline}', '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', []),
    ('Langform reicht', _A + 'p a{text-decoration-line:underline}', '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', []),
    ('Strich mit Staerke in der Kurzform reicht', _A + 'p a{text-decoration:underline 1px}', '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', []),
    ('Nur mit der Maus unterstrichen reicht nicht', _A + 'a:hover{text-decoration:underline}', '<main><p>Der <a href="/">L</a> haelt lange.</p></main>', ['L']),
    ('Die Regel gilt nur in <p>, der Link steht im Kasten', _A + ':where(p) a{text-decoration:underline}', '<main><div class="note">Der <a href="/">L</a> haelt.</div></main>', ['L']),
    ('Eine Klasse nimmt den Strich weg', _A + ':where(p) a{text-decoration:underline}.x{text-decoration:none}', '<main><p>Der <a class="x" href="/">L</a> haelt.</p></main>', ['L']),
    ('Fett gesetzter Link im Satz', _A, '<main><p>Der <strong><a href="/">L</a></strong> haelt lange.</p></main>', ['L']),
    ('Der Text steht im fetten Teil', _A, '<main><li><strong>Tablet:</strong> <a href="/">L</a></li></main>', ['L']),
    ('Linkliste ohne eigene Woerter', _A, '<main><td><a href="/">L</a> · <a href="/">L</a></td></main>', []),
    ('Brotkrumen', _A, '<main><nav class="breadcrumb"><a href="/">L</a> › Seite</nav></main>', []),
    ('Knopf neben Text', _A, '<main><div>Noch Fragen? <a class="btn btn-primary" href="/">L</a></div></main>', []),
    ('Karte umschliesst den Absatz', _A, '<main><a href="/"><p>L mit Text</p></a></main>', []),
    ('Ausserhalb von <main>', _A, '<footer><p>Der <a href="/">L</a> haelt lange.</p></footer>', []),
]


def selbsttest():
    """Liste der Faelle, in denen die Auswertung etwas anderes ergibt als erwartet."""
    fehler = []
    for name, css, markup, soll in _FAELLE_LINK:
        ist = ohne_strich(markup, css)
        if ist != soll:
            fehler.append(f'{name}: erwartet {soll}, gefunden {ist}')
    for name, css, markup, soll in _FAELLE_KLASSE:
        ist = [x[0] for x in verliert(markup, css)]
        if ist != soll:
            fehler.append(f'{name}: erwartet {soll}, gefunden {ist}')
    for name, css, markup, maus, soll in _FAELLE:
        ist = [k for k, text, *_ in messe(markup, css, maus) if text == 'T']
        if len(ist) != 1 or (ist[0] is None) != (soll is None) or (soll is not None and abs(ist[0] - soll) > .01):
            fehler.append(f'{name}: erwartet {soll}, gerechnet {ist}')
    return fehler


def bestand(seiten, css_text):
    """(Zahl der Texte, blass, verloren, strichlos) ueber alle Seiten.
    blass: {(Maus?, Regel, Schrift, Grund): (Kontrast, Seiten, Text)} unter der Grenze. Kontrast None
    heisst: nicht zu beurteilen. Was schon in Ruhe auffaellt, kommt fuer den Zustand mit der Maus
    nicht ein zweites Mal vor.
    verloren: {(Regel, staerkere Regel): ({Eigenschaft: (Wert, deren Wert)}, Seiten)}.
    strichlos: [(Seite, Linktext)]."""
    zahl, blass, verloren, strichlos = 0, {}, {}, []
    for seite in seiten:
        with open(seite, encoding='utf-8') as datei:
            inhalt = datei.read()
        ruhe, maus = messe(inhalt, css_text), messe(inhalt, css_text, True)
        zahl += len(ruhe)
        for r, m in zip(ruhe, maus):
            schwach = [(art, x) for art, x in ((False, r), (True, m)) if x[0] is None or x[0] < GRENZE][:1]
            for art, (k, text, schrift, grund, regel) in schwach:
                s = (art, regel, schrift, grund)
                alt = blass.get(s, (k, [], text))
                blass[s] = (k, alt[1] + [seite] * (seite not in alt[1]), alt[2])
        for regel, name, w, staerker, w2 in verliert(inhalt, css_text):
            eig, wo = verloren.setdefault((regel, staerker), ({}, []))
            eig[name] = (w, w2)
            if seite not in wo:
                wo.append(seite)
        strichlos += [(seite, text) for text in ohne_strich(inhalt, css_text)]
    return zahl, blass, verloren, strichlos


def als_text(f):
    return 'unbekannt' if f is None else '#%02x%02x%02x' % tuple(int(round(x)) for x in f[:3])


def satz_verloren(regel, staerker, eig):
    return (f'`{regel}` verliert gegen `{staerker}`: '
            + ', '.join(f'{n} {w2} statt {w}' for n, (w, w2) in sorted(eig.items())))


if __name__ == '__main__':
    if len(sys.argv) > 1:
        os.chdir(sys.argv[1])
    falsch = selbsttest()
    for z in falsch:
        print('FALLTABELLE', z)
    alle = [f for f in sorted(glob.glob('**/*.html', recursive=True))
            if not re.match(r'(brain|SPC-Gaming-Visuals|scripts)/', f)]
    with open('assets/css/style.css', encoding='utf-8') as datei:
        zahl, blass, verloren, strichlos = bestand(alle, datei.read())
    for (maus, regel, schrift, grund), (k, seiten, text) in sorted(
            blass.items(), key=lambda x: (x[1][0] or 0, -len(x[1][1]))):
        print(f'{"nicht zu beurteilen" if k is None else f"{k:.2f}:1"} {"mit Maus" if maus else "        "} '
              f'{len(seiten):3d} Seiten  {als_text(schrift)} auf {als_text(grund)}  {regel}  „{text[:50]}"  {seiten[0]}')
    for (regel, staerker), (eig, seiten) in sorted(verloren.items(), key=lambda x: -len(x[1][1])):
        print(f'{len(seiten):3d} Seiten  {satz_verloren(regel, staerker, eig)}  {seiten[0]}')
    for seite, text in strichlos:
        print(f'Link ohne Strich  {seite}  „{text[:60]}"')
    print(f'{len(_FAELLE) + len(_FAELLE_KLASSE) + len(_FAELLE_LINK)} Faelle, {len(falsch)} falsch; {len(alle)} Seiten, '
          f'{zahl} Texte, {len(blass)} Gruppen unter {GRENZE}:1, {len(verloren)} ueberstimmte Klassen, '
          f'{len(strichlos)} Links ohne Strich')
    sys.exit(1 if falsch or blass or verloren or strichlos or not zahl else 0)

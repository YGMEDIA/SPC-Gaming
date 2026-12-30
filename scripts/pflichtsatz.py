#!/usr/bin/env python3
"""Amazons Pflichtsatz im Footer: Er steht auf jeder Seite, und keine CSS-Regel macht ihn unlesbar (Constitution §C2).

Geprüft wird (befunde(), aufgerufen von verify.py):
  1. Der Satz steht als erster im Hinweis im Footer, ohne weitere Angaben an den Tags, und diesen Hinweis gibt es einmal je Seite.
  2. Alle CSS-Regeln, die den Satz, seinen Absatz, den Kasten oder den Footer treffen können, in style.css und im <style> einer Seite, setzen zusammen
     genau das, was in AUSSEHEN steht. Eine Liste der Verbote übersah zweimal einen Weg, den Satz zu verstecken. Wer das Aussehen ändert, sieht nach und
     trägt es dort ein. Farben am Footer und am Kasten sind frei, die prüft §A7 (Kontrast).
  3. Keine Regel blendet die ganze Seite aus.
Im Zweifel trifft eine Regel: :hover, :last-child oder :has() zählt, als stünde es nicht da, :not() nur mit einfachen Namen, und bei „a + b" nur b.

Was das nicht sieht: JavaScript, eine zweite CSS-Datei, ein style-Attribut am Footer (das prüft sync_footer.py --check), Klassennamen mit
Backslash, und wenn die ganze Seite anders verschwindet als mit display, visibility oder opacity.

Aufruf: python3 scripts/pflichtsatz.py    druckt Befunde, Exit 1 bei Fehlern"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from css_kaskade import WEG, _argument, _trenne, gruppe, regeln   # noqa: E402

SATZ = 'Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.'
HINWEIS = re.compile(rf'<p class="foot-affiliate">\s*<strong>{re.escape(SATZ)}</strong>')
_ALLE = {('box-sizing', 'border-box'), ('margin', '0'), ('padding', '0')}          # die Regel für „*"
AUSSEHEN = {
    'footer': _ALLE | {('margin-top', 'auto')},
    'div': _ALLE | {('max-width', 'var(--max-w)'), ('margin', '0 auto'), ('padding', '0 20px'), ('width', '100%')},
    'p': _ALLE | {('font-size', '11.5px'), ('color', '#8496ad'), ('line-height', '1.6'), ('padding', '0 0 24px')},
    'strong': _ALLE | {('display', 'block'), ('margin-bottom', '4px'), ('font-size', '14px'), ('font-weight', '600'), ('color', '#dbe6f3')},
}
FARBEN = ('background', 'background-color', 'color')
# Versteckt nichts: Rahmen beim Fokus, Abstand beim Springen, abgeschaltete Bewegung
HARMLOS = re.compile(r'(?:outline|scroll-margin|scroll-padding)[\w-]*: .*|(?:animation|transition)[\w-]*: none(?: ?! ?important)?')
# Von außen nach innen, so wie buildFooter() in main.js es baut
KETTE = [{'tag': 'html', 'a': {'lang': 'de'}}, {'tag': 'body'}, {'tag': 'footer', 'id': 'site-footer', 'c': ['site-footer'], 'a': {'class': 'site-footer', 'id': 'site-footer'}},
         {'tag': 'div', 'c': ['container'], 'a': {'class': 'container'}}, {'tag': 'p', 'c': ['foot-affiliate'], 'a': {'class': 'foot-affiliate'}}, {'tag': 'strong'}]


def _grob(teil):
    """Der Teil ohne alles, was von Zustand, Platz oder Umgebung abhängt."""
    aus, i = '', 0
    while i < len(teil):
        m = re.compile(r'\[[^\]]*\]|:([\w-]+)|.', re.S).match(teil, i)
        i = m.end()
        name = (m.group(1) or '').lower()
        if not name:
            aus += m.group()
        elif teil[i:i + 1] == '(':
            innen, i = _argument(teil, i)
            if name in ('is', 'where', 'matches', 'any'):
                aus += ':is(' + ','.join(_grob(x.strip()) or '*' for x in _trenne(innen, ',')) + ')'
            elif name == 'not' and not re.search(r'[\s>+~:]', re.sub(r'\s*,\s*', ',', innen.strip())):
                aus += f':not({innen})'
    return aus


def _kann(teil, element):
    teil = teil.replace(':root', 'html')
    if element['tag'] in ('html', 'body') and re.match(element['tag'] + r'(?![\w-])', teil):
        return True                                         # Klassen und Attribute setzen dort einzelne Seiten und main.js
    return gruppe(_grob(teil) or '*', element)[0] is not False


def _treffer(selektor):
    """Welche Elemente der Kette dieser Selektor treffen kann."""
    if re.search(r'::(?!first-l)', selektor):               # ::before steht daneben, ::first-line ist der Satz selbst
        return []
    selektor = re.sub(r'::first-l\w+', '', selektor)
    dicht = re.sub(r'\s*([+~])\s*(?![^\[]*\])', r'\1', selektor.strip())            # „.a p + p" wird „.a p+p": Vom Nachbarn zählt nur der letzte
    *davor, letzter = [_trenne(t, '+~')[-1] for t in _trenne(dicht, ' \t\n>') if t] or ['*']
    if not all(any(_kann(t, e) for e in KETTE) for t in davor):
        return []
    return [e for e in KETTE if _kann(letzter, e)]


def _regel_in_regel(css):
    stapel = []
    for kopf, zeichen in re.findall(r'([^{};]*)([{};])', css):
        if zeichen == '{':
            if stapel and not stapel[-1].startswith('@'):
                return stapel[-1]
            stapel.append(kopf.strip())
        elif zeichen == '}' and stapel:
            stapel.pop()
    return ''


def stil_fehler(css, wo, alles_da=False):
    """alles_da: Hier muss AUSSEHEN auch vollständig stehen, das gilt nur für style.css."""
    css = re.sub(r'@(?:charset|import|namespace|layer)\b[^{};]*;', ' ', re.sub(r'/\*.*?\*/', ' ', css, flags=re.S))
    if _regel_in_regel(css):
        yield f'{wo}: In „{_regel_in_regel(css)}" steckt eine weitere Regel. So etwas liest css_kaskade.py nicht, bitte getrennt schreiben'
    da = {tag: set() for tag in AUSSEHEN}
    for selektoren, angaben, _, bedingung in regeln(css, wo):
        for selektor in _trenne(selektoren, ','):
            for e in _treffer(selektor):
                for name, wert in re.findall(r'([\w-]+)\s*:\s*([^;]+)', angaben):
                    name, wert = name.lower(), ' '.join(wert.split())
                    if e['tag'] in AUSSEHEN:
                        da[e['tag']].add((name, wert))
                        falsch = (name, wert) not in AUSSEHEN[e['tag']] and (e['tag'] in ('p', 'strong') or name not in FARBEN)
                    else:
                        falsch = name in WEG and WEG[name](re.sub(r'\s*!\s*important', '', wert.lower()))
                    if falsch and not HARMLOS.fullmatch(f'{name}: {wert.lower()}'):
                        yield (f'{wo}: „{selektor.strip()} {{ {name}: {wert} }}"{" in " + bedingung if bedingung else ""} kann Amazons Pflichtsatz im Footer treffen '
                               f'(<{e["tag"]}>). Er muss gut lesbar bleiben, erlaubt ist nur, was in scripts/pflichtsatz.py steht')
    for tag, soll in AUSSEHEN.items() if alles_da else ():
        for name, wert in sorted(soll - da[tag]):
            yield f'{wo}: Für Amazons Pflichtsatz im Footer fehlt „{name}: {wert}" am <{tag}>, so steht es in scripts/pflichtsatz.py'


def befunde(seiten):
    with open('assets/css/style.css', encoding='utf-8') as f:
        yield from stil_fehler(f.read(), 'assets/css/style.css', alles_da=True)
    bekannt = {}
    for datei in seiten:
        with open(datei, encoding='utf-8') as f:
            seite = re.sub(r'<!--.*?-->', '', f.read(), flags=re.S)
        if 'http-equiv="refresh"' in seite:
            continue
        if len(HINWEIS.findall(seite)) != 1 or len(re.findall(r'class="[^"]*\bfoot-affiliate\b', seite)) != 1:
            yield f'{datei}: Amazons Pflichtsatz steht nicht genau einmal am Anfang des Hinweises im Footer („{SATZ}")'
        for css in re.findall(r'<style\b[^>]*>(.*?)</style>', seite, re.S | re.I):
            if css not in bekannt:
                bekannt[css] = [x[1:] for x in stil_fehler(css, '§')]
            yield from (datei + x for x in bekannt[css])


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    liste = list(befunde([f for f in sorted(glob.glob('**/*.html', recursive=True)) if f.split(os.sep)[0] not in ('SPC-Gaming-Visuals', 'brain')]))
    print('\n'.join(liste) or 'Amazons Pflichtsatz: auf jeder Seite, gut lesbar')
    sys.exit(1 if liste else 0)

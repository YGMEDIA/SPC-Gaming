#!/usr/bin/env python3
"""Der Tag in sitemap.xml (§B): Ändert sich der Text einer Seite, steht dort der Tag der Änderung.

Google schaut auf `lastmod`, um zu entscheiden, was es neu liest, aber nur, solange der Tag verlässlich stimmt. Am 30.12.2026 standen 103 von 116 Seiten auf dem
23.12., auch solche, deren Text seitdem fast ganz neu war. Bis dahin trug ihn jemand von Hand ein.

  python3 scripts/sync_lastmod.py           trägt bei jeder geänderten Seite den heutigen Tag ein
  python3 scripts/sync_lastmod.py --check   nennt nur, was fehlt

Verglichen wird der lesbare Text in <main> mit dem letzten Commit. Es zählt ab einem Prozent der Wörter, mindestens fünf. Ein neuer Preis in den Daten für Google
(JSON-LD) zählt immer, auch auf einer Übersicht. Kopf, Fuß, Klassen und Bilder zählen nie. Steht schon ein neuerer Tag da als im letzten Commit, bleibt er.

WAS ES NICHT KANN: etwas zu Änderungen sagen, die schon committet sind. Deshalb gehört es vor den Commit, und verify.py meldet es dort. Verschobene Absätze sieht es nicht,
es vergleicht Wörter. Ohne Git (Kopie des Ordners, Festplatte) tut es nichts."""
import collections
import datetime
import html
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADRESSE = 'https://smartphone-controller.com/'
_EINTRAG = re.compile(r'(<loc>\s*' + re.escape(ADRESSE) + r'([^<\s]*)\s*</loc>\s*<lastmod>)(\d{4}-\d\d-\d\d)(</lastmod>)')


def woerter(seite):
    """Wie oft jedes Wort im Haupttext vorkommt."""
    i, j = seite.find('<main'), seite.rfind('</main>')
    haupt = re.sub(r'<!--.*?-->|<(script|style|svg)\b.*?</\1>', ' ', seite[i:j] if 0 <= i < j else seite, flags=re.S)
    return collections.Counter(html.unescape(re.sub(r'<[^>]+>', ' ', haupt)).split())


def _preise(seite):
    return sorted(re.findall(r'"price":\s*"?([\d.]+)', seite))


def geaendert(alt, neu):
    """Ist es mehr als eine Kleinigkeit?"""
    a, b = woerter(alt), woerter(neu)
    return _preise(alt) != _preise(neu) or max(sum((a - b).values()), sum((b - a).values())) >= max(5, sum(b.values()) // 100)


def letzter_commit(dateien, wurzel=ROOT):
    """{Datei: Inhalt im letzten Commit, None für eine neue}. None statt des Ganzen, wenn es hier kein Git gibt."""
    if not os.path.exists(os.path.join(wurzel, '.git')):
        return None
    lauf = subprocess.run(['git', 'cat-file', '--batch'], cwd=wurzel, input=''.join(f'HEAD:{d}\n' for d in dateien).encode(), capture_output=True)
    if lauf.returncode:
        return None
    aus, rest = {}, lauf.stdout
    for d in dateien:
        kopf, _, rest = rest.partition(b'\n')
        teile = kopf.split()
        if len(teile) == 3 and teile[1] == b'blob':
            laenge = int(teile[2])
            aus[d], rest = rest[:laenge].decode('utf-8', 'replace'), rest[laenge + 1:]
        else:
            aus[d] = None
    return aus


def offen(wurzel=ROOT, heute=None):
    """[(Pfad, Tag in der Sitemap)] der Seiten, deren Text neu ist und deren Tag noch der alte ist."""
    heute = heute or datetime.date.today().isoformat()
    gestern = (datetime.date.fromisoformat(heute) - datetime.timedelta(days=1)).isoformat()
    with open(os.path.join(wurzel, 'sitemap.xml'), encoding='utf-8') as f:
        tage = {pfad: tag for _, pfad, tag, _ in _EINTRAG.findall(f.read())}
    datei = {pfad: pfad + 'index.html' for pfad in tage if os.path.exists(os.path.join(wurzel, pfad, 'index.html'))}
    stand = letzter_commit(['sitemap.xml', *datei.values()], wurzel)
    if stand is None or stand['sitemap.xml'] is None:        # kein Git, oder noch kein Commit: Dann waere jede Seite neu
        return []
    frueher = {pfad: tag for _, pfad, tag, _ in _EINTRAG.findall(stand['sitemap.xml'] or '')}
    aus = []
    for pfad, d in datei.items():
        if tage[pfad] >= heute:
            continue
        if stand[d] is None:                                 # neue Seite: Der Tag darf von gestern sein, wenn der Commit nach Mitternacht kommt
            if tage[pfad] < gestern:
                aus.append((pfad, tage[pfad]))
            continue
        if tage[pfad] > frueher.get(pfad, ''):               # gestern Abend schon eingetragen
            continue
        with open(os.path.join(wurzel, d), encoding='utf-8') as f:
            neu = f.read()
        if stand[d] != neu and geaendert(stand[d], neu):
            aus.append((pfad, tage[pfad]))
    return aus


def befunde(wurzel=ROOT):
    return [f'sitemap.xml nennt für /{pfad} den {tag}, der Text der Seite ist aber neu. Fix: python3 scripts/sync_lastmod.py' for pfad, tag in offen(wurzel)]


def main():
    if sys.argv[1:] not in ([], ['--check']):
        sys.exit('Aufruf: sync_lastmod.py [--check]')
    if sys.argv[1:]:
        fehler = befunde()
        print('\n'.join(fehler) or 'sitemap.xml: Jeder Tag passt zum Text der Seite')
        return 1 if fehler else 0
    heute = datetime.date.today().isoformat()
    neu = {pfad for pfad, _ in offen(heute=heute)}
    if neu:
        ziel = os.path.join(ROOT, 'sitemap.xml')
        with open(ziel, encoding='utf-8') as f:
            s = f.read()
        with open(ziel, 'w', encoding='utf-8') as f:
            f.write(_EINTRAG.sub(lambda m: m.group(1) + (heute if m.group(2) in neu else m.group(3)) + m.group(4), s))
    print(f'sitemap.xml: {len(neu)} Seite(n) auf den {heute} gesetzt' + (': ' + ', '.join('/' + p for p in sorted(neu)) if neu else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Bringt den Projektordner auf der Festplatte auf den Stand, der bei GitHub liegt.

Auf der Platte laeuft dabei NIE ein Git-Befehl. Sie ist mit NTFS formatiert, und der Treiber von
Paragon hat den Rechner am 29.12.2026 mitten in einem `git add` abstuerzen lassen (Absturzbericht:
Prozess `git`, `com.paragon-software.filesystems.ntfs` im Backtrace). Gearbeitet wird deshalb in einem
Klon auf dem Rechner. Dieses Skript kopiert nur, was sich geaendert hat, eine Datei nach der anderen.

Aufruf:  python3 scripts/platte.py          zeigt, was zu tun ist, schreibt nichts
         python3 scripts/platte.py --los    kopiert und liest jede Datei zur Kontrolle zurueck
         ... --ziel ORDNER                  anderer Ordner (fuer Proben)

Es bricht ab, bevor es etwas schreibt, wenn
* der Klon selbst auf einer Platte unter /Volumes liegt,
* hier etwas nicht committet oder nicht hochgeladen ist,
* auf der Platte eine Datei steht, deren Inhalt Git in keiner Fassung kennt. Dann hat dort jemand
  etwas geaendert, und das soll nicht verloren gehen.
"""
import os
import subprocess
import sys
import tempfile

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATTE = '/Volumes/Seagate Portable Drive/YG MEDIA/YG-Projekte/SPC-Gaming'
UNWICHTIG = {'.DS_Store', 'settings.local.json'}   # schreibt der Finder um; Freigaben gelten nur an ihrem Ort


class Abbruch(Exception):
    pass


def git(*teile, eingabe=None, umgebung=None):
    """Git im Klon. Der Ordner ist fest verdrahtet, damit nie einer auf der Platte gemeint sein kann."""
    r = subprocess.run(['git', '-C', HIER, *teile], input=eingabe, capture_output=True,
                       env={**os.environ, **(umgebung or {})})
    if r.returncode:
        raise Abbruch(f"git {' '.join(teile[:3])}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def lies(pfad):
    try:
        with open(pfad, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None


def schreib(pfad, inhalt):
    """Einfach ueberschreiben, kein Umbenennen: Beim Absturz verschwand genau die Datei, die Git gerade
    per Umbenennen ersetzte. Danach zuruecklesen."""
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'wb') as f:
        f.write(inhalt)
        f.flush()
        os.fsync(f.fileno())
    if lies(pfad) != inhalt:
        raise Abbruch(f'zurueckgelesen, stimmt nicht: {pfad}')


def stand_hier():
    if HIER.startswith('/Volumes/'):
        raise Abbruch('dieser Klon liegt selbst auf einer Platte. Bitte in ~/Desktop/SPC arbeiten.')
    offen = [z for z in git('status', '--porcelain').decode().splitlines()
             if os.path.basename(z[3:].strip('"')) not in UNWICHTIG]
    if offen:
        raise Abbruch('hier ist noch etwas nicht committet:\n  ' + '\n  '.join(offen[:10]))
    git('fetch', '--quiet', 'origin')
    neu, oben = (git('rev-parse', r).decode().strip() for r in ('HEAD', 'origin/main'))
    if neu != oben:
        raise Abbruch(f'HEAD ({neu[:7]}) ist nicht origin/main ({oben[:7]}). Erst hochladen.')
    return neu


def stand_dort(ziel):
    kopf = lies(os.path.join(ziel, '.git/refs/heads/main'))
    if not kopf or not os.path.exists(os.path.join(ziel, 'CLAUDE.md')):
        raise Abbruch(f'kein Projektordner oder Platte nicht angeschlossen: {ziel}')
    alt = kopf.decode().strip()
    git('merge-base', '--is-ancestor', alt, 'HEAD')          # wirft, wenn dort ein fremder Commit liegt
    return alt


def bekannt(inhalt):
    """Steht genau dieser Inhalt in der Historie? Dann geht beim Ueberschreiben nichts verloren."""
    try:
        git('cat-file', '-e', git('hash-object', '--stdin', eingabe=inhalt).decode().strip())
        return True
    except Abbruch:
        return False


def aufgaben(ziel, alt, neu):
    """[(Pfad, neuer Inhalt oder None fuer loeschen)], dazu die Dateien mit fremden Aenderungen."""
    roh = git('diff', '--name-only', '-z', '--no-renames', alt, neu).decode().split('\0')
    tun, fremd = [], []
    for pfad in filter(None, roh):
        if os.path.basename(pfad) in UNWICHTIG:
            continue
        inhalt = {}
        for name, commit in (('alt', alt), ('neu', neu)):
            da = git('ls-tree', '-z', '--name-only', commit, '--', pfad)
            inhalt[name] = git('show', f'{commit}:{pfad}') if da else None
        dort = lies(os.path.join(ziel, pfad))
        if dort == inhalt['neu']:
            continue
        frei = dort == inhalt['alt'] or (dort is not None and bekannt(dort))
        (tun if frei else fremd).append((pfad, inhalt['neu']))
    return tun, fremd


def nur_dort(ziel):
    """Dateien auf der Platte, die Git nicht kennt, zum Beispiel neue Abzuege von Amazon."""
    kennt = set(git('ls-files', '-z').decode().split('\0'))
    for ordner, unter, dateien in os.walk(ziel):
        unter[:] = [u for u in unter if u not in ('.git', '__pycache__')]
        for d in dateien:
            pfad = os.path.relpath(os.path.join(ordner, d), ziel)
            if pfad not in kennt and d not in UNWICHTIG and not d.startswith('._'):
                yield pfad


def git_daten(ziel, alt, neu):
    """Historie nachtragen, ohne Git dort zu starten: ein Paket mit den neuen Objekten, dann Index und Zeiger.
    Die Zeiger kommen zuletzt. Bricht es vorher ab, zeigt der Ordner weiter auf den alten, vollstaendigen Stand."""
    with tempfile.TemporaryDirectory() as tmp:
        if alt != neu:
            git('pack-objects', '--quiet', '--revs', os.path.join(tmp, 'pack'), eingabe=f'{neu}\n^{alt}\n'.encode())
            for name in sorted(os.listdir(tmp), key=lambda n: n.endswith('.idx')):       # .idx nach .pack
                schreib(os.path.join(ziel, '.git/objects/pack', name), lies(os.path.join(tmp, name)))
        index = os.path.join(tmp, 'index')
        git('read-tree', neu, umgebung={'GIT_INDEX_FILE': index})
        schreib(os.path.join(ziel, '.git/index'), lies(index))
    for zeiger in ('refs/remotes/origin/main', 'refs/heads/main'):
        schreib(os.path.join(ziel, '.git', zeiger), f'{neu}\n'.encode())


def main(argumente):
    ziel = argumente[argumente.index('--ziel') + 1] if '--ziel' in argumente else PLATTE
    neu, alt = stand_hier(), stand_dort(ziel)
    tun, fremd = aufgaben(ziel, alt, neu)
    print(f'Platte {alt[:7]} -> GitHub {neu[:7]}: {len(tun)} Dateien zu kopieren')
    for pfad, inhalt in tun:
        print('  weg ' if inhalt is None else '  neu ', pfad)
    for pfad in sorted(nur_dort(ziel)):
        print('  nur auf der Platte, Git kennt sie nicht:', pfad)
    if fremd:
        raise Abbruch('auf der Platte geaendert, nichts kopiert:\n  ' + '\n  '.join(p for p, _ in fremd))
    if '--los' not in argumente:
        print('Nur angesehen. Kopieren mit --los')
        return
    if alt == neu and not tun and os.path.exists(os.path.join(ziel, '.git/index')):
        print('Schon aktuell.')
        return
    for pfad, inhalt in tun:
        voll = os.path.join(ziel, pfad)
        if inhalt is None:
            os.remove(voll)
        else:
            schreib(voll, inhalt)
    git_daten(ziel, alt, neu)
    print(f'Fertig, der Ordner auf der Platte steht auf {neu[:7]}.')


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except Abbruch as e:
        sys.exit(f'ABBRUCH: {e}')

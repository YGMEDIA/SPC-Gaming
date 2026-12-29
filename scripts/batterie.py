#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Die Fälle einer Batterie nebeneinander laufen lassen (29.12.2026).

Jeder Fall bekommt seine eigene Kopie des Repos, keiner braucht das Ergebnis eines anderen. Nacheinander bräuchten links_, finder_ und
besten_batterie.py zusammen rund anderthalb Stunden, nebeneinander sind es 24 Minuten. Und solange sie liefen, durfte niemand im Ordner
arbeiten: Jeder Fall kopierte den Stand, der gerade da lag. Jetzt gibt es am Anfang einen Abzug, aus dem alle Fälle kopieren.

`fall(kopie, *eintrag)` bekommt den Pfad seiner frischen Kopie und gibt (Urteil, Zeile) zurück, Urteil ist 'ok', 'falsch' oder 'ungegriffen'.
Es druckt nicht selbst, sonst mischen sich die Zeilen. Der erste Eintrag muss die Nullprobe sein: Ist schon die unveränderte Kopie nicht
grün, sagt kein anderer Fall etwas aus, und der Lauf endet dort.
"""
import os
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor

OHNE = shutil.ignore_patterns('.git', 'node_modules', 'SPC-Gaming-Visuals', '__pycache__')
NEBENEINANDER = max(1, (os.cpu_count() or 2) // 2)      # die halbe Zahl der Kerne
NACHRANG = 15               # so weit hinten steht jeder Fall in der Schlange, wer am Rechner arbeitet, hat Vorrang


def alle(wurzel, fall, faelle, name):
    """Erzeugt (Eintrag, Urteil, Zeile) in der Reihenfolge der Tabelle. Bricht nach einer roten Nullprobe ab."""
    if 'Nullprobe' not in faelle[0][0]:
        raise SystemExit(f'FEHLER: Der erste Fall ist „{faelle[0][0]}", dort gehört die Nullprobe hin')
    os.nice(max(0, NACHRANG - os.nice(0)))
    rumpf = tempfile.mkdtemp(prefix=f'spc-{name}-')
    try:
        abzug = os.path.join(rumpf, 'abzug')
        shutil.copytree(wurzel, abzug, ignore=OHNE)

        def einer(nr):
            kopie = os.path.join(rumpf, f'fall-{nr}')
            try:
                shutil.copytree(abzug, kopie)
                return fall(kopie, *faelle[nr])
            except Exception as e:
                return 'falsch', f'>>> {faelle[nr][0]}: Der Fall selbst ist abgebrochen ({type(e).__name__}: {e})'
            finally:
                shutil.rmtree(kopie, ignore_errors=True)

        urteil, zeile = einer(0)
        yield faelle[0], urteil, zeile
        if urteil != 'ok':
            return
        with ThreadPoolExecutor(NEBENEINANDER) as gruppe:
            for nr, (urteil, zeile) in enumerate(gruppe.map(einer, range(1, len(faelle))), 1):
                yield faelle[nr], urteil, zeile
    finally:
        shutil.rmtree(rumpf, ignore_errors=True)

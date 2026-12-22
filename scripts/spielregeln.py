#!/usr/bin/env python3
"""Aussagen über die Regeln fremder Spiele (§A6, 22.12.2026).

Ob PUBG Mobile Trigger erlaubt oder Controller sperrt, entscheidet nicht unsere Seite. Bis zum 22.12.2026
stand auf 15 Seiten „erlaubt", „kein Bann-Risiko" oder „im Ranked-Modus gebannt". Belegt war davon nichts, und
in offiziellen Turnieren gilt etwas anderes.

DIE REGEL: Ein Satz, der für ein Spiel, ein Turnier oder für Trigger etwas erlaubt, verbietet oder eine Sperre
ankündigt, nennt im selben Satz, woher das stammt (Regelwerk, Herausgeber, Turnier), oder er sagt, dass wir
keine Regel gefunden haben. Fragen und „ob"-Sätze sind frei.

WAS DAS NICHT KANN: Es prüft nicht, ob die genannte Quelle das wirklich sagt. Ein Satz mit „laut Regelwerk" und
falschem Inhalt läuft durch. Es kennt nur die Wörter unten: Wer „kein Problem" oder „du darfst" schreibt, kommt
vorbei. „Nur mit Genehmigung" und „nicht ohne Genehmigung" gehen ohne Quelle durch. Steht das Spiel erst im Satz
davor („Ja, sie sind erlaubt."), sieht es nichts. Ob ein Spiel Controller offiziell unterstützt, prüft es nicht.

Aufruf:  python3 scripts/spielregeln.py     prüft die Falltabelle
verify.py ruft `falsche_faelle()` und `befund(satz)` auf.
"""
import re
import sys

# Ein Urteil über Erlaubnis, Verbot oder Strafe.
URTEIL = re.compile(
    r'(?<![\w-])(?i:erlaub(?:t|te|ten|en|nis)|verbot\w*|verbiete[nt]|untersagt|zugelassen|zulässig|'
    r'(?:ge)?sperr(?:t|en|e)|(?:ge)?bannt|bannen|bann(?:-?risiko)?|sanktion(?:en)?|(?:il)?legal(?:e|en)?|'
    r'regelkonform|blockiert|unproblematisch|unkritisch|bedenkenlos|risikofrei|ohne risiko|grauzone)(?![\w-])')
# Worüber geurteilt wird. „Trigger" allein reicht nicht: Controller haben auch Trigger.
SPIEL = re.compile(
    r'PUBG|(?<![\w-])CoD(?![\w-])|Call of Duty|Fortnite|Free Fire|Genshin|Ranked|Matchmaking|[Tt]urnier|'
    r'Meisterschaft|Shootern?(?![\w-])|Trigger-(?:Aufs|Set|Grip)|Aufsteck|(?:[Kk]apazitive|[Mm]echanische) Trigger|'
    r'(?<![\w-])Trigger (?:sind|seien|ist)|(?:[Ss]ind|für) Trigger(?![\w-])|Schnellfeuer|Finger[- ]Sleeves|'
    r'Kein Bluetooth|Hardware-Aufs')
# Woher es stammt, oder das Eingeständnis, dass wir nichts gefunden haben.
ANKER = re.compile(
    r'Regelwerk|KRAFTON|Tencent|Activision|Epic Games|HoYoverse|Garena|Katar|EFC Series|Weltmeisterschaft|'
    r'(?:nur mit|nicht ohne) (?:\w+ )?(?:Genehmigung|Zustimmung)|'
    r'[Kk]eine (?:\w+ ){0,2}Regel|[Kk]eine der Regeln|[Kk]eine offizielle|stand hier')


def befund(satz):
    """Das Urteilswort, wenn der Satz eine Spielregel ohne Quelle behauptet, sonst None."""
    satz = satz.strip()
    if not SPIEL.search(satz) or ANKER.search(satz):
        return None
    for m in URTEIL.finditer(satz):
        if re.search(r'(?<![\w-])[Oo]b(?![\w-])[^,:;]*$', satz[:m.start()]):      # „ob" lässt es offen
            continue
        if not re.match(r'[^.!:;]*\?', satz[m.end():]):      # eine Frage behauptet nichts
            return m.group(0)
    return None


# (Satz, muss gemeldet werden). Die oberen standen bis zum 22.12.2026 auf der Site.
_FAELLE = [
    ('Kapazitive Trigger sind erlaubt, Bluetooth-Controller nicht im Ranked-Modus.', True),
    ('Kapazitive Trigger sind im Ranked-Modus erlaubt', True),
    ('Wie alle mechanischen Trigger arbeiten sie rein physisch: kein Bann-Risiko in PUBG & CoD.', True),
    ('Kein Bluetooth/App — kein Bann-Risiko', True),
    ('PUBG Mobile sperrt Controller im normalen Matchmaking, Trigger-Aufsätze nicht.', True),
    ('Bluetooth-Controller werden in PUBG Mobile und CoD Mobile im Ranked-Modus gebannt.', True),
    ('Die legale Alternative dort sind Trigger-Aufsätze.', True),
    ('Anders als Controller sind sie in PUBG Mobile und Co. völlig unproblematisch.', True),
    ('Mechanische Trigger sind unkritisch.', True),
    ('Trigger sind in Fortnite nicht verboten.', True),
    ('Im Turnier sind Finger Sleeves zugelassen.', True),
    ('Verboten sind Software-Hilfen, keine Hardware-Aufsätze.', True),
    ('Sind Trigger erlaubt? Ja, PUBG Mobile sperrt nur Controller.', True),
    ('Trigger sind in PUBG Mobile ohne Genehmigung erlaubt.', True),
    ('Gesperrt werden in PUBG Mobile nur Controller.', True),
    ('Eine Sperre droht dir in PUBG Mobile nicht.', True),
    ('Egal ob Ranked oder Turnier, Trigger sind in PUBG Mobile erlaubt.', True),
    ('Ob Trigger im Turnier erlaubt sind, sagt dir die Turnierleitung.', False),
    ('Sind Trigger bei PUBG Mobile erlaubt?', False),
    ('[Sind Trigger bei PUBG erlaubt?](https://smartphone-controller.com/blog/trigger-erlaubt-pubg/)', False),
    ('Sind Trigger bei PUBG Mobile erlaubt? →', False),
    ('Für normale Matches haben wir keine Regel gefunden, die Trigger-Aufsätze erlaubt oder verbietet.', False),
    ('Spielst du Turniere, klär vorher, ob Trigger erlaubt sind.', False),
    ('Die EFC Series 2023 verbot Aufsteck-Trigger ganz.', False),
    ('Im offiziellen Turnier sind Trigger nur mit Genehmigung erlaubt.', False),
    ('GameSir erlaubt beim X2s nur Hüllen bis 1 mm.', False),
    ('Die App erlaubt es, die Trigger einzeln zu kalibrieren.', False),
    ('Aktiviere den Spielemodus deines Handys, er blockiert Benachrichtigungen.', False),
]


def falsche_faelle():
    """Fälle, die anders ausgehen als erwartet. Leer heißt: Die Regel tut, was oben steht."""
    return [f'"{satz}" → {befund(satz)!r}, erwartet {"Befund" if soll else "frei"}'
            for satz, soll in _FAELLE if bool(befund(satz)) != soll]


if __name__ == '__main__':
    falsch = falsche_faelle()
    for z in falsch:
        print('FALSCH', z)
    print(f'{len(_FAELLE)} Fälle, {len(falsch)} falsch')
    sys.exit(1 if falsch else 0)

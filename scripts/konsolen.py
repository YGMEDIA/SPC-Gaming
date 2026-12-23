#!/usr/bin/env python3
"""Ab welcher Android- und iOS-Version ein Konsolen-Controller am Handy läuft. Gate zu /blog/controller-mit-handy-verbinden/.

Beleg: brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md. Wer hier eine Zahl ändert, ändert zuerst die Zeile dort.

Geprüft wird (befunde(), aufgerufen von verify.py):
  1. Jede Zeile aus MINDEST steht mit denselben Zahlen in der Tabelle der Belegdatei.
  2. Im Artikel nennen Kachel und Kopf der Anleitung zu jedem dieser Controller genau diese zwei Zahlen.
  3. Auf allen Seiten und in llms.txt: Steht in einem Satz, einem Listenpunkt oder einer Tabellenzeile „Android 12" oder „iOS 14.5", gehört die Zahl zu dem
     Controller direkt dahinter („iOS 13 für den DualShock 4", „Android 10 (DualShock 4)"), sonst zum letzten davor, sonst zum ersten danach. Titel,
     Suchtext, Bildtext und Schema zählen mit.
  4. Jede Kachel führt zu einer Überschrift, die es gibt, und jede Zeichnung findet ihre Vorlage. Ohne die bliebe das Bild leer.

Was das nicht sieht:
  * ob die Belegdatei die Quelle richtig wiedergibt, und ob ein Bild die Taste an der richtigen Stelle zeigt
  * eine Zahl in einem zweiten Satz ohne Controller („Dein Handy braucht Android 9.") und Zahlen ohne „Android" oder „iOS" direkt davor,
    zum Beispiel die 11 in „Android 12 oder 11"
  * zwei Controller mit einer Zahl („DualSense und DualShock 4 ab Android 10"): Geprüft wird nur der letzte
  * andere Namen, zum Beispiel „das Pad der PS5"
  Falsch schlägt es an, wenn die Zahl nichts mit dem Koppeln zu tun hat („Mit dem DualSense läuft das Spiel ab iOS 16"). Dann zwei Sätze daraus machen.
  * Xbox-Controller: Für sie kennen wir keine belegte Mindestversion"""
import glob
import html
import os
import re

ARTIKEL = 'blog/controller-mit-handy-verbinden/index.html'
BELEG = 'brain/03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md'
# Abschnitt im Artikel: (Name in der Belegdatei, Android ab, iOS ab)
MINDEST = {
    'ps5': ('DualSense (PS5)', '12', '14.5'),
    'ps4': ('DualShock 4 (PS4)', '10', '13'),
    'switch-pro': ('Switch Pro Controller', '10', '16'),
    'joy-con': ('Joy-Con', '10', '16'),
}
# Wie die Controller auf der Seite heißen. None: Für den gibt es keine belegte Zahl, was dahinter steht, wird nicht geprüft.
_NAMEN = (
    (r'Switch[- ]2[- ]Pro(?:[- ]Controller)?|Joy[- ]?Con[- ]2|Xbox[\w-]*|PS3[\w-]*|DualShock 3|Backbone[\w -]*|Kishi[\w -]*', None),
    (r'Dual[- ]?Sense(?: Edge)?|(?:PS-?|PlayStation[- ])5[- ](?:Controller|Gamepad|Pad)\w*|Controller (?:von )?(?:der|deiner|einer|zur) (?:PS|PlayStation )5', 'ps5'),
    (r'Dual[- ]?Shock[- ]?4|(?:PS-?|PlayStation[- ])4[- ](?:Controller|Gamepad|Pad)\w*|Controller (?:von )?(?:der|deiner|einer|zur) (?:PS|PlayStation )4', 'ps4'),
    (r'Joy[- ]?Con\w*', 'joy-con'),
    (r'(?:Switch[- ]|Nintendo )?Pro[- ]Controller\w*|Switch[- ]Pro\b', 'switch-pro'),
)
_NAME = re.compile('(?i)' + '|'.join(f'(?P<n{i}>{m})' for i, (m, _) in enumerate(_NAMEN)))
_ZAHL = re.compile(r'\b(?P<system>Android|i(?:Pad)?OS)(?:[ -]Version)?[\s(]*(?:(?:ab|mindestens)\s+)?(?:Version\s+|v\.?\s?|[≥>]=?\s*)?(?P<zahl>\d{1,2}(?:\.\d+)*)(?!\w)')
# „iOS 13 für den DualShock 4" und „Android 10 (DualShock 4)": Der Name gehört zur Zahl davor
_DAHINTER = re.compile(r'\+?\s*(?:(?:und|oder) neuer\s+)?(?:für\s+(?:den|die|deinen|einen)?\s*|(\())\s*')
_STUECK = re.compile(r'</?(?:p|li|tr|h[1-6]|div|dt|dd|summary|figcaption|title|ul|ol|table|details|a)\b[^>]*>|\n\s*\n')
_SATZ = re.compile(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ„])')


def _glatt(s):
    return re.sub(r'[ \t\r\n\u00a0\u202f]+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def _saetze(seite):
    """Alles, was Menschen oder Suchmaschinen lesen, in Sätzen."""
    kopf = re.findall(r'<meta\b[^>]*\bcontent="([^"]*)"', seite) + re.findall(r'\b(?:alt|title|aria-label)="([^"]*)"', seite)
    kopf += re.findall(r'"(?:text|name|headline|description)":\s*"((?:[^"\\]|\\.)*)"', seite)
    rumpf = re.sub(r'<!--.*?-->|<(script|style)\b.*?</\1>', ' ', seite, flags=re.S)
    for stueck in kopf + _STUECK.split(rumpf):
        yield from _SATZ.split(_glatt(stueck))


def satz_fehler(satz):
    """Die Zahlen eines Satzes, die nicht zum Controller davor gehören."""
    namen = [(m.start(), m.end(), _NAMEN[int(m.lastgroup[1:])][1]) for m in _NAME.finditer(satz)]
    if not namen:
        return
    for z in _ZAHL.finditer(satz):
        davor = [n for n in namen if n[1] <= z.start()]
        dahinter = _DAHINTER.match(satz, z.end())
        direkt = [n for n in namen if dahinter and n[0] == dahinter.end() and (not dahinter[1] or satz[n[1]:n[1] + 1] == ')')]
        abschnitt = (direkt or davor[-1:] or namen)[0][2]
        if abschnitt is None:
            continue
        name, android, ios = MINDEST[abschnitt]
        soll = android if z['system'] == 'Android' else ios
        if re.sub(r'(?:\.0)+$', '', z['zahl']) != soll:
            yield f'{name} läuft laut Beleg ab {z["system"]} {soll}, dort steht {z["zahl"]}: „{satz[:120]}"'


def seiten_fehler(datei, seite):
    return sorted({f'{datei}: {b}' for satz in _saetze(seite) for b in satz_fehler(satz)})


def beleg_fehler(text):
    zeilen = {}
    for z in text.splitlines():
        zellen = [x.strip() for x in z.strip().strip('|').split('|')]
        if z.startswith('|') and len(zellen) == 4:
            zeilen[zellen[0]] = zellen[1:3]
    return [f'{BELEG}: Zeile „{name}" fehlt oder nennt andere Zahlen als scripts/konsolen.py ({android}, {ios})'
            for name, android, ios in MINDEST.values() if zeilen.get(name) != [android, ios]]


def artikel_fehler(seite):
    ids = re.findall(r'(?<![\w-])id="([^"]+)"', seite)
    m = re.search(r'<ul class="kx-wahl">(.*?)</ul>', seite, re.S)
    kacheln = dict(re.findall(r'<a href="#([^"]+)">(.*?)</a>', m.group(1), re.S)) if m else {}
    if not kacheln:
        yield f'{ARTIKEL}: Die Kacheln „Welchen Controller hast du?" fehlen'
    for ziel in kacheln:
        if ids.count(ziel) != 1:
            yield f'{ARTIKEL}: Die Kachel führt zu #{ziel}, das gibt es {ids.count(ziel)}-mal'
    for vorlage in sorted(set(re.findall(r'<use\b[^>]*\bhref="#([^"]+)"', seite))):
        if ids.count(vorlage) != 1:
            yield f'{ARTIKEL}: Die Zeichnung #{vorlage} gibt es {ids.count(vorlage)}-mal, das Bild bleibt leer oder zeigt das falsche'
    for abschnitt, (name, android, ios) in MINDEST.items():
        kopf = re.search(rf'<h2 id="{abschnitt}">.*?<ul class="kx-was">(.*?)</ul>', seite, re.S)
        for wo, stueck in (('Kachel', kacheln.get(abschnitt)), ('Kopf der Anleitung', kopf and kopf.group(1))):
            ist = [(z['system'], z['zahl']) for z in _ZAHL.finditer(_glatt(stueck or ''))]
            if ist != [('Android', android), ('iOS', ios)]:
                yield f'{ARTIKEL}: {wo} zu {name} nennt {ist or "keine Version"}, belegt sind Android {android} und iOS {ios}'


# Sätze, an denen das Gate gemessen ist: (Satz, Zahl der Befunde)
FAELLE = (
    ('Der DualSense läuft ab Android 12 und ab iOS 14.5.', 0), ('Der DualSense läuft ab Android 10.', 1),
    ('DualSense ab Android 12, DualShock 4 ab Android 10, Joy-Con ab iOS 16.', 0), ('DualSense ab Android 10, DualShock 4 ab Android 12.', 2),
    ('Unter Android geht es seit Version 5.5 mit DualSense (ab Android 12), DualShock 4 (ab Android 10) und Xbox-Controllern (ab Android 9).', 0),
    ('Für den DualShock 4 nennt Sony iPhones ab iOS 13 und Android ab Version 10.', 0), ('Für den DualShock 4 nennt Sony Android ab Version 9.', 1),
    ('Ab Android 10 koppelst du den Switch Pro Controller.', 0), ('Ab Android 12 koppelst du den Switch Pro Controller.', 1),
    ('Der Switch 2 Pro Controller geht auch mit Android 14 nicht.', 0), ('Xbox Cloud Gaming öffnest du ab iOS 14.4 im Browser.', 0),
    ('Joy-Con brauchen iOS 15.', 1), ('Dein iPhone braucht mindestens iOS 16.', 0),
    # 23.12.2026, frische Sätze: Doppelpunkt, Klammer, andere Namen, Name hinter der Zahl
    ('DualSense: Android 11, iOS 14.5', 1), ('Mindestens Android 11: So koppelst du den DualSense.', 1), ('Android (ab 11) und iOS (ab 14.5) reichen dem DualSense.', 1),
    ('Der Controller deiner PS5 geht ab Android 10.', 1), ('Switch Pro: ab iOS 15', 1), ('Der DualSense braucht Android 12.0 oder neuer.', 0),
    ('iOS 14.5 für den DualSense, iOS 13 für den DualShock 4.', 0), ('iOS 13 für den DualSense, iOS 13 für den DualShock 4.', 1),
    ('Ab Android 10 (DualShock 4) oder Android 12 (DualSense).', 0), ('Ab Android 12 (DualShock 4) oder Android 12 (DualSense).', 1),
    # Sätze des Prüfers, die durchkamen
    ('DualSense ab Android v11.', 1), ('DualSense: Android ≥ 11.', 1), ('Der PS-5-Controller läuft ab Android 11.', 1), ('Dual Sense ab Android 11.', 1),
    ('DualShock4 ab Android 8.', 1), ('Dual Sense ab Android v12.', 0), ('Joy Con ab Android 9.', 1),
    ('DualShock 4 ab Android 10 (DualSense ab Android 12).', 0), ('Unter Android seit Version 5.5: DualSense ab Android 12.', 0), ('PS Remote Play holt Spiele deiner PS5 ab Android 10 aufs Handy.', 0),
)


def befunde(wurzel='.'):
    for satz, soll in FAELLE:
        ist = len(list(satz_fehler(satz)))
        if ist != soll:
            yield f'scripts/konsolen.py: Falltabelle, „{satz}" ergibt {ist} statt {soll} Befunde'
    for datei, pruefe in ((BELEG, beleg_fehler), (ARTIKEL, artikel_fehler)):
        pfad = os.path.join(wurzel, datei)
        if not os.path.exists(pfad):
            yield f'{datei} fehlt'
            continue
        with open(pfad, encoding='utf-8') as f:
            yield from pruefe(f.read())
    for pfad in sorted(glob.glob(os.path.join(wurzel, '**', '*.html'), recursive=True)) + [os.path.join(wurzel, 'llms.txt')]:
        datei = os.path.relpath(pfad, wurzel)
        if datei.split(os.sep)[0] in ('SPC-Gaming-Visuals', 'brain', '.git') or not os.path.exists(pfad):
            continue
        with open(pfad, encoding='utf-8', errors='replace') as f:
            yield from seiten_fehler(datei, f.read())


if __name__ == '__main__':
    import sys
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    liste = list(befunde())
    print('\n'.join(liste) or 'Konsolen-Controller: alles belegt')
    sys.exit(1 if liste else 0)

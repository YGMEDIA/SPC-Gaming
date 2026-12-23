#!/usr/bin/env python3
"""Was wir über Stick-Drift sagen dürfen: Ein Stick mit Magnet beugt vor. Dass er nie driftet, belegt niemand.

Beleg: brain/03-research/raw/messwerte/2026-12-23-stick-drift-hall-tmr.md. Bis zum 23.12.2026 standen
auf 50 Seiten 149 Sätze, die mehr versprachen: „driftfrei", „verhindert Drift dauerhaft". Der Kontakt, der sich abreibt, fehlt dort wirklich. Feder,
Kunststoff und Schmutz bleiben, und zu einem Hall-Modell aus unserer Auswahl gibt es eine Käuferklage über Drift.

Geprüft wird (befunde(), aufgerufen von verify.py) jeder Satz auf jeder Seite, dazu Titel, Beschreibung, Bildtexte, Schema und
llms.txt. Gemeldet wird ein Satz, wenn ein Wort mit „drift" und im selben Teilsatz etwas Absolutes steht (ABSOLUT: nie, nicht, kein,
ohne, dauerhaft, Schluss, schließt aus …) oder wenn VERSPRECHEN passt. Erlaubt sind drei Dinge:
  * eine Frage („Verhindert Hall wirklich Drift?")
  * eine ehrliche Verneinung („Ganz ausgeschlossen ist Drift nicht"), die Formen stehen in EHRLICH und werden vorher herausgenommen
  * ein Satz, der das Versprechen jemand anderem zuschreibt: „laut Razer", „angeblich", oder ein Sprecher mit einem Verb des Sagens.
    „Hall-Sticks versprechen Spielen ohne Drift" zählt nicht dazu, ein Stick ist kein Sprecher.
Im Zweifel meldet es zu viel. Dann den Satz umstellen, oder die ehrliche Form in EHRLICH und in FAELLE eintragen.

Hat ein Controller laut products.json weder Hall- noch TMR-Sticks, darf auf seiner eigenen Seite auch kein Satz behaupten, dass sie es hätten oder dass sie vor Drift
schützen (ohne_magnet()). Erlaubt sind dort eine Frage, eine Verneinung und ein Satz, der ein anderes Modell nennt. Der Kishi Ultra hat Hall-Sensoren,
aber nur in den Triggern.

Was das nicht sieht:
  * Umschreibungen ohne das Wort Drift („hält ewig", „bleibt immer in der Mitte"). Gelesen werden dazu nur Verschleiß, Abnutzung und Abrieb
  * Redensarten, die nicht in ABSOLUT stehen („Tschüss, Stick-Drift", „Damit ist Stick-Drift vom Tisch")
  * ein Versprechen, das der Text einer Quelle zuschreibt, die es gar nicht gibt
  * ob ein Modell wirklich Hall-Sticks hat, wenn der Satz auf einer anderen Seite steht als auf seiner eigenen
  * ob eine Antwort auf eine Frage stimmt, wenn sie den Drift nicht noch einmal nennt („Ja, dauerhaft.")
  * ein Versprechen, das den Drift nur „er" nennt oder im selben Satz steht wie die Aussage eines Händlers

Aufruf: python3 scripts/stickdrift.py     druckt Befunde, Exit 1 bei Fehlern"""
import glob
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from produktdaten import spec, text as feld          # noqa: E402

_DRIFT = r'[\w-]*drift[\w-]*'
_STAMM = 'verhinder|vermeide|vermied|stopp|beseitig|eliminier|beheb|behob|besieg|verbann|unterbind|unterbunden'
_VERB = r'(?:' + _STAMM + r')\w*'
# Gilt über Kommas hinweg: „Hall verhindert, dass die Sticks driften"
VERSPRECHEN = re.compile(
    r'(?i)drift-?(?:frei|los|sicher|resistent|fest)|\bdrift frei'
    r'|\b' + _VERB + r'\b[^.!?]{0,60}?' + _DRIFT + r'|' + _DRIFT + r'[^.!?]{0,40}?\b' + _VERB +
    r'|\bverschlei(?:ß|ss)-?(?:frei|los)|\b(?:abnutzungs|abrieb)-?(?:frei|los)|\bnutz\w*\s+sich\s+(?:\w+\s+)?(?:nicht|nie|niemals)\s+ab\b'
    r'|\b(?:ohne|kein\w*|null|nie|niemals)\s+(?:\w+e[nrsm]?\s+)?(?:verschlei(?:ß|ss)\w*|abnutzung|abrieb)\b'
    r'|\bverschlei(?:ß|ss)en\s+(?:\w+\s+)?(?:nicht|nie|niemals)\b')
# Zählt nur zusammen mit einem Drift-Wort im selben Teilsatz
ABSOLUT = re.compile(
    r'(?i)\b(?:nie|niemals|nicht|nichts|kein\w*|null|zero|dauerhaft\w*|endgültig\w*|lebenslang\w*|jahrelang\w*|für immer|immun(?:e[nmrs]?)?|gefeit|geschützt(?:e[nmrs]?)?|resistent(?:e[nms]?)?'
    r'|unempfindlich|unanfällig\w*|unmöglich|ausgeschlossen|erledigt|vorbei|passé|ad[eé]|adieu|Schluss|Vergangenheit|Geschichte|von gestern|war gestern|war einmal|\w*-?Problem los|garantiert\w*'
    r'|(?:das|ein) Ende|frei von|sicher vor|ausschließ\w*)\b|\b0\s?%|\bvor ' + _DRIFT + r' (?:\w+ )?sicher\b'
    r'|\bschließ\w*\b[^.!?]*\baus\b|\b(?:ge)?lös(?:en|t|te|ung)\b(?![^.!?]*\baus\b)|\bbleib\w*\b[^.!?]*\baus\b'
    r'|\bohne\s+(?:(?:de[nrm]|das|ein\w*|\w+e[nrsm]?)\s+){0,3}' + _DRIFT)
_KEIN_UND = r'(?:(?!\b(?:und|aber|sondern|so)\b)[^.,;:!?])'
# Ein Vergleich im selben Teilsatz: „Vor Drift schützt kein Stick ganz" ist ehrlich, „… kein Stick unter 50 € besser" ist Werbung. Ein Einschub zählt mit
_VERGLEICH = (r'[^.,;:!?–—]*(?:[,–—][^.,;:!?–—]*[,–—][^.,;:!?–—]*)?\b(?:so|wie|als|besser|sicherer|zuverlässiger|wirksamer|effektiver|stärker|länger'
              r'|(?:ähnlich|gleich|genauso|ebenso|vergleichbar)\s+gut|(?:vergleichbar|ähnlich|zweit|weiter)e[nrsm]?)\b')
# Ehrliche Sätze, die ein absolutes Wort enthalten. Was hier passt, wird vor der Prüfung herausgenommen, der Rest des Satzes bleibt. Vor „und"
# und „so" ist Schluss: Dahinter kann das Versprechen stehen („Vom Drift berichtet niemand und die Sticks sind driftfrei")
EHRLICH = re.compile(
    r'(?i)^dass\b[^.!?]*\b(?:belegt|beweist|garantiert|verspricht|zeigt)\s+(?:niemand|keiner|nichts)\b'
    r'|\b(?:wenn|falls|solange|sobald|ob)\b(?:(?!drift-?(?:frei|los|sicher|resistent))[^.,;:!?])*|\banti-?\s?drift[\w-]*'
    r'|\b(?:' + _STAMM + r'|heil|hilf|lös|schließ|schütz)\w*\b' + _KEIN_UND + r'{0,50}?\bnicht\b(?!\s+nur\b)(?:\s+(?:ganz|völlig|immer|dauerhaft|vollständig|aus))*'
    r'|\b(?:nicht|nie|niemals)\s+(?:(?:ganz|völlig|gänzlich|wirklich|sicher|immer|dauerhaft|automatisch)\s+)*(?:zu\s+)?(?:ausgeschlossen|auszuschließen'
    r'|ausschließen|unmöglich|verhinder\w*|vermeiden|beheben|behoben|beseitigen|garantiert|ohne\s+\w+|\w*-?(?:frei|los|sicher|resistent)|immun|unanfällig|gefeit|geschützt|(?:vor|gegen)\s+' + _DRIFT + r'\s+(?:sicher|immun|gefeit|geschützt))\b'
    r'|\bausgeschlossen\s+(?:ist|sind|wäre)\b' + _KEIN_UND + r'{0,40}?\bnicht\b(?!\s+nur\b)'
    r'|\b(?:keine?|nicht)\b' + _KEIN_UND + r'{0,30}\bGarantie(?:n|fall(?!\s+mehr\b))?\b|(?<!mit )\bGarantien?\b' + _KEIN_UND + r'{0,80}\b(?:nicht|kein\w*|niemand)\b'
    r'|\bnicht\s+(?:nur|immer|sofort|gleich|jede\w*|alle\w*|unbedingt|zwingend|automatisch|das einzige|der einzige)\b'
    r'|\bnichts\b[^.,;:!?]*\bzu tun\b|\bschützt\s+(?:nichts|niemand|kein\w*(?!\s+ander))\b(?!' + _VERGLEICH + r')|\bhilf\w*\s+(?:nichts|kein\w*)\b' + _KEIN_UND + r'*(?:\bund\s+(?:auch\s+)?kein\w*\s+(?!\w*drift)[\w-]+)?|\b(?:kein\w*|ohne)\s+(?:\w+e[nrsm]?\s+)?drift-?schutz\w*'
    r'|\bkein\w*\s+(?!ander)(?:[\w-]+\s+)?[\w-]*(?:stick|controller|gamepad|modell|sensor|technik|hersteller)\w*\b' + _KEIN_UND + r'*?(?:sicher|immun|unanfällig|gefeit|geschützt|resistent|driftfrei|frei von|ohne [\w-]*drift\w*)\b'
    r'|\bkein\w*\s+(?:[\w-]+\s+)?(?:klage|beschwerde|hinweis|bericht|rezension|stimme)\w*\b' + _KEIN_UND + r'*?' + _DRIFT +
    r'|\b(?:vo[nm]|über|zum?)\s+' + _DRIFT + r'\s+(?:berichtet|schreibt|klagt)\b' + _KEIN_UND + r'*'
    r'|\b(?:beheb|behebt)\w*\b[^.,;:!?]{0,40}\b(?:manchmal|vielleicht|vorübergehend|eine Weile|nur kurz)\b')
_SPRECHER = (r'(?:Hersteller|Händler|Anbieter|Marke|Angebot|Listing|Produktseite|Werbung|Verpackung|Rezension|Käufer)\w*'
             r'|Razer|GameSir|8BitDo|Backbone|abxylute|EasySMX|Scuf|Mars Gaming|GuliKit|iFixit|PC Games|Gameswelt|Asus|Turtle Beach|Trust|ShanWan|HELLCOOL|VITURE')
_ZITAT = re.compile(r'(?i)\blaut\s+[\w-]+|\bangeblich\b|\b(?:' + _SPRECHER + r')\b[^.!?]*\b(?:verspr[ia]ch\w*|w[ia]rb\w*|werben|behaupte\w*|nennt|nennen|schreib\w*|sagt|sagen)\b'
                    r'|\b(?:verspr[ia]ch\w*|w[ia]rbt|werben|behaupte\w*|nennt|nennen|schreib\w*|sagt|sagen)\s+(?:der\s+|die\s+|das\s+)?(?:' + _SPRECHER + r')\b')
_GRENZE = re.compile(r'</?(?:p|li|ul|ol|div|h[1-6]|t[dhr]|table|thead|tbody|summary|details|figure|figcaption|d[dlt]|section|article|main|nav|header|'
                     r'footer|button|option|label|br|strong)\b[^>]*>')


def _schema(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from _schema(v)
    elif isinstance(x, list):
        for v in x:
            yield from _schema(v)
    elif isinstance(x, str):
        yield x


def saetze(seite):
    """Alles, was jemand liest oder eine Suchmaschine übernimmt, in Sätzen. Eine Frage behält ihr Fragezeichen."""
    stuecke = re.findall(r'<title>(.*?)</title>', seite, re.S)
    stuecke += re.findall(r'\b(?:content|alt|title|aria-label)="([^"]*)"', seite)
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', seite, re.S):
        try:
            stuecke += list(_schema(json.loads(block)))
        except ValueError:
            stuecke.append(block)
    rest = re.sub(r'<!--.*?-->|<(script|style|svg)\b.*?</\1>', ' ', seite, flags=re.S)
    # <strong> grenzt nur ab, wenn es einen eigenen Satz enthält; sonst gehört das Wort in den Satz drumherum
    rest = re.sub(r'</?strong\b[^>]*>', '', rest)
    stuecke += _GRENZE.sub('\n', rest).split('\n')
    for s in stuecke:
        text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
        text = re.sub(r'[\u2010\u2011]', '-', re.sub(r'[\u00ad\u200b-\u200d\u2060]', '', text))
        yield from (x for x in re.split(r'(?<=[.!?])\s+', text) if x)


def verspricht(satz):
    """True, wenn der Satz mehr zusagt als „beugt vor\". Die Zeichensetzung trennt Teilsätze, ABSOLUT muss neben dem Drift stehen."""
    if satz.endswith('?') or _ZITAT.search(satz):
        return False
    rest = EHRLICH.sub(' ', satz)
    return bool(VERSPRECHEN.search(rest) or any(re.search(_DRIFT, t, re.I) and ABSOLUT.search(t) for t in re.split(r'[,;:–—()]', rest)))


def seiten_fehler(datei, seite):
    return [f'{datei} verspricht Sticks ohne Drift, belegt ist nur „beugt vor": „{satz[:150]}"'
            for satz in dict.fromkeys(saetze(seite)) if verspricht(satz)]


SCHUTZ = re.compile(r'(?i)\b(?:(?:vor)?(?:ge)?beug|(?:ge)?schütz|bewahr|hilf|helf|verringer|reduzier|minder|senk|spar)\w*|\b(?:gegen|vor|weniger|selten\w*|kaum|sicher\w*)\b|\w*schutz\b')
_MAGNET = re.compile(r'\bHall\b|\bTMR\b|\b[Mm]agnet')
_NEIN = re.compile(r'(?i)\b(?:nicht|kein\w*|ohne|nie|niemals|fehl\w*|weder|nur|statt)\b')
_WUNSCH = re.compile(r'(?:Suchst|Willst|Brauchst|Möchtest) du\b|Wer\b|Wenn\b|Falls\b')
# Diese Blöcke handeln von anderen Modellen
_ANDERE = re.compile(r'<!-- (ARTIKELKARTEN:\w+|AEHNLICHE|DUELLE|HUBLINKS|GUENSTIGER):START.*?<!-- \1:END', re.S)


def ohne_magnet(datei, seite, andere):
    """Die Seite eines Controllers ohne Hall- und TMR-Sticks. `andere`: Namen der übrigen Modelle, ein Satz über eins davon ist hier erlaubt."""
    aus, vorher = [], ''
    for satz in saetze(_ANDERE.sub(' ', seite)):
        satz, vorher = (vorher + ' ' + satz if vorher.endswith(' (ca.') or vorher.endswith(' ca.') else satz), satz
        if satz.endswith('?') or _NEIN.search(satz) or _WUNSCH.match(satz) or any(name in satz for name in andere):
            continue
        if re.search(_DRIFT, satz, re.I) and SCHUTZ.search(satz):
            aus.append(f'{datei}: Die Sticks haben laut products.json weder Hall noch TMR, der Satz verspricht trotzdem Schutz vor Drift: „{satz[:150]}"')
        elif _MAGNET.search(satz) and re.search(r'(?i)stick', satz):
            aus.append(f'{datei}: Die Sticks haben laut products.json weder Hall noch TMR, der Satz sagt etwas anderes: „{satz[:150]}"')
    return list(dict.fromkeys(aus))


FAELLE_OHNE_MAGNET = (
    ('<p>Gegen Stick-Drift schützen ihn die Hall-Sensoren in den Triggern.</p>', 1), ('<p>Die Hall-Trigger beugen Stick-Drift vor.</p>', 1),
    ('<li>Hall-Sensoren in den Triggern: gut gegen Drift</li>', 1), ('<p>Damit driften die Sticks seltener.</p>', 1), ('<p>Der Drift-Schutz überzeugt.</p>', 1),
    ('<p>Die Sticks arbeiten mit Hall-Sensoren.</p>', 1), ('<li>✓ Hall-Effect-Sticks</li>', 1), ('<p>In den Sticks stecken TMR-Sensoren.</p>', 1), ('<p>Er hat Sticks mit Magnet.</p>', 1),
    ('<p>Der Drift-Schutz gilt nicht für die Sticks.</p>', 0), ('<p>Nur die Trigger arbeiten mit Hall, die Sticks sind TPSiV.</p>', 0),
    ('<p>Die Hall-Sticks des G8 Galileo beugen Drift vor.</p>', 0), ('<p>Der G8 Galileo (ca. 68 €) hat dazu Hall-Effect-Sticks.</p>', 0),
    ('<p>Hat er Hall-Sticks?</p>', 0), ('<p>Suchst du Sticks mit Magnetsensoren, schau dir diese drei an.</p>', 0), ('<p>Zu Drift schreibt Macwelt etwas.</p>', 0),
    ('<!-- ARTIKELKARTEN:kaufen:START (x) --><p>Auch er hat Hall-Sticks.</p><!-- ARTIKELKARTEN:kaufen:ENDE -->', 0),
)

FAELLE = (
    ('<p>Die Sticks sind driftfrei.</p>', 1), ('<p>Hall-Sticks driften nicht.</p>', 1), ('<p>Hall-Sticks driften praktisch nie.</p>', 1),
    ('<p>Hall-Effect verhindert <strong>Stick-Drift</strong> dauerhaft.</p>', 1), ('<p>Drift ist damit kein Thema mehr.</p>', 1),
    ('<p>Mit Magnet gibt es keinen Stick-Drift.</p>', 1), ('<p>Drift wird dadurch verhindert.</p>', 1), ('<p>Die Sticks arbeiten verschleißfrei.</p>', 1),
    ('<p>Hall-Sticks nutzen sich nicht ab.</p>', 1), ('<p>Damit ist Stick-Drift Geschichte.</p>', 1), ('<p>Hall-Sticks sind immun gegen Drift.</p>', 1),
    ('<li>Schluss mit Stick-Drift</li>', 1), ('<meta name="description" content="Beide Techniken verhindern Drift.">', 1),
    ('<script type="application/ld+json">{"text": "Ohne Abrieb entsteht kein Drift."}</script>', 1),
    ('<p>Hall-Sticks beugen Stick-Drift vor.</p>', 0), ('<p>Ganz ausgeschlossen ist Drift nicht.</p>', 0),
    ('<summary>Verhindert Hall-Effect wirklich Stick-Drift?</summary>', 0), ('<p>Der Hersteller verspricht Sticks ohne Drift.</p>', 0),
    ('<p>Von Drift berichtet keine der Rezensionen.</p>', 0), ('<p>Das überdeckt leichten Drift, es heilt ihn nicht.</p>', 0), ('<p>Sie driften seltener.</p>', 0),
    # 23.12.2026, Prüflauf: Diese Formen kamen durch, obwohl das Wort Drift darin steht
    ('<p>Nie wieder Stick-Drift.</p>', 1), ('<p>Stick-Drift ist bei Hall-Sticks kein Thema.</p>', 1), ('<p>Spiel ohne nervigen Stick-Drift.</p>', 1),
    ('<p>Hall-Sticks driften auch nach Jahren nicht.</p>', 1), ('<p>Der Magnet schließt Stick-Drift aus.</p>', 1), ('<p>Hier driftet nichts.</p>', 1),
    ('<p>Kein Joystick-Drift.</p>', 1), ('<li>driftsichere Hall-Sticks</li>', 1), ('<p>Das Drift-Problem ist damit gelöst.</p>', 1),
    ('<p>Hall-Sticks versprechen präzises Spielen ohne Stick-Drift.</p>', 1), ('<p>Wenn du driftfreie Sticks willst, nimm Hall.</p>', 1),
    ('<p>Hall verhindert, dass die Sticks irgendwann driften.</p>', 1), ('<p>Sticks: drift<b>frei</b></p>', 1), ('<p>Kein Verschleiß an den Sticks.</p>', 1),
    # … und diese ehrlichen Sätze waren rot
    ('<p>Laut Razer sind die Sticks ohne Drift.</p>', 0), ('<p>GameSir nennt die Sticks driftfrei.</p>', 0), ('<p>Auch Hall-Sticks verhindern Stick-Drift nicht völlig.</p>', 0),
    ('<p>Drift lässt sich nie ganz ausschließen.</p>', 0), ('<p>Kein Stick ist vor Drift ganz sicher.</p>', 0), ('<p>Hall-Sticks sind nicht driftfrei.</p>', 0),
    ('<p>Hall-Sticks beugen Stick-Drift vor, Bluetooth hat er nicht.</p>', 0), ('<p>Gegen Drift hilft kein Update.</p>', 0), ('<p>Ohne Magnet driften Sticks früher.</p>', 0),
    ('<p>Hall-Sticks sind resistent gegen Stick-Drift.</p>', 1), ('<p>Kein Stick ist resistent gegen Drift.</p>', 0), ('<p>Zum Drift schreibt keine Rezension etwas.</p>', 0),
    ('<p>Kein anderer Stick ist resistent gegen Drift.</p>', 1), ('<p>Kein Stick ist so driftfrei wie dieser.</p>', 1), ('<p>Gegen Drift resistente Sticks.</p>', 1),
    ('<p>Vom Drift berichtet niemand und die Sticks sind driftfrei.</p>', 1), ('<p>Hall verhindert nicht nur Stick-Drift.</p>', 1), ('<p>Mit Garantie driften Hall-Sticks nicht.</p>', 1),
    ('<p>TMR-Sticks sind unanfällig für Drift.</p>', 1), ('<p>Drift war einmal.</p>', 1), ('<p>Damit bist du das Drift-Problem los.</p>', 1), ('<p>Vor Drift schützt kein anderer Stick so gut.</p>', 1),
    ('<p>Vor Drift schützt kein Stick so gut wie dieser.</p>', 1), ('<p>Vor Drift schützt nichts besser als Hall.</p>', 1), ('<p>Vor Drift schützt kein Controller in dieser Preisklasse besser.</p>', 1), ('<p>Vor Drift schützt kein Controller unter 50 € besser.</p>', 1), ('<p>Vor Drift schützt kein Stick, den wir kennen, wirksamer.</p>', 1),
    ('<p>Vor Drift schützt kein Stick wie dieser.</p>', 1), ('<p>Vor Drift schützt kein Stick ganz, Hall-Sticks halten aber besser durch.</p>', 0), ('<p>Kein Garantiefall mehr wegen Drift.</p>', 1),
    ('<p>Vor Drift schützt kein Stick zu hundert Prozent.</p>', 0), ('<p>Hall-Sticks sind nicht unanfällig für Drift.</p>', 0), ('<p>Stick-Drift ist kein Garantiefall, wenn der Controller gefallen ist.</p>', 0),
    ('<p>Gegen Drift hilft kein Update und auch kein Neustart.</p>', 0), ('<p>Hall-Sticks sind resistenter gegen Drift als normale.</p>', 0), ('<p>Eine Garantie auf Sticks ohne Drift gibt niemand.</p>', 0),
    ('<p>Schmutz löst Stick-Drift aus.</p>', 0), ('<p>Wenn der Stick nicht driftet, brauchst du nichts zu tun.</p>', 0),
)


def befunde(wurzel='.'):
    aus = [f'Falltabelle: „{f}" ergibt {len(seiten_fehler("x", f))} statt {n}. Die Regeln in stickdrift.py lesen nicht mehr richtig'
           for f, n in FAELLE if len(seiten_fehler('x', f)) != n]
    aus += [f'Falltabelle: „{f}" ergibt {len(ohne_magnet("x", f, ("G8 Galileo",)))} statt {n}. Die Regel für Controller ohne Magnet-Sticks liest nicht mehr richtig'
            for f, n in FAELLE_OHNE_MAGNET if len(ohne_magnet('x', f, ('G8 Galileo',))) != n]
    dateien = [d for d in sorted(glob.glob('**/*.html', root_dir=wurzel, recursive=True)) if not d.startswith(('brain/', 'SPC-Gaming-Visuals/'))]
    if not dateien:
        return aus + ['Keine einzige Seite gefunden, die Sätze über Stick-Drift sind ungeprüft']
    for datei in dateien + [d for d in ('llms.txt',) if os.path.exists(os.path.join(wurzel, d))]:
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            aus += seiten_fehler(datei, f.read())
    with open(os.path.join(wurzel, 'assets/data/products.json'), encoding='utf-8') as f:
        controller = [p for p in json.load(f) if isinstance(p, dict) and feld(p, 'type') == 'controller']
    for p in controller:
        datei = feld(p, 'detail').strip('/') + '/index.html'
        if re.search(r'Hall|TMR', spec(p, 'Sticks') or '') or not os.path.exists(os.path.join(wurzel, datei)):
            continue
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            aus += ohne_magnet(datei, f.read(), [n for n in (feld(q, 'name') for q in controller if q is not p) if n and n not in feld(p, 'name')])
    return aus


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else 'Stick-Drift: kein Satz verspricht zu viel')
    sys.exit(1 if gefunden else 0)

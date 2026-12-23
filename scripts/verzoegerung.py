#!/usr/bin/env python3
"""Messwerte zur Verzögerung von Controllern (Gamepadla): die Zahlen, die Grafik daraus und die Prüfung der Seiten.

Beleg: brain/03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md. Wer hier eine Zahl ändert, trägt dort zuerst
die Fundstelle ein.

Geprüft wird (befunde(), aufgerufen von verify.py), ab 1 immer an der fertigen Seite:
  0. Jeder Wert aus WERTE und UNSERE steht in der Belegdatei in der Zeile mit derselben Adresse, das Kabel in der Spalte „Kabel",
     Bluetooth in der Spalte „Bluetooth". ANDERER_MODUS steht dort hinter „DInput".
  1. Die Grafik im Artikel steht Zeichen für Zeichen so da, wie dieses Skript sie baut. Balken, Zahl und Name werden dazu
     noch einmal ohne die Funktionen oben zurückgelesen.
  2. Der Artikel verlinkt die Messseite jedes Controllers aus der Grafik und zählt sie richtig.
  3. Nennt ein Absatz oder eine Tabellenzeile irgendwo Millisekunden zu einem Controller, zu Bluetooth oder einem Kabel (_GERAET), nennt
     sie auch Gamepadla, NVIDIA oder sagt „gemessen", und jede Zahl vor „ms" oder „Millisekunden" steht in ERLAUBT. Zahlwörter bis
     zwanzig und die Zehner bis sechzig zählen mit, „0,015 Sekunden" auch. Wir messen nicht selbst: „Wir haben 5 ms gemessen" ist falsch.
  4. Kein Satz verspricht, dass ein Controller gar keine Verzögerung hat (OHNE). Erlaubt ist, was jemand anderes sagt (_STIMME), und
     die ehrliche Verneinung („Kein Controller reagiert ohne Verzögerung", EHRLICH).
  3 und 4 gelten auch für Titel, Suchtext, Bildtexte, Schema und llms.txt.

Was das nicht sieht:
  * ob die Belegdatei Gamepadla richtig wiedergibt, und ob eine erlaubte Zahl beim richtigen Gerät steht
  * eine Zahl ohne Einheit dahinter („12 Millisekunden, im anderen Modus 54") und Behauptungen ohne Zahl („viel langsamer")
  * bei 4 Werbung in anderen Worten („Mit Kabel ist Latenz kein Thema", „Die Latenz liegt bei null")

Aufruf:
  python3 scripts/verzoegerung.py              druckt Befunde, Exit 1 bei Fehlern
  python3 scripts/verzoegerung.py --schreiben  setzt die Grafik im Artikel neu"""
import glob
import html
import json
import os
import re
import sys

ARTIKEL = 'blog/usb-c-vs-bluetooth/index.html'
BELEG = 'brain/03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md'
SITE = 'https://gamepadla.com/'
# (Name, Seite bei Gamepadla, Kabel in ms, Bluetooth in ms). Tasten, Mittelwert, Methode Prometheus 82, Windows 11.
WERTE = (
    ('8BitDo Ultimate 2C Wireless', '8bitdo-ultimate-2c-wireless.html', 5.12, 15.16),
    ('Xbox Series Controller', 'xbox-core-controller.html', 6.50, 12.23),
    ('8BitDo Ultimate 2 Wireless', '8bitdo-ultimate-2-wireless-controller.html', 2.81, 12.02),
    ('8BitDo Pro 3', '8bitdo-pro-3.html', 5.85, 11.93),
    ('8BitDo Ultimate Bluetooth', '8bitdo-ultimate-bluetooth-controller.html', 10.11, 11.54),
    ('Mobapad Chitu 2', 'mobapad-chitu-2.html', 6.14, 9.02),
    ('DualSense (PS5)', 'sony-dualsense.html', 11.27, 5.96),
)
# Unsere Modelle, beide nur am Kabel: (Name, Seite, Kabel in ms)
UNSERE = (('GameSir G8 Galileo', 'gamesir-g8-galileo.html', 4.28), ('GameSir X5 Lite', 'gamesir-x5-lite.html', 7.00))
ANDERER_MODUS = 53.51       # 8BitDo Pro 3 per Bluetooth im Modus DInput
OBEN = 16                   # rechtes Ende der Balken in ms
ZAHLWORT = ('null', 'eins', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn')


def ganz(x):
    return str(int(x + 0.5))


def _erlaubt():
    alle = [w for _n, _s, k, b in WERTE for w in (k, b)] + [w for _n, _s, w in UNSERE] + [ANDERER_MODUS]
    unterschiede = [abs(b - k) for _n, _s, k, b in WERTE]
    return ({ganz(w) for w in alle} | {f'{w:.1f}'.replace('.', ',') for w in alle} | {ganz(u) for u in unterschiede}
            | {'17', '16,7', '1', '40', '80'})      # ein Bild bei 60 Bildern je Sekunde, Abfrage bei 1.000 Hz, NVIDIAs Grenzen


ERLAUBT = _erlaubt()


def link(seite, wort):
    return f'<a href="{SITE}{seite}" target="_blank" rel="noopener">{wort}</a>'


def grafik():
    """Je Controller zwei Balken, die Zahl steht daneben. Ohne JavaScript, ohne Bilddatei."""
    zeilen = ''.join(
        f'<li><span class="vz-name">{link(seite, name)}</span>'
        + ''.join(f'<span class="vz-balken"><small>{wort}</small><i class="vz-{k}" style="--g:{wert / OBEN:.4f}" aria-hidden="true"></i>'
                  f'<b>{ganz(wert)}&nbsp;ms</b></span>' for k, wort, wert in (('kabel', 'Kabel', kabel), ('funk', 'Bluetooth', funk)))
        + '</li>\n' for name, seite, kabel, funk in WERTE)
    return ('<figure class="vz-bild"><figcaption><strong>So lange braucht ein Tastendruck bis zum PC</strong><span>Mittelwerte in '
            'Millisekunden (ms), gerundet. Kürzer ist besser. Gemessen von Gamepadla, März 2025 bis Juni 2026</span></figcaption>\n'
            f'<ul class="vz-liste">\n{zeilen}</ul></figure>\n')


# ------------------------------------------------------------------------------------------------ Prüfung
def beleg_fehler(text):
    aus = []
    for name, seite, *werte in WERTE + UNSERE:
        zeile = next((z for z in text.splitlines() if z.startswith('|') and SITE + seite in z), '')
        felder = [f.strip() for f in zeile.split('|')[2:4]] + ['', '']      # | Name | Kabel | Bluetooth |
        fehlt = [f'{w} ({spalte})' for w, spalte, feld in zip(werte, ('Kabel', 'Bluetooth'), felder)
                 if not feld.startswith(f'{w:.2f} ('.replace('.', ','))]
        if fehlt:
            aus.append(f'{BELEG}: Zu {name} steht dort nicht {" und ".join(fehlt)} ms, scripts/verzoegerung.py rechnet aber damit')
    if f'DInput: {ANDERER_MODUS:.2f} ms'.replace('.', ',') not in text:
        aus.append(f'{BELEG}: Der Wert im Modus DInput ({ANDERER_MODUS} ms) steht dort nicht, scripts/verzoegerung.py rechnet aber damit')
    return aus


def _text(stueck):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', stueck))).replace('\xa0', ' ').strip()


def artikel_fehler(seite):
    aus = []
    bild = re.search(r'<figure class="vz-bild">.*?</figure>\n', seite, re.S)
    if not bild:
        return [f'{ARTIKEL}: Die Grafik mit den Messwerten fehlt']
    if bild.group(0) != grafik():
        aus.append(f'{ARTIKEL}: Die Grafik weicht von scripts/verzoegerung.py ab. Neu setzen: verzoegerung.py --schreiben')
    gelesen = []
    for name, rest in re.findall(r'<li><span class="vz-name">(.*?)</span>(.*?)</li>', bild.group(0), re.S):
        paar = re.findall(r'<small>(.*?)</small><i class="vz-(kabel|funk)" style="--g:([\d.]+)"[^>]*></i><b>(\d+)&nbsp;ms</b>', rest)
        gelesen.append((_text(name), [(a, k, float(g), int(z)) for a, k, g, z in paar]))
    for (name, _seite, kabel, funk), (ist_name, paar) in zip(WERTE, gelesen):
        soll = [('Kabel', 'kabel', kabel), ('Bluetooth', 'funk', funk)]
        if ist_name != name or len(paar) != 2:
            aus.append(f'{ARTIKEL}: In der Grafik steht „{ist_name}" mit {len(paar)} Balken, erwartet ist „{name}" mit zwei')
            continue
        for (wort, klasse, laenge, zahl), (w, k, wert) in zip(paar, soll):
            if (wort, klasse) != (w, k) or abs(zahl - wert) > 0.5 or abs(laenge * OBEN - wert) > 0.01:
                aus.append(f'{ARTIKEL}: {name}, {wort}: Balken {laenge * OBEN:.2f} ms, Zahl {zahl}, gemessen sind {wert} ({BELEG})')
    if len(gelesen) != len(WERTE):
        aus.append(f'{ARTIKEL}: Die Grafik zeigt {len(gelesen)} Controller, gemessen sind {len(WERTE)}')
    for name, adresse, *_ in WERTE + UNSERE:
        if f'href="{SITE}{adresse}"' not in seite:
            aus.append(f'{ARTIKEL} verlinkt die Messung zum {name} nicht ({SITE}{adresse})')
    schneller = sum(k < b for _n, _s, k, b in WERTE)
    text = _text(seite[seite.find('<main'):])
    for a, b in re.findall(r'(?i)\b(' + '|'.join(ZAHLWORT) + r') von (' + '|'.join(ZAHLWORT) + r') (?:Controllern|Fällen|Messungen)', text):
        if (ZAHLWORT.index(a.lower()), ZAHLWORT.index(b.lower())) != (schneller, len(WERTE)):
            aus.append(f'{ARTIKEL}: „{a} von {b}", es sind {ZAHLWORT[schneller]} von {ZAHLWORT[len(WERTE)]}')
    for a in re.findall(r'(?i)gemessen sind (' + '|'.join(ZAHLWORT) + r') Controller', text):
        if ZAHLWORT.index(a.lower()) != len(WERTE):
            aus.append(f'{ARTIKEL}: „Gemessen sind {a} Controller", es sind {ZAHLWORT[len(WERTE)]}')
    return aus


_ZAHL = r'\d{1,3}(?:,\d+)?'
_MS = re.compile(r'(?<![\w,.])' + _ZAHL + r'(?:\s?(?:-|–|—|/|,|bis|und|oder|statt)\s?' + _ZAHL + r'){0,3}\s?(?:ms|msec|msek|Millisekunden?|Millisek)\b')
_GERAET = re.compile(r'(?i)controller|gamepad|\w+-pad\b|bluetooth|usb|kabel|stecker|funk|tastendruck|eingabe|latenz|verzögerung|\blags?\b|reagier|dualsense|dualshock|xbox'
                     r'|gamesir|8bitdo|backbone|razer|kishi|scuf|abxylute|easysmx|shanwan|mobapad|turtle beach|\bg8\b|\bx5\b')
_WER = re.compile(r'(?i)gamepadla|nvidia|gemessen|messung')
_SELBST = re.compile(r'(?i)\bwir\b(?![^.!?]*\b(?:kein\w*|nicht)\b)[^.!?]*\bgemessen\b|\bwir (?:messen|maßen)\b(?!\s+nicht)|\bunsere[rnms]? (?:eigene[rnms]? )?mess(?:ung|wert)')
# Trennt Absätze. Eine Tabellenzeile bleibt ganz, sonst stünde „Bluetooth" ohne seine Zahl da
_GRENZE = re.compile(r'</?(?:p|li|ul|ol|div|h[1-6]|tr|table|thead|tbody|caption|summary|details|figure|figcaption|dl|blockquote|section|article|main|nav|header'
                     r'|footer|button|option|label)\b[^>]*>')
# Ein Controller ohne jede Verzögerung gibt es nicht. „ohne Funkverzögerung" ist erlaubt: Am Kabel wird nicht gefunkt.
_LAG = r'(?:(?:input|eingabe|tasten)[-\s]?)?(?:lags?|latenz(?:en)?|verzögerung(?:en)?)\b'
_FREI = r'\b(?:latenz|verzögerungs|lag)-?(?:frei|los)\w*'
OHNE = re.compile(r'(?i)\b(?:ohne|kein\w*|null|zero)[\s-]+(?:(?!gr[oö]ß|hoh|höh|läng|lang|weiter|zusätzlich|ander)\w+e[nrsm]?\s+){0,2}' + _LAG + r'|' + _FREI +
                  r'|\b' + _LAG + r'[^.,;:!?]{0,40}\b(?:(?:gleich|praktisch|quasi|nahezu) null|gibt es (?:\w+ ){0,3}nicht|entfällt|fällt weg|verschwindet|geschichte|vergangenheit|gestern|passé)\b'
                  r'|\b(?:entfällt|verschwindet)\b[^.,;:!?]{0,20}\b' + _LAG + r'|\b(?:spiel|reagier|steuer)\w*\b[^.,;:!?]{0,30}\bin echtzeit\b'
                  r'|(?<!fast )\b(?:nie(?:mals)?(?:\s+(?:wieder|mehr))?|schluss mit)\s+' + _LAG)
# Eine Verneinung endet vor „und", „aber", „sondern" und „so": „Kein Controller spielt so latenzfrei" ist ein Versprechen
_KEIN_UND = r'(?:(?!\b(?:und|aber|sondern|so)\b)[^.,;:!?])'
_KEIN_MODELL = r'\bkein\w*\s+(?!ander)(?:[\w-]+\s+)?(?:controller|gamepad|modell|gerät)\w*\b'
_OHNE_LAG = r'(?:\bohne\b' + _KEIN_UND + r'{0,30}?' + _LAG + r'|' + _FREI + r')'
EHRLICH = re.compile(r'(?i)' + _KEIN_MODELL + _KEIN_UND + r'*'
                     r'|' + _OHNE_LAG + r'(?:\s+(?:controller|gamepad|modell|gerät)\w*)?\s+(?:ist|sind|geht|gibt|läuft|reagier\w*|spiel\w*|arbeitet)\b' + _KEIN_UND +
                     r'{0,50}(?:\b(?:nicht|nie|niemals)\b(?!\s+(?:nur|bloß|allein|ausschließlich|selten|zuletzt|umsonst|mehr|wieder|zu|ohne)\b)|' + _KEIN_MODELL + r')'
                     r'|\b(?:nicht|nie)\s+(?:(?:ganz|völlig|wirklich)\s+)*' + _OHNE_LAG)
_STIMME = re.compile(r'(?i)käufer|rezension|bericht|gamestar|gamingtrend|\blaut\s+[\w-]+|\bangeblich\b'
                     r'|\b(?:hersteller|händler|angebot|marke|werbung|gamesir|razer|8bitdo|trust|scuf|abxylute|backbone)\w*\b[^.!?]*\b(?:wirbt|verspricht|nennt|schreibt|behauptet)\b')


_WORTZAHL = {w: str(n) for n, w in enumerate(ZAHLWORT) if n > 1} | {'elf': '11', 'zwölf': '12', 'dreizehn': '13', 'vierzehn': '14', 'fünfzehn': '15',
             'sechzehn': '16', 'siebzehn': '17', 'achtzehn': '18', 'neunzehn': '19', 'zwanzig': '20', 'dreißig': '30', 'vierzig': '40', 'fünfzig': '50',
             'sechzig': '60'}
_WORT_MS = re.compile(r'(?i)\b(eine[rnms]?|' + '|'.join(_WORTZAHL) + r')(?=\s+Millisekunden?\b)')


def _zahlen_statt_woerter(t):
    t = re.sub(r'\b0,(0\d{1,2})\s?Sekunden?\b', lambda m: f'{int(m.group(1).ljust(3, "0"))} Millisekunden', t)
    return _WORT_MS.sub(lambda m: _WORTZAHL.get(m.group(1).lower(), '1'), t)


def _schema(x):
    if isinstance(x, (dict, list)):
        for v in x.values() if isinstance(x, dict) else x:
            yield from _schema(v)
    elif isinstance(x, str):
        yield x


def _absaetze(seite):
    aus = _GRENZE.split(re.sub(r'<!--.*?-->|<(script|style|svg)\b.*?</\1>', ' ', seite, flags=re.S))
    aus += re.findall(r'\b(?:content|alt|title|aria-label)="([^"]*)"', seite)
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', seite, re.S):
        try:
            aus += list(_schema(json.loads(block)))
        except ValueError:
            aus.append(block)
    return [t for t in dict.fromkeys(_zahlen_statt_woerter(_text(a)) for a in aus) if t]


def seiten_fehler(datei, seite):
    aus = []
    # Die Grafik nennt Gamepadla in ihrer Unterschrift, nicht in jeder Zeile. Ausgenommen ist sie nur, wenn sie genau so dasteht
    for t in _absaetze(seite.replace(grafik(), '')):
        if _GERAET.search(t):
            zahlen = [z for m in _MS.finditer(t) for z in re.findall(_ZAHL, m.group(0))]
            if zahlen and not _WER.search(t):
                aus.append(f'{datei} nennt Millisekunden und nicht, wer sie gemessen hat: „{t[:140]}"')
            if zahlen and _SELBST.search(t):
                aus.append(f'{datei} schreibt, wir hätten gemessen. Das tun wir nicht: „{t[:140]}"')
            fremd = sorted(set(zahlen) - ERLAUBT)
            if fremd:
                aus.append(f'{datei}: {", ".join(fremd)} ms steht nicht in scripts/verzoegerung.py ({BELEG}): „{t[:140]}"')
        for satz in re.split(r'(?<=[.!?])\s+', t):
            if OHNE.search(EHRLICH.sub(' ', satz)) and not _STIMME.search(satz):
                aus.append(f'{datei} verspricht einen Controller ohne jede Verzögerung: „{satz[:140]}"')
    return aus


FAELLE = (('<p>Eine USB-C-Verbindung überträgt Eingaben in rund einer Millisekunde.</p>', 1),
          ('<meta name="description" content="Bluetooth kostet 8 Millisekunden.">', 2),
          ('<script type="application/ld+json">{"text": "Am Kabel spielst du ohne Input-Lag."}</script>', 1),
          ('<p>Gamepadla hat einen Controller gemessen, der am Kabel zwölf Millisekunden braucht.</p>', 0),
          ('<p>Bluetooth braucht 8 bis 15 Millisekunden.</p>', 2), ('<p>Gamepadla hat am Kabel 5 ms gemessen, per Bluetooth 15 ms.</p>', 0),
          ('<p>Gamepadla hat am Kabel 50 ms gemessen.</p>', 1), ('<p>Bluetooth hat 20–60 ms mehr Latenz.</p>', 2),
          ('<p>USB-C-Controller spielen praktisch ohne Input-Lag.</p>', 1), ('<p>Er hat praktisch keinen Input-Lag.</p>', 1), ('<p>Die USB-C-Variante spielt praktisch latenzfrei.</p>', 1),
          ('<p>Kabelgebunden, also ohne Funkverzögerung.</p>', 0), ('<p>Die Berichte gehen auseinander: An einem iPad lief alles ohne Verzögerung.</p>', 0),
          ('<p>Der Test dauert 20 ms.</p>', 0),
          # 23.12.2026, Prüflauf: Diese Formen kamen durch
          ('<table><tr><th>Bluetooth</th><td>20–60 ms</td></tr></table>', 2), ('<span>Bluetooth kostet 25 ms.</span>', 2), ('<p>Der GameSir G8 Galileo reagiert in 1 ms.</p>', 1),
          ('<p>Der DualSense braucht per Funk 20 ms.</p>', 2), ('<p>Bluetooth braucht 8, 10 oder 14 ms.</p>', 2), ('<p>Am Kabel haben wir 1 ms gemessen.</p>', 1),
          ('<p>Am Kabel spielst du ohne Input-Lags.</p>', 1), ('<p>Am Kabel spielst du ohne merkliche Verzögerung.</p>', 1), ('<p>Am Kabel gibt es keine Latenzen.</p>', 1),
          ('<p>Am Kabel spielst du latenz-frei.</p>', 1), ('<p>Am Kabel spielst du lagfrei.</p>', 1), ('<p>Eine Verzögerung gibt es am Kabel nicht.</p>', 1),
          ('<img alt="Controller ohne Input-Lag">', 1), ('<p>Am Kabel lief jedes Spiel ohne Input-Lag.</p>', 1),
          # … und diese ehrlichen Sätze waren rot
          ('<p>Kein Controller reagiert ohne Verzögerung.</p>', 0), ('<p>Einen latenzfreien Controller gibt es nicht.</p>', 0),
          ('<p>Der Hersteller wirbt mit „verzögerungsfrei“, einen Messwert nennt er nicht.</p>', 0),
          # 23.12.2026, zweiter Prüflauf: Werbesätze mit einer Verneinung darin
          ('<p>Latenzfrei spielst du nicht nur zu Hause.</p>', 1), ('<p>Latenzfrei spielst du nicht bloß zu Hause.</p>', 1), ('<p>Latenzfrei ist er nicht zuletzt dank USB-C.</p>', 1), ('<p>Ohne Input-Lag verpasst du nie wieder einen Treffer.</p>', 1), ('<p>Nicht ohne Grund spielst du hier latenzfrei.</p>', 1),
          ('<p>Kein Controller reagiert so verzögerungsfrei wie dieser.</p>', 1), ('<p>Kein anderer Controller ist latenzfrei.</p>', 1), ('<p>Am Kabel bemerkt man keine Verzögerung.</p>', 1),
          ('<p>Nie wieder Input-Lag.</p>', 1), ('<p>Mit USB-C ist Input-Lag Geschichte.</p>', 1), ('<p>Mit Stecker ist die Latenz praktisch null.</p>', 1),
          ('<p>Ganz ohne Verzögerung spielst du auch am Kabel nicht.</p>', 0), ('<p>Latenzfrei ist Bluetooth nie.</p>', 0))


def befunde(wurzel='.'):
    aus = [f'Falltabelle: „{f}" ergibt {len(seiten_fehler("x", f))} statt {n}. Die Regeln in verzoegerung.py lesen nicht mehr richtig'
           for f, n in FAELLE if len(seiten_fehler('x', f)) != n]
    if not os.path.exists(os.path.join(wurzel, BELEG)):
        aus.append(f'{BELEG} fehlt, die Messwerte haben keinen Beleg')
    else:
        with open(os.path.join(wurzel, BELEG), encoding='utf-8') as f:
            aus += beleg_fehler(f.read())
    if not os.path.exists(os.path.join(wurzel, ARTIKEL)):
        return aus + [f'{ARTIKEL} fehlt']
    for datei in sorted(glob.glob('**/*.html', root_dir=wurzel, recursive=True)):
        if datei.startswith(('brain/', 'SPC-Gaming-Visuals/')):
            continue
        with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
            seite = f.read()
        aus += seiten_fehler(datei, seite)
        if datei == ARTIKEL:
            aus += artikel_fehler(seite)
    if os.path.exists(os.path.join(wurzel, 'llms.txt')):
        with open(os.path.join(wurzel, 'llms.txt'), encoding='utf-8') as f:
            aus += seiten_fehler('llms.txt', ''.join(f'<p>{html.escape(z)}</p>' for z in f.read().splitlines()))
    return aus


def schreiben():
    with open(ARTIKEL, encoding='utf-8') as f:
        seite = f.read()
    neu, n = re.subn(r'<figure class="vz-bild">.*?</figure>\n', lambda _: grafik(), seite, flags=re.S)
    if n != 1:
        sys.exit(f'{ARTIKEL}: {n} Grafiken gefunden, erwartet ist eine. Nichts geschrieben')
    if neu != seite:
        with open(ARTIKEL, 'w', encoding='utf-8') as f:
            f.write(neu)
    print(f'{ARTIKEL}: Grafik {"neu gesetzt" if neu != seite else "unverändert"}')


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if sys.argv[1:] not in ([], ['--schreiben']):
        sys.exit('Aufruf: verzoegerung.py [--schreiben]')
    if sys.argv[1:]:
        schreiben()
    gefunden = befunde()
    print('\n'.join(gefunden) if gefunden else 'Verzögerung: Grafik, Quellen und Zahlen stimmen')
    sys.exit(1 if gefunden else 0)

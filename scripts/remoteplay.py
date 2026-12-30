#!/usr/bin/env python3
"""Welcher unserer Controller mit PS Remote Play läuft, für /blog/ps5-auf-dem-handy-spielen/. Aus Quellen, nicht aus eigenen Tests.

Daraus entstehen drei Bausteine, sync_remoteplay.py setzt sie in den Artikel: die Übersicht je Controller, die Balken zur Verzögerung und die Preiszeile
im Vergleich mit dem PlayStation Portal. Dazu kommen zeile() für den Kasten „Passt an" auf den Produktseiten (kompat.py) und duell() und nachteil() für die
Duelle unter /vergleich/ (gen_vergleich.py). Beleg: brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md. Wer hier etwas ändert, ändert zuerst die Zeile dort.

Geprüft wird (befunde(), aufgerufen von verify.py):
  0. WISSEN nennt jeden Controller aus products.json genau einmal, und in der Belegdatei steht zu jedem derselbe Stand. Wer hinter „laut" steht, steht
     auch in dieser Zeile, ebenso das Handy, für das der PS-Modus belegt ist („Android im PS-Modus", „Beide im PS-Modus"). „passt nicht" steht genau dort,
     wo der Controller laut products.json nicht an dieses Handy passt. Nennt der Händler die PlayStation nicht, sagt es die Notiz. Die Zahlen aus TEMPO
     und PORTAL_PREIS stehen in der Zeile zu GIGA.
  1. Die Bausteine stehen so im Artikel, wie dieses Skript sie baut. Dazu wird jeder ohne die Funktionen oben aus der fertigen Seite gelesen: Jeder
     Controller steht einmal da, mit dem belegten Stand für iPhone und Android, und was es gerade nicht regulär gibt, trägt „derzeit". Jeder Balken
     nennt die Zahlen aus der Zeile zu GIGA, und alle Balken haben denselben Maßstab. Die Preiszeile nennt den kleinsten und den größten Preis der
     Kaufkarten daneben.
  2. Das Schild einer Kaufkarte im Artikel, auch im GTA-6-Artikel unter „Für die PS5", nennt nur Handys, für die WISSEN das hergibt, und dazu, wer es sagt.
     Nennt WISSEN für iPhone und Android verschiedene Tester, steht beim Handy der richtige, auf dem Schild wie im Satz. Macht der Controller unter Android
     nicht mit, steht im Satz darunter „Android … nicht". Muss man ihn erst in den PS-Modus schalten, steht das auch dort. Die ersten Kaufknöpfe über dem
     Text (VORAB) nennen den Tester und den PS-Modus auf dem Schild und haben weiter unten eine Karte für die PS5. Nennt eine Karte in einem anderen
     Artikel nebenbei die PS5, nennt sie auch den PS-Modus. Überall gilt er nur für das Handy, für das er belegt ist. Der Abschnitt #ps-modus erklärt genau
     die Controller, die ihn brauchen, bei einem Namen, den kein anderer hat, und mit den Tasten aus der Belegzeile in dieser Reihenfolge.
  3. Auf allen Seiten und in llms.txt: Ein Satz, der PS Remote Play und einen unserer Controller nennt, sagt auch, woher das kommt („laut", „nennt",
     „schreibt", eine Quelle beim Namen). Fragen sind ausgenommen. „Jeder Controller geht mit PS Remote Play" ist immer falsch.
  4. Im Kasten „Passt an" jeder Produktseite steht die Zeile „PS5 am Handy?" genau dort, wo WISSEN etwas hergibt. Sie sagt zu iPhone und Android
     dasselbe wie WISSEN, nennt, wer es sagt, und führt zum passenden Abschnitt des Artikels. Sagt ein Satz, dass es geht, läuft oder klappt, nennt er dazu eine
     Quelle aus der Belegzeile. „Wirbt mit PS Remote Play" steht nur, wo der Händler laut Belegzeile die PlayStation nennt, eine Rezension zählt nicht. Der
     PS-Modus steht genau dort, wo ihn WISSEN nennt, und nur für das Handy, für das er belegt ist. Lässt ein Tester laut WISSEN etwas offen („nennt
     GGRecon nicht"), steht das auch auf der Seite. Der Tag, an dem wir zuletzt gesucht haben, ist der aus der Belegzeile, sonst der oben in der Datei.
  5. In der Tabelle eines Duells steht die Zeile „PS5 am Handy" genau dort, wo WISSEN zu einem der beiden etwas hergibt. Je Handy steht da das belegte
     Zeichen, der PS-Modus, wo er nötig ist, und wer es sagt, darunter jeder Vorbehalt aus der Notiz. Dafür steht jedes Stück einer Notiz in VORBEHALT oder
     in OHNE_ZEILE. Steht der Verlierer an einem Handy besser da als der Sieger, sagt es „Was gegen den Sieger spricht", mit beiden Namen und dem, was zu
     jedem belegt ist. Alles andere zur PS5 wird dort gemeldet, auch wenn es stimmt: Der Absatz kommt ganz aus gen_vergleich.py.

Was das nicht sieht:
  * ob die Belegdatei die Quelle richtig wiedergibt
  * was außer Quelle und PS-Modus in einer Notiz steht, und was sonst im Satz einer Kaufkarte oder einer Produktseite steht, zum Beispiel wie lange jemand
    getestet hat
  * die Tabelle „Welcher Controller macht mit?" und den übrigen Text im Artikel, auch die Zeichnungen und was unter #ps-modus nicht fett ist. Beides ist
    von Hand
  * was der Abschnitt „Und für die PS5?" im Duell Backbone One gegen G8 Galileo sagt und die Antwort auf „Geht der GameSir G8 Galileo mit der PS5?" auf
    seiner Testseite. Auch das ist von Hand, geprüft ist dort nur 3
  * bei 2 ein Handy unter anderem Namen („iPhone und Galaxy")
  * bei 2 und 4 einen Bezug über zwei Sätze („Unter Android schaltest du in den PS-Modus. Das gilt auch fürs iPhone.")
  * bei 3 einen Satz, in dem zwischen „PS5" und „Remote Play" mehr als 100 Zeichen stehen
  * bei 3 „jeder" ohne das Wort Controller („jeder hier geht") oder mit einem Einschub („jeder in Deutschland verkaufte Controller")
  * bei 3 eine Behauptung in zwei Sätzen („Der X5 Lite kann viel. Auch PS Remote Play."), eine Quelle, die etwas anderes sagt, und Wörter wie „steht"
    oder „Test", die gar keine Quelle meinen
  * umgekehrt meldet 3 auch „Dass PS Remote Play mit jedem Controller geht, stimmt nicht.": Ein „nicht" zählt nur direkt vor „jeder". Dann anders
    formulieren
  * ob Sony die App geändert hat. Das zeigt nur ein neuer Blick auf die Quellen

Aufruf: python3 scripts/remoteplay.py    druckt Befunde, Exit 1 bei Fehlern"""
import glob
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ARTIKEL = 'blog/ps5-auf-dem-handy-spielen/index.html'
KARTENBLOECKE = ((ARTIKEL, 'kaufen'), ('blog/gta-6-auf-dem-handy/index.html', 'ps5'))   # Hier steht PS Remote Play auf dem Schild
BELEG = 'brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md'
PRODUKTE = 'assets/data/products.json'
JA, HAENDLER, UMWEG, NEIN, OFFEN, FREMD = STAND = ('geht', 'händler', 'umweg', 'geht nicht', 'offen', 'passt nicht')
# slug: (Stand am iPhone, Stand unter Android, wer das sagt). Beim Händler steht es schon in der Zelle
WISSEN = {
    'backbone-one-ps': (JA, FREMD, 'laut Sony, bis iPhone 14'),
    'backbone-one-2': (JA, NEIN, 'laut TechRadar, die Generation steht dort nicht. Passt ab iPhone 15'),
    'scuf-nomad': (JA, FREMD, 'laut Test von GamingBible'),
    'razer-kishi-ultra': (OFFEN, UMWEG, 'Tasten erst zuweisen, laut PlayStation LifeStyle, getestet am Android-Handy. Am iPad mini lief es laut Gamereactor, die App steht dort nicht'),
    'abxylute-s8': (JA, JA, 'im PS-Modus, laut XiaomiToday. Getestet wurde dort mit Android-Handys, ein Modell steht nicht dabei'),
    'gamesir-x2s': (HAENDLER, HAENDLER, ''),
    'shanwan-bt-white': (HAENDLER, HAENDLER, ''),
    'shanwan-teleskop-black': (HAENDLER, HAENDLER, ''),
    'shanwan-metallic': (HAENDLER, HAENDLER, ''),
    'marsgaming-mgpx': (HAENDLER, HAENDLER, ''),
    'marsgaming-mgpxpro': (HAENDLER, HAENDLER, 'der Händler nennt die PlayStation nicht'),
    'trust-gxt-rgb': (HAENDLER, NEIN, 'soll unter Android nicht gehen, laut einer Rezension'),
    'gamesir-g8-plus': (OFFEN, UMWEG, 'Tasten erst zuweisen, laut einer Rezension, gespielt am Android-Tablet'),
    'hellcool-controller': (HAENDLER, HAENDLER, 'nur mit PlayStation-Tasten, unser Link führt zur Fassung mit Xbox-Tasten'),
    'backbone-pro': (JA, HAENDLER, "laut Tom's Guide, getestet am iPhone 15 Pro, der Händler nennt die PlayStation nicht"),
    'gamesir-g8-galileo': (JA, JA, 'Android im PS-Modus laut GamesRadar+, iPhone laut GGRecon. App und Modus nennt GGRecon nicht'),
    'gamesir-x5-lite': (OFFEN, UMWEG, 'nur über die App GameHub, laut GadgetMatch. Mit Sonys App verträgt er sich nicht, laut PocketGamer'),
    'razer-kishi-v3': (OFFEN, OFFEN, ''),
    'razer-kishi-v3-pro': (OFFEN, NEIN, 'die App wollte einen DualSense, laut Showmetech. Auch GamesRadar+ hat es mit Controllern von Razer nie hinbekommen'),
    'easysmx-m15': (OFFEN, OFFEN, ''),
    '8bitdo-ultimate-2c': (FREMD, OFFEN, ''),
    'abxylute-m4-snapon': (OFFEN, OFFEN, ''),
    '8bitdo-ultimate-mobile': (FREMD, OFFEN, ''),
    'viture-8bitdo': (FREMD, OFFEN, ''),
    'asus-rog-tessen': (FREMD, OFFEN, ''),
    'gamesir-x3-pro': (FREMD, OFFEN, ''),
    'marsgaming-mgp-bt2': (OFFEN, OFFEN, ''),
    'turtle-beach-atom': (FREMD, OFFEN, ''),
}
# Die Zeile „PS5 am Handy?" im Kasten „Passt an" der Produktseite. Wer nur beim Händler etwas dazu findet, bekommt den Satz unter ''
AUF_DER_SEITE = {
    '': 'Der Händler wirbt mit PS Remote Play. Einen Test dazu kennen wir nicht, probier es gleich nach dem Auspacken aus.',
    'backbone-one-ps': 'PS Remote Play geht laut Sony am iPhone.',
    'backbone-one-2': 'PS Remote Play geht laut TechRadar am iPhone, unter Android nicht. Welche Generation gemeint ist, steht dort nicht.',
    'scuf-nomad': 'PS Remote Play geht laut einem Test von GamingBible am iPhone.',
    'razer-kishi-ultra': 'Unter Android geht PS Remote Play laut PlayStation LifeStyle nur mit einem Umweg: Du musst die Tasten erst zuweisen. Fürs iPhone haben wir '
                         'keinen Beleg gefunden.',
    'gamesir-g8-plus': 'Unter Android geht PS Remote Play laut einer Rezension nur mit einem Umweg: Du musst die Tasten erst zuweisen. Gespielt wurde dort am Tablet. '
                       'Fürs iPhone haben wir keinen Beleg gefunden.',
    'abxylute-s8': 'PS Remote Play geht laut XiaomiToday am iPhone und unter Android, sobald er im PS-Modus ist. Getestet wurde dort mit Android-Handys, von einem iPhone im Test steht dort nichts.',
    'gamesir-g8-galileo': 'PS Remote Play geht laut GamesRadar+ unter Android und laut GGRecon am iPhone. Unter Android schaltest du ihn vorher in den PS-Modus. '
                          'Fürs iPhone nennt GGRecon weder App noch Modus.',
    'gamesir-x5-lite': 'Unter Android geht PS Remote Play laut GadgetMatch nur mit einem Umweg: über GameHub, die App von GameSir. PocketGamer nennt ihn mit Sonys App nicht '
                       'verträglich. Fürs iPhone haben wir keinen Beleg gefunden.',
    'razer-kishi-v3-pro': 'Unter Android geht PS Remote Play laut Showmetech nicht: Die App verlangte dort einen DualSense. Fürs iPhone haben wir keinen Beleg gefunden.',
    'backbone-pro': "PS Remote Play geht laut Tom's Guide am iPhone. Für Android wirbt der Händler allgemein mit Remote Play von der Konsole, einen Test kennen wir nicht.",
    'marsgaming-mgpxpro': 'Der Händler wirbt mit den Remote-Play-Apps deiner Konsole, die PlayStation nennt er dabei nicht. Einen Test dazu kennen wir nicht.',
    'trust-gxt-rgb': 'Der Händler wirbt mit PS Remote Play. Unter Android soll es laut einer Rezension nicht gehen.',
    'hellcool-controller': 'PS Remote Play geht laut Händler nur in der Fassung mit PlayStation-Tasten. Unser Link führt zur Fassung mit Xbox-Tasten.',
}
WEITER = {JA: ('#einrichten', 'So richtest du es ein'), UMWEG: ('#android', 'Warum Android Ärger macht'), HAENDLER: ('#sortiment', 'Bei welchen es belegt ist'),
          NEIN: ('#android', 'Warum Android Ärger macht')}
PS_MODUS = 'im PS-Modus'                    # Steht das in der Notiz, muss man den Controller erst umschalten. „Android im PS-Modus laut …" gilt nur für Android
OHNE_PS = 'der Händler nennt die PlayStation nicht'
# Constitution §A6: Die Seite nennt den Tag, an dem wir nachgesehen haben. GELESEN steht unter der Tabelle eines Duells, GESUCHT auf der Produktseite, sonst 23.
GELESEN = '23. und 30. Dezember 2026'
GESUCHT = dict.fromkeys(('abxylute-s8', 'backbone-pro', 'gamesir-g8-galileo', 'gamesir-g8-plus', 'gamesir-x5-lite', 'razer-kishi-v3-pro'), '30. Dezember 2026')
# Jedes Stück einer Notiz steht hier oder in OHNE_ZEILE. Ein Vorbehalt bekommt im Duell unter den Handys eine eigene Zeile
VORBEHALT = ('bis iPhone 14', 'die Generation steht dort nicht', 'nur mit PlayStation-Tasten, unser Link führt zur Fassung mit Xbox-Tasten', OHNE_PS, 'gespielt am Android-Tablet',
             'App und Modus nennt GGRecon nicht', 'Getestet wurde dort mit Android-Handys', 'Mit Sonys App verträgt er sich nicht, laut PocketGamer',
             'Auch GamesRadar+ hat es mit Controllern von Razer nie hinbekommen')
# Das steht im Duell schon im Zeichen, betrifft ein Gerät außerhalb der Zelle oder nennt nur das Handy aus dem Test
OHNE_ZEILE = ('Passt ab iPhone 15', 'Tasten erst zuweisen', 'nur über die App GameHub', 'soll unter Android nicht gehen', 'die App wollte einen DualSense',
              'getestet am iPhone 15 Pro', 'getestet am Android-Handy', 'ein Modell steht nicht dabei',
              'Am iPad mini lief es laut Gamereactor', 'die App steht dort nicht')
# So steht der Stand in der Tabelle: (Klasse, Zeichen, Wort)
ZELLE = {JA: ('ja', '✓', 'geht'), HAENDLER: ('frage', '?', 'laut Händler'), UMWEG: ('teils', '±', 'mit Umweg'), NEIN: ('nein', '✗', 'geht nicht'),
         OFFEN: ('leer', '–', 'offen'), FREMD: ('leer', '–', 'passt nicht')}
WELTEN = ('iPhone', 'Android')
MONATE = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
_OHNE_MODUS = re.compile(r'(?i)^(?!.*\bohne (?:den )?PS-Modus\b.*\b(?:nicht|nichts|kein\w*)\b).*(?:\b(?:ohne|keinen?|nicht)\b[^.,:]{0,20}PS-Modus|'
                         r'PS-Modus\b[^.,:]*\b(?:nicht|nie|unnötig|überflüssig|fehlt)\b)')
_PS5 = re.compile(r'\bPS\s?5\b|\bPS Remote\b|\bPlayStation\b(?! Edition|-Tasten)')
_GERAET = {'iPhone': r'\biPhone\b', 'Android': r'\b(?:Android|Galaxy|Pixel|Xperia)\b'}
_TASTE = r'\b(?:[ABXY]|Home|View|Menu|Start|Select|Options|Share)\b'
_TEIL = re.compile(r'(?<=[.,;:])\s')
# (Name, Zusatz, von, bis). bis = None heißt „mindestens". Millisekunden vom Tastendruck bis zum Bild, alles am PlayStation Portal
TEMPO = (('Am Fernseher', 'PS5 direkt angeschlossen', 30, 40),
         ('Remote Play zu Hause', 'Portal und PS5 im selben Netz', 70, 80),
         ('Aus der Cloud', 'ohne eigene PS5, stabiles WLAN', 80, 90),
         ('Remote Play im schwachen Netz', 'oder über einen Handy-Hotspot', 110, None))
OBEN = 130                                  # rechtes Ende der Balken
PORTAL_PREIS = (220, 245)                   # Händlerpreise im GIGA-Artikel, gerundet
GIGA_MS = {str(z) for _n, _z, von, bis in TEMPO for z in (von, bis) if z}


DERZEIT = {'nein': 'derzeit nicht verfügbar', 'drittanbieter': 'derzeit nur über Drittanbieter', 'gebraucht': 'derzeit nur gebraucht'}


def _rahmen(name):
    return f'<!-- REMOTEPLAY:{name}:START (scripts/remoteplay.py) -->\n', f'<!-- REMOTEPLAY:{name}:ENDE -->\n'


def controller(wurzel='.'):
    with open(os.path.join(wurzel, PRODUKTE), encoding='utf-8') as f:
        return [p for p in json.load(f) if p.get('type') == 'controller']


def wissen(p):
    if p['slug'] not in WISSEN:
        raise ValueError(f'scripts/remoteplay.py: {p["slug"]} fehlt in WISSEN, ohne ihn lässt sich die Übersicht nicht bauen')
    return WISSEN[p['slug']]


def zeile(p):
    """Was auf der Produktseite zu PS Remote Play steht, mit Link in den Artikel. '' heißt: Wir haben nichts gefunden, also steht nichts da."""
    staende = WISSEN.get(p.get('slug'), (OFFEN, OFFEN, ''))[:2]
    if set(staende) <= {OFFEN, FREMD}:
        return ''
    anker, wort = next(WEITER[x] for x in (JA, UMWEG, HAENDLER, NEIN) if x in staende)
    if PS_MODUS in WISSEN[p['slug']][2]:
        anker, wort = '#ps-modus', 'So schaltest du ihn um'
    return (f'{AUF_DER_SEITE.get(p["slug"], AUF_DER_SEITE[""])} Nach Belegen gesucht haben wir zuletzt am {GESUCHT.get(p["slug"], "23. Dezember 2026")}. '
            f'<a href="/{os.path.dirname(ARTIKEL)}/{anker}">{wort}</a>')


def nichts_belegt(p):
    return set(wissen(p)[:2]) <= {OFFEN, FREMD}


def _belegt(slug):
    """Je Handy: (Handy, Stand, „laut …", „ im PS-Modus" oder '')."""
    *staende, notiz = WISSEN[slug]
    einer, je_welt = re.search(r'laut [^,.]+', notiz), dict(_je_welt(notiz))
    return [(w, x, f'laut {je_welt[w]}' if w in je_welt else 'laut Händler' if x == HAENDLER else einer.group(0) if einer else '',
             f' {PS_MODUS}' if w in modus_welten(slug) else '') for w, x in zip(WELTEN, staende)]


def duell(p):
    """Die Zelle „PS5 am Handy" in der Tabelle eines Duells: je Handy eine Zeile, darunter jeder Vorbehalt."""
    wort = {JA: '✓ {}{}, {}', NEIN: '✗ {}{}, {}', UMWEG: '± {}{} nur mit Umweg, {}', HAENDLER: '? {}{}, {}', OFFEN: '? {}, nichts gefunden', FREMD: '– {}, passt nicht'}
    if set(wissen(p)[:2]) == {OFFEN}:
        return 'nichts gefunden'
    return '<br>'.join([wort[x].format(w, modus, wer) if x not in (OFFEN, FREMD) else wort[x].format(w) for w, x, wer, modus in _belegt(p['slug'])]
                       + [f'({v})' for v in VORBEHALT if v in WISSEN[p['slug']][2]])


def nachteil(s, v):
    """Für „Was gegen den Sieger spricht": je Handy ein Stück, an dem der Verlierer v bei der PS5 besser dasteht als der Sieger s."""
    from fotokarte import esc
    rang = {JA: 2, UMWEG: 1, HAENDLER: 1, OFFEN: 1, NEIN: 0}
    wort = {JA: 'mit dem {} {}{}', UMWEG: 'mit dem {} {} nur mit Umweg', NEIN: 'mit dem {} {} nicht'}
    satz = lambda p, w, x, wer, modus: wort[x].format(esc(p['name']), wer, modus) if x in wort else f'zum {esc(p["name"])} kennen wir dazu keinen Test'
    stuecke = []
    for (w, x, *von_s), (_, y, *von_v) in zip(_belegt(s['slug']), _belegt(v['slug'])):
        if FREMD not in (x, y) and rang[y] > rang[x]:
            paar = [satz(v, w, y, *von_v), satz(s, w, x, *von_s)]
            ort = 'am iPhone' if w == 'iPhone' else 'unter Android'
            stuecke.append((f'{ort} gehen sie ' if stuecke else f'PS5-Spiele gehen {ort} per PS Remote Play ') + ', '.join(paar if y in wort else paar[::-1]))
    return stuecke


def uebersicht(wurzel='.'):
    """Eine Zeile je Controller, zu dem etwas belegt ist, der Rest in einem Satz. Erst was am iPhone und unter Android geht, dann was an einem davon geht,
    dann was lieferbar ist, dann nach Bewertung."""
    import produktdaten
    from fotokarte import esc, voller_name
    rang = lambda p: (min(STAND.index(x) for x in wissen(p)[:2]), wissen(p)[:2] != (JA, JA), produktdaten.stock(p) != 'ja', -(produktdaten.bewertung(p)[0] or 0), p['slug'])
    alle = sorted(controller(wurzel), key=rang)
    link = lambda p: f'<a href="{esc(p["detail"])}">{esc(voller_name(p))}</a>'
    stumm = [p for p in alle if set(WISSEN[p['slug']][:2]) <= {OFFEN, FREMD}]
    zeilen = ''
    for p in alle:
        if p not in stumm:
            *staende, notiz = WISSEN[p['slug']]
            if produktdaten.stock(p) != 'ja':
                notiz = ', '.join(filter(None, [notiz, DERZEIT.get(produktdaten.stock(p), 'derzeit nicht regulär lieferbar')]))
            zellen = ''.join('<td class="%s"><b>%s</b>%s</td>' % ZELLE[x] for x in staende)
            zeilen += f'<tr><th scope="row">{link(p)}{notiz and f"<small>{notiz}</small>"}</th>{zellen}</tr>\n'
    return ('<table class="rp-matrix rp-sortiment"><colgroup><col><col><col></colgroup><thead><tr><th scope="col">Controller</th><th scope="col">iPhone</th>'
            f'<th scope="col">Android</th></tr></thead><tbody>\n{zeilen}</tbody></table>\n'
            f'<p class="rp-rest"><strong>Zu diesen haben wir nichts gefunden:</strong> {", ".join(map(link, stumm))}.</p>\n')


def tempo():
    zeilen = ''
    for name, zusatz, von, bis in TEMPO:
        breit = lambda z: f'{z / OBEN:.3f}'.rstrip('0').rstrip('.')
        balken = (f'<i style="--g:{breit(von)}"></i><i class="bis" style="--g:{breit(bis - von)}"></i><b>{von} bis {bis}</b>' if bis
                  else f'<i class="ab" style="--g:{breit(von)}"></i><b>ab {von}</b>')
        zeilen += f'<tr><th scope="row">{name}<small>{zusatz}</small></th><td><div>{balken}</div></td></tr>\n'
    return ('<figure class="rp-tempo"><figcaption><strong>Vom Tastendruck bis zum Bild</strong><span>am PlayStation Portal, in Millisekunden. Ungefähre Angaben von GIGA, November '
            f'2026</span></figcaption>\n<table><tbody>\n{zeilen}</tbody></table></figure>\n')


def preis(wurzel='.'):
    import artikelkarten
    import produktdaten
    slugs = [k[0] for k in artikelkarten.KARTEN[ARTIKEL]['kaufen']]
    zahlen = sorted(produktdaten.preis_zahl(p) for p in controller(wurzel) if p['slug'] in slugs)
    assert len(zahlen) == len(slugs) and all(zahlen), slugs
    ganz = lambda x: str(int(x + .5))
    return ('<tr><th scope="row">Preis</th><td class="plus">0&nbsp;€ mit dem DualSense, den du schon hast. Zum Einspannen '
            f'{ganz(zahlen[0])} bis {ganz(zahlen[-1])}&nbsp;€</td><td>{PORTAL_PREIS[0]} bis {PORTAL_PREIS[1]}&nbsp;€</td></tr>\n')


BAUSTEINE = {'uebersicht': uebersicht, 'tempo': lambda wurzel='.': tempo(), 'preis': preis}


def setze(seite, wurzel='.'):
    for name, baue in BAUSTEINE.items():
        a, b = _rahmen(name)
        if seite.count(a) != 1 or seite.count(b) != 1 or seite.index(a) > seite.index(b):
            raise ValueError(f'{ARTIKEL}: Baustein „{name}" fehlt oder steht mehrfach')
        seite = seite[:seite.index(a) + len(a)] + baue(wurzel) + seite[seite.index(b):]
    return seite


# ---------- Prüfung ----------
def _glatt(s):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).split())


def _haendler_nennt_ps(zeile):
    """Nennt das Angebot laut Belegzeile die PlayStation? Eine Rezension („S. 3 Rezension …") zählt nicht."""
    angebot = ' '.join(t for t in re.split(r'(?=\bS\. \d)', zeile.replace('PlayStation steht nicht dabei', '')) if re.match(r'S\. \d', t) and 'Rezension' not in t)
    return bool(re.search(r'\bPlayStation\b|\bPS(?:\s?[45])?\b', angebot))


def beleg_fehler(text, produkte):
    zeilen, belegt = {}, {}
    for z in text.splitlines():
        zellen = [x.strip() for x in z.strip().strip('|').split('|')]
        if z.startswith('|') and len(zellen) == 4:
            zeilen.setdefault(zellen[0], []).append(zellen[1:3])
            belegt[zellen[0]] = zellen[3]
    da = [p['slug'] for p in produkte]
    for slug in da:
        if slug not in WISSEN:
            yield f'scripts/remoteplay.py: {slug} fehlt in WISSEN. Was ist über ihn und PS Remote Play belegt? Sonst „offen"'
    for slug, (iphone, android, notiz) in WISSEN.items():
        if slug not in da:
            yield f'scripts/remoteplay.py: {slug} steht in WISSEN, aber nicht in products.json'
        if iphone not in STAND or android not in STAND:
            yield f'scripts/remoteplay.py: {slug} hat einen Stand, den es nicht gibt ({iphone}, {android})'
        if {iphone, android} & {JA, UMWEG, NEIN} and 'laut' not in notiz:
            yield f'scripts/remoteplay.py: {slug}, hinter dem Stand steht nicht, wer das sagt'
        for wer in re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz):
            if wer not in belegt.get(slug, ''):
                yield f'scripts/remoteplay.py: {slug} beruft sich auf „{wer}", die Zeile in der Belegdatei nennt das nicht'
        zeile = belegt.get(slug, '')
        modus = [w for w in WELTEN if f'Beide {PS_MODUS}' in zeile or f'{w} {PS_MODUS}' in zeile]
        if modus_welten(slug) != modus:
            yield f'scripts/remoteplay.py: {slug} braucht laut Notiz den PS-Modus für {modus_welten(slug)}, in der Belegdatei steht er für {modus}'
        if HAENDLER in (iphone, android) and _haendler_nennt_ps(zeile) == (OHNE_PS in notiz):
            yield f'scripts/remoteplay.py: {slug}, laut Belegdatei nennt der Händler die PlayStation {"nicht" if OHNE_PS not in notiz else "doch"}, die Notiz sagt es anders'
        rest = notiz
        for x in VORBEHALT:
            rest = rest.replace(x, '')
        for x in re.split(r', |\. ', rest):
            if x not in OHNE_ZEILE and not re.fullmatch(rf'(?:(?:iPhone|Android) )?(?:{PS_MODUS} ?)?(?:laut .+)?', x):
                yield f'scripts/remoteplay.py: {slug}, „{x}" steht weder in VORBEHALT noch in OHNE_ZEILE. In einem Duell fehlte es still'
        if zeilen.get(slug) != [[iphone, android]]:
            yield f'{BELEG}: Die Zeile zu {slug} fehlt oder sagt etwas anderes als scripts/remoteplay.py ({iphone}, {android})'
    import kompat
    for p in produkte:
        if p['slug'] in WISSEN:
            laeuft = kompat.laeuft_mit(p)
            for welt, stand in zip(WELTEN, WISSEN[p['slug']]):
                if (stand == FREMD) == (welt in laeuft):
                    yield f'scripts/remoteplay.py: {p["slug"]} und {welt}: „{stand}" passt nicht zu products.json ({laeuft})'
    giga = [z for z in text.splitlines() if z.startswith('| [GIGA](')]
    if len(giga) != 1:
        yield f'{BELEG}: Die Zeile zu GIGA fehlt oder steht mehrfach'
        return
    zahlen = set(re.findall(r'\d+', giga[0]))
    for z in sorted(GIGA_MS, key=int):
        if z not in zahlen:
            yield f'{BELEG}: {z} ms steht nicht in der Zeile zu GIGA'
    euro = sorted(float(z.replace(',', '.')) for z in re.findall(r'(\d+,\d\d)\s*€', giga[0]))
    if not euro or [int(euro[0] + .5), int(euro[-1] + .5)] != list(PORTAL_PREIS):
        yield f'{BELEG}: Die Preise des Portals passen nicht zu PORTAL_PREIS ({euro})'


def _gelesen(seite):
    """Die Übersicht aus der fertigen Seite: {Adresse: [Wort am iPhone, Wort unter Android]}, ohne die Funktionen oben."""
    aus = {}
    tabelle = re.search(r'<table class="rp-matrix rp-sortiment">.*?</table>\s*(<p class="rp-rest">.*?</p>)?', seite, re.S)
    if not tabelle or re.findall(r'<th scope="col">([^<]*)</th>', tabelle.group(0)) != ['Controller', 'iPhone', 'Android']:
        return aus
    for zeile in re.findall(r'<tr>(<th scope="row">.*?)</tr>', tabelle.group(0), re.S):
        ziel = re.search(r'<a href="([^"]+)"', zeile)
        aus.setdefault(ziel.group(1) if ziel else '?', []).append([_glatt(z) for z in re.findall(r'<td\b[^>]*>(.*?)</td>', zeile, re.S)])
    for ziel in re.findall(r'<a href="([^"]+)"', tabelle.group(1) or ''):
        aus.setdefault(ziel, []).append(None)
    return aus


# Von Hand aus der Belegdatei, nicht aus TEMPO gebaut: so steht es in der Zeile zu GIGA, so auf der Seite, und das ist die obere (sonst einzige) Zahl
_GIGA = {'Am Fernseher': ('Fernseher etwa 30 bis 40 ms', '30 bis 40', 40), 'Remote Play zu Hause': ('Remote Play im selben Netz etwa 70 bis 80 ms', '70 bis 80', 80),
         'Aus der Cloud': ('aus der Cloud 80 bis 90 ms', '80 bis 90', 90), 'Remote Play im schwachen Netz': ('110 ms (Remote Play)', 'ab 110', 110)}


def tempo_fehler(seite, beleg):
    """Die Balken aus der fertigen Seite gegen die Zeile zu GIGA."""
    giga = ' '.join(z for z in beleg.splitlines() if z.startswith('| [GIGA]('))
    block = re.search(r'<figure class="rp-tempo">.*?</figure>', seite, re.S)
    zeilen = re.findall(r'<tr><th scope="row">([^<]*)(?:<small>[^<]*</small>)?</th><td>(.*?)</td></tr>', block.group(0) if block else '', re.S)
    if [n for n, _ in zeilen] != list(_GIGA):
        yield f'{ARTIKEL}: Die Balken zeigen {[n for n, _ in zeilen]} statt {list(_GIGA)}'
        return
    if 'PlayStation Portal' not in _glatt(block.group(0)) or 'GIGA' not in _glatt(block.group(0)):
        yield f'{ARTIKEL}: Über den Balken steht nicht, dass GIGA am PlayStation Portal misst und nicht am Handy'
    massstab = set()
    for name, zelle in zeilen:
        satz, wort, oben = _GIGA[name]
        if satz not in giga:
            yield f'{BELEG}: „{satz}" steht nicht in der Zeile zu GIGA'
        if _glatt(zelle) != wort:
            yield f'{ARTIKEL}: Der Balken „{name}" sagt „{_glatt(zelle)}", GIGA sagt „{wort}"'
        massstab.add(round(sum(float(g) for g in re.findall(r'--g:([\d.]+)', zelle)) / oben, 4))
    if max(massstab) - min(massstab) > .0001:
        yield f'{ARTIKEL}: Die Balken haben verschiedene Maßstäbe {sorted(massstab)}'


def preis_fehler(seite):
    """Die Preiszeile gegen die Kaufkarten auf derselben Seite."""
    block = re.search(r'<!-- ARTIKELKARTEN:kaufen:START.*?<!-- ARTIKELKARTEN:kaufen:ENDE', seite, re.S)
    karten = [float(x.replace('.', '').replace(',', '.')) for x in re.findall(r'<div class="kauf-fuss"><b>\D*([\d.,]+)', block.group(0))] if block else []
    zeile = re.search(r'<tr><th scope="row">Preis</th><td[^>]*>(.*?)</td><td[^>]*>(.*?)</td></tr>', seite, re.S)
    if not karten or not zeile:
        yield f'{ARTIKEL}: Kaufkarten oder Preiszeile fehlen'
        return
    soll = f'Zum Einspannen {int(min(karten) + .5)} bis {int(max(karten) + .5)} €'
    if not _glatt(zeile.group(1)).endswith(soll):
        yield f'{ARTIKEL}: Die Preiszeile sagt „{_glatt(zeile.group(1))}", die Kaufkarten ergeben „{soll}"'
    if re.findall(r'\d+', _glatt(zeile.group(2))) != ['220', '245']:
        yield f'{ARTIKEL}: Die Preiszeile nennt für das Portal „{_glatt(zeile.group(2))}", GIGA nennt 219,98 bis 244,99 €'


def artikel_fehler(seite, produkte, wurzel='.'):
    try:
        if setze(seite, wurzel) != seite:
            yield f'{ARTIKEL}: Übersicht, Balken oder Preiszeile sind veraltet. python3 scripts/sync_remoteplay.py setzt sie neu'
    except ValueError as e:
        yield str(e)
        return
    worte = {JA: '✓ geht', HAENDLER: '? laut Händler', UMWEG: '± mit Umweg', NEIN: '✗ geht nicht', OFFEN: '– offen', FREMD: '– passt nicht'}
    ist = _gelesen(seite)
    soll = {p['detail']: [None if set(w[:2]) <= {OFFEN, FREMD} else [worte[w[0]], worte[w[1]]]] for p in produkte for w in [WISSEN.get(p['slug'], (OFFEN, OFFEN))]}
    for ziel in sorted(set(ist) | set(soll)):
        if ist.get(ziel) != soll.get(ziel):
            yield f'{ARTIKEL}: In der Übersicht steht zu {ziel} {ist.get(ziel)}, belegt ist {soll.get(ziel)}'
    for p in produkte:                                  # Wer nicht regulär zu haben ist, steht nicht ohne Hinweis zwischen den anderen
        reihe = re.search(rf'<tr><th scope="row"><a href="{re.escape(p["detail"])}">.*?</tr>', seite, re.S)
        if reihe and ('derzeit' in _glatt(reihe.group(0))) != (p.get('stock') != 'ja'):
            yield f'{ARTIKEL}: Die Zeile zu {p["slug"]} passt nicht zum Lieferstatus aus products.json ({p.get("stock")})'
    yield from preis_fehler(seite)
    yield from modus_fehler(seite, produkte, wurzel)
    yield from karten_fehler()
    yield from vorab_fehler()


def karten_fehler():
    """Die Kaufkarten, auf deren Schild PS Remote Play steht, gegen WISSEN."""
    import artikelkarten
    for seite, slug, art, schild, warum in [(s, *k) for s, block in KARTENBLOECKE for k in artikelkarten.KARTEN[s][block]]:
        *staende, notiz = WISSEN.get(slug, (OFFEN, OFFEN, ''))
        genannt = {stand for welt, stand in zip(WELTEN, staende) if welt in schild}
        if not genannt or genannt - ({JA, HAENDLER} if art == 'offen' else {JA}):
            yield f'{seite}: Die Kaufkarte zu {slug} („{schild}") verspricht mehr, als belegt ist {staende}'
        wer = ['Händler'] if HAENDLER in genannt else re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz)
        if not any(name in schild for name in wer):
            yield f'{seite}: Die Kaufkarte zu {slug} („{schild}") sagt nicht, von wem das kommt ({", ".join(wer) or "in WISSEN steht niemand"})'
        for welt, tester in _je_welt(notiz):
            if welt in schild and not re.search(rf'\b{welt}\b,? laut {re.escape(tester)}(?!\w)', schild):
                yield f'{seite}: Die Kaufkarte zu {slug} („{schild}") nennt für {welt} nicht {tester}'
        if PS_MODUS in notiz and not modus_fuer(warum, slug):
            yield f'{seite}: Die Kaufkarte zu {slug} sagt nicht, dass man ihn erst in den PS-Modus schaltet'
        yield from _falsches_handy(f'{seite}: Die Kaufkarte zu {slug}', f'{schild}. {warum}', slug)
        if staende[1] in (UMWEG, NEIN) and not re.search(r'Android[^.]*\bnicht\b', warum):
            yield f'{seite}: Die Kaufkarte zu {slug} sagt nicht, dass er unter Android nicht mitmacht'
        for welt, tester in _je_welt(notiz):
            da = lambda w, t: re.search(_GERAET[w], t)
            vertauscht = any(tester in t and not da(welt, t) and any(da(w, t) for w in WELTEN) for t in _TEIL.split(warum))
            if vertauscht or tester in warum and not any(tester in s and da(welt, s) for s in _SATZ.split(warum)):
                yield f'{seite}: Die Kaufkarte zu {slug} nennt {tester}, aber nicht {welt}. Nur dort hat {tester} ihn benutzt: „{warum}"'
    for seite, bloecke in artikelkarten.KARTEN.items():         # Karten in anderen Artikeln, die nebenbei die PS5 nennen
        for block, karten in bloecke.items():
            for slug, _art, schild, warum in karten if (seite, block) not in KARTENBLOECKE else ():
                if modus_welten(slug) and _PS5.search(f'{schild} {warum}'):
                    if not modus_fuer(f'{schild}. {warum}', slug):
                        yield f'{seite}: Die Kaufkarte zu {slug} nennt die PS5, aber nicht den PS-Modus'
                    yield from _falsches_handy(f'{seite}: Die Kaufkarte zu {slug}', f'{schild}. {warum}', slug)


def vorab_fehler():
    """Die ersten Kaufknöpfe beider Artikel stehen in VORAB, vor den Karten. Geht es dort um die PS5, nennt das Schild den PS-Modus und den Tester."""
    import artikelkarten
    for seite, block in KARTENBLOECKE:
        unten = {k[0]: k[2] for k in artikelkarten.KARTEN[seite][block]}
        for eintrag in artikelkarten.VORAB[seite][1]:
            slug, schild = (eintrag, '') if isinstance(eintrag, str) else (eintrag[0], eintrag[1].get('schild', ''))
            schild = schild or (artikelkarten._vorab_karte(seite, slug) or ('', ''))[1]     # ohne eigenes Schild gilt das der Karte
            if seite != ARTIKEL and not _PS5.search(schild) and schild != unten.get(slug):
                continue
            notiz = WISSEN.get(slug, (OFFEN, OFFEN, ''))[2]
            if slug not in unten:
                yield f'{seite}: {slug} steht vorab für die PS5 („{schild}"), eine Kaufkarte dazu fehlt weiter unten'
            if not any(name in schild for name in re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz)):
                yield f'{seite}: Das Schild vorab zu {slug} („{schild}") sagt nicht, von wem das kommt'
            if PS_MODUS in notiz and not modus_fuer(schild, slug):
                yield f'{seite}: Das Schild vorab zu {slug} („{schild}") nennt den PS-Modus nicht'
            yield from _falsches_handy(f'{seite}: Das Schild vorab zu {slug}', schild, slug)


def modus_welten(slug):
    """Die Handys, für die der PS-Modus belegt ist. Leer, wenn es ohne geht."""
    *staende, notiz = WISSEN.get(slug, (OFFEN, OFFEN, ''))
    einzeln = [w for w in WELTEN if f'{w} {PS_MODUS}' in notiz]
    return einzeln or [w for w, x in zip(WELTEN, staende) if x == JA and PS_MODUS in notiz]


def modus_fuer(text, slug):
    """Die Handys, für die der Text den PS-Modus verlangt. „Den PS-Modus brauchst du nicht" verlangt nichts, „fürs iPhone nennt er keinen Modus" auch nicht.
    Nennt ein Satz kein Handy, zählt das seines Testers. Fehlt beides überall, gilt es für jedes Handy, an dem der Controller läuft."""
    *staende, notiz = WISSEN.get(slug, (OFFEN, OFFEN, ''))
    aus, saetze = set(), [s for s in _SATZ.split(text) if 'PS-Modus' in s and not _OHNE_MODUS.search(s)]
    for satz in saetze:
        teile = [t for t in _TEIL.split(satz) if 'PS-Modus' in t or not re.search(r'\b(?:nicht|weder|kein\w*|offen|unklar)\b', t)]
        aus |= {w for w in WELTEN if any(re.search(_GERAET[w], t) for t in teile)} or {w for w, tester in _je_welt(notiz) if tester in satz}
    return aus or ({w for w, x in zip(WELTEN, staende) if x == JA} or set(WELTEN) if saetze else set())


def _falsches_handy(wo, text, slug):
    belegt = modus_welten(slug)
    fremd = [w for w in WELTEN if w in modus_fuer(text, slug) and w not in belegt]
    if fremd:
        yield f'{wo} verlangt den PS-Modus auch für {fremd[0]}, belegt ist er nur für {", ".join(belegt) or "andere Controller"}: „{text}"'


def _je_welt(notiz):
    """„Android laut A, iPhone laut B" als Paare. Leer, wenn die Notiz nicht nach Handys trennt."""
    return [(w, m.group(1)) for w in WELTEN for m in [re.search(rf'\b{w}(?: {PS_MODUS})? laut ([^,.]+)', notiz)] if m]


def zeilen_fehler(datei, seite, p, belegt, tag):
    """Die Zeile „PS5 am Handy?" auf der fertigen Produktseite gegen WISSEN und die Belegzeile, ohne zeile() und AUF_DER_SEITE. tag: der aus dem Kopf der Belegdatei."""
    iphone, android, notiz = WISSEN.get(p['slug'], (OFFEN, OFFEN, ''))
    kasten = re.search(r'<div class="kompat-box".*?</div>\s*\n</div>|<div class="kompat-box".*?\n</div>', seite, re.S)
    zeilen = re.findall(r'<strong>PS5 am Handy\?</strong>(.*?)</p>', kasten.group(0) if kasten else '', re.S)
    if len(re.findall(r'PS5 am Handy\?', seite)) != len(zeilen) or len(zeilen) != (0 if {iphone, android} <= {OFFEN, FREMD} else 1):
        yield f'{datei}: Die Zeile „PS5 am Handy?" steht {len(zeilen)} Mal im Kasten „Passt an", zu {p["slug"]} ist belegt: iPhone {iphone}, Android {android}'
        return
    if not zeilen:
        return
    text = _glatt(re.sub(r'<a\b.*?</a>', ' ', zeilen[0], flags=re.S))
    tag = (re.findall(r'\bZuletzt gesucht (\d\d\.\d\d\.\d{4})', belegt) or [tag])[0]
    if [f'{int(d):02}.{MONATE.index(m) + 1:02}.{j}' for d, m, j in re.findall(rf'\bNach Belegen gesucht haben wir zuletzt am (\d+)\. ({"|".join(MONATE)}) (\d{{4}})\.', text)] != [tag]:
        yield f'{datei}: „PS5 am Handy?" sagt nicht, dass wir zuletzt am {tag} gesucht haben, so steht es in der Belegdatei: „{text}"'
    soll = {(JA, 0): r'\bgeht laut [^.,]*\bam iPhone\b(?![^.,]*\b(?:nicht|nie|kaum)\b)', (HAENDLER, 0): r'\bHändler\b',
            (JA, 1): r'\bgeht laut [^.,]*\bunter Android\b(?![^.]*\b(?:nur|nicht|nie|kaum)\b)',
            (OFFEN, 0): r'\biPhone haben wir keinen Beleg', (NEIN, 1): r'(?i)\bunter Android\b[^.,:]*\bnicht\b(?!\s+nur\b)',
            (UMWEG, 1): r'\bUnter Android geht [^.]*\bnur mit einem Umweg\b', (HAENDLER, 1): r'\bHändler\b'}
    for i, stand in enumerate((iphone, android)):
        if (stand, i) in soll and not re.search(soll[stand, i], text):
            yield f'{datei}: „PS5 am Handy?" sagt zu {WELTEN[i]} nicht, was belegt ist ({stand}): „{text}"'
    zu_android = [s for s in _SATZ.split(text) if 'Android' in s and not (android == HAENDLER and 'Händler' in s)]
    if iphone != JA and re.search(r'\bgeht\b[^.]*\biPhone\b', text) or android not in (JA, UMWEG, NEIN) and zu_android:
        yield f'{datei}: „PS5 am Handy?" behauptet mehr, als belegt ist (iPhone {iphone}, Android {android}): „{text}"'
    for wer in re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz.split('. ')[0]):      # der zweite Satz einer Notiz steht nur in der Übersicht
        if not re.search(rf'\b[Ll]aut (?:eine[mr] |dem |der )?(?:Test von )?{re.escape(wer)}(?!\w)', text):
            yield f'{datei}: „PS5 am Handy?" sagt nicht, dass es von „{wer}" kommt: „{text}"'
    for satz in _SATZ.split(text):
        wer = re.findall(r'\b[Ll]aut (?:eine[mr] |dem |der )?(?:Test von )?([\w-]+)', satz)
        if re.search(r'(?i)\b(?:geht|gehen|läuft|laufen|klappt|klappen|funktionier\w*)\b', satz) and not re.search(r'(?i)\bob\b', satz) and (
                not wer or any(w not in belegt and not (w == 'Händler' and HAENDLER in (iphone, android)) for w in wer)):
            yield f'{datei}: „PS5 am Handy?" sagt, dass es geht, ohne eine Quelle aus der Belegzeile: „{satz}"'
    if re.search(r'\bwirbt\b[^.]*\bmit (?:PS|PlayStation)\b', text) and not _haendler_nennt_ps(belegt):
        yield f'{datei}: „PS5 am Handy?" sagt, der Händler werbe mit PS Remote Play. Aus dem Angebot nennt die Belegzeile keine PlayStation: „{belegt}"'
    if 'nur mit PlayStation-Tasten' in notiz and not re.search(r'\bnur\b[^.]*\bPlayStation-Tasten\b.*\bXbox-Tasten\b', text):
        yield f'{datei}: „PS5 am Handy?" sagt nicht, dass unser Link zur falschen Fassung führt: „{text}"'
    for welt, tester in _je_welt(notiz):
        if f'laut {tester} {"am" if welt == "iPhone" else "unter"} {welt}' not in text:
            yield f'{datei}: „PS5 am Handy?" sagt nicht, dass es für {welt} von {tester} kommt: „{text}"'
    if (PS_MODUS in notiz) != bool(modus_fuer(text, p['slug'])):
        yield f'{datei}: „PS5 am Handy?" und WISSEN sind sich nicht einig, ob man erst in den PS-Modus schalten muss: „{text}"'
    yield from _falsches_handy(f'{datei}: „PS5 am Handy?"', text, p['slug'])
    for offen, tester in re.findall(r'([^.]*)\bnennt ([\w+]+) nicht\b', notiz):
        worte = re.findall(r'\b[A-ZÄÖÜ]\w+', offen)          # „App und Modus nennt …": beides muss vorkommen
        if not any(tester in s and re.search(r'\b(?:nicht|weder|kein\w*)\b', s) and all(w in s for w in worte) for s in _SATZ.split(text)):
            yield f'{datei}: „PS5 am Handy?" verschweigt, was {tester} offen lässt („{notiz}"): „{text}"'
    ziel = ('ps-modus' if PS_MODUS in notiz else 'einrichten' if JA in (iphone, android) else 'android' if UMWEG in (iphone, android) else
            'sortiment' if HAENDLER in (iphone, android) else 'android')
    if re.findall(r'href="([^"]*)"', zeilen[0]) != [f'/blog/ps5-auf-dem-handy-spielen/#{ziel}']:
        yield f'{datei}: „PS5 am Handy?" führt nicht zu #{ziel} im Artikel'


def duell_fehler(datei, seite, sieger, a, b, namen):
    """Zeile „PS5 am Handy" und Gegenrede auf der fertigen Duellseite gegen WISSEN, ohne duell() und nachteil()."""
    zeilen = re.findall(r'<tr><td>(?:<a href="([^"]*)">)?PS5 am Handy(?:</a>)?</td><td[^>]*>(.*?)</td><td[^>]*>(.*?)</td></tr>', seite)
    soll_zeile = any(x not in (OFFEN, FREMD) for slug in (a, b) for x in WISSEN[slug][:2])
    if len(zeilen) != soll_zeile:
        yield f'{datei}: Die Zeile „PS5 am Handy" steht {len(zeilen)} Mal in der Tabelle, erwartet {int(soll_zeile)}'
        return
    def tester(slug, welt):
        notiz = WISSEN[slug][2]
        return dict(_je_welt(notiz)).get(welt) or (re.findall(r'laut ([^,.]+)', notiz) or [''])[0]
    for slug, zelle in zip((a, b), zeilen[0][1:] if zeilen else ()):
        *staende, notiz = WISSEN[slug]
        soll = []
        for welt, stand in zip(WELTEN, staende):
            hier = welt + (' im PS-Modus' if welt in modus_welten(slug) else '')
            soll += [{JA: f'✓ {hier}, laut {tester(slug, welt)}', NEIN: f'✗ {hier}, laut {tester(slug, welt)}', UMWEG: f'± {hier} nur mit Umweg, laut {tester(slug, welt)}',
                      HAENDLER: f'? {hier}, laut Händler', OFFEN: f'? {welt}, nichts gefunden', FREMD: f'– {welt}, passt nicht'}[stand]]
        soll += [f'({x})' for x in VORBEHALT if x in notiz]
        ist = [_glatt(t) for t in zelle.split('<br>')]
        if ist != (['nichts gefunden'] if staende == [OFFEN, OFFEN] else soll):
            yield f'{datei}: „PS5 am Handy" sagt zu {slug} {ist}, belegt ist {soll}'
    if zeilen and f'Die Tests zur PS5 haben wir am {GELESEN} gelesen.' not in _glatt(seite):
        yield f'{datei}: Die Seite sagt nicht, dass wir die Tests zur PS5 am {GELESEN} gelesen haben'
    if zeilen and zeilen[0][0] != '/blog/ps5-auf-dem-handy-spielen/#sortiment':
        yield f'{datei}: „PS5 am Handy" führt nicht zur Übersicht im Artikel, sondern zu „{zeilen[0][0]}"'
    rede = re.search(r'Was gegen den Sieger spricht:</strong>(.*?)</p>', seite, re.S)
    rede = _glatt(rede.group(1)) if rede else ''
    for slug in sorted((a, b), key=lambda x: -len(namen[x])):          # der längere Name zuerst, „Kishi V3" steckt in „Kishi V3 Pro"
        rede = rede.replace(namen[slug], f'«{slug}»')
    andere = a if sieger == b else b
    zur_ps5, gelesen = [x.strip() for x in re.split(r'; (?:und )?|\. ', rede) if re.search(r'\bPS\s?5|PlayStation|\bPS Remote|\bgehen sie\b', x)], []
    for welt, ort, oben, unten in zip(WELTEN, ('am iPhone', 'unter Android'), WISSEN[andere], WISSEN[sieger]):
        dagegen = unten == NEIN and oben in (JA, UMWEG, HAENDLER, OFFEN) or oben == JA and unten in (UMWEG, HAENDLER, OFFEN)
        anfang = f'{ort} gehen sie ' if gelesen else f'PS5-Spiele gehen {ort} per PS Remote Play '
        da = [x for x in zur_ps5 if x.startswith(anfang)]
        gelesen += da
        if len(da) != dagegen:
            yield f'{datei}: „Was gegen den Sieger spricht" {"verschweigt" if dagegen else "behauptet"}, dass {andere} bei der PS5 {ort} besser dasteht als {sieger}'
        elif dagegen:
            teile = [{JA: f'mit dem «{slug}» laut {tester(slug, welt)}{" im PS-Modus" if welt in modus_welten(slug) else ""}', NEIN: f'mit dem «{slug}» laut {tester(slug, welt)} nicht',
                      UMWEG: f'mit dem «{slug}» laut {tester(slug, welt)} nur mit Umweg'}.get(stand, f'zum «{slug}» kennen wir dazu keinen Test')
                     for slug, stand in ((andere, oben), (sieger, unten))]
            if da[0] not in (anfang + ', '.join(teile), anfang + ', '.join(teile[::-1])):
                yield f'{datei}: „Was gegen den Sieger spricht" sagt {ort} etwas anderes, als belegt ist ({andere}: {oben}, {sieger}: {unten}): „{da[0]}"'
    for x in zur_ps5:
        if x not in gelesen:
            yield f'{datei}: „Was gegen den Sieger spricht" sagt zur PS5 etwas, das WISSEN nicht hergibt oder das hier niemand prüft: „{x}"'


def modus_fehler(seite, produkte, wurzel='.'):
    """Die Anleitung zum PS-Modus im Artikel nennt genau die Controller, die ihn laut WISSEN brauchen, und die Tasten aus der Belegzeile („PS-Modus (B und Home)")."""
    abschnitt = re.search(r'<h2 id="ps-modus">.*?(?=<h2\b)', seite, re.S)
    braucht = {s for s, w in WISSEN.items() if PS_MODUS in w[2]}
    if not abschnitt:
        if braucht:
            yield f'{ARTIKEL}: Der Abschnitt #ps-modus fehlt. Dort steht, wie man umschaltet ({", ".join(sorted(braucht))})'
        return
    erklaert = set(re.findall(r'<li data-modus="([^"]+)"', abschnitt.group(0)))
    if erklaert != braucht:
        yield f'{ARTIKEL}: Der Abschnitt #ps-modus erklärt {sorted(erklaert)}, den PS-Modus brauchen laut WISSEN {sorted(braucht)}'
    ueber = _glatt(re.search(r'<h2\b.*?</h2>', abschnitt.group(0), re.S).group(0))
    namen = {p['slug']: _glatt(f'{p.get("brand", "")} {p.get("name", "")}') for p in produkte}
    for slug, name in re.findall(r'<li data-modus="([^"]+)".*?<strong>(.*?)</strong>', abschnitt.group(0), re.S):
        if [s for s, n in namen.items() if name in n] != [slug] or name not in ueber:
            yield f'{ARTIKEL}: Unter #ps-modus steht „{name}" bei {slug}, im Datenkern heißt er „{namen.get(slug)}", in der Überschrift steht „{ueber}"'
    with open(os.path.join(wurzel, BELEG), encoding='utf-8') as f:
        beleg = f.read()
    for slug, schritte in re.findall(r'<li data-modus="([^"]+)".*?<ol class="rp-griff">(.*?)</ol>', abschnitt.group(0), re.S):
        tasten = re.search(rf'^\| {re.escape(slug)} \|.*?PS-Modus \((\w+) und (\w+)\)', beleg, re.M)
        fett = [re.findall(_TASTE, ' '.join(re.findall(r'<b>(.*?)</b>', s))) for s in re.findall(r'<li>(.*?)</li>', schritte, re.S)]
        if not tasten or list(tasten.groups()) not in fett or {t for s in fett for t in s} != set(tasten.groups()):
            yield f'{ARTIKEL}: Unter #ps-modus sind bei {slug} die Tasten „{" | ".join(" ".join(s) for s in fett if s)}" hervorgehoben, in der Belegzeile stehen {tasten.groups() if tasten else "keine"}'


_PS = r'\b(?:PS\s?[45]?|PlayStation(?:\s?[45])?|Sonys?)\b'
_REMOTE = re.compile(rf'(?i){_PS}[^.!?]{{0,100}}\bRemote(?:[\s-]*Play)?\b|\bRemote[\s-]*Play\b[^.!?]{{0,100}}{_PS}')
_NAME = re.compile(r'(?i)\b(?:G8(?:[\s-](?:Plus|Galileo))?|X5[\s-]Lite|X2s|X3[\s-]Pro|GameSir|Kishi\w*|Backbone\w*|abxylute|S8|M4[\s-]Snap\w*|EasySMX|M15|8BitDo|Ultimate[\s-](?:2C|Mobile)|VITURE'
                   r'|Tessen|Trust|GXT\w*|Mylox|ShanWan|Mars[\s-]Gaming|MGP\w*|HELLCOOL|Turtle[\s-]Beach|Atom|Scuf|Nomad)\b')
_WER = re.compile(r'(?i)\blaut\b|\bnenn|\bnannte|\bschreib|\bschrieb|\bbericht|\bsteht\b|\bstand\b|\bhändler|\bhersteller|\bkäufer|\brezens|\bangaben?\b|\bsony(?::|\s+(?:empf|liste|führ|erlaub))|\bsagt\b|\bwirb|\bversprich|\btest\b|\btests\b|\btester|\bgamingbible|\btechradar|\binsider\b'
                  r'|\bvideogamer|\bengadget|\bpc games|\blifestyle\b|\bforum|\bangeblich|\bsolle?n?\b|\bnichts gefunden|\bwissen wir nicht|\bnicht (?:selbst )?(?:geprüft|getestet|ausprobiert|probiert)|\bunklar|\bfraglich')
_JEDER = re.compile(r'(?i)\b(?:jede[rnms]?|alle[nr]?|sämtliche[nr]?|beliebige[nr]?|egal,?\s+welche[rnms]?)\s+(?!(?:mit|ohne)\b)(?:(?-i:[a-zäöüß\d])[\w-]*\s+){0,3}(?:[\w-]+\s+)?(?:[\w-]+-)?(?:controller(?!s\b)|gamepad|pad|modell)\w*')
_NICHT = re.compile(r'(?i)\bnicht\s+(?!nur\b)(?:\w+\s+){0,2}$')   # nur direkt davor: „nicht mit jedem", „nicht alle"
_STUECK = re.compile(r'</?(?:p|li|tr|td|th|h[1-6]|div|dt|dd|summary|figcaption|title|ul|ol|table|details|small)\b[^>]*>|\n\s*\n|\n(?=[ \t]*[-*+#] )')   # am Ende: Listenzeilen in llms.txt
_SATZ = re.compile(r'(?<=[.!?])(?<!\(\d\.)\s+(?=[A-ZÄÖÜ„])')      # „Backbone One (2. Gen)" ist kein Satzende


def satz_fehler(satz):
    if not _REMOTE.search(satz) or satz.rstrip().endswith('?'):
        return
    if _NAME.search(satz) and not _WER.search(satz):
        yield f'sagt nicht, woher die Aussage zu PS Remote Play kommt: „{satz[:150]}"'
    if any(not _NICHT.search(satz[:m.start()]) for m in _JEDER.finditer(satz)):
        yield f'verspricht PS Remote Play für jeden Controller: „{satz[:150]}"'


def _saetze(seite):
    kopf = re.findall(r'<meta\b[^>]*\bcontent="([^"]*)"', seite) + re.findall(r'\b(?:alt|title|aria-label)="([^"]*)"', seite)
    kopf += re.findall(r'"(?:text|name|headline|description)":\s*"((?:[^"\\]|\\.)*)"', seite)
    rumpf = re.sub(r'<!--.*?-->|<(script|style)\b.*?</\1>', ' ', seite, flags=re.S)
    for stueck in kopf + _STUECK.split(rumpf):
        yield from _SATZ.split(_glatt(stueck or ''))


def seiten_fehler(datei, seite):
    return sorted({f'{datei} {b}' for satz in _saetze(seite) for b in satz_fehler(satz)})


FAELLE = (
    ('Der GameSir X5 Lite läuft mit PS Remote Play.', 1), ('Der Händler nennt beim S8 PS Remote Play.', 0), ('Laut TechRadar geht am iPhone auch der Backbone One mit PS Remote Play.', 0),
    ('Mit dem Kishi V3 spielst du per PlayStation Remote Play.', 1), ('Remote Play von der PS5 klappt mit dem Nomad.', 1), ('Remote Play von der PS5 klappte im Test mit dem Nomad.', 0),
    ('Geht der Backbone One mit PS Remote Play?', 0), ('PS Remote Play gibt es bei Google Play.', 0), ('Der X5 Lite kostet 36 €.', 0),
    ('PS Remote Play geht mit jedem Controller.', 1), ('PS Remote Play geht nicht mit jedem Controller.', 0), ('PS Remote Play geht mit jedem Controller, ein Kabel brauchst du nicht.', 1), ('Unter iOS kennt PS Remote Play alle Bluetooth-Controller.', 1),
    ('PS5 über Remote Play mit dem Backbone Pro spielen.', 1), ('Sonys Remote Play kennt den X2s.', 1), ('Dank PS-Remote ist der S8 ideal für die PS5.', 1),
    ('Egal, welcher Controller: PS Remote Play nimmt ihn.', 1), ('Der Sony DualSense geht mit PS Remote Play, der Kishi V3 auch.', 1),
    ('Ob der G8 Plus mit PS Remote Play klappt, haben wir nicht geprüft.', 0), ('Xbox Remote Play geht mit dem Kishi V3.', 0),
    ('Perfekt für PS5 Remote Play: der Backbone Pro.', 1), ('Ob der Tessen mit PS Remote Play läuft, wissen wir nicht.', 0), ('Der G8 Plus ist wie gemacht für Remote Play mit der PlayStation.', 1),
    ('Remote Play mit dem G8 Galileo läuft am besten, wenn deine PlayStation am Kabel hängt.', 1), ('Mit PS Remote Play kannst du jedes Gamepad nehmen, kein Problem.', 1),
    ('Deine PS5-Spiele holst du mit dem Kishi V3 bequem und ohne jeden Umweg per Remote Play aufs Handy.', 1), ('Dass PS Remote Play mit jedem Controller geht, stimmt nicht.', 1),
    ('Jeder unserer 28 Controller geht mit PS Remote Play.', 1), ('Alle hier gezeigten Controller laufen mit PS Remote Play.', 1), ('Nicht jeder dieser vier Controller geht mit PS Remote Play.', 0),
    ('PS Remote Play geht nicht nur mit jedem Controller, sondern auch mit Tasten auf dem Bild.', 1), ('Alle Tasten deines Controllers gehen laut Sony auch mit PS Remote Play.', 0),
    ('PS Remote Play ist etwas für alle mit eigenem Controller.', 0),
)


def befunde(wurzel='.'):
    for satz, soll in FAELLE:
        ist = len(list(satz_fehler(satz)))
        if ist != soll:
            yield f'scripts/remoteplay.py: Falltabelle, „{satz}" ergibt {ist} statt {soll} Befunde'
    if len(seiten_fehler('', '- Eins, laut Käufern\n- Backbone Pro: ideal für PS Remote Play\n  - Kishi V3: PS Remote Play ohne Mühe\n+ Vier, laut Käufern')) != 2:
        yield 'scripts/remoteplay.py: Die Listenzeilen in llms.txt werden nicht einzeln geprüft'
    produkte, texte = controller(wurzel), {}
    for datei, pruefe in ((BELEG, lambda t: beleg_fehler(t, produkte)), (ARTIKEL, lambda t: artikel_fehler(t, produkte, wurzel))):
        pfad = os.path.join(wurzel, datei)
        if not os.path.exists(pfad):
            yield f'{datei} fehlt'
            continue
        with open(pfad, encoding='utf-8') as f:
            texte[datei] = f.read()
        yield from pruefe(texte[datei])
    if len(texte) == 2:
        yield from tempo_fehler(texte[ARTIKEL], texte[BELEG])
    belegt = {zellen[0]: zellen[3] for z in texte.get(BELEG, '').splitlines() if z.startswith('|')
              for zellen in [[x.strip() for x in z.strip().strip('|').split('|')]] if len(zellen) == 4}
    tag = (re.findall(r'(?m)^Gelesen am (\d\d\.\d\d\.\d{4}), wo nichts anderes steht', texte.get(BELEG, '')) or [''])[0]
    for p in produkte:
        datei = f'{p["detail"].strip("/")}/index.html'
        if os.path.exists(os.path.join(wurzel, datei)):
            with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
                yield from zeilen_fehler(datei, f.read(), p, belegt.get(p['slug'], ''), tag)
    from gen_vergleich import VERGLEICHE        # erst hier, gen_vergleich liest selbst remoteplay
    for v in VERGLEICHE:
        if os.path.exists(os.path.join(wurzel, v['datei'])):
            with open(os.path.join(wurzel, v['datei']), encoding='utf-8') as f:
                yield from duell_fehler(v['datei'], f.read(), v['sieger'], v['a'], v['b'], {p['slug']: p['name'] for p in produkte})
    for pfad in sorted(glob.glob(os.path.join(wurzel, '**', '*.html'), recursive=True)) + [os.path.join(wurzel, 'llms.txt')]:
        datei = os.path.relpath(pfad, wurzel)
        if datei.split(os.sep)[0] in ('SPC-Gaming-Visuals', 'brain', '.git') or not os.path.exists(pfad):
            continue
        with open(pfad, encoding='utf-8', errors='replace') as f:
            yield from seiten_fehler(datei, f.read())


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    liste = list(befunde())
    print('\n'.join(liste) or 'PS Remote Play: alles belegt')
    sys.exit(1 if liste else 0)

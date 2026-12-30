#!/usr/bin/env python3
"""Welcher unserer Controller mit PS Remote Play läuft, für /blog/ps5-auf-dem-handy-spielen/. Aus Quellen, nicht aus eigenen Tests.

Daraus entstehen drei Bausteine, sync_remoteplay.py setzt sie in den Artikel: die Übersicht je Controller, die Balken zur Verzögerung und die Preiszeile
im Vergleich mit dem PlayStation Portal. Dazu kommt zeile() für den Kasten „Passt an" auf den Produktseiten (kompat.py). Beleg: brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md. Wer hier etwas ändert, ändert
zuerst die Zeile dort.

Geprüft wird (befunde(), aufgerufen von verify.py):
  0. WISSEN nennt jeden Controller aus products.json genau einmal, und in der Belegdatei steht zu jedem derselbe Stand. Wer hinter „laut" steht, steht
     auch in dieser Zeile. „passt nicht" steht genau dort, wo der Controller laut products.json nicht an dieses Handy passt. Die Zahlen aus TEMPO und
     PORTAL_PREIS stehen in der Zeile zu GIGA.
  1. Die Bausteine stehen so im Artikel, wie dieses Skript sie baut. Dazu wird jeder ohne die Funktionen oben aus der fertigen Seite gelesen: Jeder
     Controller steht einmal da, mit dem belegten Stand für iPhone und Android, und was es gerade nicht regulär gibt, trägt „derzeit". Jeder Balken
     nennt die Zahlen aus der Zeile zu GIGA, und alle Balken haben denselben Maßstab. Die Preiszeile nennt den kleinsten und den größten Preis der
     Kaufkarten daneben.
  2. Das Schild einer Kaufkarte im Artikel nennt nur Handys, für die WISSEN das hergibt, und dazu, wer es sagt. Macht der Controller unter Android
     nicht mit, steht im Satz darunter „Android … nicht".
  3. Auf allen Seiten und in llms.txt: Ein Satz, der PS Remote Play und einen unserer Controller nennt, sagt auch, woher das kommt („laut", „nennt",
     „schreibt", eine Quelle beim Namen). Fragen sind ausgenommen. „Jeder Controller geht mit PS Remote Play" ist immer falsch.
  4. Im Kasten „Passt an" jeder Produktseite steht die Zeile „PS5 am Handy?" genau dort, wo WISSEN etwas hergibt. Sie sagt zu iPhone und Android
     dasselbe wie WISSEN, nennt, wer es sagt, und führt zum passenden Abschnitt des Artikels. Sagt ein Satz, dass es geht, läuft oder klappt, nennt er dazu eine
     Quelle aus der Belegzeile. „Wirbt mit PS Remote Play" steht nur, wo der Händler laut Belegzeile die PlayStation nennt.

Was das nicht sieht:
  * ob die Belegdatei die Quelle richtig wiedergibt
  * was außer der Quelle in einer Notiz steht, was sonst im Satz einer Kaufkarte steht, und die Tabelle „Welcher Controller macht mit?". Die ist von Hand
  * bei 2 ein Handy unter anderem Namen („iPhone und Galaxy")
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
BELEG = 'brain/03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md'
PRODUKTE = 'assets/data/products.json'
JA, HAENDLER, UMWEG, NEIN, OFFEN, FREMD = STAND = ('geht', 'händler', 'umweg', 'geht nicht', 'offen', 'passt nicht')
# slug: (Stand am iPhone, Stand unter Android, wer das sagt). Beim Händler steht es schon in der Zelle
WISSEN = {
    'backbone-one-ps': (JA, FREMD, 'laut Sony, bis iPhone 14'),
    'backbone-one-2': (JA, NEIN, 'laut TechRadar, die Generation steht dort nicht. Passt ab iPhone 15'),
    'scuf-nomad': (JA, FREMD, 'laut Test von GamingBible'),
    'razer-kishi-ultra': (OFFEN, UMWEG, 'Tasten erst zuweisen, laut PlayStation LifeStyle, getestet am Android-Handy. Am iPad mini lief es laut Gamereactor, die App steht dort nicht'),
    'abxylute-s8': (HAENDLER, HAENDLER, 'PS5-Spiele auf dem Handy laut einer Rezension zur blauen Fassung, App und Handy unbekannt'),
    'gamesir-x2s': (HAENDLER, HAENDLER, ''),
    'shanwan-bt-white': (HAENDLER, HAENDLER, ''),
    'shanwan-teleskop-black': (HAENDLER, HAENDLER, ''),
    'shanwan-metallic': (HAENDLER, HAENDLER, ''),
    'marsgaming-mgpx': (HAENDLER, HAENDLER, ''),
    'marsgaming-mgpxpro': (HAENDLER, HAENDLER, ''),
    'trust-gxt-rgb': (HAENDLER, NEIN, 'soll unter Android nicht gehen, laut einer Rezension'),
    'gamesir-g8-plus': (OFFEN, UMWEG, 'Tasten erst zuweisen, laut einer Rezension'),
    'hellcool-controller': (HAENDLER, HAENDLER, 'nur mit PlayStation-Tasten, unser Link führt zur Fassung mit Xbox-Tasten'),
    'backbone-pro': (HAENDLER, HAENDLER, 'läuft laut einer Rezension, Handy unbekannt'),
    'gamesir-g8-galileo': (OFFEN, OFFEN, ''),
    'gamesir-x5-lite': (OFFEN, OFFEN, ''),
    'razer-kishi-v3': (OFFEN, OFFEN, ''),
    'razer-kishi-v3-pro': (OFFEN, OFFEN, ''),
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
    'gamesir-g8-plus': 'Unter Android geht PS Remote Play laut einer Rezension nur mit einem Umweg: Du musst die Tasten erst zuweisen. Fürs iPhone haben wir keinen Beleg '
                       'gefunden.',
    'abxylute-s8': 'Der Händler wirbt mit PS Remote Play. Laut einer Rezension zur blauen Fassung laufen PS5-Spiele damit auf dem Handy. Welche App und welches Handy, steht dort nicht.',
    'backbone-pro': 'Der Händler wirbt mit Remote Play von der Konsole. PS Remote Play läuft laut einer Rezension, das Handy steht dort nicht.',
    'marsgaming-mgpxpro': 'Der Händler wirbt mit den Remote-Play-Apps deiner Konsole, die PlayStation nennt er dabei nicht. Einen Test dazu kennen wir nicht.',
    'trust-gxt-rgb': 'Der Händler wirbt mit PS Remote Play. Unter Android soll es laut einer Rezension nicht gehen.',
    'hellcool-controller': 'PS Remote Play geht laut Händler nur in der Fassung mit PlayStation-Tasten. Unser Link führt zur Fassung mit Xbox-Tasten.',
}
WEITER = {JA: ('#einrichten', 'So richtest du es ein'), UMWEG: ('#android', 'Warum Android Ärger macht'), HAENDLER: ('#sortiment', 'Bei welchen es belegt ist')}
# So steht der Stand in der Tabelle: (Klasse, Zeichen, Wort)
ZELLE = {JA: ('ja', '✓', 'geht'), HAENDLER: ('frage', '?', 'laut Händler'), UMWEG: ('teils', '±', 'mit Umweg'), NEIN: ('nein', '✗', 'geht nicht'),
         OFFEN: ('leer', '–', 'offen'), FREMD: ('leer', '–', 'passt nicht')}
WELTEN = ('iPhone', 'Android')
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
    anker, wort = next(WEITER[x] for x in (JA, UMWEG, HAENDLER) if x in staende)
    return f'{AUF_DER_SEITE.get(p["slug"], AUF_DER_SEITE[""])} <a href="/{os.path.dirname(ARTIKEL)}/{anker}">{wort}</a>'


def uebersicht(wurzel='.'):
    """Eine Zeile je Controller, zu dem etwas belegt ist, der Rest in einem Satz. Erst was belegt geht, dann was lieferbar ist, dann nach Bewertung."""
    import produktdaten
    from fotokarte import esc, voller_name
    rang = lambda p: (min(STAND.index(x) for x in wissen(p)[:2]), produktdaten.stock(p) != 'ja', -(produktdaten.bewertung(p)[0] or 0), p['slug'])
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
    import artikelkarten
    for slug, art, schild, warum in artikelkarten.KARTEN[ARTIKEL]['kaufen']:
        *staende, notiz = WISSEN.get(slug, (OFFEN, OFFEN, ''))
        genannt = {stand for welt, stand in zip(WELTEN, staende) if welt in schild}
        if not genannt or genannt - ({JA, HAENDLER} if art == 'offen' else {JA}):
            yield f'{ARTIKEL}: Die Kaufkarte zu {slug} („{schild}") verspricht mehr, als belegt ist {staende}'
        wer = ['Händler'] if HAENDLER in genannt else re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz)
        if not any(name in schild for name in wer):
            yield f'{ARTIKEL}: Die Kaufkarte zu {slug} („{schild}") sagt nicht, von wem das kommt ({", ".join(wer) or "in WISSEN steht niemand"})'
        if staende[1] in (UMWEG, NEIN) and not re.search(r'Android[^.]*\bnicht\b', warum):
            yield f'{ARTIKEL}: Die Kaufkarte zu {slug} sagt nicht, dass er unter Android nicht mitmacht'


def zeilen_fehler(datei, seite, p, belegt):
    """Die Zeile „PS5 am Handy?" auf der fertigen Produktseite gegen WISSEN und die Belegzeile, ohne zeile() und AUF_DER_SEITE."""
    iphone, android, notiz = WISSEN.get(p['slug'], (OFFEN, OFFEN, ''))
    kasten = re.search(r'<div class="kompat-box".*?</div>\s*\n</div>|<div class="kompat-box".*?\n</div>', seite, re.S)
    zeilen = re.findall(r'<strong>PS5 am Handy\?</strong>(.*?)</p>', kasten.group(0) if kasten else '', re.S)
    if len(re.findall(r'PS5 am Handy\?', seite)) != len(zeilen) or len(zeilen) != (0 if {iphone, android} <= {OFFEN, FREMD} else 1):
        yield f'{datei}: Die Zeile „PS5 am Handy?" steht {len(zeilen)} Mal im Kasten „Passt an", zu {p["slug"]} ist belegt: iPhone {iphone}, Android {android}'
        return
    if not zeilen:
        return
    text = _glatt(re.sub(r'<a\b.*?</a>', ' ', zeilen[0], flags=re.S))
    soll = {(JA, 0): r'\bgeht laut [^.,]*\bam iPhone\b', (HAENDLER, 0): r'\bHändler\b', (OFFEN, 0): r'\biPhone haben wir keinen Beleg', (NEIN, 1): r'(?i)\bunter Android\b[^.]*\bnicht\b',
            (UMWEG, 1): r'\bUnter Android geht [^.]*\bnur mit einem Umweg\b', (HAENDLER, 1): r'\bHändler\b'}
    for i, stand in enumerate((iphone, android)):
        if (stand, i) in soll and not re.search(soll[stand, i], text):
            yield f'{datei}: „PS5 am Handy?" sagt zu {WELTEN[i]} nicht, was belegt ist ({stand}): „{text}"'
    if iphone != JA and re.search(r'\bgeht\b[^.]*\biPhone\b', text) or android not in (UMWEG, NEIN) and 'Android' in text:
        yield f'{datei}: „PS5 am Handy?" behauptet mehr, als belegt ist (iPhone {iphone}, Android {android}): „{text}"'
    for wer in re.findall(r'laut (?:Test von |einer )?([^,.]+)', notiz.split('. ')[0]):      # der zweite Satz einer Notiz steht nur in der Übersicht
        if wer not in text:
            yield f'{datei}: „PS5 am Handy?" sagt nicht, dass es von „{wer}" kommt: „{text}"'
    for satz in _SATZ.split(text):
        wer = re.findall(r'\b[Ll]aut (?:eine[mr] |dem |der )?(?:Test von )?([\w-]+)', satz)
        if re.search(r'(?i)\b(?:geht|gehen|läuft|laufen|klappt|klappen|funktionier\w*)\b', satz) and not re.search(r'(?i)\bob\b', satz) and (
                not wer or any(w not in belegt and not (w == 'Händler' and HAENDLER in (iphone, android)) for w in wer)):
            yield f'{datei}: „PS5 am Handy?" sagt, dass es geht, ohne eine Quelle aus der Belegzeile: „{satz}"'
    if re.search(r'\bwirbt mit (?:PS|PlayStation)\b', text) and not re.search(r'\bPlayStation\b|\bPS(?:\s?[45])?\b', belegt):
        yield f'{datei}: „PS5 am Handy?" sagt, der Händler werbe mit PS Remote Play. Die Belegzeile nennt keine PlayStation: „{belegt}"'
    if 'nur mit PlayStation-Tasten' in notiz and not re.search(r'\bnur\b[^.]*\bPlayStation-Tasten\b.*\bXbox-Tasten\b', text):
        yield f'{datei}: „PS5 am Handy?" sagt nicht, dass unser Link zur falschen Fassung führt: „{text}"'
    ziel = 'einrichten' if JA in (iphone, android) else 'android' if UMWEG in (iphone, android) else 'sortiment'
    if re.findall(r'href="([^"]*)"', zeilen[0]) != [f'/blog/ps5-auf-dem-handy-spielen/#{ziel}']:
        yield f'{datei}: „PS5 am Handy?" führt nicht zu #{ziel} im Artikel'


_PS = r'\b(?:PS\s?[45]?|PlayStation(?:\s?[45])?|Sonys?)\b'
_REMOTE = re.compile(rf'(?i){_PS}[^.!?]{{0,100}}\bRemote(?:[\s-]*Play)?\b|\bRemote[\s-]*Play\b[^.!?]{{0,100}}{_PS}')
_NAME = re.compile(r'(?i)\b(?:G8(?:[\s-](?:Plus|Galileo))?|X5[\s-]Lite|X2s|X3[\s-]Pro|GameSir|Kishi\w*|Backbone\w*|abxylute|S8|M4[\s-]Snap\w*|EasySMX|M15|8BitDo|Ultimate[\s-](?:2C|Mobile)|VITURE'
                   r'|Tessen|Trust|GXT\w*|Mylox|ShanWan|Mars[\s-]Gaming|MGP\w*|HELLCOOL|Turtle[\s-]Beach|Atom|Scuf|Nomad)\b')
_WER = re.compile(r'(?i)\blaut\b|\bnenn|\bnannte|\bschreib|\bschrieb|\bbericht|\bsteht\b|\bstand\b|\bhändler|\bhersteller|\bkäufer|\brezens|\bangaben?\b|\bsony(?::|\s+(?:empf|liste|führ|erlaub))|\bsagt\b|\bwirb|\bversprich|\btest\b|\btests\b|\btester|\bgamingbible|\btechradar|\binsider\b'
                  r'|\bvideogamer|\bengadget|\bpc games|\blifestyle\b|\bforum|\bangeblich|\bsolle?n?\b|\bnichts gefunden|\bwissen wir nicht|\bnicht (?:selbst )?(?:geprüft|getestet|ausprobiert|probiert)|\bunklar|\bfraglich')
_JEDER = re.compile(r'(?i)\b(?:jede[rnms]?|alle[nr]?|sämtliche[nr]?|beliebige[nr]?|egal,?\s+welche[rnms]?)\s+(?!(?:mit|ohne)\b)(?:(?-i:[a-zäöüß\d])[\w-]*\s+){0,3}(?:[\w-]+\s+)?(?:[\w-]+-)?(?:controller(?!s\b)|gamepad|pad|modell)\w*')
_NICHT = re.compile(r'(?i)\bnicht\s+(?!nur\b)(?:\w+\s+){0,2}$')   # nur direkt davor: „nicht mit jedem", „nicht alle"
_STUECK = re.compile(r'</?(?:p|li|tr|td|th|h[1-6]|div|dt|dd|summary|figcaption|title|ul|ol|table|details|small)\b[^>]*>|\n\s*\n|\n(?=[ \t]*[-*+#] )')   # am Ende: Listenzeilen in llms.txt
_SATZ = re.compile(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ„])')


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
    for p in produkte:
        datei = f'{p["detail"].strip("/")}/index.html'
        if os.path.exists(os.path.join(wurzel, datei)):
            with open(os.path.join(wurzel, datei), encoding='utf-8') as f:
                yield from zeilen_fehler(datei, f.read(), p, belegt.get(p['slug'], ''))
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

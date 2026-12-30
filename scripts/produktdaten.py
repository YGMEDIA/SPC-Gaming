#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Die Leseregeln fuer products.json, je einmal.

Vorgeschichte: `specs` ist eine LISTE von Paaren, kein Objekt. Jede Stelle, die sie liest,
hat das auf eigene Weise getan, und beide gaengigen Schreibweisen brechen bei einem
Eintrag ab, der nicht genau zwei Elemente hat: `dict(specs)` mit ValueError, und
`for k, v in specs` beim Entpacken. Der Pruefer hat es am 02.10.2026 mit einem
einelementigen Spec-Eintrag gezeigt: verify.py brach in Zeile 430 ab, und der gesamte Lauf
dahinter fand nie statt. Ein Gate, das bei kaputten Daten abbricht statt zu melden, prueft
genau die kaputten Daten nicht -- und meldet dafuer auch die 200 Dinge nicht mehr, die
dahinter gestanden haetten.

Dass die Regel hierher gehoert und nicht in jede Datei, ist an diesem Projekt teuer
gelernt: sechs Gates in verify.py haben rohes Markup gelesen, jedes mit eigener Fassung
derselben Regel, und jeder Fehler musste sechsmal gefunden werden (_klartext). Die
Lesezeit stand in drei Dateien mit drei Formulierungen (lesezeit.py). Und beim Schliessen
GENAU DIESES Befundes habe ich erst eine Fassung in verify.py gebaut, obwohl kompat.py
schon eine hatte -- die elfte Kopie, beim Aufraeumen der zehn.

Noch nicht umgestellt (eigener Befund, nicht hier mitgeloest): die Lesestellen in
audit_prosa.py (Z. 37), gen_longtail.py (56), gen_hubs.py (81), gen_pages.py (38, 171),
sync_product_values.py (78, 133, 421), gen_brand_sections.py -- dazu die zwei eigenen
`Bew.`-Parser in gen_preisfrage.py (54) und verify.py (575), die beim Anlegen von
`bewertung()` hier schon existierten und absichtlich nicht im selben Schritt umgebaut
wurden: Beide sind in Gates verankert, deren Rot/Gruen-Proben an ihren heutigen Zahlen
haengen. Der Umbau ist ein eigenes Arbeitspaket mit eigener Probe -- und gen_preisfrage.py, das
eigene `preis()`, `spec()` und `bewertung()` fuehrt. Dessen `preis()` kennt die
Tausenderpunkt-Regel aus `preis_zahl()` nicht: "1.299 €" waere dort 1 und hier 1299. Heute
hat kein Preis einen Tausenderpunkt (gemessen: 0 von 42; die 7 Preise mit Punkt tragen alle
nur den Abkuerzungspunkt in "ca.", in 6 Schreibweisen von "ca. 30 €" bis "ca. 50 €"), der
Unterschied ist also latent -- und genau diese Liste ist der Ort, an dem die Klasse schon
einmal zu dritt uebersehen wurde (`platformLabel`, `gallery`, `video`, R26). Sie entpacken direkt und
brechen bei denselben Daten ab. gen_brand_sections.py tut das schon heute sichtbar: Es
bricht mit Traceback ab, wenn ein Spec-Wert eine Liste ist. Das ist seit dem 01.10. als
offener Befund in STATUS notiert; verify.py MELDET diesen Abbruch inzwischen als Fehler
("Generator-Abgleich abgebrochen") statt selbst mitzusterben, und das ist der Grund, warum
der Rest dieses Laufs trotzdem prueft.
"""
import re


# §A6-Schwelle: Produkte darunter bekommen eine Warnung statt einer Kaufempfehlung.
# Stand bis zum 04.10.2026 dreimal als Literal im Repo (verify.py, assets/js/finder.js,
# und beim Bau der Bestenlisten waere es das vierte Mal geworden). verify.py prueft die
# Fassung in finder.js gegen diese hier; Python-Seite importiert.
A6_SCHWELLE = 3.8


# Massnahme B9 (Cialdini, Autoritaet am Entscheidungspunkt): Die Beschriftung des
# Detail-Knopfs sagt, WAS den Leser erwartet -- ein eigener Test oder ein Datenblatt.
# Gemessen am 05.10.2026 ueber alle Produktkarten der Site:
#   66 Karten zeigten auf eine Testseite und sagten "Mehr erfahren" -- Signal verschenkt
#   95 zeigten auf ein Datenblatt und sagten "Mehr erfahren" -- nichtssagend
#    2 zeigten auf ein Datenblatt und sagten "Zum Test"       -- schlicht falsch
#   35 + 2 waren richtig beschriftet
# Dazu benannte `main.js` jeden Knopf zur Laufzeit in "Mehr erfahren" um und loeschte
# damit genau die 35, die stimmten. Fuer den Leser mit JavaScript gab es die Unterscheidung
# also nirgends; ohne JavaScript (und damit fuer KI-Crawler, §A2) auf 37 von 200 Karten.
#
# EINE Regel, hier. Bis zum 23.12.2026 fuehrten drei Skripte im Browser eigene Fassungen. Seitdem baut keins
# mehr Karten.
LABEL_TEST = 'Zum Test'
LABEL_DATENBLATT = 'Zum Kurzcheck'


# Verfuegbarkeit. Bis zum 06.10.2026 stand "Verfügbar" 197 Mal als Literal im Markup und
# kam aus NICHTS: products.json hatte kein solches Feld, kein Gate hat die Aussage
# geprueft, und fuenf Renderer haben sie unabhaengig voneinander behauptet. Beim
# Vollabgleich am 06.10. war sie fuer 6 von 42 Produkten nachweislich falsch -- darunter
# der Backbone Pro, der mit "190 € · Verfügbar" bewarb, waehrend Amazon
# "Derzeit nicht verfügbar" sagte und die ASIN auf eine andere umleitete.
#
# Die vier Werte sind absichtlich grob. Amazons "Nur noch 2 auf Lager" ist morgen falsch;
# eine Zahl, die taeglich verfaellt, gehoert nicht in einen Datenkern mit Monats-
# Datenstand. "ja" heisst deshalb: neu bei Amazon kaufbar, Knappheitshinweis eingeschlossen.
STOCK_LABEL = {
    'ja': 'Verfügbar',
    'nein': 'Nicht verfügbar',
    'gebraucht': 'Nur gebraucht',
    'drittanbieter': 'Nur Drittanbieter',
}
# Die CSS-Klasse traegt die Farbe: gruen nur, wenn es wirklich gruen ist.
STOCK_KLASSE = {'ja': 'in-stock', 'nein': 'out-stock',
                'gebraucht': 'used-stock', 'drittanbieter': 'used-stock'}
# Die Kaufbox auf jeder Produktseite ("✓ Auf Amazon verfügbar"). Sie stand als
# Literal im Generator und war damit die 33-fache Ausnahme von der Regel, die das
# Karten-Badge gerade bekommen hat: Auf drei Seiten behauptete sie Verfuegbarkeit,
# waehrend das Schema derselben Seite OutOfStock fuehrte. Gefunden hat das der Pruefer,
# nicht das neue Gate -- weil das Gate nur Karten las.
STOCK_CTA = {
    'ja': '✓ Auf Amazon verfügbar',
    'nein': '✗ Derzeit nicht verfügbar',
    'gebraucht': '✗ Nur noch gebraucht erhältlich',
    'drittanbieter': '✗ Nur über Drittanbieter',
}
# schema.org/ItemAvailability. "InStock" fuer ein nicht kaufbares Produkt ist nicht nur
# unwahr, es ist ein Rich-Results-Risiko (§A4): Google liest das Schema.
STOCK_SCHEMA = {
    'ja': 'https://schema.org/InStock',
    'nein': 'https://schema.org/OutOfStock',
    'gebraucht': 'https://schema.org/OutOfStock',
    'drittanbieter': 'https://schema.org/LimitedAvailability',
}


def stock(p):
    """Der Verfuegbarkeits-Schluessel eines Produkts. Fehlt er, ist das KEIN "ja".

    Ein fehlendes Feld auf "verfuegbar" abzubilden waere genau der Fehler, der
    197 Mal im Markup stand: eine Behauptung ohne Beleg. `formfehler()` meldet jedes
    Produkt ohne gueltigen Wert, und verify.py ruft das auf.
    """
    w = text(p, 'stock').strip()
    return w if w in STOCK_LABEL else ''


def stock_label(p):
    """Was auf der Karte steht. Leer, wenn der Datenkern nichts belegt."""
    return STOCK_LABEL.get(stock(p), '')


def stock_klasse(p):
    return STOCK_KLASSE.get(stock(p), 'out-stock')


# Das Anker-Muster fuer Detail-Knoepfe. Es stand in verify.py und sync_product_values.py
# zeichengleich zweimal -- genau der Anti-Pattern, den sync_product_values.py selbst
# benennt ("Getrennte Muster sind am 30.09. zweimal auseinandergelaufen").
BTN_DETAIL = (r'<a[^>]*href="(?P<z1>[^"]*)"[^>]*class="[^"]*btn-detail[^"]*"[^>]*>'
              r'(?P<t1>[^<]*)</a>'
              r'|<a[^>]*class="[^"]*btn-detail[^"]*"[^>]*href="(?P<z2>[^"]*)"[^>]*>'
              r'(?P<t2>[^<]*)</a>')
# Nur diese Praefixe sind Produktziele; alles andere (Finder, Blog, externe Links) wird
# von der Regel nicht beansprucht.
PRODUKT_PRAEFIXE = ('/produkte/', '/controller/')


def btn_ziel_text(m):
    """(Ziel ohne Query/Anker, Linktext) aus einem BTN_DETAIL-Treffer."""
    ziel = (m.group('z1') or m.group('z2') or '').split('?')[0].split('#')[0]
    text = m.group('t1') if m.group('t1') is not None else m.group('t2')
    return ziel, (text or '')


def detail_label(detail):
    """Was den Leser hinter dem Knopf erwartet. Abgeleitet aus dem Ziel, nie getippt."""
    return LABEL_DATENBLATT if str(detail or '').startswith('/produkte/') else LABEL_TEST


_SYMBOL = {'kuehler': '❄️', 'finger-sleeves': '🧤', 'trigger': '🎯'}


def symbol(p):
    """Das Zeichen, das auf Karten steht, bis das Produktfoto geladen ist."""
    return _SYMBOL.get(text(p, 'platform'), '🎯') if text(p, 'type') == 'zubehoer' else '🎮'


def spec_paare(p):
    """Die lesbaren (Schluessel, Wert)-Paare eines Produkts, beide als String.

    Kaputte Eintraege werden uebersprungen, aber NICHT stumm geschluckt: `formfehler()`
    meldet jeden einzelnen, und verify.py ruft das auf. Nur ueberspringen waere derselbe
    Blindfleck, den `unerfasst()` in sync_lesezeit.py schon einmal hatte -- zaehlen, was
    man findet, und das Gefundene fuer vollstaendig erklaeren.
    """
    if not isinstance(p, dict) or not isinstance(p.get('specs'), (list, tuple)):
        return []
    return [(str(e[0]), '' if e[1] is None else str(e[1]))
            for e in p['specs'] if isinstance(e, (list, tuple)) and len(e) == 2]


def spec(p, feld, default=''):
    """Das Spec-Feld mit genau diesem Schluessel, als String."""
    return next((v for k, v in spec_paare(p) if k == feld), default)


def spec_wie(p, anfang, default=''):
    """Das erste Spec-Feld, dessen Schluessel so beginnt ("Bew" trifft "Bew.")."""
    return next((v for k, v in spec_paare(p) if k.startswith(anfang)), default)


def anschluss(p):
    """Wie ein Controller am Handy hängt: 'usb-c', 'lightning', 'beides', 'bluetooth', 'kabel' oder ''.

    Meist steht das in `Verb.`. Zwei Modelle von Mars Gaming haben USB-C nur für PC und Konsole, am Handy koppeln sie. Bei ihnen
    sagt es das Feld `Am Handy`, sonst stünden sie unter „Beides" und jemand kaufte sie fürs Kabel.
    """
    verb = spec(p, 'Am Handy') or spec(p, 'Verb.')
    if 'BT' in verb or 'Bluetooth' in verb:
        return 'beides' if 'USB' in verb else 'bluetooth'
    if 'Lightning' in verb:
        return 'lightning'
    if 'kabelgebunden' in verb:
        return 'kabel'
    return 'usb-c' if 'USB-C' in verb else ''


def preis_zahl(p):
    """Der Preis als ganze Zahl, oder None wenn keiner lesbar ist.

    str(): Ein Zahlenwert in `price` liess `re.search` mit TypeError abbrechen. Das stand
    an zwei Stellen noch offen, und mein eigener Beweis dafuer hat sie uebersehen, weil
    das Probe-Produkt die Filter davor nicht passierte. Eine Probe an EINEM Produkt
    beweist nichts ueber eine Stelle, die nur bestimmte Produkte erreichen.

    GRENZE: `.replace('.', '')` liest "1.299 €" als 1299; so rechnete die Mehrheit der
    Aufrufstellen schon. Heute traegt kein Preis einen Tausenderpunkt, die Regel ist also
    an keiner Stelle sichtbar. Der Satz hat hier bis R30 "die einzigen Punkte stehen in
    'ca. 40 €'" gelautet und damit eine vollstaendige Aufzaehlung behauptet; gemessen
    tragen 7 der 42 Preise einen Punkt, in 6 Schreibweisen, und keiner davon ist ein
    Tausenderpunkt -- richtig war die Aussage nur in dem, was sie nicht sagte. Darum
    zaehlt der Satz jetzt nicht mehr auf, sondern verify.py prueft die Eigenschaft
    ("Tausenderpunkt im Preis"): Bei einem vierstelligen Preis liest der Textvergleich in
    §A1 auf der SEITENseite weiter "299" und meldete dann einen Fehlalarm, und
    gen_preisfrage.py rechnete STILL mit 1. Dann gehoeren beide Stellen mitgeaendert.
    """
    m = re.search(r'(\d+)', str((p or {}).get('price') or '').replace('.', ''))
    return int(m.group(1)) if m else None


def bewertung(p):
    """(Sterne als float, Anzahl als int) aus `Bew.`, oder (None, None).

    Dasselbe Muster `([\\d,]+)\\s*\\(([\\d.]+)\\)` stand beim Anlegen dieser Funktion an
    drei Stellen einzeln: gen_preisfrage.py, verify.py und die Marken-Tabelle. Die
    Tausenderpunkt-Behandlung der Anzahl ("2.188" -> 2188) ist dabei dieselbe Klasse, die
    `preis_zahl()` als GRENZE fuehrt -- nur dass sie hier NOETIG ist, weil
    vierstellige Bewertungszahlen der Normalfall sind (gemessen: 7 der 28 Controller).

    Die Typsicherheit liegt eine Ebene tiefer: `spec_paare()` gibt jeden Wert schon als
    String zurueck, deshalb steht hier KEIN eigenes `str()`. Der Docstring hat bis R31
    eines begruendet, das im Code nicht steht -- eine Begruendung fuer eine Zeile, die es
    nicht gibt, ist genauso falsch wie eine fehlende Zeile.
    """
    m = re.match(r'([\d,]+)\s*\(([\d.]+)\)', spec_wie(p, 'Bew'))
    if not m:
        return None, None
    return float(m.group(1).replace(',', '.')), int(m.group(2).replace('.', ''))


def sterne_text(wert):
    """4.2 -> "4,2". Deutsche Schreibweise, damit die Zahl im Text der im JSON gleicht."""
    return f'{wert:.1f}'.replace('.', ',')


def anzahl_text(wert):
    """2188 -> "2.188". Dieselbe Schreibweise, in der `Bew.` die Anzahl fuehrt."""
    return f'{wert:,}'.replace(',', '.')


# Die kleine Fassung eines Produktfotos: Der Bildserver liefert jede Groesse ueber das Kuerzel
# im Dateinamen, aus `._SL1500_.jpg` wird `._SL480_.jpg`. Was nicht genau diese Form hat,
# bleibt unveraendert.
KARTENBILD_KANTE = 480
KARTENBILD_FORM = (r'^(https://m\.media-amazon\.com/images/I/[A-Za-z0-9+%-]+)\._(AC_)?SL(\d+)_'
                   r'\.(jpg|png|webp)$')


def bild_in(p, kante):
    """Adresse des Produktfotos mit hoechstens `kante` Pixeln Kantenlaenge, oder '' ohne Foto."""
    bild = text(p, 'img')
    m = re.match(KARTENBILD_FORM, bild)
    if not m or int(m.group(3)) <= kante:
        return bild
    return f'{m.group(1)}._{m.group(2) or ""}SL{kante}_.{m.group(4)}'


def kartenbild(p):
    """Adresse des Produktfotos in Kartengroesse, oder '' ohne Foto."""
    return bild_in(p, KARTENBILD_KANTE)


# Felder, die ueberall als String gelesen werden. Der achtzehnte Pruefbericht hat fuenf
# weitere Abbruchstellen gezeigt, alle derselben Klasse wie die Spec-Werte: `name` als
# Zahl liess `sorted()` mit TypeError abbrechen, `name` als Liste mit "cannot use 'tuple'
# as a set element", `brand` als Zahl dito, `claim` als Zahl liess `re.search` abbrechen,
# `img` als Zahl `.startswith`. Einzeln zu haerten hat in Runde 17 nicht gereicht -- es
# gibt keinen Grund, warum die naechste Lesestelle es besser machen sollte. Deshalb wird
# die FORM hier zentral gemeldet, und die Lesestellen nehmen str().
TEXTFELDER = ('slug', 'asin', 'name', 'brand', 'type', 'platform', 'platformLabel',
              'price', 'stock', 'detail', 'claim', 'img')
LISTENFELDER = ('worksOn', 'specs', 'gallery')
OBJEKTFELDER = ('video',)
# Jedes Feld in products.json MUSS in einer der drei Listen stehen. Ohne diese Regel ist
# die Haertung ein Hase-und-Igel-Spiel: Runde 18 hat die Listen eingefuehrt, Runde 19 hat
# `platformLabel`, `gallery` und `video` darin vermisst und dafuer elf weitere
# Abbruchstellen belegt -- dieselbe Klasse, nur in den Feldern, die ich nicht aufgezaehlt
# hatte. Ein neues Feld erzwingt jetzt eine Entscheidung statt stillschweigend
# ungeprueft zu bleiben.


def text(p, feld, default=''):
    """Ein Textfeld als String. Nie None, nie eine Zahl, nie eine Liste.

    Die breite Typprobe hat nach dem Haerten von vier Einzelstellen weitere Abbrueche
    gefunden, die dasselbe Muster haben:
    `name` als Zahl in einem len(), `name` als None in einem `in`-Test, `platform` und
    `type` als Liste oder Objekt als dict-Schluessel, `worksOn` als Zahl in einem set().
    Zwei Runden Einzelflicken haben gezeigt, dass es keinen Grund gibt, warum die
    naechste Lesestelle es besser machen sollte.
    """
    w = (p or {}).get(feld) if isinstance(p, dict) else None
    return default if w is None else str(w)


def liste(p, feld):
    """Ein Listenfeld als Liste von Strings. Ein Nicht-Listenwert ergibt []."""
    w = (p or {}).get(feld) if isinstance(p, dict) else None
    return [str(x) for x in w] if isinstance(w, (list, tuple)) else []


def formfehler(items):
    """Jede Form, die die Leser oben ueberspringen muessen, als Meldungstext.

    Ohne diese Funktion waere die Haertung ein Blindfleck: Die Leser liefern dann
    stillschweigend '' fuer ein Feld, das in Wahrheit kaputt ist, und jede Aussage
    darueber faellt lautlos aus.
    """
    aus = []
    for p in items or []:
        if not isinstance(p, dict):
            continue   # unten eigene Meldung
        for f in TEXTFELDER:
            if f in p and p[f] is not None and not isinstance(p[f], str):
                aus.append(f"§A1: {p.get('slug')} fuehrt {f} als "
                           f"{type(p[f]).__name__} statt als Text ({p[f]!r}) — jede "
                           f"Aussage, die dieses Feld liest, wird dadurch unzuverlaessig")
        for f in LISTENFELDER:
            if f in p and p[f] is not None and not isinstance(p[f], (list, tuple)):
                aus.append(f"§A1: {p.get('slug')} fuehrt {f} als "
                           f"{type(p[f]).__name__} statt als Liste")
        for f in OBJEKTFELDER:
            if f in p and p[f] is not None and not isinstance(p[f], dict):
                aus.append(f"§A1: {p.get('slug')} fuehrt {f} als "
                           f"{type(p[f]).__name__} statt als Objekt")
        for f in p:
            if f not in TEXTFELDER + LISTENFELDER + OBJEKTFELDER:
                aus.append(f"§A1: {p.get('slug')} fuehrt das Feld \"{f}\", das in "
                           f"scripts/produktdaten.py in keiner Feldliste steht — sein Typ "
                           f"wird dadurch nicht geprueft, und jede Lesestelle kann daran "
                           f"abbrechen. Entweder in TEXTFELDER/LISTENFELDER/OBJEKTFELDER "
                           f"aufnehmen oder das Feld entfernen")
    for p in items or []:
        if not isinstance(p, dict):
            aus.append(f"§A1: products.json enthaelt einen Eintrag, der kein Objekt ist "
                       f"({type(p).__name__}) — er wird von allen Produkt-Gates "
                       f"uebersprungen")
            continue
        if p.get('specs') is not None and not isinstance(p.get('specs'), (list, tuple)):
            aus.append(f"§A1: {p.get('slug')} fuehrt specs als "
                       f"{type(p['specs']).__name__}, erwartet ist eine Liste von Paaren "
                       f"— damit faellt JEDE Spec-Aussage ueber dieses Produkt stumm aus "
                       f"(Bewertung, Verb., Sticks)")
            continue
        for e in (p.get('specs') or []):
            if not (isinstance(e, (list, tuple)) and len(e) == 2):
                aus.append(f"§A1: {p.get('slug')} hat den Spec-Eintrag {e!r}, der kein "
                           f"Paar aus Schluessel und Wert ist — er wird von allen "
                           f"Spec-Gates uebersprungen")
        # Verfuegbarkeit ist Pflicht, nicht optional. Ohne diese Zeile faellt ein Produkt
        # ohne `stock` auf das leere Label zurueck, die Karte zeigt gar keinen Hinweis,
        # und das bleibt unbemerkt -- derselbe stille Ausfall, den `spec_paare()` oben
        # beschreibt. Ein fehlender Beleg muss laut werden, nicht leer.
        if 'stock' not in p:
            aus.append(f"§A5: {p.get('slug')} hat kein Feld \"stock\" — die "
                       f"Verfuegbarkeit auf der Karte waere dann wieder eine Behauptung "
                       f"ohne Beleg. Erlaubt: {', '.join(sorted(STOCK_LABEL))}")
        elif not stock(p):
            aus.append(f"§A5: {p.get('slug')} fuehrt stock={p.get('stock')!r}, erlaubt "
                       f"sind nur {', '.join(sorted(STOCK_LABEL))}")
    return aus

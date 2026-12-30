#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kompatibilitaets-Antwort je Produkt: "Passt an / Passt nicht an" (Massnahme B1).

Warum: Die Buecher-Synthese vom 30.09. nennt als gemeinsame Aussage von Jaeckel und
Sheridan, dass der Wert einer Affiliate-Seite in der Information liegt, die der Shop
nicht gibt. Amazon zeigt Sterne und Specs; es zeigt nicht, ob dieser Controller an das
Telefon in der Hand des Lesers passt. Diese Antwort stand bei uns bisher verstreut im
Fliesstext oder gar nicht.

Warum abgeleitet statt getextet: 42 handgepflegte Kompatibilitaetsbloecke wuerden genauso
altern wie alles andere, was diese Session an veralteten Handtexten gefunden hat. Der
Block entsteht deshalb ausschliesslich aus Feldern von products.json. Bei Controllern sind es fuenf:

  worksOn      welche Plattformen das Produkt bedient
  Verb.        die Anschlussart (Spec-Feld)
  iPhone       "15+", wenn das Listing nur iPhones mit USB-C nennt (Spec-Feld, seit 22.12.2026
               auch fuer Modelle mit Bluetooth: beim EasySMX M15 sitzt der Stecker im Rahmen)
  Handylänge   die Klemmweite aus dem Listing in Millimetern (Spec-Feld, 22.12.2026). Fehlt sie,
               fehlt die Zeile: Aus einer Bildschirmdiagonale in
               Zoll rechnen wir sie nicht, und wir schaetzen nicht.
  Nicht für    Geraete, die der Haendler ausschliesst, obwohl Plattform und Laenge passen (Spec-Feld,
               30.12.2026: Beim abxylute S8 steht die Liste nur auf einem Bild im Angebot)

Bei Zubehoer (seit 22.12.2026):

  Für          Handydicke, Handybreite oder Halterung, so wie der Haendler sie nennt
  Breite, Displaygröße   zweites Mass, wenn es eins gibt
  Hülle        "zählt zur Dicke mit" oder "muss ab, ...". Fehlt das Feld bei einem Trigger, sagt
               der Haendler nichts dazu, und genau das steht dann da.
  Nicht für    was der Haendler ausschliesst

Nichts davon ist erfunden (§A5). Die sechs Controller, denen `Verb.` fehlte, haben den
Wert am 01.10. aus ihrer EIGENEN Review-Seite bekommen, wo er laengst stand.

Die eine Schlussfolgerung, die der Code zieht, ist Geraetegeschichte und keine
Produktbehauptung: Das iPhone 15 ist das erste mit USB-C. Ein kabelgebundener
USB-C-Controller passt daher nicht an iPhone 14 und aelter, ein Lightning-Controller
nicht an iPhone 15 und neuer. Dieselbe Herleitung steht seit Juli in den FAQ mehrerer
Review-Seiten.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Derselbe Leser wie in verify.py. Die eigene Fassung hier hat verify.py am 02.10. mit
# ValueError abbrechen lassen, sobald `specs` ein Objekt statt einer Liste war: Dieses
# Modul ist Teil des Gates, weil verify.py es importiert.
from produktdaten import spec as _spec, liste as _liste, anschluss   # noqa: E402
from iphone import DUO   # noqa: E402


_DICKE = re.compile(r'^(Smartphone|Tablet/iPad)\s*(?:(\d+)\s*[–-]\s*(\d+)|(bis|unter|<)\s*(\d+))\s*mm$')


def _mass_lesbar(fuer):
    """"Smartphone 5–13mm" -> "Handys von 5 bis 13 mm Dicke". Was anders aussieht, bleibt stehen."""
    m = _DICKE.match(fuer)
    if not m:
        return fuer
    geraet = 'Tablets' if m.group(1).startswith('Tablet') else 'Handys'
    if m.group(2):
        return f'{geraet} von {m.group(2)} bis {m.group(3)} mm Dicke'
    return f'{geraet} {"unter" if m.group(4) in ("unter", "<") else "bis"} {m.group(5)} mm Dicke'


def _zubehoer(p):
    """Dieselben drei Teile wie kompat(), fuer Trigger und Kuehler. Finger Sleeves nennen kein Mass."""
    fuer = str(_spec(p, 'Für') or _spec(p, 'Kompatibel') or '').strip()
    if not fuer:
        return None
    ja, nein, hinweis = [_mass_lesbar(fuer)], [], None
    breite = str(_spec(p, 'Breite') or '').strip()
    if breite:
        ja.append(f'{breite} breit')
    zoll = str(_spec(p, 'Displaygröße') or '').strip()
    if zoll:
        ja.append(zoll)
    raus = str(_spec(p, 'Nicht für') or '').strip()
    if raus:
        nein.append(raus)
    huelle = str(_spec(p, 'Hülle') or '').strip()
    if huelle.startswith('muss ab'):
        nein.append('Handys mit Hülle')
        hinweis = f'Die Hülle {huelle}.'
    elif huelle:
        hinweis = (f'Die Hülle {huelle}. Miss dein Handy also mit Hülle, wenn sie beim Spielen '
                   f'dranbleiben soll.')
    elif p.get('platform') == 'trigger':
        geraet = 'Tablet' if ja[0].startswith('Tablets') else 'Handy'
        hinweis = (f'Ob die Hülle mitzählt, sagt der Händler nicht. Miss dein {geraet} so, wie du '
                   f'damit spielen willst.')
    return ja, nein, hinweis


# Weder „Passt an" noch „Passt nicht an": Das Angebot bei Amazon nennt nur Android, der Hersteller auf der eigenen Seite auch das iPhone, und die Tests
# sind uneins. Der Satz verweist auf den Streitpunkt weiter unten auf der Seite (testlage.py). Nennt ein neuer Abzug des Angebots das iPhone, kommt `ios`
# in worksOn und der Eintrag hier weg. Beleg: brain/03-research/raw/messwerte/2026-12-30-8bitdo-ultimate-mobile-tests.md
IPHONE_OFFEN = {
    '8bitdo-ultimate-mobile': 'Beim iPhone gehen die Angaben auseinander: Das Angebot bei Amazon nennt nur Android, 8BitDo selbst inzwischen auch das iPhone. '
                              'Was die Tests dazu schreiben, steht weiter unten.',
}


def kompat(p):
    """(passt_an, passt_nicht_an, hinweis) oder None, wenn die Daten nichts hergeben.

    None ist ausdruecklich ein gueltiges Ergebnis: Die Finger Sleeves fuehren keine
    Massangabe, und "passt an alle Finger" waere eine Behauptung, die wir nicht
    belegen koennen. Lieber kein Block als ein beliebiger.
    """
    verb = _spec(p, 'Verb.') or ''
    # str(): Ein Nicht-String-Wert (Zahl, None, Liste) liess `in` hier mit TypeError
    # statt einer Meldung abbrechen.
    verb = str(verb or '')
    hat_bt = 'BT' in verb or 'Bluetooth' in verb
    lightning = 'Lightning' in verb
    usb_nur = ('USB' in verb) and not hat_bt
    # Bluetooth UND ein Stecker, der fest im Rahmen sitzt: Dann entscheidet der Stecker, welches
    # iPhone hineinpasst. Nur der Datenkern kann das sagen ("BT/USB-C" steht auch beim Backbone
    # Pro, den man lose neben das Handy legen darf), deshalb haengt es am Feld `iPhone`.
    stecker_fest = hat_bt and str(_spec(p, 'iPhone') or '').strip() == '15+'

    if p.get('type') == 'zubehoer':
        return _zubehoer(p)

    # _liste(): worksOn als Zahl oder bool liess den `in`-Test hier mit TypeError
    # abbrechen, und weil verify.py dieses Modul AUFRUFT, starb der ganze Lauf.
    # Die letzte der 13 Abbruchstellen aus den Runden 17 und 18.
    w = _liste(p, 'worksOn')
    ja, nein, hinweis = [], [], None

    if 'android' in w:
        ja.append('Android-Smartphones' + (' mit USB-C' if usb_nur or stecker_fest else ''))
    else:
        nein.append('Android-Smartphones')

    if 'ios' in w:
        if lightning:
            ja.append('iPhone bis 14 (Lightning)')
            nein.append('iPhone 15 und neuer (USB-C)')
        elif usb_nur or stecker_fest:
            ja.append('iPhone ab 15 (USB-C)')
            nein.append('iPhone 14 und älter (Lightning)')
        else:
            ja.append('iPhone')
    elif p.get('slug') in IPHONE_OFFEN:
        hinweis = IPHONE_OFFEN[p['slug']]
    else:
        # Bei einem Funk-Controller ist "passt nicht" ohne Zusatz zu hart.
        nein.append('iPhone' + (' (vom Hersteller nicht vorgesehen)' if hat_bt else ''))

    # Alle Controller mit 'tablet' sind heute Klammern bis zur iPad-mini-Klasse (22.12.2026:
    # fuenf Modelle, hoechstens 216 mm oder 8,8 Zoll). "Tablets" ohne Zusatz haette ein
    # 10-Zoll-Geraet mit versprochen. Kommt ein eigenstaendiges Gamepad mit Tablet-Angabe
    # dazu, braucht diese Zeile einen zweiten Fall.
    if 'tablet' in w:
        ja.append('kleine Tablets (iPad-mini-Klasse)')

    if stecker_fest:
        hinweis = ('Bluetooth kann er auch, der USB-C-Stecker sitzt aber fest im Rahmen. Ein '
                   'iPhone mit Lightning passt deshalb nicht hinein.')
    elif not nein and hat_bt and not hinweis:
        hinweis = ('Der Controller koppelt per Bluetooth und ist damit an keine '
                   'Anschlussart gebunden.')
    # Erst hier: Der Satz zu Bluetooth oben haengt daran, dass keine Plattform wegfaellt.
    raus = str(_spec(p, 'Nicht für') or '').strip()
    if raus:
        nein.append(f'laut Angebot {raus}')
    return (ja, nein, hinweis)


def ausschluss(p):
    """Das Feld „Nicht für" oder ''. Für Karten und Kaufzeilen: Dort fehlt der Kasten „Passt nicht an", der Kaufknopf aber nicht."""
    return str(_spec(p, 'Nicht für') or '').strip()


def nicht_fuer(p):
    """Eine Zeile für den Kopf der Produktseite, nah am Kaufknopf: beim Controller die ersten zwei Geräte, beim Zubehör das ganze Feld."""
    return ausschluss_kurz(p) or (f'Nicht für: {ausschluss(p)}' if ausschluss(p) else '')


def ausschluss_kurz(p):
    """Die ersten zwei Geräte daraus für die schmale Kaufzeile eines Controllers: „Nicht für: Galaxy S25 Ultra, Galaxy Z Fold7 und andere"."""
    teile = [x.strip() for x in ausschluss(p).split(',') if x.strip()] if p.get('type') == 'controller' else []
    return f'Nicht für: {", ".join(teile[:2])}{" und andere" if len(teile) > 2 else ""}' if teile else ''


_KURZ = {'Android-Smartphones': 'Android', 'Android-Smartphones mit USB-C': 'Android', 'iPhone': 'iPhone',
         'iPhone ab 15 (USB-C)': 'iPhone ab 15', 'iPhone bis 14 (Lightning)': 'iPhone bis 14',
         'kleine Tablets (iPad-mini-Klasse)': 'kleine Tablets'}


def laeuft_mit(p):
    """Die Zeile "Läuft mit" auf der Produktkarte ("iPhone ab 15, Android"), oder '' bei Zubehoer.

    Sie kommt aus kompat(), damit Karte und Produktseite nicht zwei Antworten geben. Eine Formulierung, die _KURZ nicht
    kennt, bricht ab: Sonst fiele auf der Karte still ein Geraet weg.
    """
    if p.get('type') != 'controller' or not kompat(p):
        return ''
    kurz = [_KURZ[x] for x in kompat(p)[0]]
    return ', '.join(sorted(kurz, key=lambda x: (not x.startswith('iPhone'), x != 'Android')))


# Das faltbare iPhone hat USB-C, aber aufgeklappt sitzt der Anschluss an der langen Unterkante. „iPhone ab 15" allein haette
# seine Besitzer falsch kaufen lassen (29.12.2026). Zeichnung, Maße und Rechnung: scripts/iphone.py.
_DUO_SEITE = '/blog/controller-iphone-duo/'
_DUO_GETESTET = {'backbone-pro': 'Im Praxistest ging es quer auch zugeklappt nicht. '}      # Belege: 2026-12-29-iphone.md, „Praxistests am Duo"


def duo_satz(p, ja):
    """Was das faltbare iPhone Duo an diesem Controller tut, mit Link. '' heißt: Wir wissen es nicht, also steht nichts da."""
    if 'iPhone ab 15 (USB-C)' in ja or 'iPhone' in ja and anschluss(p) == 'beides':      # auch der Backbone Pro hat den Stecker im Griff
        return (f'Hältst du es aufgeklappt und quer, trifft der Stecker den Anschluss nicht. {_DUO_GETESTET.get(p.get("slug"), "")}'
                f'<a href="{_DUO_SEITE}">Was stattdessen geht</a>')
    m = re.fullmatch(r'(?:(\d+) )?bis (\d+) mm', handylaenge(p))
    if 'iPhone' in ja and m and int(m.group(1) or 0) <= DUO['offen'][0] <= int(m.group(2)):
        return ('Der Länge nach passt es aufgeklappt hinein, der rechte Griff kann dabei aber auf die Seitentaste drücken. '
                f'<a href="{_DUO_SEITE}#praxis">Was Tester am Duo erlebt haben</a>')
    return ''


MASS_HINWEIS = ('Miss die lange Seite deines Geräts, und zwar mit Hülle, falls sie beim Spielen '
                'dranbleiben soll.')


def handylaenge(p):
    """Die Klemmweite aus dem Listing ("110 bis 185 mm") oder ''.

    Eigene Funktion statt eines vierten Elements im Ergebnis von kompat(): verify.py und
    positionierung.py entpacken dort drei.
    """
    if p.get('type') != 'controller':
        return ''
    return str(_spec(p, 'Handylänge') or '').strip()


# Gruppe -> (Adresse, Linktext) unter dem Kasten. Passt das Gerät nicht, stehen dort alle Modelle nach demselben Maß.
WEG = {
    'trigger': ('/zubehoer/trigger/#dicke', 'Alle Trigger nach Handydicke'),
    'kuehler': ('/zubehoer/handy-kuehler/#halterung', 'Welcher Kühler hält an deinem Handy?'),
}


def kompat_html(p, esc):
    """Der fertige Block, oder '' wenn die Daten nichts hergeben.

    `esc` wird hereingereicht, damit Generator und Sync dieselbe Escaping-Regel benutzen —
    zwei Kopien derselben Regel sind am 30.09./01.10. dreimal auseinandergelaufen.
    """
    r = kompat(p)
    if not r:
        return ''
    ja, nein, hinweis = r
    zeilen = [f'<div class="kompat-zeile kompat-ja"><span class="kompat-label">Passt an</span>'
              f'<span class="kompat-werte">{esc(" · ".join(ja))}</span></div>']
    if nein:
        zeilen.append(f'<div class="kompat-zeile kompat-nein">'
                      f'<span class="kompat-label">Passt nicht an</span>'
                      f'<span class="kompat-werte">{esc(" · ".join(nein))}</span></div>')
    mass = handylaenge(p)
    if mass:
        zeilen.append(f'<div class="kompat-zeile kompat-mass">'
                      f'<span class="kompat-label">Handylänge</span>'
                      f'<span class="kompat-werte">{esc(mass)}</span></div>')
    text = ' '.join(t for t in (hinweis, MASS_HINWEIS if mass else None) if t)
    if text:
        zeilen.append(f'<p class="kompat-hinweis">{esc(text)}</p>')
    duo = duo_satz(p, ja) if p.get('type') == 'controller' else ''
    if duo:
        zeilen.append(f'<p class="kompat-hinweis"><strong>iPhone Duo?</strong> {duo}</p>')
    if p.get('type') == 'controller':
        import remoteplay                       # erst hier, remoteplay liest selbst kompat
        ps5 = remoteplay.zeile(p)
        if ps5:
            zeilen.append(f'<p class="kompat-hinweis"><strong>PS5 am Handy?</strong> {ps5}</p>')
    if p.get('platform') in WEG:
        adresse, wort = WEG[p['platform']]
        zeilen.append(f'<p class="kompat-hinweis"><a href="{adresse}">{esc(wort)}</a></p>')
    return ('<div class="kompat-box" aria-label="Kompatibilität">\n  '
            + '\n  '.join(zeilen) + '\n</div>')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bindet eigene Bilder klein ein und setzt die Fotos in die Koepfe der Uebersichtsseiten.

ZWEI AUFGABEN, EINE QUELLE:

1. KLEINE FASSUNGEN. Jedes JPEG aus /assets/img/blog/, ratgeber/, hub/, zeichnung/ und direkt aus
   /assets/img/, das in einer Karte oder unter einer Artikel-Ueberschrift steht, bekommt ein
   `<picture>` mit WebP-Fassungen davor. Anlass (22.12.2026): Die Blog-Uebersicht lud fuer 18
   Vorschaubilder von 150 px Hoehe 2,8 MB, 14 davon in 1.600 px Breite.
   In der Seite schreibt man nur das `<img>`, den Rest setzt dieses Skript.

2. FOTO IM SEITENKOPF. KOPF sagt, welches Bild auf welcher Uebersichtsseite steht. Jedes
   traegt die Beschriftung "Symbolbild (KI-generiert)" (§A7).

Die Fassungen selbst entstehen am Mac mit `cwebp` und `sips`, hier werden sie nur
eingebunden. Welche es gibt, liest das Skript aus dem Ordner: `name-480.webp`,
`name-800.webp`, `name-1200.webp` neben `name.jpg`.

Aufruf:  python3 scripts/sync_bilder.py            schreibt
         python3 scripts/sync_bilder.py --check    prueft nur, Exit 1 bei Abweichung

Was die Pruefung meldet: ein eigenes Bild, das in keinem `<picture>` mit WebP-Fassung steht
(gleich welche Endung und Schreibweise; SVG braucht keine), eine Fassung ueber der Grenze in
MAX_KB (nur blog/, ratgeber/, hub/, zeichnung/ und direkt in assets/img/, nicht home/), eine `name-480.webp`, die nicht 480 px breit ist, ein Bild in einem unbekannten
Rahmen, ein Seitenkopf ohne sein Foto, eine Datei, deren Endung nicht zum Inhalt passt
(`hall-effect.jpg` war bis zum 22.12.2026 ein AVIF).
WAS SIE NICHT KANN: sagen, ob ein Bild zum Thema der Seite passt oder die kleine Fassung
dasselbe Motiv zeigt; Bilder aus CSS oder JavaScript sehen; pruefen, ob eine WebP-Quelle
von Hand auf eine zu grosse Datei zeigt.
"""
import glob
import html
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUR_PRUEFEN = '--check' in sys.argv[1:]

# Obergrenze je Fassung in KB. Gemessen am 22.12.2026: groesste 480er 21, 800er 43, 1200er 47,
# ohne home/: Die Fotos der Startseite prueft diese Grenze nicht.
MAX_KB = {480: 35, 800: 70, 1200: 90}

# Rahmen, in denen ein Bild stehen darf, mit der Breite, die es dort einnimmt
RAHMEN = {
    'article-thumb': '(max-width: 600px) 100vw, 400px',
    'article-hero-img': '(max-width: 800px) 100vw, 760px',
    'cat-bild': '(max-width: 860px) 50vw, 280px',
    'magazin-bild': '(max-width: 900px) 100vw, 640px',          # Startseite, der grosse Beitrag
    'magazin-klein': '(max-width: 560px) 116px, (max-width: 1000px) 50vw, 290px',
    'emo-bild': '(max-width: 860px) 100vw, 520px',              # Startseite, blaues Band
    'streifen-bild': '(max-width: 700px) 50vw, 300px',          # Startseite, die zwei Streifen zu Samsung und iPhone
    'band-bild': '(max-width: 640px) 100vw, 560px',             # /zubehoer/, der breite Streifen zum Gaming-Handy
}
KOPF_SIZES = '(max-width: 899px) 100vw, 420px'
KOPF_BREITEN = (480, 800)          # mehr braucht der Rahmen nicht: 420 px, auf dem Handy flach

# Seite -> (Bild ohne Endung, Alternativtext). Ein dritter Wert setzt den Bildausschnitt auf
# dem Handy (object-position) und die Beschriftung nach links, wenn das Motiv rechts unten sitzt.
KOPF = {
    'controller/index.html': (
        'hub/handy-controller-wohnzimmer',
        'Zwei Hände halten ein Handy in einem Teleskop-Controller, im Hintergrund ein helles Wohnzimmer'),
    'controller/ios/index.html': (
        'hub/controller-usb-c-stecker',
        'Nahaufnahme: Der USB-C-Stecker wird in ein Handy gesteckt, das im Controller sitzt'),
    'controller/android/index.html': (
        'hub/handy-in-controller-einsetzen',
        'Zwei Hände setzen ein Handy in einen ausgezogenen Teleskop-Controller ein'),
    'controller/universal/index.html': (
        'blog/controller-mit-handy-verbinden',
        'Kabelloses Gamepad neben einem Smartphone, verbunden durch eine blaue Lichtspur'),
    'controller/tablet/index.html': (
        'blog/controller-fuer-tablet',
        'Tablet auf einem Ständer mit kabellosem Gamepad davor, in blauem Licht', '50% 96%'),
    'controller/mini-gamepad/index.html': (
        'hub/mini-gamepad-in-der-hand',
        'Kleines schwarzes Gamepad auf einer offenen Handfläche, daneben eine Jeansjacke'),
    'controller/beste/index.html': (
        'blog/was-kostet-ein-handy-controller',
        'Drei Smartphone-Controller auf aufsteigenden Podesten in blauem Licht'),
    'zubehoer/index.html': (
        'blog/mobile-gaming-setup',
        'Controller, Kühler, Trigger, Finger Sleeves und Kabel, von oben auf dunklem Tisch'),
    'zubehoer/finger-sleeves/index.html': (
        'blog/finger-sleeves-sinnvoll',
        'Nahaufnahme: Finger mit Gaming-Sleeves tippen auf ein feuchtes, leuchtendes Display'),
    'zubehoer/handy-kuehler/index.html': (
        'blog/handy-kuehler-sinnvoll',
        'Handy-Rückseite mit aufgesetztem Lüfter-Kühler, kalte Luft im blauen Licht'),
    'zubehoer/trigger/index.html': (
        'hub/trigger-am-handy',
        'Zwei Hände spielen am Handy, oben am Rand klemmen zwei Trigger'),
    'vergleich/index.html': (
        'blog/gamesir-oder-backbone',
        'Zwei Controller-Hälften in Weiß und Blau stehen sich gegenüber, dazwischen Funken'),
    'geschenke/index.html': (
        'blog/geschenke-fuer-mobile-gamer',
        'Smartphone-Controller vor einem blauen Geschenk mit Schleife und Tannenzweig'),
}

fehler = []


def lies(pfad):
    with open(os.path.join(ROOT, pfad), encoding='utf-8') as f:
        return f.read()


def jpeg_masse(pfad):
    """Breite und Hoehe aus dem SOF-Abschnitt. None, wenn die Datei fehlt oder kein JPEG ist."""
    if not os.path.isfile(pfad):
        return None
    with open(pfad, 'rb') as f:
        b = f.read()
    if b[:2] != b'\xff\xd8':
        return None
    i = 2
    while i + 9 < len(b):
        if b[i] != 0xFF:
            i += 1
            continue
        marke = b[i + 1]
        if marke in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            hoehe, breite = struct.unpack('>HH', b[i + 5:i + 9])
            return breite, hoehe
        if marke == 0xFF or marke == 0x01 or 0xD0 <= marke <= 0xD9:
            i += 2 if marke != 0xFF else 1
            continue
        i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
    return None


def webp_breite(b):
    """Breite aus dem Kopf einer WebP-Datei (VP8, VP8L oder VP8X). None, wenn unlesbar."""
    if b[12:16] == b'VP8X':
        return 1 + int.from_bytes(b[24:27], 'little')
    if b[12:16] == b'VP8L':
        return 1 + (int.from_bytes(b[21:25], 'little') & 0x3FFF)
    if b[12:16] == b'VP8 ' and b[23:26] == b'\x9d\x01\x2a':
        return int.from_bytes(b[26:28], 'little') & 0x3FFF
    return None


def fassungen(basis, breiten=None):
    """[(480, '/assets/img/…-480.webp'), …] aus dem Ordner, aufsteigend."""
    treffer = []
    for pfad in glob.glob(os.path.join(ROOT, 'assets/img', basis + '-*.webp')):
        m = re.fullmatch(re.escape(os.path.basename(basis)) + r'-(\d+)\.webp', os.path.basename(pfad))
        if m and (breiten is None or int(m.group(1)) in breiten):
            treffer.append((int(m.group(1)), f'/assets/img/{basis}-{m.group(1)}.webp'))
    return sorted(treffer)


def quelle(basis, sizes, breiten=None):
    menge = fassungen(basis, breiten)
    if not menge:
        fehler.append(f'/assets/img/{basis}.jpg hat keine kleine Fassung ({os.path.basename(basis)}-480.webp fehlt)')
        return ''
    satz = ', '.join(f'{pfad} {breite}w' for breite, pfad in menge)
    return f'<source type="image/webp" srcset="{satz}" sizes="{sizes}">'


# ---------- 1 · Bilder in Karten und Artikeln ----------
_BILD = r'<img\b[^>]*\bsrc="/assets/img/(?P<basis>(?:(?:blog|ratgeber|hub|zeichnung)/)?[^"/]+)\.jpg"[^>]*>'
_FREMD = re.compile(r'(?:https?:)?//(?!(?:www\.)?smartphone-controller\.com(?![\w.-]))|data:', re.I)
_IM_RAHMEN = re.compile(
    r'(?P<auf><(?:div|figure|span)\b[^>]*\bclass="(?:[^"]*\s)?(?P<art>' + '|'.join(RAHMEN) +
    r')(?:\s[^"]*)?"[^>]*>\s*)(?:<picture>\s*(?:<source\b[^>]*>\s*)*)?(?P<img>' + _BILD + r')(?:\s*</picture>)?')


def bilder(text, datei):
    def ersetze(m):
        q = quelle(m.group('basis'), RAHMEN[m.group('art')])
        return f'{m.group("auf")}<picture>{q}{m.group("img")}</picture>' if q else m.group(0)
    im_rahmen = [m.group('basis') for m in _IM_RAHMEN.finditer(text)]
    ausser_kopf = _KOPFBILD.sub('', text)
    alle = [m.group('basis') for m in re.finditer(_BILD, ausser_kopf)]
    if len(alle) != len(im_rahmen):
        rest = list(alle)
        for b in im_rahmen:
            rest.remove(b)
        fehler.append(f'{datei}: Bild ausserhalb der bekannten Rahmen ({", ".join(sorted(set(rest)))}) '
                      f'— Rahmen: {", ".join(RAHMEN)}')
    return _IM_RAHMEN.sub(ersetze, text)


def ohne_fassung(text, datei):
    """Eigene Bilder, die in keinem <picture> mit WebP-Quelle stehen. Hier faellt auf, was
    `_BILD` nicht liest und `bilder` deshalb nicht umbaut: .jpeg, .JPG, .png, ein grosses WebP
    direkt im src, einfache Anfuehrungszeichen, die ausgeschriebene Adresse."""
    rest = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
    rest = re.sub(r'<picture\b.*?</picture>', lambda m: ' ' if re.search(
        r'type\s*=\s*["\']?image/webp', m.group(0), re.I) else m.group(0), rest, flags=re.S | re.I)
    for tag in re.findall(r'<img\b[^>]*>', rest, re.I):
        m = re.search(r'(?<![\w-])src\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', tag, re.I)
        ziel = next((g for g in m.groups() if g is not None), '').strip() if m else ''
        if not ziel or _FREMD.match(ziel) or re.fullmatch(_BILD, tag):
            continue                            # fremd, oder `bilder` hat es schon gemeldet
        if not re.split(r'[?#]', ziel)[0].lower().endswith('.svg'):
            fehler.append(f'{datei}: {ziel} steht in keinem <picture> mit WebP-Fassung. Erwartet: '
                          f'JPEG mit der Endung .jpg, daneben name-480.webp, im src "/assets/img/…"')


# ---------- 2 · Foto im Seitenkopf ----------
_START = '<!-- KOPFBILD:START (scripts/sync_bilder.py, nicht von Hand editieren) -->'
_ENDE = '<!-- KOPFBILD:ENDE -->'
_KOPFBILD = re.compile(r'\s*<!-- KOPFBILD:START.*?<!-- KOPFBILD:ENDE -->', re.S)
_SEITENKOPF = re.compile(r'<section class="page-hero(?: mit-bild)?">(?P<inhalt>.*?)(?P<zu>\s*</div>\s*</section>)', re.S)


def kopfbild(text, datei):
    nackt = _KOPFBILD.sub('', text)
    nackt = nackt.replace('<section class="page-hero mit-bild">', '<section class="page-hero">')
    if datei not in KOPF:
        return nackt
    m = _SEITENKOPF.search(nackt)
    if not m:
        fehler.append(f'{datei}: kein <section class="page-hero"> gefunden, das Foto hat keinen Platz')
        return text
    basis, alt, *ausschnitt = KOPF[datei]
    masse = jpeg_masse(os.path.join(ROOT, 'assets/img', basis + '.jpg'))
    if not masse:
        fehler.append(f'{datei}: /assets/img/{basis}.jpg fehlt oder ist kein JPEG')
        return text
    q = quelle(basis, KOPF_SIZES, KOPF_BREITEN)
    if not q:
        return text
    bild = (f'\n    {_START}\n    <figure class="kopf-bild"><picture>{q}'
            f'<img src="/assets/img/{basis}.jpg" width="{masse[0]}" height="{masse[1]}" '
            f'alt="{html.escape(alt)}" fetchpriority="high"'
            + (f' style="object-position:{ausschnitt[0]}"' if ausschnitt else '') + '></picture>'
            f'<figcaption class="symbolbild{" symbolbild-links" if ausschnitt else ""}">'
            f'Symbolbild (KI-generiert)</figcaption></figure>\n    {_ENDE}')
    return (nackt[:m.start()] + '<section class="page-hero mit-bild">' + m.group('inhalt') + bild
            + m.group('zu') + nackt[m.end():])


# ---------- 3 · Die Dateien selbst ----------
_ANFANG = {'.jpg': (b'\xff\xd8',), '.jpeg': (b'\xff\xd8',), '.png': (b'\x89PNG',),
           '.gif': (b'GIF8',), '.svg': (b'<svg', b'<?xml', b'<!--')}


def pruefe_dateien():
    for pfad in sorted(glob.glob(os.path.join(ROOT, 'assets/img/**/*'), recursive=True)):
        endung = os.path.splitext(pfad)[1].lower()
        kurz = os.path.relpath(pfad, ROOT)
        if not os.path.isfile(pfad):
            continue
        with open(pfad, 'rb') as f:
            kopf = f.read(64)
        if endung == '.webp':
            echt = kopf[:4] == b'RIFF' and kopf[8:12] == b'WEBP'
        elif endung in _ANFANG:
            echt = kopf.lstrip().startswith(_ANFANG[endung])
        else:
            continue
        if not echt:
            fehler.append(f'{kurz}: Der Inhalt passt nicht zur Endung {endung}')
        m = re.search(r'-(\d+)\.webp$', kurz)
        if m and echt and webp_breite(kopf) != int(m.group(1)):
            fehler.append(f'{kurz}: ist {webp_breite(kopf)} px breit, der Name sagt {m.group(1)}')
        if m and int(m.group(1)) in MAX_KB and os.path.dirname(kurz).rsplit('/', 1)[-1] in ('blog', 'ratgeber', 'hub', 'zeichnung', 'img'):
            kb = os.path.getsize(pfad) / 1024
            if kb > MAX_KB[int(m.group(1))]:
                fehler.append(f'{kurz}: {kb:.0f} KB, erlaubt sind {MAX_KB[int(m.group(1))]} KB bei {m.group(1)} px')


def main():
    geaendert = []
    for datei in KOPF:
        if not os.path.isfile(os.path.join(ROOT, datei)):
            fehler.append(f'{datei}: steht in KOPF, die Seite gibt es nicht')
    seiten = sorted(os.path.relpath(p, ROOT) for p in
                    glob.glob(os.path.join(ROOT, '**/*.html'), recursive=True))
    for datei in seiten:
        if datei.startswith(('brain/', 'SPC-Gaming-Visuals/')):
            continue
        alt = lies(datei)
        neu = kopfbild(bilder(alt, datei), datei)
        ohne_fassung(neu, datei)
        if neu != alt:
            geaendert.append(datei)
            if not NUR_PRUEFEN:
                with open(os.path.join(ROOT, datei), 'w', encoding='utf-8') as f:
                    f.write(neu)
    pruefe_dateien()
    for f in fehler:
        print(f'FEHLER {f}')
    if NUR_PRUEFEN:
        for d in geaendert:
            print(f'WUERDE AENDERN {d}')
    print(f'{len(geaendert)} Datei(en) {"waeren geaendert" if NUR_PRUEFEN else "geschrieben"}, '
          f'{len(KOPF)} Seitenkoepfe mit Foto, {len(fehler)} Fehler')
    return 1 if fehler or (NUR_PRUEFEN and geaendert) else 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut den Favicon-Satz aus der Bildmarke in assets/img/brand/.

Bis zum 20.12.2026 hatte die Domain KEIN Favicon: keine favicon.ico, kein
<link rel="icon"> auf einer der 129 Seiten. Browser-Tab, Lesezeichen, Verlauf und
die Trefferliste bei Google zeigten das leere Standardsymbol. Seit dem Pinterest-Konto
existiert eine Bildmarke (dunkles Navy, zwei blaue Griffe, weisses Handy dazwischen) --
sie lag nur nirgends auf der Seite selbst.

Quelle der Form ist assets/img/brand/logo-mark.svg. Die Rasterstufen leitet dieses
Script aus assets/img/brand/logo-mark-1024.png ab, dem bereits im Repo liegenden
Rasterbild derselben Marke (gen_pins.py nutzt die 512er-Stufe). Verkleinert wird mit
`sips`, weil auf diesem Mac weder ImageMagick noch Pillow noch ein SVG-Rasterizer
installiert ist -- geprueft am 20.12.2026.

Erzeugt:
  favicon.ico                      16 + 32 + 48, klassisches ICO (BMP 24 bpp)
  favicon.svg                      aus logo-mark.svg abgeleitet, ohne feste Pixelmasse
  apple-touch-icon.png             180x180, iOS-Homescreen
  assets/img/brand/icon-192.png    Android/PWA
  assets/img/brand/icon-512.png    Android/PWA, Splash
  site.webmanifest                 verweist auf die beiden PNG-Stufen

WARUM BMP UND NICHT PNG IM ICO: Ein ICO darf PNG-Daten tragen, und jeder aktuelle
Browser liest das. Der Favicon-Abholer von Google ist aber genau die Stelle, wegen der
das ICO ueberhaupt noch gebaut wird, und fuer den ist die klassische BMP-Fassung der
belegte Weg. 11 kB Mehrkosten gegenueber PNG-im-ICO, einmalig.

WARUM EIN EIGENES ICO-SCHREIBEN: `sips` kann kein .ico (nur .icns, und das liest kein
Browser), `iconutil` ebenfalls nicht. Das ICO-Format ist aber nur ein Verzeichnis plus
BITMAPINFOHEADER; sips liefert mit `-s format bmp` genau die Pixeldaten dafuer.

Aufruf:  python3 scripts/gen_favicon.py                      (bauen)
         python3 scripts/gen_favicon.py --check              (Bestand pruefen)
         python3 scripts/gen_favicon.py --marke-bestaetigen  (nach Markenwechsel)

--check kommt OHNE sips aus und laeuft deshalb auch in CI auf Linux. Geprueft wird die
Struktur, nicht die Bytegleichheit: dass jede Stufe existiert, dass das ICO-Verzeichnis
genau 16/32/48 fuehrt und jeder Eintrag die Masse traegt, die sein BITMAPINFOHEADER
auch wirklich hat, dass die PNG-Stufen die Masse ihres Dateinamens haben und dass
favicon.svg die Ableitung aus logo-mark.svg ist. Was --check NICHT beweist: dass die
Rasterstufen dieselbe Form zeigen wie die SVG-Marke. Dafuer braucht es einen
Rasterizer; die Form ist Augenarbeit geblieben.
"""
import json
import os
import re
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

MARKE_SVG = 'assets/img/brand/logo-mark.svg'
MARKE_PNG = 'assets/img/brand/logo-mark-1024.png'

# Die Marke hat zwei Quellen, und niemand kann sie hier ineinander ueberfuehren: die
# Form steht in der SVG, die Rasterstufen stammen alle aus der PNG, und ein
# SVG-Rasterizer ist auf diesem Rechner nicht installiert. Ohne Bindung zerfaellt das
# bei der ersten Markenaenderung lautlos: wer nur die SVG anfasst, bekommt eine neue
# Marke in Kopf und Fuss (die haengt an der SVG) und die ALTE im Browser-Tab (die haengt
# an der PNG) -- zwei verschiedene Marken auf derselben Seite, und jedes Gate gruen.
# Nachgestellt am 20.12.2026 und genau so eingetreten.
# marke-stand.json ist der Beleg, dass beide Dateien zuletzt ZUSAMMEN bestaetigt wurden,
# gefuehrt als Inhalts-Hash. Aendert sich eine von beiden allein, faellt das auf.
# WAS DIESER BELEG NICHT IST: eine Aussage darueber, ob die PNG die SVG zeigt. Das kann
# hier niemand pruefen. Er sagt nur: ein Mensch hat die beiden einmal zusammen
# abgenommen, und seitdem hat sich keine der beiden hinter dem Ruecken der anderen
# geaendert.
MARKE_STAND = 'assets/img/brand/marke-stand.json'

ICO_STUFEN = [16, 32, 48]
ICO_DATEI = 'favicon.ico'
SVG_DATEI = 'favicon.svg'
APPLE_DATEI = 'apple-touch-icon.png'
APPLE_GROESSE = 180
PWA_STUFEN = {192: 'assets/img/brand/icon-192.png',
              512: 'assets/img/brand/icon-512.png'}
MANIFEST = 'site.webmanifest'

NAVY = '#0b2540'


# ---------------------------------------------------------------- SVG ableiten

def svg_soll():
    """favicon.svg aus logo-mark.svg ableiten.

    Einzige Aenderung: die festen width/height fallen weg. Ein Favicon wird in jeder
    Groesse zwischen 16 und 192 Pixeln ausgespielt; die Marke soll dabei dem viewBox
    folgen und nicht an 512 Pixeln kleben. Alles andere bleibt zeichengleich, damit
    die Form nachweisbar dieselbe ist und nicht zur zweiten Pflegestelle wird.
    """
    quelle = open(MARKE_SVG, encoding='utf-8').read()
    ohne = re.sub(r'\s+width="512"\s+height="512"', '', quelle, count=1)
    if ohne == quelle:
        raise SystemExit(f'FEHLER: {MARKE_SVG} fuehrt nicht mehr width="512" '
                         f'height="512" — Ableitung von {SVG_DATEI} pruefen')
    return ohne


# ---------------------------------------------------------------- PNG lesen

def _hash(pfad):
    import hashlib
    return hashlib.sha256(open(pfad, 'rb').read()).hexdigest()[:16]


def marke_stand_soll():
    return json.dumps({MARKE_SVG: _hash(MARKE_SVG), MARKE_PNG: _hash(MARKE_PNG)},
                      indent=2) + '\n'


def marke_stand_pruefen():
    """Gibt eine Fehlermeldung zurueck, oder None."""
    for pfad in (MARKE_SVG, MARKE_PNG):
        if not os.path.exists(pfad):
            return f'{pfad} fehlt — die Bildmarke ist damit unbelegt'
    if not os.path.exists(MARKE_STAND):
        return (f'{MARKE_STAND} fehlt — ohne ihn ist nicht belegt, dass {MARKE_SVG} und '
                f'{MARKE_PNG} dieselbe Marke zeigen '
                f'(python3 scripts/gen_favicon.py --marke-bestaetigen)')
    stand = json.load(open(MARKE_STAND, encoding='utf-8'))
    abweichung = [p for p in (MARKE_SVG, MARKE_PNG) if stand.get(p) != _hash(p)]
    if abweichung:
        return (f'{" und ".join(abweichung)} hat sich seit der letzten gemeinsamen '
                f'Abnahme geaendert. Wurde die Marke geaendert, muss BEIDES nachgezogen '
                f'werden: {MARKE_PNG} neu aus {MARKE_SVG} rendern (hier gibt es keinen '
                f'Rasterizer), danach "python3 scripts/gen_favicon.py '
                f'--marke-bestaetigen" und "python3 scripts/gen_favicon.py". Sonst zeigt '
                f'der Browser-Tab eine andere Marke als Kopf- und Fusszeile')
    return None


def png_masse(pfad):
    """Breite/Hoehe aus dem IHDR eines PNG. Ohne Fremdbibliothek, damit --check
    auch auf einem Rechner ohne Pillow laeuft."""
    with open(pfad, 'rb') as f:
        kopf = f.read(24)
    if kopf[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError(f'{pfad} ist kein PNG')
    return struct.unpack('>II', kopf[16:24])


# ---------------------------------------------------------------- ICO schreiben

def bmp_lesen(pfad):
    """Pixeldaten aus einem 24-bpp-BMP von sips holen: (breite, hoehe, zeilen).

    `zeilen` ist von OBEN nach unten sortiert, egal wie das BMP es speichert. sips
    schreibt top-down (negative biHeight), das ICO braucht bottom-up -- ohne diese
    Normalisierung stuende die Marke im Tab auf dem Kopf.
    """
    roh = open(pfad, 'rb').read()
    if roh[:2] != b'BM':
        raise ValueError(f'{pfad} ist kein BMP')
    versatz = struct.unpack('<I', roh[10:14])[0]
    breite, hoehe, ebenen, bits = struct.unpack('<iihh', roh[18:30])
    kompression = struct.unpack('<I', roh[30:34])[0]
    if bits != 24 or kompression != 0:
        raise ValueError(f'{pfad}: erwartet 24 bpp unkomprimiert, gefunden '
                         f'{bits} bpp, Kompression {kompression}')
    topdown = hoehe < 0
    hoehe = abs(hoehe)
    schritt = ((breite * 3 + 3) // 4) * 4
    zeilen = [roh[versatz + i * schritt: versatz + i * schritt + breite * 3]
              for i in range(hoehe)]
    if not topdown:
        zeilen.reverse()
    return breite, hoehe, zeilen


def ico_bauen(bmps):
    """Ein ICO aus mehreren 24-bpp-Bildern zusammensetzen.

    Aufbau: ICONDIR (6 Byte) · je Stufe ein ICONDIRENTRY (16 Byte) · dann je Stufe
    ein BITMAPINFOHEADER mit DOPPELTER Hoehe (Bild + AND-Maske), die Pixelzeilen
    bottom-up und eine AND-Maske aus Nullen (alles deckend; die Marke ist ein voller
    Navy-Block, sie braucht keine Transparenz).
    """
    bloecke = []
    for breite, hoehe, zeilen in bmps:
        maskenschritt = ((breite + 31) // 32) * 4
        kopf = struct.pack('<IiiHHIIiiII',
                           40,                 # biSize
                           breite,             # biWidth
                           hoehe * 2,          # biHeight: Bild + Maske
                           1,                  # biPlanes
                           24,                 # biBitCount
                           0,                  # biCompression
                           0,                  # biSizeImage
                           0, 0, 0, 0)         # Aufloesung, Farbtabelle
        bild = b''.join(reversed(zeilen))      # bottom-up
        maske = b'\x00' * (maskenschritt * hoehe)
        bloecke.append(kopf + bild + maske)

    kopf = struct.pack('<HHH', 0, 1, len(bloecke))
    versatz = 6 + 16 * len(bloecke)
    verzeichnis = b''
    for (breite, hoehe, _), block in zip(bmps, bloecke):
        verzeichnis += struct.pack('<BBBBHHII',
                                   breite if breite < 256 else 0,
                                   hoehe if hoehe < 256 else 0,
                                   0, 0, 1, 24, len(block), versatz)
        versatz += len(block)
    return kopf + verzeichnis + b''.join(bloecke)


def ico_lesen(pfad):
    """Das ICO-Verzeichnis zurueckgeben: [(breite_eintrag, hoehe_eintrag,
    breite_header, hoehe_header, bits)]. Fuer --check, ohne Fremdbibliothek."""
    roh = open(pfad, 'rb').read()
    res, typ, anzahl = struct.unpack('<HHH', roh[:6])
    if res != 0 or typ != 1:
        raise ValueError(f'{pfad}: kein ICO (reserved={res}, type={typ})')
    eintraege = []
    for i in range(anzahl):
        b, h, _farben, _res, _ebenen, bits, groesse, versatz = \
            struct.unpack('<BBBBHHII', roh[6 + 16 * i: 22 + 16 * i])
        kopfgroesse = struct.unpack('<I', roh[versatz:versatz + 4])[0]
        if kopfgroesse != 40:
            raise ValueError(f'{pfad}: Eintrag {i} traegt keinen '
                             f'BITMAPINFOHEADER (biSize={kopfgroesse})')
        hb, hh = struct.unpack('<ii', roh[versatz + 4: versatz + 12])
        hbits = struct.unpack('<H', roh[versatz + 14: versatz + 16])[0]
        if versatz + groesse > len(roh):
            raise ValueError(f'{pfad}: Eintrag {i} zeigt ueber das Dateiende hinaus')
        eintraege.append((b or 256, h or 256, hb, hh, hbits))
    return eintraege


# ---------------------------------------------------------------- Manifest

def manifest_soll():
    """site.webmanifest als Text. Bewusst knapp: Name, Startadresse, Farben, Icons.

    `display: browser` statt `standalone` -- diese Seite ist ein Fachportal mit
    Affiliate-Links nach aussen, keine App. Standalone nimmt dem Nutzer die
    Adresszeile und damit den sichtbaren Beleg, auf welcher Domain er steht.
    """
    icons = [{'src': '/' + PWA_STUFEN[g], 'sizes': f'{g}x{g}', 'type': 'image/png'}
             for g in sorted(PWA_STUFEN)]
    daten = {
        'name': 'smartphone-controller.com',
        # Unter dem Symbol auf dem Homescreen steht der Kurzname, und Android schneidet
        # ihn bei etwa zwoelf Zeichen ab. "SPC" ist die interne Abkuerzung des Repos und
        # sagt einem Besucher nichts; "Controller" sagt zusammen mit dem Symbol, worum
        # es geht.
        'short_name': 'Controller',
        'description': 'Unabhängige Tests und Vergleiche für '
                       'Smartphone-Gaming-Controller und Zubehör.',
        'lang': 'de',
        'start_url': '/',
        'scope': '/',
        'display': 'browser',
        'background_color': '#ffffff',
        'theme_color': NAVY,
        'icons': icons,
    }
    # ensure_ascii=False: Die Beschreibung ist deutscher Fliesstext, kein Code. Als
    # \u00e4-Folge waere sie zwar gueltig, aber in der Datei nicht mehr lesbar.
    return json.dumps(daten, indent=2, ensure_ascii=False) + '\n'


# ---------------------------------------------------------------- bauen

def sips(*args):
    r = subprocess.run(['sips', *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f'FEHLER: sips {" ".join(args)}\n{r.stderr.strip()}')


def bauen():
    # Nicht aus einem ungeklaerten Stand bauen: sonst entsteht ein Favicon-Satz aus einer
    # Rastervorlage, die vielleicht nicht mehr die Marke der SVG zeigt.
    fehler = marke_stand_pruefen()
    if fehler:
        raise SystemExit(f'FEHLER: {fehler}')

    tmp = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'spc-favicon')
    os.makedirs(tmp, exist_ok=True)

    # ICO-Stufen ueber BMP, weil sips kein ICO kann.
    bmps = []
    for g in ICO_STUFEN:
        ziel = os.path.join(tmp, f'ico-{g}.bmp')
        sips('-s', 'format', 'bmp', '-z', str(g), str(g), MARKE_PNG, '--out', ziel)
        bmps.append(bmp_lesen(ziel))
    open(ICO_DATEI, 'wb').write(ico_bauen(bmps))
    print(f'  {ICO_DATEI}: {" + ".join(f"{g}x{g}" for g in ICO_STUFEN)}')

    # PNG-Stufen direkt aus der 1024er-Marke.
    for g, pfad in [(APPLE_GROESSE, APPLE_DATEI)] + sorted(PWA_STUFEN.items()):
        sips('-s', 'format', 'png', '-z', str(g), str(g), MARKE_PNG, '--out', pfad)
        print(f'  {pfad}: {g}x{g}')

    open(SVG_DATEI, 'w', encoding='utf-8').write(svg_soll())
    print(f'  {SVG_DATEI}: aus {MARKE_SVG} abgeleitet')

    open(MANIFEST, 'w', encoding='utf-8').write(manifest_soll())
    print(f'  {MANIFEST}: {len(PWA_STUFEN)} Icon-Stufen')
    return 0


# ---------------------------------------------------------------- pruefen

def pruefen():
    fehler = []

    # 0) Zuerst: zeigen SVG und Rastervorlage noch nachweislich dieselbe Marke?
    _stand = marke_stand_pruefen()
    if _stand:
        fehler.append(_stand)

    # 1) ICO: Verzeichnis und Kopfdaten muessen sich decken. Ein Eintrag, der 48x48
    #    behauptet und 16x16 liefert, faellt sonst niemandem auf.
    if not os.path.exists(ICO_DATEI):
        fehler.append(f'{ICO_DATEI} fehlt — ohne sie bleibt der Tab leer, und der '
                      f'Abholer von Google findet nichts')
    else:
        try:
            eintraege = ico_lesen(ICO_DATEI)
            masse = sorted(e[0] for e in eintraege)
            if masse != sorted(ICO_STUFEN):
                fehler.append(f'{ICO_DATEI} fuehrt die Stufen {masse}, erwartet '
                              f'{sorted(ICO_STUFEN)}')
            for b, h, hb, hh, hbits in eintraege:
                if b != h:
                    fehler.append(f'{ICO_DATEI}: Eintrag {b}x{h} ist nicht quadratisch')
                if hb != b or hh != 2 * h:
                    fehler.append(f'{ICO_DATEI}: Eintrag {b}x{h} traegt im '
                                  f'BITMAPINFOHEADER {hb}x{hh}, erwartet '
                                  f'{b}x{2 * h} (Bild + AND-Maske)')
                if hbits != 24:
                    fehler.append(f'{ICO_DATEI}: Eintrag {b}x{h} hat {hbits} bpp, '
                                  f'erwartet 24')
        except Exception as e:
            fehler.append(f'{ICO_DATEI} ist nicht lesbar ({type(e).__name__}: {e})')

    # 2) PNG-Stufen: Masse aus dem IHDR gegen den Dateinamen.
    for g, pfad in [(APPLE_GROESSE, APPLE_DATEI)] + sorted(PWA_STUFEN.items()):
        if not os.path.exists(pfad):
            fehler.append(f'{pfad} fehlt')
            continue
        try:
            b, h = png_masse(pfad)
            if (b, h) != (g, g):
                fehler.append(f'{pfad} ist {b}x{h}, erwartet {g}x{g}')
        except Exception as e:
            fehler.append(f'{pfad} ist nicht lesbar ({type(e).__name__}: {e})')

    # 3) favicon.svg muss die Ableitung aus logo-mark.svg sein, zeichengleich.
    if not os.path.exists(SVG_DATEI):
        fehler.append(f'{SVG_DATEI} fehlt')
    elif not os.path.exists(MARKE_SVG):
        fehler.append(f'{MARKE_SVG} fehlt — Ableitung nicht pruefbar')
    else:
        try:
            if open(SVG_DATEI, encoding='utf-8').read() != svg_soll():
                fehler.append(f'{SVG_DATEI} weicht von der Ableitung aus {MARKE_SVG} '
                              f'ab — python3 scripts/gen_favicon.py laufen lassen; '
                              f'gehoert die Aenderung zur Marke, dann in {MARKE_SVG}')
        except SystemExit as e:
            fehler.append(str(e))

    # 4) Manifest: zeichengleich, und die genannten Icons muessen existieren.
    if not os.path.exists(MANIFEST):
        fehler.append(f'{MANIFEST} fehlt')
    else:
        text = open(MANIFEST, encoding='utf-8').read()
        if text != manifest_soll():
            fehler.append(f'{MANIFEST} weicht vom Soll in scripts/gen_favicon.py ab')
        try:
            for icon in json.loads(text).get('icons', []):
                if not os.path.exists(icon['src'].lstrip('/')):
                    fehler.append(f'{MANIFEST} nennt {icon["src"]}, die Datei fehlt')
        except json.JSONDecodeError as e:
            fehler.append(f'{MANIFEST} ist kein gueltiges JSON ({e})')

    for f in fehler:
        print(f'FEHLER: {f}')
    if fehler:
        print(f'\n{len(fehler)} Abweichung(en) im Favicon-Satz')
        return 1
    print(f'Favicon-Satz in Ordnung: {ICO_DATEI} ('
          f'{"+".join(str(g) for g in ICO_STUFEN)}), {SVG_DATEI}, {APPLE_DATEI}, '
          f'{len(PWA_STUFEN)} PWA-Stufen, {MANIFEST}')
    return 0


def main():
    if '--marke-bestaetigen' in sys.argv:
        # Der Mensch erklaert hiermit: logo-mark.svg und logo-mark-1024.png zeigen
        # dieselbe Marke. Das Script kann das nicht nachrechnen, es haelt nur fest,
        # WELCHE zwei Dateien abgenommen wurden.
        for pfad in (MARKE_SVG, MARKE_PNG):
            if not os.path.exists(pfad):
                raise SystemExit(f'FEHLER: {pfad} fehlt')
        open(MARKE_STAND, 'w', encoding='utf-8').write(marke_stand_soll())
        print(f'{MARKE_STAND} geschrieben: {MARKE_SVG} und {MARKE_PNG} gelten ab jetzt '
              f'als gemeinsam abgenommen')
        return 0
    if '--check' in sys.argv:
        return pruefen()
    return bauen()


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Welche Handyspiele laufen mit Controller? Die Liste auf /blog/welche-spiele-controller/ (§A6, 23.12.2026).

Bis zum 23.12.2026 stand dort, Genshin Impact gehe unter Android nur mit Zusatz-App und Fortnite am iPhone nur
aus der Cloud. Beides war seit Monaten falsch, eine Quelle stand nicht dabei.

DIE REGEL: Jedes Spiel sagt fuer iPhone und Android getrennt, was wir wissen, und nennt die Quelle.
  ja        Hersteller, App Store oder Fachpresse sagen es.
  haken     Es geht, aber nicht ueberall oder mit Fehlern.
  bericht   Einzelne Kaeufer, Spieler oder Magazine berichten es, der Hersteller schweigt oder widerspricht.
  nein      Eine Quelle sagt ausdruecklich nein.
  nichts    Wir haben nachgesehen und nichts gefunden. Das ist kein Nein.
Ein eigenes Wort fuers Schild steht hinter dem Doppelpunkt: 'haken:Nur im Match'.

ERST SUCHEN, DANN "NICHTS": Am 23.12.2026 standen Honkai: Star Rail und Wuthering Waves schon unter "nichts gefunden",
weil im App Store nichts stand. Eine Websuche je Spiel hat beide gerettet.

WAS DAS NICHT KANN: Es liest die Quellen nicht nach. Aendert ein Hersteller etwas, steht hier das Alte, bis jemand
nachsieht. Wann das war, steht auf der Seite (GELESEN).

Neues Spiel: Eintrag in SPIELE, `python3 scripts/sync_spiele.py`, danach die Zahlen im Text der Seite. Die prueft befunde().
"""
import html
import os
import re
from typing import NamedTuple

SEITE = 'blog/welche-spiele-controller/index.html'
GELESEN = '22. und 23. Dezember 2026'

STUFEN = {'ja': ('✓', 'Ja'), 'haken': ('!', 'Mit Fehlern'), 'bericht': ('±', 'Laut Käufer'), 'nein': ('✗', 'Nein'),
          'nichts': ('–', 'Keine Angabe')}
# Gruppe -> Ueberschrift im Ueberblick
GRUPPEN = {'ja': '✓ Mit Controller', 'unklar': '± Unklar', 'nein': '✗ Offiziell ohne Controller'}
# Kurze Namen, wie sie auf Kaufkarten und im Text stehen -> Name in SPIELE
KURZ = {'Call of Duty': 'Call of Duty: Mobile', 'CoD Mobile': 'Call of Duty: Mobile', 'FC Mobile': 'EA SPORTS FC Mobile',
        'Asphalt': 'Asphalt Legends', 'Rainbow Six': 'Rainbow Six Mobile', 'The Division': 'The Division Resurgence',
        'Star Rail': 'Honkai: Star Rail', 'Wild Rift': 'League of Legends: Wild Rift', 'PUBG': 'PUBG Mobile'}
# Controller, die viele schon haben -> (Schild, Name). Welche Spiele ihn nennen, steht in Spiel.pads
PADS = {'ps5': ('PS5', 'PS5-Controller (DualSense)'), 'ps4': ('PS4', 'PS4-Controller (DualShock 4)'),
        'xbox': ('Xbox', 'Xbox-Controller')}

_AS = 'https://apps.apple.com/de/app/'
_STORE = 'App Store'
_PG = ('https://www.pocketgamer.com/android/best-games-controller-support', 'Pocket Gamer (Android)')
AMAZON = 'Amazon-Rezension'      # ohne Adresse: Die Stelle steht mit Seite in brain/03-research/raw/spiele/


class Spiel(NamedTuple):
    name: str
    zeichen: str
    farben: tuple
    gruppe: str
    iphone: str
    android: str
    satz: str
    quellen: list          # (Adresse, Name). Die Adresse darf nur bei AMAZON fehlen
    pads: dict = {}        # Schluessel aus PADS -> Einschraenkung oder ''


SPIELE = [
    Spiel('Call of Duty: Mobile', '🎯', ('#0b2540', '#c2410c'), 'ja', 'ja', 'ja',
          'Offiziell mit Controllern von Xbox und PlayStation und dem Backbone One. Damit spielst du nur gegen andere '
          'Controller-Spieler. <a href="/blog/controller-fuer-call-of-duty-mobile/">Welcher passt zu dir?</a>',
          [('https://activision.helpshift.com/hc/de/3-cod-mobile/faq/86-what-kind-of-controllers-are-supported/', 'Activision')],
          {'ps5': '', 'ps4': 'ab der zweiten Generation', 'xbox': ''}),
    Spiel('Fortnite', '🏗️', ('#5b21b6', '#0a6ed1'), 'ja', 'ja', 'ja',
          'Controller gehen am Handy seit 2019. Für Android gibt es das Spiel bei Google Play, für iPhones in der EU im Epic '
          'Games Store.',
          [('https://www.gsmarena.com/fortnite_adds_bluetooth_controller_support_on_mobile-news-35299.php', 'GSMArena'),
           ('https://heise.de/-11215745', 'heise'),
           ('https://www.giga.de/games/nach-ueber-5-jahren-fortnite-feiert-sein-grosses-comeback--01KC9F4C1T3CN7SKJQ8NYC3RBN',
            'GIGA')]),
    Spiel('Genshin Impact', '⚔️', ('#0f766e', '#5fb0ff'), 'ja', 'ja', 'ja',
          'Am iPhone seit Version 1.3, unter Android seit Version 5.5: DualSense ab Android 12, DualShock 4 ab 10, '
          'Xbox-Controller ab 9. Die Steuerung stellst du im Spiel um.',
          [('https://www.charlieintel.com/games/genshin-impact-controller-support-explained-how-to-play-with-a-controller-on-'
            'mobile-223749/', 'Charlie INTEL (iPhone)'),
           ('https://www.gosugamers.net/genshin-impact/news/74476-genshin-impact-5-5-to-boost-player-experience-with-tons-of-'
            'new-and-enhanced-features', 'GosuGamers (Android)'),
           ('https://www.androidpolice.com/genshin-impact-finally-adds-controller-support-to-android/',
            'Android Police')],
          {'ps5': 'nur Android', 'ps4': '', 'xbox': ''}),
    Spiel('Diablo Immortal', '😈', ('#450a0a', '#c81e1e'), 'ja', 'ja', 'ja',
          'Blizzard führt je eine Liste für iPhone und Android, darunter DualSense, DualShock 4, Xbox-Controller und Razer Kishi.',
          [('https://news.blizzard.com/en-us/article/23814052/diablo-immortal-cut-down-demons-with-a-controller', 'Blizzard')],
          {'ps5': '', 'ps4': '', 'xbox': ''}),
    Spiel('Minecraft', '⛏️', ('#14532d', '#65a30d'), 'ja', 'ja', 'ja',
          'Im App Store steht „Controller: Unterstützt“. Für Android führt es Pocket Gamer in seiner Controller-Liste, und ein '
          'Käufer spielt es dort mit dem <a href="/produkte/abxylute-s8/">abxylute S8</a> in Blau.',
          [(_AS + 'minecraft-spiel-baue-%C3%BCberlebe/id479516143', _STORE), _PG, ('', AMAZON)]),
    Spiel('Roblox', '🧱', ('#1e293b', '#64748b'), 'ja', 'ja', 'ja',
          'Die App versteht Controller auf Handy und Tablet. In den einzelnen Spielen darin kann es anders aussehen.',
          [('https://devforum.roblox.com/t/focus-navigation-library-release-gamepad-and-keyboard-helpers-for-lua/3410716',
            'Roblox')]),
    Spiel('The Division Resurgence', '🗽', ('#1c1917', '#ea580c'), 'ja', 'ja', 'ja',
          'Ubisoft nennt Controller von PS5, Xbox und Backbone. Zwischen iPhone und Android unterscheidet es dabei nicht.',
          [('https://www.ubisoft.com/en-gb/game/the-division/resurgence/news-updates/1wetWFRDXzvICd2JuTQwBO/'
            'controller-layout-update', 'Ubisoft')],
          {'ps5': '', 'xbox': ''}),
    Spiel('Rainbow Six Mobile', '🚁', ('#0f172a', '#ca8a04'), 'ja', 'haken:Nur im Match', 'haken:Nur im Match',
          'Der Controller geht nur im laufenden Match, Menüs bedienst du mit dem Finger. Ein Käufer spielt es am Google Pixel mit '
          'dem <a href="/produkte/abxylute-m4-snapon/">abxylute M4</a>.',
          [('https://gamingonphone.com/guides/rainbow-six-mobile-controller-support-guide-how-to-play-with-a-controller',
            'GamingOnPhone'), ('', AMAZON)],
          {'xbox': 'nur im Match'}),
    Spiel('Wuthering Waves', '🌊', ('#0c4a6e', '#67e8f9'), 'ja', 'ja', 'ja',
          'Der Hersteller nennt am Handy laut senseos.gg nur kabellose Controller von Xbox, PS4 und PS5. Bei einem Käufer läuft es '
          'mit dem <a href="/produkte/easysmx-m15/">EasySMX M15</a> auch ohne Bluetooth.',
          [('https://senseos.gg/guides/wuthering-waves/wuthering-waves-system-requirements/', 'senseos.gg'), ('', AMAZON)],
          {'ps5': 'nur kabellos', 'ps4': 'nur kabellos', 'xbox': 'nur kabellos'}),
    Spiel('Zenless Zone Zero', '📺', ('#18181b', '#a3e635'), 'ja', 'ja', 'ja',
          'Mit Controllern von Xbox, PS4 und PS5, per Kabel oder Bluetooth. Manche Fenster brauchen trotzdem den Finger.',
          [('https://gamingonphone.com/guides/zenless-zone-zero-controller-support-guide-how-to-play-with-a-controller',
            'GamingOnPhone')],
          {'ps5': '', 'ps4': '', 'xbox': ''}),
    Spiel('Asphalt Legends', '🏎️', ('#7c2d12', '#f59e0b'), 'ja', 'ja', 'bericht',
          'Hieß früher Asphalt 9. Im App Store steht „Controller: Unterstützt“. Unter Android spielt es ein Käufer mit dem <a '
          'href="/produkte/abxylute-m4-snapon/">abxylute M4</a>.',
          [(_AS + 'asphalt-legends/id805603214', _STORE), ('', AMAZON)]),
    Spiel('Stardew Valley', '🌾', ('#3f6212', '#eab308'), 'ja', 'ja', 'haken',
          'Pocket Gamer lobt die volle Unterstützung unter Android. Im Forum des Spiels melden Spieler dort aber Fehler: Der '
          'rechte Stick tut nichts, bei Händlern lässt sich nichts kaufen.',
          [(_AS + 'stardew-valley/id1406710800', _STORE), _PG,
           ('https://forums.stardewvalley.net/threads/1-6-14-controller-bug.33376/latest', 'Forum')]),
    Spiel('Terraria', '🌳', ('#166534', '#0a6ed1'), 'ja', 'ja', 'ja',
          'Mit Bluetooth-Controllern und frei belegbaren Tasten. Die von PS4 und Xbox One laufen laut Pocket Gamer gut.',
          [(_AS + 'terraria/id640364616', _STORE),
           ('https://www.pocketgamer.com/terraria/terraria-gets-a-major-update-that-finally-adds-controller-support-for-ios-'
            'and-an', 'Pocket Gamer')],
          {'ps4': '', 'xbox': ''}),
    Spiel('Dead Cells', '🏰', ('#312e81', '#db2777'), 'ja', 'ja', 'ja',
          'Unter Android laut Pocket Gamer sehr gut umgesetzt. Am iPhone braucht der Controller mindestens acht Tasten und vier '
          'Achsen, also zwei Sticks.',
          [(_AS + 'dead-cells/id1389752090', _STORE), _PG]),
    Spiel('GTA: San Andreas', '🌴', ('#6d1f6b', '#ffb86b'), 'ja', 'ja', 'ja',
          'Am iPhone mit Controllern, die für iOS gemacht sind. Und GTA 6? <a href="/blog/gta-6-auf-dem-handy/">Das geht nur über '
          'deine Konsole.</a>',
          [(_AS + 'grand-theft-auto-san-andreas/id763708676', _STORE), _PG]),

    Spiel('Where Winds Meet', '🥋', ('#134e4a', '#a3e635'), 'unklar', 'bericht', 'bericht',
          'Zwei Käufer spielen es mit Controller, einer am iPhone 17, einer am Galaxy S25 Ultra. In den offiziellen Fragen zur '
          'Handy-Version steht nichts dazu.',
          [('https://wherewindsmeetgame.com/news/official/MobileFAQ.html', 'Hersteller'),
           ('https://allthings.how/where-winds-meet-controller-support-and-vs-keyboard-and-mouse-on-pc-and-mobile/',
            'allthings.how'), ('', AMAZON)]),
    Spiel('Honkai: Star Rail', '🚂', ('#1e1b4b', '#a78bfa'), 'unklar', 'bericht:Laut Magazin', 'bericht:Laut Magazin',
          'Das Magazin everyeye schrieb zum Start 2023 von voller Unterstützung. Vom Hersteller haben wir keine Angabe gefunden, '
          'und im App Store steht nichts davon.',
          [('https://www.everyeye.it/notizie/honkai-star-rail-supporta-controller-pc-iphone-android-647336.html', 'everyeye'),
           (_AS + 'honkai-star-rail/id1599719154', _STORE)]),
    Spiel('EA SPORTS FC Mobile', '⚽', ('#052e16', '#16a34a'), 'unklar', 'nein', 'bericht',
          'EA schrieb vor etwa zwei Jahren im eigenen Forum, Controller würden nicht unterstützt. Ein Käufer spielt es trotzdem, '
          'am Google Pixel mit dem <a href="/produkte/abxylute-m4-snapon/">abxylute M4</a>.',
          [('https://forums.ea.com/discussions/fc-mobile-technical-issues-en/re-can-you-connect-a-controller-to-fc/8051321',
            'EA-Forum'), ('', AMAZON)]),
    Spiel('Clash Royale', '👑', ('#1e3a8a', '#60a5fa'), 'unklar', 'nichts', 'nichts',
          'Im App Store steht nichts von Controllern, und auch sonst haben wir keine Angabe gefunden.',
          [(_AS + 'clash-royale/id1053012308', _STORE)]),

    Spiel('PUBG Mobile', '🪂', ('#422006', '#ca8a04'), 'nein', 'nein', 'nein',
          'Offiziell nicht, schrieb Alphr schon 2021. Im App Store steht bis heute nichts davon. Was die Regeln sagen, liest du in <a '
          'href="/blog/trigger-erlaubt-pubg/">unserem PUBG-Artikel</a>.',
          [('https://www.alphr.com/pubg-mobile-play-with-controller/', 'Alphr'), (_AS + 'pubg-mobile/id1330123889', _STORE)]),
    Spiel('Brawl Stars', '⭐', ('#7e22ce', '#facc15'), 'nein', 'nein', 'nein',
          'Offiziell nicht, schreibt Nacon, das selbst Controller baut. Supercell verbietet laut dem Magazin everyeye andere '
          'Steuerungen, dein Konto kann gesperrt werden.',
          [('https://www.nacongaming.com/de-DE/blog/brawl-stars-controller', 'Nacon'),
           ('https://www.everyeye.it/notizie/giocare-brawl-stars-controller-ps5-ps4-713665.html', 'everyeye')]),
    Spiel('League of Legends: Wild Rift', '🛡️', ('#0b2540', '#c8a04a'), 'nein', 'nein', 'nein',
          'Offiziell nicht, schrieb esports.net im Juni 2024. Im App Store steht bis heute nichts davon.',
          [('https://www.esports.net/news/mobile-games/can-you-play-wild-rift-with-a-controller/', 'esports.net'),
           (_AS + 'league-of-legends-wild-rift/id1480616990', _STORE)]),
    Spiel('Delta Force', '🪖', ('#1c1917', '#4d7c0f'), 'nein', 'nein', 'nein',
          'Das Studio will Controller am Handy vorerst nicht unterstützen, schreibt Pocket Tactics im Februar 2026.',
          [('https://www.pockettactics.com/delta-force-controller-support', 'Pocket Tactics')]),
]


def in_gruppe(gruppe):
    return [s for s in SPIELE if s.gruppe == gruppe]


def anker(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


def _schild(geraet, stufe):
    art, _, wort = stufe.partition(':')
    zeichen, sonst = STUFEN[art]
    return f'<span class="s-{art}">{geraet} <b>{zeichen} {wort or sonst}</b></span>'


def karte(s):
    links = ', '.join(f'<a href="{url}" target="_blank" rel="noopener">{wort}</a>' if url else wort for url, wort in s.quellen)
    return (f'<li id="{anker(s.name)}"><div class="spiel-kopf"><span class="spiel-bild" style="--a:{s.farben[0]};--b:{s.farben[1]}" '
            f'aria-hidden="true">{s.zeichen}</span><h3>{html.escape(s.name)}</h3></div>'
            f'<p class="spiel-wo">{_schild("iPhone", s.iphone)}{_schild("Android", s.android)}</p><p>{s.satz}</p>'
            f'<small>{"Quellen" if len(s.quellen) > 1 else "Quelle"}: {links}</small></li>\n')


def fuer(pad):
    """Die Spiele, die diesen Controller nennen, mit Einschraenkung, nach Namen sortiert."""
    return [s.name + (f' ({s.pads[pad]})' if s.pads[pad] else '')
            for s in sorted((s for s in SPIELE if pad in s.pads), key=lambda s: s.name.lower())]


def bloecke():
    """Name des Blocks -> HTML: der Ueberblick, die Karten je Gruppe, die Spiele je vorhandenem Controller."""
    aus = {g: '<ul class="spiele">\n' + ''.join(karte(s) for s in in_gruppe(g)) + '</ul>\n' for g in GRUPPEN}
    aus['blick'] = '<div class="blick">\n' + ''.join(
        f'<div class="blick-{g}"><strong>{wort} ({len(in_gruppe(g))})</strong><p>'
        + ''.join(f'<a href="#{anker(s.name)}"><span aria-hidden="true">{s.zeichen}</span> {html.escape(s.name)}</a>'
                  for s in in_gruppe(g)) + '</p></div>\n' for g, wort in GRUPPEN.items()) + '</div>\n'
    aus['pads'] = '<ul class="pad-liste">\n' + ''.join(
        f'<li><b aria-hidden="true">{kurz}</b><div><strong>{lang}</strong>{html.escape(", ".join(fuer(p)))}</div></li>\n'
        for p, (kurz, lang) in PADS.items()) + '</ul>\n'
    return aus


def marken(name):
    return f'<!-- SPIELE:{name}:START (scripts/spiele.py, nicht von Hand editieren) -->\n', f'<!-- SPIELE:{name}:ENDE -->'


def setze(s):
    """Die Bloecke in den Text der Seite schreiben. Fehlt eine Marke, ist das ein Fehler, kein stilles Weglassen."""
    for name, block in bloecke().items():
        auf, zu = marken(name)
        if s.count(auf) != 1 or s.count(zu) != 1:
            raise ValueError(f'Marke SPIELE:{name} steht nicht genau einmal in {SEITE}')
        i = s.index(auf) + len(auf)
        s = s[:i] + block + s[s.index(zu, i):]
    return s


# Zahlen, die in Kopf und Text von Hand stehen -> wie viele Spiele sie weglassen, weil sie davor schon genannt sind
_ZAHLEN = [(r'(\d+) Spiele auf einen Blick', 0), (r'für (\d+) Spiele nachgesehen', 0), (r'und (\d+) weitere Handyspiele', 3)]


def _tabelle():
    """Passt jeder Eintrag zu sich selbst?"""
    aus = []
    for s in SPIELE:
        art = {w.partition(':')[0] for w in (s.iphone, s.android)}
        if s.gruppe not in GRUPPEN or not art <= set(STUFEN) or not set(s.pads) <= set(PADS):
            aus.append(f'{s.name}: Gruppe, Stufe oder Controller unbekannt')
            continue
        passt = {'ja': bool(art & {'ja', 'haken'}) and 'nein' not in art, 'nein': art == {'nein'},
                 'unklar': not art & {'ja', 'haken'} and art != {'nein'}}[s.gruppe]
        if not passt:
            aus.append(f'{s.name}: Gruppe „{s.gruppe}“ passt nicht zu iPhone „{s.iphone}“ und Android „{s.android}“')
        if s.pads and s.gruppe != 'ja':
            aus.append(f'{s.name}: nennt Controller, steht aber nicht unter „Mit Controller“')
        fremd = [u for u, _ in s.quellen if u]
        if not fremd or any(not u.startswith('https://') or 'smartphone-controller.com' in u for u in fremd):
            aus.append(f'{s.name}: braucht eine fremde Quelle mit Adresse, unsere eigene Seite ist kein Beleg')
        if any(not u and w != AMAZON for u, w in s.quellen):
            aus.append(f'{s.name}: Quelle ohne Adresse')
        if ('Käufer' in s.satz) != ('' in [u for u, _ in s.quellen]):
            aus.append(f'{s.name}: Der Satz nennt Käufer, die Quelle dazu fehlt, oder umgekehrt')
    if len({anker(s.name) for s in SPIELE}) != len(SPIELE):
        aus.append('Zwei Spiele teilen sich einen Anker')
    return aus


def _seite(s):
    """Sagt der Rest der Seite dasselbe wie die Tabelle? Gelesen am fertigen HTML."""
    aus = []
    if setze(s) != s:
        aus.append(f'{SEITE} stimmt nicht mit SPIELE ueberein. Fix: python3 scripts/sync_spiele.py')
    if GELESEN not in s:
        aus.append(f'{SEITE} sagt nicht, dass die Quellen am {GELESEN} gelesen wurden')
    for muster, weg in _ZAHLEN:
        gefunden = re.findall(muster, s)
        if not gefunden or any(int(n) != len(SPIELE) - weg for n in gefunden):
            aus.append(f'{SEITE}: „{muster}“ nennt {gefunden or "keine Zahl"}, es sind {len(SPIELE) - weg}')
    # Die Antwort oben und die Frage nach dem PS5-Controller zaehlen Spiele von Hand auf
    lesbar = html.unescape(re.sub(r'<[^>]+>', '', s))
    antwort = re.search(r'Direkt-Antwort\s*(.*?)Achte auf dein Handy', lesbar, re.S)
    gut, _, schlecht = antwort.group(1).partition('Offiziell nicht') if antwort else ('', '', '')
    for teil, gruppe in ((gut, 'ja'), (schlecht, 'nein')):
        kurz = {x.name.replace('League of Legends: ', ''): x.gruppe for x in SPIELE}
        genannt = [n for n in kurz if n in teil]
        if not genannt or any(kurz[n] != gruppe for n in genannt) or (gruppe == 'nein' and len(genannt) != len(in_gruppe('nein'))):
            aus.append(f'{SEITE}: Die Direkt-Antwort nennt unter „{gruppe}“ {genannt}, das passt nicht zu SPIELE')
    frage = re.search(r'<summary>[^<]*PS5-Controller[^<]*</summary><div class="faq-a">(.*?)</div>', s, re.S)
    soll = {x.name for x in SPIELE if 'ps5' in x.pads}
    if not frage or {x.name for x in SPIELE if x.name in html.unescape(frage.group(1))} != soll:
        aus.append(f'{SEITE}: Die Frage zum PS5-Controller nennt nicht genau {sorted(soll)}')
    for ziel in set(re.findall(r'href="(/[^"#]*)', ''.join(bloecke().values()))):
        if not os.path.exists(ziel.strip('/') + '/index.html'):
            aus.append(f'{SEITE}: Link auf {ziel}, die Seite gibt es nicht')
    return aus


def _nennt(text):
    """(Namen aus SPIELE, die im Text stehen, der Text ohne sie). Kennt auch KURZ, gross oder klein ist egal.
    Ein Spiel, das in keiner der beiden Listen steht, erkennt es nicht."""
    rest, genannt = re.sub(r'\s+', ' ', html.unescape(text)), []
    # Lange Namen zuerst, sonst bleibt von "Rainbow Six Mobile" ein "Mobile" uebrig
    for wort, name in sorted([(s.name, s.name) for s in SPIELE] + list(KURZ.items()), key=lambda paar: -len(paar[0])):
        rest, treffer = re.subn(r'(?i)(?<!\w)' + re.escape(wort) + r'(?!\w)', ' ', rest)
        if treffer and name not in genannt:
            genannt.append(name)
    return genannt, rest


# Andere Seiten, die Spiele mit oder ohne Controller aufzaehlen: Seite, Anfang der Stelle, Geraete, Stufe laut Tabelle
ANDERSWO = [('controller/ios/index.html', 'Welche iPhone-Spiele unterstützen Controller', ('iphone',), 'ja'),
            ('gaming-phones/index.html', 'Dein Spiel muss ihn aber verstehen', ('iphone', 'android'), 'nein')]


def _anderswo():
    """Nennt eine andere Seite ein Spiel, das laut Tabelle auf diesem Geraet auf einer anderen Stufe steht?"""
    aus = []
    for seite, frage, geraete, stufe in ANDERSWO:
        with open(seite, encoding='utf-8') as f:
            s = re.sub(r'<script.*?</script>', '', f.read(), flags=re.S)
        ab = s.partition(frage)[2]
        namen, _ = _nennt(re.sub(r'<[^>]+>', '', re.split(r'</details>|<h[23]\b', ab)[0]))
        genannt = [x for x in SPIELE if x.name in namen]
        if not genannt:
            aus.append(f'{seite}: Unter „{frage}“ steht kein Spiel aus SPIELE, die Aufzaehlung ist ungeprueft')
        aus += [f'{seite}: Unter „{frage}“ steht {x.name}, laut SPIELE steht es bei {geraet} auf „{getattr(x, geraet)}“, nicht auf „{stufe}“'
                for x in genannt for geraet in geraete if getattr(x, geraet) != stufe]
    return aus


def _karten():
    """Ein gruener Haken auf einer Kaufkarte nennt kein Spiel, das laut Tabelle unklar ist oder nicht geht.

    Im Entwurf vom 23.12.2026 stand auf der Seite dieser Liste "✓ FC Mobile und Asphalt", zwei Absaetze unter "FC Mobile:
    iPhone nein". Gelesen wird das Schild, nicht der Satz darunter: Dort darf stehen, was ein einzelner Kaeufer erlebt hat.
    Ob ein Spiel am iPhone oder nur unter Android geht, prueft es nicht. Ein Spiel, das nicht in der Tabelle steht, faellt nur
    auf der Seite dieser Liste auf."""
    import artikelkarten
    gruppe = {s.name: s.gruppe for s in SPIELE}
    aus = []
    for seite, bloecke_ in artikelkarten.KARTEN.items():
        for slug, art, schild, _ in [karte_ for karten in bloecke_.values() for karte_ in karten]:
            if art != 'gut':
                continue
            genannt, rest = _nennt(schild)
            aus += [f'{seite}: {slug} traegt den gruenen Haken „{schild}“, laut SPIELE ist {name} „{gruppe[name]}“'
                    for name in genannt if gruppe[name] != 'ja']
            if seite == SEITE and re.sub(r'\bund\b|[,\s]', '', rest):
                aus.append(f'{seite}: {slug} traegt den gruenen Haken „{schild}“, „{rest.strip()}“ ist kein Spiel aus SPIELE')
    return aus


def befunde():
    """Was an der Tabelle oder an den Seiten nicht stimmt. Leer heisst: alles passt."""
    aus = _tabelle()
    try:
        with open(SEITE, encoding='utf-8') as f:
            aus += _seite(f.read())
        aus += _anderswo()
        aus += _karten()
    except (OSError, ValueError) as e:
        aus.append(str(e))
    return aus

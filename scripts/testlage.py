#!/usr/bin/env python3
"""Was fremde Tests über ein Modell schreiben, das wir selbst nicht getestet haben: gezählt, mit Namen und Link.

Warum es das gibt: 29 Produktseiten sind Kurzchecks ohne eigenen Test. Wer „scuf nomad test" sucht, findet dort Daten, aber keine Erfahrung.
Haben mehrere Magazine das Modell getestet, zeigt die Seite, worin sie sich einig sind, worin nicht, und wer was schreibt.

Neues Modell eintragen:
  1. Tests lesen, Belegdatei unter brain/03-research/raw/messwerte/ anlegen. Darin steht die Tabelle „Auf der Seite gezählt" mit Punkt und
     Kürzeln, genau wie hier in `dafuer` und `dagegen`.
  2. Eintrag in TESTLAGEN, Texte in gen_content.py, Kaufkarten in artikelkarten.KARTEN.
  3. `python3 scripts/gen_pages.py --regen <slug>`

Regeln (§A6): Mindestens drei Tests. Gezählt wird, wer einen Punkt nennt. Wer ihn nicht nennt, hat ihn nicht bestritten, das steht dabei. Ließ sich ein Test
nur zum Teil lesen, steht sein Kürzel unter `teilweise` und in der Belegdatei hinter „Nur zum Teil gelesen:", und die Seite sagt es zweimal: unter der Liste der Tests und dort, wo
sie den leeren Punkt erklärt. Steht in der Belegdatei beim Urteil „vom Händler …" oder „Selbst gekauft", steht es unter `herkunft` und unter der Liste. Hat ein Test kein
Datum, heißt sein Tag „ohne Datum", und unter der Liste steht, bei wem es fehlt. Was eine Zählung nicht zeigt (jemand sieht es anders, zwei Texte gleichen sich, der Preis
von damals), steht unter `dazu`. Kein Satz klingt nach einem eigenen Test. Fremde Noten stehen nie im Schema, die gehören den anderen.

Geprüft wird (befunde(), aufgerufen von verify.py) an der fertigen Seite: Zahl der vollen Punkte, „8 von 10" und Namen gegen die Tabelle in der
Belegdatei, jeder Test mit Link, Tag und Note, woher das Gerät kam, von wann bis wann die Tests sind, die Zahl der Tests in Titel, Überschrift und Text. Direkt über der Zählung
steht, dass wir das Modell nicht hatten und was ein leerer Punkt heißt. Auf den anderen Seiten: der Weg aus den Übersichten und jede Zahl von Tests im selben
Absatz oder in derselben Tabellenzeile wie der Name.

Was das nicht sieht: ob ein Test den Punkt wirklich nennt oder einer fehlt, ob ein Punkt in der richtigen Spalte steht, ob ein Urteil oder ein Fall im Streit
fair zusammengefasst ist, ob das Stylesheet die Zeile auf den Übersichten versteckt, und ob eine Zahl im Fließtext zum richtigen Punkt gehört. Nennen vier Tests
den einen und fünf den anderen, geht „vier Tests" bei beiden durch. Eigene Erfahrung erkennt es nur an den üblichen Wendungen („in unserem Test", „wir haben ihn
gespielt", „bei uns lief"), „Uns gefielen die Sticks" geht durch. Umgekehrt meldet es auf der Seite eines Modells auch eine wahre Zahl zu einem anderen („zum 8BitDo haben wir
fünf Tests gelesen"). Dafür liest jemand die Belegdatei und jeden Satz mit einer Zahl oder einem „wir"."""
import glob
import html as _html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fotokarte import esc, satz, voller_name, ziel          # noqa: E402
from galaxy import KURZ                # noqa: E402
from produktdaten import text          # noqa: E402

ZAHLWORT = ('null', 'ein', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn', 'elf', 'zwölf')
MINDESTENS = 3
MONATE = ('Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember')
ZEICHEN = {'gut': '✓', 'geteilt': '±', 'schlecht': '✗'}
OHNE_TAG = 'ohne Datum'
# Woher das Gerät kam, wenn nicht vom Hersteller: Muster im Urteil der Belegdatei -> Satz auf der Seite hinter dem Namen
HERKUNFT = ((r'vom Händler ([\w.-]*\w)', 'hatte das Gerät kostenlos vom Händler {}'), (r'\b[Ss]elbst gekauft\b', 'hat das Gerät selbst gekauft'))

TESTLAGEN = {
    'scuf-nomad': {
        'beleg': '2026-12-23-scuf-nomad-tests.md',
        'zeitraum': 'Die Tests sind von Juli 2024 bis Januar 2025.',
        # Kürzel: Name, Adresse, Tag, Sprache, Urteil in eigenen Worten
        'tests': {
            'GS': ('GameStar', 'https://www.gamestar.de/artikel/scuf-nomad-test,3421133.html', '19. Oktober 2024', 'deutsch',
                   'Einer der besten Teleskop-Controller fürs iPhone.'),
            'MW': ('Macwelt', 'https://www.macwelt.de/article/2446991/scuf-gaming-nomad-im-test.html', '26. September 2024', 'deutsch',
                   'Keine Note. Groß genug für alle Smartphones, wohl nichts für große Hände.'),
            'GW': ('Gameswelt', 'https://www.gameswelt.de/scuf-nomad/test/test-das-duell-der-mobile-controller-327868', '19. September 2024', 'deutsch',
                   'Empfehlenswert. Gegen den Backbone One entscheidet, was dir wichtiger ist.'),
            'TR': ('TechRadar', 'https://www.techradar.com/gaming/scuf-nomad-review', '27. August 2024', 'englisch', 'Gut, aber nicht herausragend.'),
            'GT': ('GamingTrend', 'https://gamingtrend.com/reviews/scuf-nomad-mobile-gaming-controller-review-the-new-1-in-mobile-gaming-accessories',
                   '18. Januar 2025', 'englisch', '95 von 100 Punkten.'),
            'AC': ('Android Central', 'https://www.androidcentral.com/accessories/scuf-nomad-review', '2. Juli 2024', 'englisch',
                   'Fürs iPhone die naheliegende Wahl.'),
            'KG': ('KitGuru', 'https://www.kitguru.net/peripherals/mat-mynett/scuf-nomad-mobile-controller-review/', '23. Oktober 2024', 'englisch',
                   '8,5 von 10 Punkten.'),
            'CM': ('Cult of Mac', 'https://www.cultofmac.com/?p=863724', '25. Juli 2024', 'englisch', '4 von 5 Sternen.'),
            'GR': ('Gamereactor', 'https://www.gamereactor.eu/scuf-nomad-1419583/', '15. August 2024', 'englisch',
                   'Fürs iPhone fällt es schwer, etwas anderes zu empfehlen. Auch für etwas größere Hände gut.'),
            'GB': ('GamingBible', 'https://gamingbible.com/reviews/scuf-nomad-controller-review-420299-20240703', '4. Juli 2024', 'englisch',
                   'Keine Note, viel Lob.'),
        },
        'gestellt': ('GS', 'GT', 'CM', 'GB'),
        'fuer_wen': 'Er passt zu dir, wenn du am iPhone kabellos spielst, deine Hülle dranlassen willst und Rücktasten suchst. Trifft eins davon nicht '
                    'zu oder hast du ein Android-Handy, schau dir diese drei an.',
        'dafuer': [
            ('Sticks mit Hall-Sensoren', 'GS MW GW TR AC KG CM GR'),
            ('Rücktasten', 'MW GW TR GT AC CM GR'),
            ('Liegt bequem in der Hand', 'GS TR GT AC KG CM GR'),
            ('Viele Hüllen dürfen dranbleiben', 'GS GW GT AC CM GR'),
            ('App kostenlos oder ohne Abo', 'GW TR GT AC KG CM'),
        ],
        'dagegen': [
            ('Lädt das iPhone beim Spielen nicht', 'GS MW GW AC KG GR'),
            ('Keine Kopfhörerbuchse', 'GW GT AC KG GR'),
            ('Sticks geben sehr leicht nach', 'GS MW GW TR GT'),
            ('Kleine oder enge Tasten', 'GS MW GW TR AC'),
            ('Tasten liegen unter dem rechten Stick', 'GS MW GW GT'),
        ],
        # Zeichnung: Datei, Alternativtext. Die Nummern darauf gehören zu `stellen`.
        'zeichnung': [
            ('scuf-nomad-vorn', 'Zeichnung des Scuf Nomad von vorn mit eingespanntem iPhone. 1: beide Sticks auf gleicher Höhe. 2: kleine Tasten unter dem '
                                'rechten Stick. 3: rechter Griff ohne Stecker fürs Handy.'),
            ('scuf-nomad-hinten', 'Zeichnung des Scuf Nomad von hinten. 4: zwei Rücktasten bei den Mittelfingern. 5: USB-C-Buchse unten am linken Griff.'),
        ],
        'stellen': [
            ('Beide Sticks sitzen oben, auf gleicher Höhe.', 'Fünf Tests finden sie sehr leichtgängig. Android Central und GamingBible loben sie.'),
            ('Die Tasten liegen darunter und sind klein.', 'Bei Gameswelt waren A und B mit langen Fingern schlecht zu erreichen, TechRadar kam gut heran.'),
            ('Hier fehlt ein Stecker.', 'Das iPhone hängt nur über Bluetooth dran und lädt beim Spielen nicht.'),
            ('Zwei Rücktasten bei den Mittelfingern.', 'Was sie tun, legst du in der App fest.'),
            ('USB-C lädt nur den Controller.', 'Eine Kopfhörerbuchse gibt es nicht.'),
        ],
        # Worin sich die Tests widersprechen: Überschrift, Einleitung, (Zeichen, Wer und womit, Was herauskam), Schluss
        'streit': {
            'titel': 'Läuft der Scuf Nomad mit Android?',
            'vorweg': 'Scuf sagt nein. Vier Magazine haben es trotzdem probiert: Bei zweien war er kaum zu gebrauchen, bei einem hakte es, bei einem lief er.',
            'faelle': [
                ('schlecht', 'GameStar mit dem Nothing Phone 2', 'Er verbindet sich, aber die Tasten tun nichts, und die Richtungen der Sticks sind vertauscht.'),
                ('schlecht', 'TechRadar, Handy nicht genannt', 'Er verbindet sich, läuft in den meisten Spielen aber nicht richtig.'),
                ('geteilt', 'Android Central mit Pixel 8 Pro und Xiaomi 14 Ultra', 'Er verbindet sich, reagiert zeitweise verzögert, und die Tasten lassen sich nicht umbelegen.'),
                ('gut', 'Macwelt mit dem Oppo A55 einer Kollegin', 'Keine Probleme.'),
            ],
            'schluss': 'Auf Android ist beim Nomad also kein Verlass. Nimm dort einen Controller, der dafür gemacht ist.',
        },
    },
    'razer-kishi-ultra': {
        'beleg': '2026-12-23-razer-kishi-ultra-tests.md',
        'zeitraum': 'Die Tests sind von April bis Dezember 2024.',
        'teilweise': 'TR',
        'tests': {
            'MW': ('Macwelt', 'https://www.macwelt.de/article/2318113/razer-kishi-ultra-test.html', '10. Dezember 2024', 'deutsch',
                   '5 von 5 Sternen, nach einem Update von 4,5 angehoben. Lohnt sich vor allem fürs iPad mini.'),
            'PT': ('Pocket Tactics', 'https://www.pockettactics.com/razer-kishi-ultra-review', '16. Mai 2024', 'englisch',
                   '9 von 10 Punkten. Sehr bequem, aber etwas sperrig und damals teuer.'),
            'TR': ('TechRadar', 'https://www.techradar.com/gaming/razer-kishi-ultra-review', '12. Mai 2024', 'englisch',
                   'Für TechRadar damals der beste Handy-Controller am Markt, aber teuer.'),
            'GR': ('Gamereactor', 'https://www.gamereactor.eu/razer-kishi-ultra-1382623/', '25. April 2024', 'englisch',
                   'Keine Note. Das Richtige, wenn du von der Konsole oder aus der Cloud streamst.'),
            'PL': ('PlayStation LifeStyle', 'https://www.playstationlifestyle.net/?p=903678', '19. April 2024', 'englisch', 'Keine Note, viel Lob.'),
            'GI': ('Gizmodo', 'https://gizmodo.com/razer-kishi-ultra-review-tablets-smartphones-gaming-1851417852', '18. April 2024', 'englisch',
                   '4 von 5 Sternen. Der beste Weg, aus einem Falt-Handy eine Konsole zu machen.'),
            'SN': ('Shacknews', 'https://shacknews.com/article/139513/razer-kishi-ultra-review-score', '18. April 2024', 'englisch', '8 von 10 Punkten.'),
        },
        'gestellt': ('PL', 'SN'),
        'fuer_wen': 'Er passt zu dir, wenn du meist zu Hause spielst, am Handy oder am iPad mini, und Griffe wie bei einem Konsolen-Controller magst. '
                    'Suchst du etwas Leichtes für unterwegs oder Sticks mit Magnetsensoren, schau dir diese drei an.',
        'dafuer': [
            ('Lädt das Handy beim Spielen', 'MW TR PT GI SN PL GR'),
            ('Nimmt auch ein iPad mini auf', 'MW TR PT GI SN PL GR'),
            ('Liegt bequem in der Hand', 'MW TR PT SN GR'),
            ('Kopfhörerbuchse', 'MW TR PT GI PL'),
            ('Tasten frei belegbar', 'MW TR GI SN PL'),
            ('Das Handy darf in der Hülle bleiben', 'MW PT GI SN'),
        ],
        'dagegen': [
            ('Sperrig oder schwer', 'MW TR PT GI GR'),
            ('Kein Bluetooth, nur USB-C', 'MW TR PL'),
            ('Teuer zum Preis von damals', 'MW TR PT'),
            ('Kein eigener Akku, der Strom kommt vom Handy', 'SN PL GR'),
            ('Beim Streamen hakte es', 'GI SN'),
            ('Vibriert nicht am iPhone', 'MW TR'),
        ],
        'zeichnung': [
            ('razer-kishi-ultra-tablet', 'Zeichnung des Razer Kishi Ultra mit iPad mini. 1: große Griffe links und rechts. 2: Das Tablet steckt quer dazwischen '
                                         'und ist höher als die Griffe.'),
            ('razer-kishi-ultra-handy', 'Zeichnung des Razer Kishi Ultra mit Handy im gleichen Maßstab. 3: Zusatztasten oben. 4: Kopfhörerbuchse unten links. '
                                        '5: USB-C-Buchse unten rechts.'),
        ],
        'zeichnung_notiz': 'Eigene Zeichnung nach dem Produktfoto. iPad mini und Handy sind im gleichen Maßstab gezeichnet.',
        'stellen': [
            ('Griffe wie bei einem Konsolen-Controller.', 'Fünf Tests finden sie bequem. Bei Gizmodo wurden nach rund 40 Minuten die Handgelenke müde.'),
            ('Ein iPad mini passt quer dazwischen.', 'Laut Macwelt nur ohne Hülle und mit den beiliegenden Einsätzen, sonst drückt der Controller auf die Tasten am '
                                                     'Rand. Gizmodo und Shacknews schreiben dagegen, es passe auch mit Hülle.'),
            ('Oben sitzt auf jeder Seite eine Zusatztaste.', 'Was sie tut, legst du in der App Razer Nexus fest.'),
            ('Die Kopfhörerbuchse sitzt unten links.', 'Hier steckst du ein Headset mit Kabel ein.'),
            ('USB-C unten rechts lädt das Handy beim Spielen.', 'Am iPad mini waren bei Macwelt die Stecker vieler Kabel etwas zu lang dafür.'),
        ],
        'streit': {
            'titel': 'Stört das Klicken der Tasten?',
            'vorweg': 'Sechs Magazine beschreiben die Tasten, und sie sind sich nicht einig: Dreien gefallen sie, zwei haben am Klicken etwas auszusetzen, '
                      'eines legt sich nicht fest.',
            'faelle': [
                ('geteilt', 'Macwelt', 'Das Feedback ist großartig, aber sie klicken sehr laut, und das nervt auf Dauer.'),
                ('geteilt', 'Pocket Tactics', 'Die Schultertasten sind großartig. A, B, X und Y fühlen sich etwas zu sehr nach Plastik an, und ihr Klicken gefällt dort nicht '
                                              'besonders.'),
                ('geteilt', 'Shacknews', 'Sie klicken mechanisch wie bei Razers Wolverine-Controllern. Ob das stört, steht nicht da.'),
                ('gut', 'TechRadar', 'Sie reagieren schnell und klicken angenehm.'),
                ('gut', 'Gizmodo', 'Das Klicken des Steuerkreuzes gefällt.'),
                ('gut', 'Gamereactor', 'Die Tasten fühlen sich mechanisch an, das Steuerkreuz ist genau.'),
            ],
            'schluss': 'Schläft neben dir jemand, wiegt das Urteil von Macwelt schwerer als die anderen fünf.',
        },
    },
    '8bitdo-ultimate-mobile': {
        'beleg': '2026-12-30-8bitdo-ultimate-mobile-tests.md',
        'zeitraum': 'Die Tests sind von März 2025 bis Oktober 2026.',
        'tests': {
            'GS': ('GameStar', 'https://www.gamestar.de/artikel/8bitdo-ultimate-mobile-controller-test,3429962.html', '24. März 2025', 'deutsch',
                   'Keine Note, aber ein Preis-Leistungs-Tipp. Gehört dort zur Spitze.'),
            'RH': ('Retro Handhelds', 'https://retrohandhelds.gg/8bitdo-ultimate-mobile-gaming-controller-review/', '7. Oktober 2026', 'englisch',
                   'Keine Note. Gut, wenn dir das Nötigste reicht.'),
            'PG': ('Pocket Gamer', 'https://www.pocketgamer.com/hardware-reviews/8bitdo-ultimate-mobile-gaming-controller/', '20. April 2026', 'englisch',
                   '3,5 von 5 Sternen. Solide und bezahlbar, ein paar Funktionen fehlen.'),
            'LL': ('Loot Level Chill', 'https://lootlevelchill.com/reviews/8bitdo-ultimate-mobile-gaming-controller-review/', '17. Mai 2025', 'englisch',
                   'Eine 9, die Skala steht nicht dabei. Lohnt sich, wenn du viel am Android-Handy spielst.'),
            'PT': ('Pocket Tactics', 'https://www.pockettactics.com/8bitdo-ultimate-mobile-gaming-controller-review', '19. März 2025', 'englisch',
                   '7 von 10 Punkten. Wenig Neues, aber stark für den Preis.'),
        },
        'herkunft': {'GS': 'hatte das Gerät kostenlos vom Händler Decky.net', 'RH': 'hat das Gerät selbst gekauft'},
        'dazu': 'Retro Handhelds findet die Griffe kurz, große Hände können sich daran stören. Bei Loot Level Chill lag er in großen Händen sehr bequem. Mit Hülle wurde es bei Retro Handhelds knapp. Beim Preis gingen GameStar von 45 € und Loot '
                'Level Chill von knapp 40 Pfund aus.',
        'fuer_wen': 'Er passt zu dir, wenn dein Android-Handy höchstens 170 mm lang ist, du kabellos spielen und die Hülle dranlassen willst. Hast du ein iPhone, ein '
                    'längeres Gerät oder soll das Handy beim Spielen laden, schau dir diese drei an.',
        'dafuer': [
            ('Sticks mit Hall-Sensoren', 'GS RH PG LL PT'),
            ('Zwei belegbare Rücktasten', 'GS RH PG LL PT'),
            ('Liegt bequem in der Hand', 'GS PG LL PT'),
            ('Tasten mit gutem Druckpunkt', 'GS PG LL PT'),
            ('Viel fürs Geld', 'GS PG LL PT'),
            ('Das Handy sitzt fest', 'RH PG LL PT'),
            ('Gut verarbeitet', 'GS RH PT'),
            ('Das Handy passt samt Hülle hinein', 'RH PG PT'),
        ],
        'dagegen': [
            ('Kein Stecker, nur Bluetooth', 'GS PG PT'),
            ('Fürs iPhone nicht vorgesehen', 'PG LL PT'),
            ('Kann wenig Besonderes', 'RH PG PT'),
            ('Akku oder Ladezeit enttäuschen', 'LL PT'),
            ('App karg oder verwirrend', 'LL PT'),
        ],
        'zeichnung': [
            ('8bitdo-ultimate-mobile-vorn', 'Zeichnung des 8BitDo Ultimate Mobile von vorn mit eingespanntem Handy. 1: Das Handy darf höchstens 170 mm lang sein. 2: rechter Griff '
                                            'ohne Stecker fürs Handy. 3: Steuerkreuz unter dem linken Stick.'),
            ('8bitdo-ultimate-mobile-hinten', 'Zeichnung des 8BitDo Ultimate Mobile von hinten. 4: zwei Rücktasten bei den Mittelfingern. 5: USB-C-Buchse oben in der Mitte.'),
        ],
        'stellen': [
            ('Bei 170 mm ist Schluss.', 'Für Retro Handhelds ist das die schwächste Stelle: Das Pixel 8 Pro ging samt Hülle gerade so hinein. Bei Pocket Tactics saß ein Galaxy S25 '
                                        'Ultra mit fester Hülle gut darin.'),
            ('Hier fehlt ein Stecker.', 'Das Handy hängt nur über Bluetooth dran und lädt beim Spielen nicht. GameStar fand eine Ausnahme: Das ROG Phone 9 Pro hat eine zweite '
                                        'Buchse an der Seite.'),
            ('Das Steuerkreuz ist genau und klickt.', 'GameStar lobt es für Kampfspiele und 2D-Spiele. Retro Handhelds findet es steifer und lauter als beim Ultimate 2C.'),
            ('Zwei Rücktasten bei den Mittelfingern.', 'Du belegst sie am Controller oder in der App. Die richtige heißt Ultimate Software V2, die ohne V2 gehört zu einem anderen Modell.'),
            ('USB-C oben lädt nur den Controller.', 'Voll ist er laut Pocket Tactics nach rund 90 Minuten.'),
        ],
        'streit': {
            'titel': 'Läuft der 8BitDo Ultimate Mobile am iPhone?',
            'vorweg': 'Sechs Magazine schreiben etwas dazu. Drei sagen nein, bei einem lief er, und die zwei neuesten nennen auch iOS.',
            'faelle': [
                ('schlecht', 'Pocket Tactics, März 2025', 'Kein iPhone, das ist dort ein Minuspunkt.'),
                ('schlecht', 'Loot Level Chill, Mai 2025', 'Zurzeit kein iPhone, nur Android.'),
                ('schlecht', 'Pocket Gamer, April 2026', 'Kein iPhone, das steht dort schon in der Überschrift.'),
                ('gut', 'GameStar, März 2025', 'Lief an einem iPhone SE 3 mit iOS 18.1 ohne Probleme, obwohl die technischen Daten iOS nicht nennen.'),
                ('geteilt', 'Retro Handhelds, Oktober 2026', 'Die Tabelle nennt iOS. Als Testgerät steht dort aber nur ein Pixel 8 Pro.'),
                ('geteilt', 'TechRadar, Juli 2026', 'Hatte die Fassung für Xbox am iPhone 17 Pro. Die ohne Xbox passt laut TechRadar inzwischen an dieselben Geräte. Ob sie dort ausprobiert wurde, steht nicht da.'),
            ],
            'schluss': '8BitDo selbst führt ihn inzwischen in seiner Liste für Apple-Geräte. Im Angebot bei Amazon stand im Juli 2026 nur Android. Kaufst du fürs iPhone, nimm einen '
                       'Controller, bei dem es im Angebot steht.',
        },
    },
    'abxylute-s8': {
        'beleg': '2026-12-30-abxylute-s8-tests.md',
        'zeitraum': 'Die Tests sind von September 2025 bis Juni 2026, bei console-portable.fr steht kein Datum.',
        'tests': {
            'PT': ('Pocket Tactics', 'https://www.pockettactics.com/abxylute-s8-wireless-controller-review', '19. September 2025', 'englisch',
                   '8 von 10 Punkten. Stark fürs Geld, nur die Trigger wirken billig. Im Test steht ein Rabattcode für den Shop des Herstellers.'),
            'XT': ('XiaomiToday', 'https://xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review-hall-effect-gaming-for-switch-android-and-iphone/',
                   '17. Juni 2026', 'englisch', 'Eine 9,2, die Skala steht nicht dabei. Viel Lob, und im Test stehen Kaufknöpfe zu Amazon.'),
            'ET': ('EnosTech', 'https://www.enostech.com/abxylute-s8-wireless-mobile-controller-review/', '2. April 2026', 'englisch',
                   'Keine Note, viel Lob. Etwas ganz Neues bringt er dort nicht.'),
            'CP': ('console-portable.fr', 'https://console-portable.fr/en/controller/abxylute-s8', 'ohne Datum', 'englisch',
                   'Keine Note. Viel fürs Geld und gut gebaut, der Kunststoff wirkt aber nicht edel. Das gestellte Gerät könne das Urteil beeinflusst haben, steht dort.'),
        },
        'gestellt': ('ET', 'CP'),
        'dazu': 'Die Texte von XiaomiToday und EnosTech gleichen sich im Abschnitt zum Gerät Absatz für Absatz. Zähl sie dort eher als eine Stimme. Beim Preis ging Pocket Tactics '
                'von 55 Dollar aus.',
        'fuer_wen': 'Er passt zu dir, wenn du kabellos an mehreren Geräten spielst, zum Beispiel an iPhone, Android-Handy und Switch, und große Sticks magst. Nichts für dich ist er '
                    'am Galaxy S25 Ultra, an iPhone oder iPad mit dem Xbox Game Pass oder wenn dein Handy beim Spielen laden soll. Dann schau dir diese drei an.',
        'dafuer': [
            ('Hall-Sticks in voller Größe', 'PT XT ET CP'),
            ('Gute Tasten', 'PT XT ET CP'),
            ('Stabil gebaut', 'PT XT ET CP'),
            ('Liegt bequem in der Hand', 'PT XT ET'),
            ('Verzögerung nicht zu spüren', 'PT XT ET'),
            ('Akku reicht für lange Runden', 'PT XT ET'),
            ('Viel fürs Geld', 'PT XT CP'),
            ('Nützliche Rücktasten', 'XT ET CP'),
            ('Steuerkreuz zum Tauschen', 'XT ET CP'),
        ],
        'dagegen': [
            ('Zu klein für Tablets ab 10 Zoll', 'PT CP'),
            ('Kann wenig Besonderes', 'PT ET'),
            ('Kunststoff wirkt nicht edel', 'CP'),
        ],
        'zeichnung': [
            ('abxylute-s8-vorn', 'Zeichnung des abxylute S8 von vorn mit eingespanntem Tablet. 1: Platz für Geräte bis 216 mm. 2: Steuerkreuz mit Kappe zum Tauschen. 3: tief sitzender '
                                 'rechter Stick.'),
            ('abxylute-s8-hinten', 'Zeichnung des abxylute S8 von hinten. 4: zwei Rücktasten bei den Mittelfingern. 5: USB-C-Buchse unten am Griff.'),
        ],
        'zeichnung_notiz': 'Eigene Zeichnung nach dem Produktfoto und Fotos aus den Tests, nicht maßstabsgetreu.',
        'stellen': [
            ('Hinein passen Geräte bis 216 mm.', 'Das reicht für Tablets bis 8,8 Zoll. Ein iPad mit 10,9 Zoll war bei Pocket Tactics rund einen Zoll zu groß.'),
            ('Das Steuerkreuz kannst du tauschen.', 'Eine runde Kappe liegt bei. Drei Tests finden das praktisch.'),
            ('Der rechte Stick sitzt tief.', 'Der Daumen muss sich dafür krümmen, schreibt console-portable.fr. Pocket Tactics lobt beide Sticks als griffig.'),
            ('Zwei Rücktasten bei den Mittelfingern.', 'Du belegst sie am Controller oder in der App. Pocket Tactics findet sie etwas flach.'),
            ('USB-C unten lädt nur den Controller.', 'Dein Handy lädt beim Spielen nicht mit, und eine Klinke fürs Headset fehlt.'),
        ],
        'streit': {
            'titel': 'Taugen die Trigger des abxylute S8?',
            'vorweg': 'Vier Magazine beschreiben sie. Dreien gefallen sie, eines findet sie billig.',
            'faelle': [
                ('schlecht', 'Pocket Tactics', 'Sie wirken nach Plastik, der Weg ist kurz, und in Rennspielen fehlt der Widerstand.'),
                ('gut', 'XiaomiToday', 'Sie laufen weich und lassen sich genau dosieren.'),
                ('gut', 'EnosTech', 'In Asphalt und Need for Speed ließ sich damit gut Gas geben und bremsen.'),
                ('gut', 'console-portable.fr', 'Sie sind geriffelt und angenehm. Wer lieber klickt, schaltet sie um.'),
            ],
            'schluss': 'Fährst du viele Rennspiele und willst einen festen Druck am Gas, wiegt der Einwand von Pocket Tactics am schwersten. Zum Vergleich steht dort der Pro '
                       'Controller der Switch 2.',
        },
    },
}


def zahl(n, gross=False):
    wort = ZAHLWORT[n] if n < len(ZAHLWORT) else str(n)
    return wort[0].upper() + wort[1:] if gross else wort


def kuerzel(liste):
    return liste.split()


def titel(slug, name):
    return f'{name} Test: Das sagen {zahl(len(TESTLAGEN[slug]["tests"]))} Magazine'


def ueberschrift(slug, name):
    return f'{name} im Test: Das sagen {zahl(len(TESTLAGEN[slug]["tests"]))} Magazine'


def hinweis(*modelle):
    """Eine Zeile über den Karten einer Übersicht, für alle Modelle darunter zusammen. Leer, wenn wir zu keinem fremde Tests gelesen haben."""
    da = [p for p in modelle if text(p, 'slug') in TESTLAGEN]
    if not da:
        return ''
    if len(da) == 1:
        links = f'<a href="{esc(ziel(da[0]))}">{esc(ueberschrift(text(da[0], "slug"), voller_name(da[0])))}</a>'
    else:
        links = _aufzaehlung([f'<a href="{esc(ziel(p))}">{esc(voller_name(p))} im Test</a> ({zahl(len(TESTLAGEN[text(p, "slug")]["tests"]))} Magazine)' for p in da])
    return f'\n<p class="hub-test"><strong>Nicht selbst getestet, aber nachgelesen:</strong> {links}</p>'


def methode(produkte):
    """Satz für /ueber-uns/ und /redaktion/: zu welchen Modellen wir fremde Tests gelesen haben."""
    da = [p for p in produkte if text(p, 'slug') in TESTLAGEN]
    if not da:
        return ''
    liste = _aufzaehlung([f'<a href="{esc(ziel(p))}">{esc(voller_name(p))}</a> ({zahl(len(TESTLAGEN[text(p, "slug")]["tests"]))} Tests)' for p in da])
    return f' Bei {"einem" if len(da) == 1 else zahl(len(da))} davon zählen wir außerdem, was Magazine in ihren Tests schreiben: {liste}.'


def _aufzaehlung(namen):
    return namen[0] if len(namen) == 1 else ', '.join(namen[:-1]) + ' und ' + namen[-1]


def _zeile(punkt, wer, tests, gesamt):
    voll = len(kuerzel(wer))
    namen = ', '.join(tests[k][0] for k in tests if k in kuerzel(wer))
    punkte = '<i></i>' * voll + '<i class="leer"></i>' * (gesamt - voll)
    return (f'<li><span class="tl-was">{esc(punkt)}</span> <span class="tl-zahl">{voll} von {gesamt}</span>'
            f'<span class="tl-punkte" aria-hidden="true">{punkte}</span><small>{esc(namen)}</small></li>')


def zaehlung(slug):
    """Die zwei Listen mit Punkten."""
    t = TESTLAGEN[slug]
    gesamt = len(t['tests'])
    spalten = ''
    for klasse, titel, liste in (('dafuer', 'Dafür spricht', t['dafuer']), ('dagegen', 'Dagegen spricht', t['dagegen'])):
        zeilen = '\n'.join(_zeile(p, w, t['tests'], gesamt) for p, w in sorted(liste, key=lambda x: -len(kuerzel(x[1]))))
        spalten += f'<div class="tl-spalte {klasse}"><h3>{titel}</h3>\n<ul>\n{zeilen}\n</ul></div>\n'
    dazu = f'\n<p>{satz(t["dazu"])}</p>' if t.get('dazu') else ''
    return f'<div class="testlage">\n{spalten}</div>{dazu}'


def zeichnung(slug):
    t = TESTLAGEN[slug]
    bilder = '\n'.join(f'<div><img src="/assets/img/zeichnung/{datei}.svg" alt="{esc(alt)}" width="780" height="344" loading="lazy" decoding="async"></div>'
                       for datei, alt in t['zeichnung'])
    stellen = '\n'.join(f'<li><strong>{esc(a)}</strong> {esc(b)}</li>' for a, b in t['stellen'])
    return (f'<div class="bild-paar nummeriert">\n{bilder}\n</div>\n<ol class="nummern-liste">\n{stellen}\n</ol>\n'
            f'<p class="bild-hinweis">{esc(t.get("zeichnung_notiz", "Eigene Zeichnung nach dem Produktfoto, nicht maßstabsgetreu."))}</p>')


def streit(slug):
    s = TESTLAGEN[slug]['streit']
    faelle = '\n'.join(f'<li class="{art}"><span class="tl-zeichen" aria-hidden="true">{ZEICHEN[art]}</span><div><strong>{esc(wer)}</strong> {esc(was)}</div></li>'
                       for art, wer, was in s['faelle'])
    return (f'<h2>{esc(s["titel"])}</h2>\n<p>{satz(s["vorweg"])}</p>\n<ul class="tl-faelle">\n{faelle}\n</ul>\n<p>{satz(s["schluss"])}</p>')


def _teilweise(t):
    """Die Namen der Tests, die sich nur zum Teil lesen ließen."""
    return esc(_aufzaehlung([t['tests'][k][0] for k in kuerzel(t['teilweise'])]))


def tabelle(slug):
    """Jeder Test mit Link, Tag und Urteil."""
    t = TESTLAGEN[slug]
    zeilen = '\n'.join(f'<li><a href="{esc(adr)}" target="_blank" rel="noopener">{esc(name)}</a> <span>{esc(urteil)}</span> <small>{esc(tag)}, {esc(sprache)}</small></li>'
                       for name, adr, tag, sprache, urteil in t['tests'].values())
    gestellt = _aufzaehlung([t['tests'][k][0] for k in t.get('gestellt', ())] or [''])
    gestellt = f' Bei {esc(gestellt)} hat der Hersteller das Gerät gestellt, das steht dort dabei.' if gestellt else ''
    halb = f' Den Test von {_teilweise(t)} konnten wir nur zum Teil lesen.' if t.get('teilweise') else ''
    woher = ''.join(f' {esc(t["tests"][k][0])} {esc(satzteil)}.' for k, satzteil in t.get('herkunft', {}).items())
    return f'<ul class="tl-tests">\n{zeilen}\n</ul>\n<p class="tl-notiz">{esc(t["zeitraum"])}{gestellt}{woher}{halb}</p>'


def abschnitte(slug, name, karten):
    """Alles, was auf der Produktseite zwischen Einschätzung und technischen Daten steht. `karten`: der Block mit den Kaufkarten.
    Zeichnung und Streitpunkt sind freiwillig, nicht jedes Modell braucht sie."""
    t = TESTLAGEN[slug]
    n = zahl(len(t['tests']))
    halb = f' Bei {_teilweise(t)} kann er auch heißen: Es steht in dem Teil, den wir nicht lesen konnten.' if t.get('teilweise') else ''
    teile = [f'<h2>Das schreiben {n} Tests über den {esc(name)}</h2>\n'
             f'<p>Wir hatten ihn nicht in der Hand. Stattdessen haben wir {n} Tests gelesen und gezählt, wie viele denselben Punkt nennen. '
             f'Ein leerer Punkt heißt: Dieser Test schreibt nichts dazu oder sieht es anders.{halb}</p>\n{zaehlung(slug)}',
             f'<h2>So urteilen die {n}</h2>\n{tabelle(slug)}']
    if t.get('zeichnung'):
        teile.append(f'<h2>{zahl(len(t["stellen"]), True)} Stellen, die du kennen solltest</h2>\n{zeichnung(slug)}')
    if t.get('streit'):
        teile.append(streit(slug))
    teile.append(f'<h2>Für wen lohnt sich der {esc(name)}?</h2>\n<p>{satz(t["fuer_wen"])}</p>\n{karten}')
    return '\n\n'.join(teile)


# ---------- Prüfung an der fertigen Seite ----------
def _text(markup):
    return ' '.join(_html.unescape(re.sub(r'<[^>]+>', ' ', markup)).replace('\xa0', ' ').split())


def gezaehlt(beleg):
    """{Punkt: [Kürzel]} aus der Tabelle „Auf der Seite gezählt" der Belegdatei."""
    m = re.search(r'^## Auf der Seite gezählt\n(.*?)(?=^## |\Z)', beleg, re.S | re.M)
    if not m:
        return None
    aus = {}
    for zeile in m.group(1).splitlines():
        z = [x.strip() for x in zeile.strip().strip('|').split('|')]
        if len(z) == 2 and re.fullmatch(r'[A-Z]{2}(?:, [A-Z]{2})*', z[1]):
            aus[z[0]] = z[1].split(', ')
    return aus


def namen_im_beleg(beleg):
    """{Kürzel: (Name, Adresse, Tag, Urteil)} aus der ersten Tabelle der Belegdatei."""
    return {k: rest for k, *rest in re.findall(r'^\| ([A-Z]{2}) \| \[([^\]]+)\]\(([^)]+)\) \| ([\d.]+|ohne Datum) \| ([^|]*) \|', beleg, re.M)}


def zeitraum_soll(tests):
    """„von März 2025 bis Oktober 2026" aus den Tagen der Belegdatei. Im selben Jahr steht es nur einmal: „von April bis Dezember 2024"."""
    tage = sorted((int(j), int(m)) for _, m, j in (tag.split('.') for _, _, tag, _ in tests.values() if tag != OHNE_TAG))
    (j1, m1), (j2, m2) = tage[0], tage[-1]
    return f'von {MONATE[m1 - 1]}{"" if j1 == j2 else f" {j1}"} bis {MONATE[m2 - 1]} {j2}'


def seiten_fehler(datei, html, beleg):
    """Rechnet an der fertigen Seite nach. Quelle ist die Belegdatei, nicht TESTLAGEN."""
    tests, soll = namen_im_beleg(beleg), gezaehlt(beleg)
    if not tests or not soll:
        yield f'{datei}: Die Belegdatei nennt keine Tests oder hat keine Tabelle „Auf der Seite gezählt"'
        return
    ohne = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    haupt = re.search(r'<main\b.*?</main>', ohne, re.S)
    haupt = haupt.group(0) if haupt else ''
    kasten = re.search(r'<div class="testlage">(.*?</ul></div>\s*</div>)', haupt, re.S)
    if not kasten:
        yield f'{datei}: Die Zählung der Tests fehlt'
        return
    gesamt, da = len(tests), {}
    for z in re.findall(r'<li>(.*?)</li>', kasten.group(1), re.S):
        punkt = _text((re.search(r'<span class="tl-was">(.*?)</span>', z, re.S) or ['', ''])[1])
        zeile = _text((re.search(r'<span class="tl-zahl">(.*?)</span>', z, re.S) or ['', ''])[1])
        leer = len(re.findall(r'<i class="leer"></i>', z))
        voll = len(re.findall(r'<i></i>', z))
        namen = [n.strip() for n in _text((re.search(r'<small>(.*?)</small>', z, re.S) or ['', ''])[1]).split(',')]
        da[punkt] = namen
        if punkt not in soll:
            yield f'{datei}: „{punkt}" steht nicht in der Tabelle „Auf der Seite gezählt" der Belegdatei'
            continue
        n = len(soll[punkt])
        if (voll, leer, zeile) != (n, gesamt - n, f'{n} von {gesamt}'):
            yield f'{datei}: „{punkt}" zeigt {voll} volle und {leer} leere Punkte und „{zeile}". Laut Belegdatei sind es {n} von {gesamt}'
        if sorted(namen) != sorted(tests[k][0] for k in soll[punkt] if k in tests):
            yield f'{datei}: „{punkt}" nennt {", ".join(namen)}. Laut Belegdatei sind es {", ".join(tests[k][0] for k in soll[punkt] if k in tests)}'
    for punkt in soll:
        if punkt not in da:
            yield f'{datei}: „{punkt}" steht in der Belegdatei, aber nicht auf der Seite'
    # Der Preis von damals, im Absatz unter der Zählung: In der Zeile „Preis" der Belegdatei steht er hinter dem Kürzel desselben Tests
    dazu = _text((re.search(r'<div class="testlage">.*?</ul></div>\s*</div>\s*<p>(.*?)</p>', haupt, re.S) or ['', ''])[1])
    preise = (re.search(r'^\| Preis \|(.*)$', beleg, re.M) or ['', ''])[1]
    for m in re.finditer(r'(\d+(?:,\d+)?) (€|Dollar|Pfund)', dazu):
        davor = re.findall('|'.join(re.escape(v[0]) for v in tests.values()), dazu[:m.start()])
        kurz = next((k for k, v in tests.items() if davor and v[0] == davor[-1]), '?')
        if not re.search(rf'\b{re.escape(kurz)} \([^)]*(?<![\d,]){re.escape(m[1])} {m[2]}', preise):
            yield f'{datei}: „{davor[-1] if davor else "Ohne Namen"}: {m[0]}" steht so nicht in der Zeile „Preis" der Belegdatei'
    zeilen = [_html.unescape(z) for z in re.findall(r'<li>(<a\b.*?)</li>', (re.search(r'<ul class="tl-tests">(.*?)</ul>', haupt, re.S) or ['', ''])[1], re.S)]
    for name, adr, tag, urteil in tests.values():
        z = next((z for z in zeilen if f'href="{adr}"' in z), None)
        if z is None:
            yield f'{datei}: Der Test von {name} ist nicht verlinkt'
            continue
        if tag == OHNE_TAG:
            datum = OHNE_TAG
        else:
            t, m, j = tag.split('.')
            datum = f'{int(t)}. {MONATE[int(m) - 1]} {j}'
        note, hier = re.match(r'[\d,]+ von \d+', urteil), _text((re.search(r'<span>(.*?)</span>', z, re.S) or ['', ''])[1])
        erfunden = set(re.findall(r'\d+(?:,\d+)?', hier)) - set(re.findall(r'\d+(?:,\d+)?', urteil))
        for was, da in (('der Name', f'>{name}</a>' in z), ('der Tag', f'<small>{datum},' in z), ('die Note', (not note or note.group(0) in hier) and not erfunden)):
            if not da:
                yield f'{datei}: Beim Test von {name} stimmt {was} nicht mit der Belegdatei überein ({tag}, {urteil[:40].strip()})'
    notiz = _text((re.search(r'<p class="tl-notiz">(.*?)</p>', haupt, re.S) or ['', ''])[1])
    vom_hersteller = (re.search(r'\bBei ((?:[^.]|\.(?=\w))*?) hat der Hersteller das Gerät gestellt', notiz) or ['', ''])[1]
    for name, _, _, urteil in tests.values():
        if ('gestellt' in urteil) != (name in vom_hersteller):
            yield f'{datei}: Ob {name} das Gerät vom Hersteller hatte, steht auf der Seite anders als in der Belegdatei'
    for muster, satzteil in HERKUNFT:
        soll_woher = {f'{name} {satzteil.format(*m.groups())}.' for name, _, _, urteil in tests.values() if (m := re.search(muster, urteil))}
        gefunden = re.finditer(r'(?:(?<=\. )|^)([^.]*?(?:\.\w+)?) ' + re.escape(satzteil).replace(r'\{\}', r'([\w.-]*\w)') + r'\.', notiz)
        ist_woher = {f'{m.group(1)} {satzteil.format(*m.groups()[1:])}.' for m in gefunden}
        for fehlt in sorted(soll_woher - ist_woher):
            yield f'{datei}: Unter der Liste der Tests fehlt „{fehlt}", so steht es in der Belegdatei'
        for zuviel in sorted(ist_woher - soll_woher):
            yield f'{datei}: Unter der Liste der Tests steht „{zuviel}", in der Belegdatei nicht'
    if zeitraum_soll(tests) not in notiz:
        yield f'{datei}: Laut Belegdatei sind die Tests {zeitraum_soll(tests)}, unter der Liste steht „{notiz[:80]}"'
    ohne_tag = sorted(name for name, _, tag, _ in tests.values() if tag == OHNE_TAG)
    gesagt_ohne = (re.search(r'\bbei (.+?) steht kein Datum\b', notiz) or ['', ''])[1]
    if sorted(re.split(r', | und ', gesagt_ohne) if gesagt_ohne else []) != ohne_tag:
        yield f'{datei}: Ohne Datum sind laut Belegdatei {", ".join(ohne_tag) or "keine"}, unter der Liste steht {gesagt_ohne or "nichts davon"}'
    if len(zeilen) != gesamt:
        yield f'{datei}: Die Liste zeigt {len(zeilen)} Tests, in der Belegdatei stehen {gesamt}'
    halb = re.search(r'^Nur zum Teil gelesen: ([A-Z, ]+)$', beleg, re.M)
    halb = halb.group(1).split(', ') if halb else []
    for k in halb:
        if k not in tests:
            yield f'{datei}: „Nur zum Teil gelesen" nennt in der Belegdatei das Kürzel {k}, ein solcher Test steht dort nicht'
    halb = [tests[k][0] for k in halb if k in tests]
    gesagt = re.search(r'Test von ([^.]*?) konnten wir nur zum Teil lesen', notiz)
    if sorted(re.split(r', | und ', gesagt.group(1)) if gesagt else []) != sorted(halb):
        yield (f'{datei}: Laut Belegdatei haben wir {", ".join(halb) or "jeden Test ganz"} {"nur zum Teil " if halb else ""}gelesen, '
               f'unter der Liste steht „{gesagt.group(0) if gesagt else "nichts davon"}"')
    davor = _text((re.search(r'<p>((?:(?!</p>).)*)</p>\s*<div class="testlage">', haupt, re.S) or ['', ''])[1])
    erklaert = re.search(r'\bBei ([^.]*?) kann er auch heißen: Es steht in dem Teil, den wir nicht lesen konnten', davor)
    if sorted(re.split(r', | und ', erklaert.group(1)) if erklaert else []) != sorted(halb):
        yield (f'{datei}: Über der Zählung muss stehen, bei welchen Tests ein leerer Punkt auch heißen kann, dass wir die Stelle nicht lesen konnten '
               f'({", ".join(halb) or "bei keinem"}). Dort steht „{erklaert.group(0) if erklaert else "nichts davon"}"')
    yield from _zahlen_im_text(datei, ohne, haupt, gesamt, {len(x) for x in soll.values()})
    yield from _ehrlich(datei, ohne, haupt)


def _als_zahl(wort):
    w = wort.lower()
    return int(w) if w.isdigit() else ZAHLWORT.index(w) if w in ZAHLWORT else None


def _zahlen_im_text(datei, html, haupt, gesamt, anzahlen):
    """„Zehn Tests" im Kopf der Seite sind alle. Im Text dürfen es auch so viele sein, wie einen Punkt nennen, aber nie „sechs der neun"."""
    kopf = {'Der Titel': r'<title>(.*?)</title>', 'Die Überschrift': r'<h1>(.*?)</h1>', 'Die Beschreibung': r'<meta name="description" content="([^"]*)"',
            'Die Zeile über der Überschrift': r'<span class="eyebrow">(.*?)</span>', 'Die Zeile unter der Überschrift': r'<div class="article-byline">(.*?)</div>'}
    for was, muster in kopf.items():
        m = re.search(muster, html, re.S)
        zahlen = [_als_zahl(w) for w in re.findall(r'(\w+) (?:Tests|Magazinen?)\b', _text(m.group(1)) if m else '')]
        if gesamt not in zahlen or any(z not in (None, gesamt) for z in zahlen):
            yield f'{datei}: {was} nennt nicht, dass es {zahl(gesamt)} Tests sind'
    faelle = re.search(r'<p>([^<]*)</p>\s*<ul class="tl-faelle">(.*?)</ul>', haupt, re.S)
    if faelle:
        n = [_als_zahl(w) for w in re.findall(r'(\w+) (?:Tests|Magazinen?)\b', _text(faelle.group(1)))]
        da = len(re.findall(r'<li\b', faelle.group(2)))
        if n != [da]:
            yield f'{datei}: Über den {da} Fällen steht „{_text(faelle.group(1))[:90]}"'
        haupt = haupt.replace(faelle.group(0), ' ')
    lesbar = _text(haupt)
    for teil, alle in re.findall(r'\b(\w+) (?:von|der) (?:den )?(\w+) (?:Tests|Magazinen?)\b', lesbar):
        if _als_zahl(alle) not in (None, gesamt):
            yield f'{datei}: „{teil} von {alle} Tests", gelesen haben wir {zahl(gesamt)}'
        elif _als_zahl(teil) is not None and _als_zahl(teil) not in anzahlen:
            yield f'{datei}: „{teil} von {alle} Tests", so viele nennen keinen Punkt der Belegdatei'
    for wort in re.findall(r'\b(\w+) (?:Tests|Magazinen?)\b', lesbar):
        if _als_zahl(wort) is not None and _als_zahl(wort) not in anzahlen | {gesamt}:
            yield f'{datei}: „{wort} Tests", so viele nennen keinen Punkt der Belegdatei, und gelesen haben wir {zahl(gesamt)}'


# Nur die üblichen Wendungen. „Wir haben den Nomad nicht selbst getestet" ist ehrlich und geht durch.
EIGENER_TEST = re.compile(r'(?i)\b(?:in|bei) unsere[mn] (?:eigenen )?Tests?\b|\b(?:im|in|bei) eigenen Tests?\b|\bunser (?:eigener )?Test\b|'
                          r'\bwir haben (?:ihn|den) (?:(?!nicht\b|nie\b)[\w-]+ ){0,6}(?:getestet|gespielt|ausprobiert|gemessen)\b|'
                          r'\bbei uns (?:hielt|lag|lief|saß|fiel)\b')


def _ehrlich(datei, html, haupt):
    """§A6: Die Seite sagt unter der Überschrift und direkt über der Zählung, dass wir das Modell nicht hatten, und erklärt dort den leeren Punkt. Keine der
    üblichen Wendungen klingt nach einem eigenen Test. Fremde Noten gehören nicht in unser Schema."""
    lesbar = _text(haupt)
    unter = re.search(r'<div class="article-byline">(.*?)</div>', haupt, re.S)
    davor = _text((re.search(r'<p>((?:(?!</p>).)*)</p>\s*<div class="testlage">', haupt, re.S) or ['', ''])[1])
    if 'nicht in der Hand' not in davor or not unter or 'selbst nicht getestet' not in _text(unter.group(1)):
        yield f'{datei}: Es fehlt der Hinweis, dass wir das Modell selbst nicht getestet haben (unter der Überschrift und über der Zählung)'
    if 'Ein leerer Punkt heißt' not in davor:
        yield f'{datei}: Über der Zählung fehlt, was ein leerer Punkt heißt'
    m = EIGENER_TEST.search(lesbar)
    if m:
        yield f'{datei}: „{m.group(0)}" klingt nach einem eigenen Test, wir hatten das Modell nicht'
    if re.search(r'"review(?:Rating)?"\s*:|"@type"\s*:\s*"Review"', ' '.join(re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S))):
        yield f'{datei}: Im Schema steht eine Note aus einem fremden Test. Die gehört dem, der getestet hat'


UEBERSICHTEN = {'controller/ios/index.html': 'gen_hubs.py', 'controller/android/index.html': 'gen_hubs.py', 'controller/universal/index.html': 'gen_hubs.py',
                'controller/tablet/index.html': 'gen_tablet_hub.py'}


def _wege(stand):
    """In jeder Übersicht, in der das Modell steht, führt eine Zeile zu den fremden Tests. Die zugeklappte Gruppe „Nicht regulär lieferbar" zählt nicht: anschluss.py
    schreibt die Zeile nur für Modelle, die es zu kaufen gibt, sonst bliebe das Gate nach einem Ausverkauf für immer rot."""
    for datei, skript in UEBERSICHTEN.items():
        pfad = os.path.join(ROOT, datei)
        if not os.path.exists(pfad):
            continue
        with open(pfad, encoding='utf-8') as f:
            roh = re.sub(r'<details class="hub-rest">.*?</details>', ' ', f.read(), flags=re.S)
        zeilen = re.findall(r'<p class="hub-test">(.*?)</p>', roh, re.S)
        for name, m in stand.items():
            if f'data-asin="{m["asin"]}"' in roh and not any(f'href="{m["ziel"]}"' in z for z in zeilen):
                yield f'{datei}: Der {name} steht hier, aber ohne den Weg zu den {zahl(m["gesamt"])} Tests. Fix: python3 scripts/{skript}'


# „Das sagen zehn Magazine", „Zehn Tests haben wir gelesen", „(zehn Tests)": Hier ist die Zahl alle, nicht die eines gezählten Punkts
_ALLE_VOR = re.compile(r'(?:\b[Dd]as (?:sagen|schreiben)|\b[Ww]as|\()\s*$')
_ALLE_NACH = re.compile(r'\s*(?:\)|ausgewertet\b|haben\b[^.!?]{0,60}?\b(?:getestet|gelesen|ausgewertet|gezählt)\b)')


def _anderswo(stand):
    """Nennen andere Seiten eine Zahl von Tests zu einem dieser Modelle, dann eine, die noch stimmt. Stehen zwei Modelle im selben Absatz, gelten die
    Zahlen von beiden, auf der Seite eines Modells auch dessen eigene."""
    for pfad in sorted(glob.glob(os.path.join(ROOT, '**/index.html'), recursive=True)) + [os.path.join(ROOT, 'llms.txt')]:
        datei = os.path.relpath(pfad, ROOT).replace(os.sep, '/')
        if datei.startswith('brain/') or not os.path.exists(pfad):
            continue
        with open(pfad, encoding='utf-8') as f:
            roh = f.read()
        fremd = [m for m in stand.values() if m['datei'] != datei and any(n in roh for n in m['namen'])]
        eigen = [m for m in stand.values() if m['datei'] == datei]
        if not fremd:
            continue
        for stueck in re.split(r'</(?:p|li|tr|div|h\d|script)>|\n', roh):
            hier = [m for m in fremd if any(n in stueck for n in m['namen'])]
            if not hier:
                continue
            hier += eigen
            alle, einzelne = {m['gesamt'] for m in hier}, set().union(*(m['anzahlen'] for m in hier))
            lesbar = _text(stueck)
            for m in re.finditer(r'\b(?:(\w+) (?:von|der) (?:den )?)?(\w+) (?:Tests|Magazinen?)\b', lesbar):
                teil, ganz = _als_zahl(m.group(1) or ''), _als_zahl(m.group(2))
                if ganz is None:
                    continue
                erlaubt = alle if _ALLE_VOR.search(lesbar[:m.start()]) or _ALLE_NACH.match(lesbar, m.end()) else alle | einzelne
                if (ganz not in alle or teil not in einzelne) if teil is not None else ganz not in erlaubt:
                    yield f'{datei}: „{m.group(0)}" passt nicht zu dem, was wir gelesen haben ({", ".join(zahl(n) for n in sorted(alle))} Tests)'


def befunde():
    import json
    with open(os.path.join(ROOT, 'assets/data/products.json'), encoding='utf-8') as f:
        by = {p['slug']: p for p in json.load(f)}
    with open(os.path.join(ROOT, 'assets/css/style.css'), encoding='utf-8') as f:
        leer = re.search(r'\.tl-punkte i\.leer\s*\{([^}]*)\}', re.sub(r'/\*.*?\*/', '', f.read(), flags=re.S))
    if TESTLAGEN and not (leer and re.search(r'background:\s*transparent', leer.group(1))):
        yield 'style.css: Leere Punkte sehen aus wie volle, „3 von 10" zeigt dann zehn. `.tl-punkte i.leer` braucht `background: transparent`'
    stand = {}
    for slug, t in TESTLAGEN.items():
        p = by.get(slug)
        if not p or not text(p, 'detail').startswith('/produkte/'):
            yield f'testlage.py: {slug} ist kein Modell mit einer Seite unter /produkte/. Selbst getestete Modelle gehören nicht hierher'
            continue
        if len(t['tests']) < MINDESTENS:
            yield f'testlage.py: {slug} hat nur {len(t["tests"])} Tests. Ab {MINDESTENS} lohnt eine Zählung'
        for punkt, wer in t['dafuer'] + t['dagegen']:
            fremd = [k for k in kuerzel(wer) if k not in t['tests']]
            if fremd or len(set(kuerzel(wer))) != len(kuerzel(wer)):
                yield f'testlage.py: {slug}, „{punkt}": {", ".join(fremd) or "ein Kürzel steht doppelt"}'
        for feld, wer in (('gestellt', t.get('gestellt', ())), ('teilweise', kuerzel(t.get('teilweise', ''))), ('herkunft', t.get('herkunft', {}))):
            for k in wer:
                if k not in t['tests']:
                    yield f'testlage.py: {slug}, `{feld}`: Einen Test mit dem Kürzel {k} gibt es dort nicht'
        datei, pfad = text(p, 'detail').strip('/') + '/index.html', os.path.join(ROOT, 'brain/03-research/raw/messwerte', t['beleg'])
        if not os.path.exists(pfad) or not os.path.exists(os.path.join(ROOT, datei)):
            yield f'testlage.py: {slug}: Belegdatei oder Seite fehlt'
            continue
        with open(pfad, encoding='utf-8') as f, open(os.path.join(ROOT, datei), encoding='utf-8') as g:
            beleg = f.read()
            yield from seiten_fehler(datei, g.read(), beleg)
        stand[text(p, 'name')] = {'namen': {text(p, 'name'), KURZ.get(slug, voller_name(p))}, 'asin': text(p, 'asin'), 'ziel': ziel(p), 'datei': datei, 'gesamt': len(namen_im_beleg(beleg)),
                                  'anzahlen': {len(x) for x in (gezaehlt(beleg) or {}).values()} | {len(t.get('streit', {}).get('faelle', ()))}}
    yield from _wege(stand)
    yield from _anderswo(stand)


if __name__ == '__main__':
    fehler = list(befunde())
    print('\n'.join(fehler) or f'{len(TESTLAGEN)} Modell(e) mit fremden Tests, 0 Befunde')
    sys.exit(1 if fehler else 0)

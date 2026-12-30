# Amazon-Beleg · 22.12.2026 · Controller gegen ihr Listing: Plattform, Handylänge, Gewicht, Sticks

> **Quelle:** Yasins Vollseiten-Abzüge von amazon.de vom 07. und 08.07.2026
> (`SPC-Gaming-Visuals/PDF/`, Dateiname enthält die ASIN). Kein neuer Zugriff auf Amazon (§A5).
> „S." ist die Seite im jeweiligen PDF.
>
> **Warum es diese Datei gibt:** Jedes Gate hielt unsere Seiten gegen `products.json`. Keines
> hielt `products.json` gegen die Quelle. Fünf reine Android-Controller standen deshalb unter
> „Universal", zwei davon auch unter „iPhone", und der Finder empfahl einen davon
> iPhone-Nutzern. `verify.py` (Gate „Datenkern gegen das Listing", Tabelle `_LISTING`) verweist
> hierher.
>
> **Was das nicht belegt:** den heutigen Stand der Listings. Preise, Sterne und
> Bewertungszahlen aus dem Juli sind nicht übernommen. Rezensionen sind Einzelfälle; auf der
> Site steht deshalb „laut einer Rezension" oder „ein Käufer". Namen aus Rezensionen gehören
> nicht hierher und nicht auf die Site.

## Was falsch war

| Auf der Site | Was der Abzug sagt |
|---|---|
| Ultimate Mobile und ROG Tessen unter „iPhone", dazu VITURE-Edition, X3 Pro und Turtle Beach Atom unter „Universal" | Alle fünf sind für Android gebaut, Einzelheiten unten |
| Ultimate Mobile sei ein Mini-Gamepad, das das Handy nicht hält | Er zieht sich aus und hält Handys von 100 bis 170 mm |
| M4 Snap-On „faltbar", „am iPhone" | Nichts klappt außer dem Magnetring; Android steht gleichberechtigt im Listing |
| ShanWan: per Key-Mapping auch Spiele ohne Controller-Support | Kein ShanWan-Abzug nennt das. M1 bis M4 legen vorhandene Tasten neu |
| HELLCOOL: „wiederholt Stick-Drift-Klagen" | Ein Käufer schreibt von zwei hängenden Sticks, Drift nennt keiner |
| Trust GXT 735G und Backbone: „klassische Potentiometer-Sticks" | Trust und Backbone One nennen keine Technik, der Backbone Pro ALPS-Sticks |
| Turtle Beach Atom: „trotz Hall-Effect" | Hall kommt im Abzug nicht vor |
| ROG Tessen: „für Shooter optimiertes Layout", „18 mm Konsolen-Joysticks" | Steht nicht da. 18 mm ist laut Asus die Höhe des rechten Sticks |
| X2s: „Die Verarbeitung schwankt", „kleinerer Griff als G8" | Keine Rezension und kein Maß im Abzug sagt das |
| iPhone-Hub: Call of Duty: Warzone Mobile | Seit dem 17.04.2026 abgeschaltet (Activision, siehe unten) |

## Maße, wie sie im Datenkern stehen

`verify.py` hält beide Spalten gegen diese Werte.

| Produkt | ASIN | Handylänge | Fundstelle | Gewicht | Fundstelle |
|---|---|---|---|---|---|
| 8BitDo Ultimate Mobile | B0DK36N98Q | 100 bis 170 mm | S. 1 | – | Datenfeld „10 x 10 x 2 cm; 50 Gramm", Platzhalter |
| ASUS ROG Tessen | B0BRYX6RQR | – | nicht genannt | – | nicht genannt |
| VITURE × 8BitDo | B0F5WRZ3LJ | 100 bis 170 mm | S. 4 | – | nicht genannt |
| GameSir X3 Pro | B0DCVZWNMY | – | nicht genannt | – | Datenfeld „10 x 2 x 2,7 cm; 50 Gramm", Platzhalter |
| Turtle Beach Atom | B0BDXSWZMF | – (Breite 67 bis 92 mm) | S. 1 | 181 g | `2026-12-21-juli-abzuege.md` |
| ShanWan weiß | B0BR7LGZ8W | 130 bis 170 mm | S. 1; Bild auf S. 2 zeigt 7.086 Zoll, also 180 mm | – | nicht genannt |
| ShanWan schwarz | B0C9J45XCV | 130 bis 180 mm | S. 1 | – | nur Verpackung, 310 g (S. 2) |
| ShanWan metallic | B0D1KFNLLM | 130 bis 180 mm | S. 1 | – | nur Verpackung, 330 g (S. 2) |
| HELLCOOL | B0F4JPSWDT | 100 bis 175 mm | S. 1 | – | nicht genannt |
| EasySMX M15 | B0D97VQGFT | 102 bis 176 mm | S. 1 | – | Datenfeld „0,35 Gramm" (S. 2), unbrauchbar |
| GameSir X2s | B0D5GTM2PL | 110 bis 168 mm | S. 2, „4,33–6,61 Zoll" | – | Datenfeld „19,2 x 12,5 x 4,39 cm; 260 Gramm" (S. 1). Ob Gerät oder Karton, steht nicht dabei; nicht übernommen |
| GameSir G8 Galileo | B0CXHVCTW9 | 110 bis 185 mm | S. 1 | – | Datenfeld „1 x 1 x 1 cm; 520 Gramm" (S. 2), Platzhalter |
| GameSir G8 Plus | B0FYQ1SHHS | 125 bis 215 mm | S. 1 und 3 | 304 g | S. 3, Vergleichstabelle |
| GameSir X5 Lite | B0DXPMVCWC | 105 bis 213 mm | S. 1 | 135 g | S. 1 und 2, „135,4 g" |
| abxylute S8 | B0FJ1GGMMZ | bis 216 mm | S. 1, „8,8 Zoll" | 256 g | S. 4 |
| abxylute M4 Snap-On | B0FWBYDF8Y | – (hält per Magnet) | S. 1 | 56 g | S. 3 und 4 |
| Backbone One (2. Gen) | B0CTJ45GLG | – | nicht genannt | 138 g | nicht aus dem Abzug, siehe unten |
| Razer Kishi V3 | B0F2JFWSJ5 | – | nicht genannt | 175 g | S. 4 |
| Razer Kishi V3 Pro | B0F2JGV9NK | bis 210 mm | S. 4, nur Obergrenze | 266 g | S. 4 |

**Backbone One, 138 g:** Das Datenfeld des Listings nennt 300 g (S. 1). TechRadar nennt im
Test der 2. Generation 138 g (https://www.techradar.com/gaming/backbone-one-2nd-gen-review), der
Händler Cazaar ebenfalls
(https://cazaar.co.uk/backbone-one-for-iphone-15-android-usb-c-2nd-gen). Dass die 300 g das
Versandgewicht sind, ist eine Vermutung. Die Tabelle auf dem Mini-Hub nennt den Widerspruch.

## 8BitDo Ultimate Mobile · B0DK36N98Q

| Merkmal | Fundstelle |
|---|---|
| Nur Android, 100 bis 170 mm, ausziehbar | S. 1 |
| Hall-Sticks und Hall-Trigger, zwei Rücktasten, Turbo und Makro | S. 1 |
| Verbindung per Bluetooth | S. 2 |
| Rezension vom 09.03.2026: Handy passt samt Hülle | S. 3 |
| Rezension vom 06.03.2025: harte, glatte Sticks, schwammiges Steuerkreuz | S. 3 |
| Rezension vom 28.03.2026: verzögerte Tasten, Sticks bleiben hängen oder driften | S. 3 |
| Rezension vom 26.04.2026: Viele Spiele unterstützen Controller nicht oder nur zum Teil | S. 3 |
| Rezension vom 13.09.2025: Galaxy Z Fold 7 passt | S. 4 |
| Rezension aus Japan vom 02.06.2026: läuft mit RetroArch am iPhone 16 | S. 4 |

Die Rezension aus Japan steht auf der Seite, mit dem Zusatz, dass der Hersteller das nicht
verspricht. Eine eigene iPhone-Version gibt es, die führen wir nicht.

## ASUS ROG Tessen · B0BRYX6RQR

| Merkmal | Fundstelle |
|---|---|
| Amazon-Feld „Android, IOS" | S. 1 |
| „für Android-Smartphones", faltbar, mechanische Schalter | S. 2 |
| Metallkuppelschalter, zwei programmierbare Rückhebel aus Aluminium | S. 3 |
| 22° Bewegungswinkel, 18 mm hoher rechter Stick | S. 1 |
| Rezension aus Spanien vom 03.02.2026: Call of Duty geht nicht | S. 5 |
| Rezension vom 22.12.2025: nicht alle Spiele laufen, Steam Link und GeForce NOW gut | S. 5 |

Das Amazon-Feld und der Text widersprechen sich. Den Ausschlag gibt Asus: Beide Produktseiten
nennen nur Android (https://rog.asus.com/controllers/rog-tessen-mobile-controller/spec/ und
https://rog.asus.com/de/controllers/rog-tessen-mobile-controller/). Hall kommt im Abzug nur in
Anzeigen für andere Produkte vor.

## VITURE × 8BitDo · B0F5WRZ3LJ

| Merkmal | Fundstelle |
|---|---|
| Kompatible Geräte: Android und XR-Brillen; Hall-Sticks und -Trigger | S. 1 |
| 100 bis 170 mm, Laden mit bis zu 45 W, Gyro, Turbo, nur Brillen von VITURE | S. 4 |
| Zwei Rezensionen (11.04.2026, 25.02.2026): Xiaomi 15 Ultra sitzt wegen des Kamera-Buckels schief | S. 7 |
| Rezension vom 01.02.2026: laden oder spielen, nicht beides | S. 7 |
| Rezension: schlanke Hülle am Galaxy S24 geht, dicke Quad-Lock-Hülle nicht | S. 8 |
| Rezension aus Saudi-Arabien vom 15.09.2025: kein iOS | S. 8 |

## GameSir X3 Pro · B0DCVZWNMY

| Merkmal | Fundstelle |
|---|---|
| Plattform Android, Hall-Sticks, Kühlung mit 12 W | S. 1 |

Ein Aufzählungspunkt nennt ihn trotzdem „iPhone Controller" (S. 1). Titel, Plattformfeld und
Stecker sprechen für Android, wir führen ihn nur dort.

## Turtle Beach Atom · B0BDXSWZMF

| Merkmal | Fundstelle |
|---|---|
| Android ab 8.0, Bluetooth zum Handy, die Hälften untereinander per 2,4 GHz, Klemmen 67 bis 92 mm samt Hülle | S. 1 |
| 20 Stunden Akku, 2,5 Stunden Ladezeit | S. 2 |
| Rezension vom 11.06.2025: Nach dem Firmware-Update geht die rechte Hälfte nicht mehr an | S. 4 |
| Rezension vom 06.02.2024: PUBG Mobile und CoD Mobile laufen schlecht oder gar nicht | S. 4 |
| Dieselbe Rezension: Das Update brach immer wieder ab und dauerte über eine Stunde | S. 5 |
| Rezension vom 30.01.2024: Akku hält 20 Stunden | S. 5 |

## abxylute M4 Snap-On · B0FWBYDF8Y

| Merkmal | Fundstelle |
|---|---|
| iOS und Android, MagSafe ab iPhone 12, Magnetaufkleber für Android und ältere iPhones | S. 1 |
| An Pro und Pro Max leicht kopflastig, nicht für faltbare Handys | S. 1 |
| Bluetooth 5.3, 12 Stunden | S. 3 |
| 74,8 × 69,5 × 15 mm, 56 g; die technischen Daten raten von großen Handys und Klapphandys ab | S. 4 |
| Zu klein für große Hände: 24.04.2026, 01.05.2026 | S. 7 |
| Sticks taugen nicht für 3D-Spiele, Magnet hat Grenzen: 21.05.2026 | S. 7 |
| Magnet und Sticks schlecht: Spanien, 17.05.2026, Farbe Weiß | S. 8 |
| Magnet hält fest: 24.04.2026 und eine weitere Rezension mit iPhone 14 | S. 7 |

## ShanWan · drei ASINs, zwei Rezensions-Töpfe

| Merkmal | Fundstelle |
|---|---|
| Weiß: Android ab 9.0 und iOS, Stick-Höhe durch Drehen, M1 bis M4, Adapter zum Laden, 13 bis 17 cm, Hülle kann dranbleiben | B0BR7LGZ8W, S. 1 |
| Weiß: Bild mit 7.086 Zoll | B0BR7LGZ8W, S. 2 |
| Schwarz: 13 bis 18 cm, linearer Trigger | B0C9J45XCV, S. 1 und 2 |
| Metallic: 13 bis 18 cm, M1 bis M4 | B0D1KFNLLM, S. 1 |

Rezensionen im Listing **weiß/schwarz** (B0BR7LGZ8W):

| Datum | Farbe | Inhalt | S. |
|---|---|---|---|
| 08.08.2023 | Weiß | geringe Latenz | 4 |
| 07.08.2023 | Schwarz | CoD Mobile läuft, keine Verzögerung | 5 |
| 29.04.2023 | Schwarz | keine Verzögerung | 5 |
| 25.11.2024 | Weiß | CoD und PUBG laufen nicht | 6 |
| 20.11.2023 | ohne Angabe | Griffe etwas zu klein | 5 |
| 06.07.2023 | ohne Angabe, Frankreich | etwas zu viel Plastik | 6 |
| 14.11.2024 | ohne Angabe, Spanien | passt mit Hülle | 7 |

Rezensionen im Listing **schwarz/metallic/silbern/weiß** (B0C9J45XCV und B0D1KFNLLM, derselbe Topf):

| Datum | Farbe | Inhalt | S. |
|---|---|---|---|
| 20.02.2026 | Silbrig | Stick-Kappe nach zwei Tagen weg, Rahmen verdeckt den Lautsprecher, Home-Taste blinkt | 4 |
| 29.05.2026 | Weiß | wenig Verzögerung, blinkende Home-Taste irritiert | 5 |
| 21.10.2023 | Weiß | passt mit Hülle | 5 |
| 24.04.2026 | Metallisch braun | Kamera-Aussparung passt mit Hülle nicht mehr, Rücktasten stören | 5 |
| 13.04.2026 | Weiß | zu klein für die Hände, eher für Jüngere | 6 |

In der Vergleichstabelle auf S. 3 steht bei einem „handy controller" mit 977 Bewertungen, dass er
keine M-Tasten hat. Das Bild dort zeigt ein anderes Gehäuse als die Hauptbilder, es ist kein
Widerspruch.

## HELLCOOL · B0F4JPSWDT

| Merkmal | Fundstelle |
|---|---|
| 10 bis 17,5 cm, rund 6 Stunden Akku, Turbo in drei Stufen, Hall-Sticks, RGB | S. 1 |
| PS Remote Play nur mit dem PlayStation-Layout | S. 4 |
| 27.06.2026: S26 Ultra mit dicker Hülle, springt gelegentlich heraus | S. 5 |
| 13.02.2026: S24 Ultra mit dicker Hülle, sitzt leicht schief | S. 6 |
| 08.02.2026: beide Sticks hängen nach weniger als einem Monat | S. 6 |
| 26.02.2026: Reaktionszeit wirkt erhöht; 18.01.2026: knapp 8 Stunden Akku | S. 6 |

## EasySMX M15 · B0D97VQGFT

| Merkmal | Fundstelle |
|---|---|
| iPhone-15-Serie mit USB-C, dazu Bluetooth; Hall-Sticks und -Trigger; Turbo in 4, Vibration in 6 Stufen; stufenlose Trigger per Tastenkombination | S. 1 |
| Der USB-C-Stecker sitzt fest im Rahmen | S. 3 |
| Tasten klicken hörbar: 09.01.2025, 11.08.2025, Schweden 01.09.2025 | S. 5 und 6 |
| Lädt nur langsam: 15.03.2026 und eine weitere Rezension | S. 5 und 6 |
| Niederlande, 02.04.2025: iPhone 15 Pro Max rutscht wegen des Kamera-Buckels heraus | S. 6 |

## Trust GXT 735G · B0DVLTX8SX

| Merkmal | Fundstelle |
|---|---|
| Handys jeder Größe, doppelte Vibration, RGB, Bluetooth 5.0, bis 12 Stunden, Remote Play | S. 1 |
| 20.03.2026: L2 und R2 sind einfache Tasten | S. 6 |
| 11.05.2026: 8 bis 10 Stunden Akku; PS Remote Play nur unter iOS | S. 6 und 7 |
| Irland, 27.04.2026, Farbe Schwarz: 3 Stunden mit Beleuchtung | S. 7 |

## Backbone, GameSir X2s, 8BitDo Ultimate 2C

| Merkmal | Fundstelle |
|---|---|
| Backbone Pro: passt an Android-Handys und die neuesten iPhones (15 und 16), dazu iPads, PC und Fernseher; USB-C oder Bluetooth Low Energy. Ein iPhone mit Lightning nennt das Angebot nicht | B0DQM23MLZ, S. 1 |
| Backbone Pro: ALPS-Sticks mit reibungsarmen Ringen | B0DQM23MLZ, S. 1 |
| Backbone Pro, Rezension vom 07.05.2026: kein Hall-Effect | B0DQM23MLZ, S. 2 |
| Backbone One: „Analogsticks", keine Technik genannt | B0CTJ45GLG, S. 1 |
| X2s: Hall-Sticks und -Trigger | B0D5GTM2PL, S. 1 |
| X2s: Tasten belegen über die App geht nur an Android-Handys | B0D5GTM2PL, S. 1 und 3 |
| X2s: Hüllen bis 1 mm | B0D5GTM2PL, S. 2 |
| X2s, Rezension vom 24.07.2024: iPhone 15 Pro Max passt mit Hülle | B0D5GTM2PL, S. 4 |
| Ultimate 2C: Windows und Android, Hall-Sticks **und** Hall-Trigger, abnehmbares Kabel | B0D72WYT8Z, S. 1 |

Dass die Backbone-Sticks Potentiometer sind, steht nirgends. Unsere Texte sagen jetzt, was
belegt ist: Die Angabe fehlt, und wo sie fehlt, sind es meist Potentiometer.

## Kabel nur für PC und Konsole · Mars Gaming MGP-BT2 und MGPX

Nachgelesen am 23.12.2026 am Bild. Beide Modelle führen `Verb.: BT 5.0 / USB-C`. Am Handy gilt davon nur Bluetooth, deshalb
das Feld `Am Handy: Bluetooth`.

| Merkmal | Fundstelle |
|---|---|
| MGP-BT2: Bluetooth an PC, Switch, Switch 2, PS4, PS3, Android und iOS ab 13.0 | B0F3P8L1B8, S. 1, letzter Punkt |
| MGP-BT2: Kabel an PC, Switch, Switch 2, PS4 und PS3 | B0F3P8L1B8, S. 1, letzter Punkt |
| MGP-BT2: per Kabel nicht mit Android oder iOS ab 13.0 | B0F3P8L1B8, S. 1, Fußnote dazu |
| MGPX: USB-C-Kabel für Konsolen und PC | B0D9HGJ1ZB, S. 1, vierter Punkt |

Die Texterkennung las beim MGP-BT2 „PS5". Im Abzug steht „PS3".

## Razer Kishi V3 Pro, Nachtrag zur Hüllen-Tabelle · B0F2JGV9NK

| Rezension | S. |
|---|---|
| 23.07.2025: Galaxy Flip 5 passt mit Hülle, wenn das Gummi auf der Stecker-Seite wegbleibt | 6 |
| 08.01.2026, Italien: iPhone 17 Pro passt mit dicken Hüllen, wenn die Gummis herauskommen | 6 |
| 22.04.2026, Ägypten: Magic V5 aufgeklappt braucht Nachhelfen, jede Hülle muss ab | 7 |

## Wessen Rezension ist das?

Amazon legt Rezensionen verschiedener Farben und Modelle in einen Topf. Unter jedem
Rezensionsdatum steht „Farbe:", „Stil:" oder „Größe:", und das ist zu lesen, bevor ein Satz
auf eine Produktseite geht:

- Beim schwarzen ShanWan stammte der Käufer mit der verlorenen Stick-Kappe von der silbernen
  Variante. Die Seite nennt das jetzt.
- Der Topf des Turtle Beach Atom enthielt im Juli auch einen Controller für Cloud-Gaming mit
  dem Stil „Recon Cloud". Alle Rezensionen, die wir nennen, tragen „Stil: Atom".
- Zwei Listings sind zwei Töpfe. Stimmen aus beiden darf nur ein Satz zusammenzählen, der auch
  beide Modelle meint. Im Hüllen-Ratgeber ist das so: Dort steht „ShanWan" für alle drei.

Und zählen heißt am Bild zählen. „Laut zwei Rezensionen keine Hall-Sticks" stand schon im
Entwurf für den Backbone Pro. Es war eine Rezension: Überschrift und Text desselben Käufers.

## Call of Duty: Warzone Mobile

Keine Produktangabe. Activision schreibt im Support-Artikel vom 16.02.2026, dass die Server am
17.04.2026 abgeschaltet werden
(https://support.activision.com/warzone-mobile/articles/warzone-mobile-service-changes). Der
iPhone-Hub empfahl das Spiel noch.

## Was offen bleibt

- **Razer Kishi Ultra** (B0CXY4MWKR): Zu ihm liegt kein Abzug vor. Dass Hall-Sensoren nur in den
  Triggern sitzen, steht auf vier Seiten und ist hier nicht belegt.
- **Handylänge** beim ROG Tessen, X3 Pro, Kishi V3, Backbone One (2. Gen) und Backbone Pro: Der Abzug nennt
  keine. Zur PlayStation Edition des Backbone One liegt keiner vor. Herstellerseiten nennen teils Werte, §A5 lässt sie nicht zu, solange Yasin das nicht
  anders entscheidet.
- **ShanWan weiß:** 17 oder 18 cm? Der Datenkern führt den kleineren Wert, die Seite nennt
  beide.

# 2026-12-22 · Content · G8 Plus ist ein Kabel-Controller · Mars Gaming: Bauform, Kabel, Switch 2 · X5 Lite fasst ein iPad mini

## Was

Fünf Produkte beschrieben wir anders als das Listing, auf das unser Kauf-Button führt.
Belege sind Yasins Amazon-Abzüge vom 08.07.2026 (`03-research/raw/amazon/2026-12-21-juli-abzuege.md`,
Abschnitte 5 bis 8, für den X5 Lite `2026-12-22-juli-abzuege-teil-2.md`).

| Produkt | Vorher | Laut Listing |
|---|---|---|
| **GameSir G8 Plus** | „der einzige GameSir, der kabelgebunden und kabellos kann" | Unsere ASIN ist die MFi-Variante: nur USB-C, kein Bluetooth. Brücke 125 bis 215 mm, 304 g, Klinke, Vibration in den Griffen, zwei Rückseitentasten |
| **Mars Gaming MGPX** | klassisches Gamepad mit abnehmbarem Halter | Handy sitzt zwischen zwei Hälften, bis 6,8 Zoll. Switch 2 erst nach Firmware-Update |
| **Mars Gaming MGPXPRO** | Schwäche „Kein Teleskop-Rahmen", Verbindung „BT 5.0 / USB-C" | Handy zwischen zwei Hälften, bis 7 Zoll. Das Listing nennt nur Bluetooth 5.0 |
| **Mars Gaming MGP-BT2** | „ohne integrierte Klemme", Kabel ohne Einschränkung, Switch 2 bejaht | Abnehmbare Halterung bis 7 Zoll liegt bei. Kabel nicht für Android und iOS. Switch 2 erst nach Firmware-Update |
| **GameSir X5 Lite** | nur fürs Handy | Eine Grafik nennt „Android Tablet" und „iPad Mini 6/7", das erste Bullet Geräte von 105 bis 213 mm |

**Der teuerste Fehler war der G8 Plus.** 17 Seiten haben das Bluetooth weitergetragen: Der
Tablet-Ratgeber empfahl ihn für große iPads auf dem Ständer, drei Duelle begründeten damit
ihr Urteil, die Markenseite schrieb „Wer Bluetooth braucht, nimmt den G8 Plus".
Wer das geglaubt hat, bekam ein Gerät mit Stecker.

**Was sich an den Empfehlungen ändert**

* **Große Tablets:** Der G8 Plus fällt weg, er fasst nur kleine. Ein klassisches Gamepad mit
  Bluetooth ist in unserem Sortiment nur der MGP-BT2, und der Text sagt dazu, dass sein
  Listing keine Tablet-Angabe macht.
* **Kabellos bei GameSir:** nur noch der X2s, mit dem Hinweis auf seine 3,9 Sterne.
* **Controller fürs kleine Tablet:** fünf Modelle statt vier. Am besten bewertet ist der
  abxylute S8 (46 €), am günstigsten der X5 Lite (36 €). Mehr Ausstattung am Stecker bringt
  der G8 Plus (72 €) mit: Klinke, Vibration, zwei Rückseitentasten.
* **Alle drei Duelle mit dem G8 Plus** haben denselben Sieger wie vorher, aber eine andere
  Begründung. Klinke, Vibration und Rückseitentasten stehen jetzt in den Tabellen, vorher
  stand dort „keine Angabe".

**Folgesätze**, die nach der neuen Bauform nicht mehr trugen: Der Android-Hub nannte
Mars Gaming und 8BitDo „klassische Gamepads mit Handy-Halterung" (der 8BitDo hat keine) und
Bluetooth-Teleskope von Trust und ShanWan „ab 30 €" (diese zwei Marken kosten ab 37 €, der
Einstieg in die Bauform liegt beim MGPX mit rund 23 €). Der Grundlagen-Ratgeber ließ Controller
dieser Bauform bei 36 € anfangen, der MGPX kostet rund 23 €. Und der X5 Lite war auf drei
Seiten der günstigste Hall-Controller im Teleskop-Format; der MGPXPRO kostet dasselbe. Mit
dem Zusatz USB-C stimmt der Satz.

**Nicht geändert:** Preise, Bewertungen, ASINs, Titel und Beschreibungen der Seiten unter
Meta-Freeze.

## Wie

Datenkern zuerst (`Verb.` bei G8 Plus und MGPXPRO, `claim` und Gewicht beim G8 Plus), dann
Generatoren, dann die von Hand gepflegten Seiten, dann alle Generatoren und Syncs. Vier
Gates in `verify.py`:

1. **Verbindung des G8 Plus:** Auf seinen eigenen Seiten, auf seinen Karten und in jedem Satz
   mit seinem Namen darf ein Funk-Wort nur neben einer Verneinung stehen.
2. **Bauform, Kabel und Switch 2 der drei Mars-Gamepads:** belegte Angaben müssen auf der
   Seite stehen, Wörter der anderen Bauform nicht.
3. **Der bestbewertete und der günstigste Controller der Tablet-Übersicht** werden gerechnet.
4. **Der günstigste USB-C-Controller mit Hall-Sticks** ebenfalls.

Gate 1 und 2 hängen an der **ASIN**. Kommt die Bluetooth-Variante des G8 Plus dazu oder
wechselt ein Link, wird das Gate laut, statt die alten Aussagen weiter zu verlangen.

## Warum so

**Der Fehler hat alle Prüfungen bestanden.** Jedes Gate hielt den Text gegen
`products.json`, und dort stand das Bluetooth. Eine Prüfung verlangte die falsche Aussage
sogar („der einzige GameSir mit BT und USB-C"). Deshalb hängen die neuen Gates am Listing.

**„Hall-Effect-Sticks nennt das Listing nicht" statt „Keine Hall-Effect-Sticks".** Dass
etwas fehlt, belegt ein Listing nicht, das nichts dazu sagt.

**HELLCOOL und Kishi V3 bleiben aus der Tablet-Übersicht.** Beide Listings werben in einer
Überschrift mit „iPad mini" und sagen an anderer Stelle etwas anderes. HELLCOOL nennt Smartphones
von 10 bis 17,5 cm Länge. Beim Kishi V3 stehen in der Tabelle nur Telefone, das iPad ist „per
USB-C-Kabel" kompatibel. Deshalb heißt es in den Artikeln „in unserer Tablet-Übersicht" und nicht
„der einzige" oder „der beste überhaupt": Der Kishi V3 hat mit 4,4 Sternen mehr als der S8.

**Die Bluetooth-Variante des G8 Plus kommt nicht von selbst ins Sortiment.** Sie ist ein
eigenes Listing und braucht Yasins Entscheidung und einen Abzug (LOOP-STATE).

## Verify

* `verify.py` grün, dazu die sechs anderen CI-Gates, alle Generatoren und Syncs wiederholbar.
* **58 Gegenproben, 0 abweichend:** 48 nachgemachte Fehler werden rot, 10 Kontrollen (richtige
  Sätze und die unten benannten Grenzen) bleiben grün.
* **Prüfer (frischer Kontext), erster Lauf: blockiert.** Kern bestätigt, sechs Funde: Auch der
  X5 Lite fasst ein iPad mini, für die Hälfte des Preises. Bluetooth-Teleskope fangen nicht bei
  37 € an. Ein STATUS-Satz schrieb die Empfehlung für große Tablets allen 17 Seiten zu. Das
  Gate zum G8 Plus ließ „bluetoothfähig", „Funkverbindung", „2,4-GHz-Dongle" und „G8-Plus"
  durch. Im Duell mit dem Kishi Ultra stand bei der App „keine Angabe", obwohl der
  Lieferumfang sie nennt. Und „der vielseitigste GameSir" hatte ohne Bluetooth keinen Grund
  mehr. Alle sechs sind behoben, dazu zwei Nebensätze (MGPXPRO „50-€-Klasse", der Rat zum
  Kabel am großen Tablet).
* **Zweiter Lauf: blockiert wegen drei Stellen, mit fertigem Ersatz und Prüfsumme.** „Nur für
  Smartphones ausgelegt" zum Kishi V3 widersprach seinem Listing, in dem eine Überschrift das iPad
  mini nennt. Die Budget-Bestenliste sprach dem 8BitDo Ultimate 2C das Tablet ab, nur weil
  `worksOn` dort nichts führt. Und zwei alte STATUS-Zeilen zum X5 Lite trugen keinen Nachtrag. Der
  Ersatz ist wörtlich übernommen, die Prüfsumme stimmt, damit freigegeben.
* **Offen, geht ins nächste Paket:** Änderungsdatum des Tablet-Ratgebers und `lastmod` in der
  Sitemap (im S8-Protokoll für dieses Paket angekündigt). Die Vorlage des Tablet-Pins („passen" statt
  „stehen in unserer Tablet-Übersicht"). Drei Schreibweisen, die das Gate zum G8 Plus nicht kennt
  („2.4 GHz", „Low-Latency-Bluetooth", der Name mit geschütztem Bindestrich). ShanWan steht auf zwei
  Archivseiten und im Hüllen-Ratgeber als Gamepad mit Halterung, das Listing zeigt eine Klammer. Und
  der Backbone Pro: Sein Listing nennt auch iPads, warum er in der Tablet-Übersicht fehlt, steht
  nirgends.

**Was die Gates nicht können:** einen Satz zuordnen, der das Modell nicht nennt und auf einer
fremden Seite steht; Verneinung verstehen; Funk ohne Funk-Wort erkennen („spielt auch ohne
Kabel"); bei den Mars-Geräten eine falsche Aussage neben der richtigen bemerken, wenn sie
keines der bekannten Wörter trägt; und sagen, ob der Abzug vom Juli heute noch stimmt.

## Gelernt

* **Ein Gate, das Text gegen den Datenkern hält, bestätigt auch einen falschen Datenkern.**
  Es ersetzt keinen Beleg.
* **Fällt die Begründung einer Empfehlung, fällt die Empfehlung mit.** Beim G8 Plus reichte
  es nicht, „Bluetooth" zu streichen: Die Seiten hätten ihn weiter für große iPads empfohlen,
  nur ohne Grund.
* **Eine neue Tatsache macht alte Superlative falsch.** Der X5 Lite war der günstigste, bis
  ein anderes Gerät als das geführt wurde, was es ist.
* **Ein Textabgleich liest keine Bilder.** Der X5 Lite galt seit dem 30.09. als nicht
  tablet-tauglich, weil Titel und Bullets kein Tablet nennen. Es steht in einer Grafik.
* **Eine Satzgrenze nach „BT2." ist eine.** Die Regel „nach einer Ziffer endet kein Satz"
  klebte zwei Sätze über verschiedene Geräte zusammen und meldete einen Fehler, wo keiner war.

# 2026-12-23 · Design · Eine Vorlage für jede große Produktkarte

## Was

Die große Produktkarte gab es fünfmal, dreimal davon in JavaScript. Jede Fassung zeigte etwas anderes: mal ohne Bewertung,
mal ohne Warnung, und das Foto kam überall erst mit JavaScript. Jetzt baut sie nur noch `scripts/produktkarte.py`.

| Seite | Was neu ist |
|---|---|
| 21 Seiten mit 209 Produktkarten | Foto im HTML, Sterne mit Anzahl, bei Controllern „Läuft mit", dazu bis zu drei Merkmale, Preis, Lieferstatus. Unter 3,8 Sternen steht „Keine Empfehlung". „Kaufen" steht nur da, wo wir das Modell empfehlen und es regulär lieferbar ist, sonst „Zu Amazon" |
| Übersichten iPhone, Android, Universal | Nach Anschluss sortiert, mit Kacheln, Zahl und Einstiegspreis. Darüber unsere erste Wahl mit Kaufknopf. Was es nicht gibt oder unter 3,8 liegt, ist eingeklappt |
| `/produkte/` | Der Filter blendet fertige Karten aus und ein, statt sie neu zu bauen |
| `/controller-finder/` | Das Ergebnis ist die Karte, die schon auf der Seite steht. Empfohlen wird nur noch, was es regulär gibt: 15 Modelle statt 16, der Backbone Pro fehlt. Verglichen werden 23 der 28 Controller statt 27, die Zahl steht auch auf der Startseite |
| Startseite und `/controller/` | Folge der Bestenliste, unter Gate. Auf `/controller/` steht der GameSir X2s statt des Backbone Pro, den es gerade nicht gibt |
| `/controller/beste/` | „Wir haben die aktuellen Modelle getestet, vom 23-Euro-Einstieg …" ist weg. Getestet sind 13 von 28, und die Liste beginnt bei 28 Euro |
| 10 Produktseiten | „Zu Amazon →" statt „Kaufen →", weil das Modell unter 3,8 liegt oder nicht regulär lieferbar ist |
| Zwei Modelle von Mars Gaming | „Am Handy: Bluetooth". Das Kabel ist bei beiden laut Listing für PC und Konsole |
| Backbone One (2. Gen) | „App kostenlos, Extras im Abo" statt nur „kostenlos". Beleg: `2026-12-22-kaufkarten-belege.md` |

**Umfang:** 33 Seiten mit geändertem Text, zwei davon mit neuer Beschreibung (`/controller/beste/` und der MGP-BT2). Beide stehen
nicht auf der Liste der eingefrorenen Metas in LOOP-STATE.

## Vorher gemessen

* **Foto:** Keine der 210 Karten hatte eins im HTML. `main.js` setzte es beim Laden ein. In §A2 stand seit Juli, dass die Seite
  ohne JavaScript alles zeigt.
* **Bewertung:** Auf 63 Karten (12 Seiten) fehlte sie.
* **Kaufknopf:** Alle 11 Karten unter 3,8 Sternen und alle 25 Karten nicht regulär lieferbarer Modelle sagten „Kaufen". 7 der 11
  trugen keine Warnung.
* **Liste für Google:** Auf `/controller/` nannte die ItemList drei von acht Modellen, auf `/geschenke/` alle 14 in anderer Folge als die Seite.
* **Tastatur:** Wer mit der Tabulatortaste auf „Kaufen" stand und Enter drückte, landete beim Test statt bei Amazon. Die ganze
  Karte war ein Link und fing die Taste ab.

| Am Handy, 375 px | Höhe vorher | jetzt | Erster Kaufknopf vorher | jetzt |
|---|---|---|---|---|
| Übersicht Android | 17.818 | 14.937 | 1.214 | 837 |
| Übersicht iPhone | 15.601 | 13.787 | 1.214 | 761 |
| Übersicht Universal | 14.032 | 12.569 | 1.016 | 704 |
| `/produkte/` | 23.501 | 18.905 | 1.452 | 1.319 |
| `/controller/` | 6.673 | 6.067 | 1.294 | 1.179 |
| `/controller/beste/` | 10.547 | 9.377 | 1.659 | 1.531 |
| `/geschenke/` | 10.593 | 9.203 | 1.276 | 1.139 |

Die Skripte sind zusammen ein Viertel kleiner (54 auf 40 KB), dafür trägt jede Übersicht ihre Karten im HTML und wird größer.

## Wie

* `scripts/produktkarte.py`: `karte(p)` baut die Karte. Die Seite bestimmt nur, was zu ihr gehört: Rang der Überschrift, Rahmen,
  Schild, Plus und Minus.
* `scripts/anschluss.py`: Kacheln, Gruppen und erste Wahl für die drei Übersichten. Das Feld `Am Handy` in `products.json` sagt, welcher
  Teil von `Verb.` am Handy gilt.
* `sync_product_values.py` füllt die Karten auf handgepflegten Seiten. Eine neue Karte ist dort eine leere mit Slug.
* `hub-render.js` und `sync_new_products.py` sind gelöscht. `produkte.js` und `finder.js` bauen keine Karte mehr, `main.js` setzt keine
  Fotos mehr ein.
* **Gate** in `verify.py`: liest die fertige Seite und rechnet selbst nach, ohne die Vorlage zu fragen. Foto, Preis, Sterne samt Balken,
  „Läuft mit", Warnung, Knopf, Lieferstatus und die ItemList für Google, dazu auf den Übersichten Gruppe, Zahl, Einstiegspreis und Folge.
  Im Finder darf nur stehen, was es gibt und was mindestens 3,8 Sterne hat. Wie viele Controller er vergleicht, misst das Gate am
  laufenden `finder.js`. Nennt die Startseite oder die Finder-Seite eine andere Zahl, ist es rot. Mit dem Generator verglichen werden
  Kacheln, Sätze und Schilder der Übersichten und ob auf `/produkte/` jedes Modell einmal steht. Den Vergleich der Karten Zeichen für
  Zeichen macht `sync_product_values.py --audit`.
* **Gegenprobe:** Auf dem Stand davor meldet das neue `verify.py` 1.436 Fehler: 210 Karten ohne Foto, dazu je 210 Meldungen zu alten
  Attributen, fehlenden Angaben, fehlenden Sternbalken und zur Abweichung von der Vorlage, 177 zu „Läuft mit". Der Rest sind Knöpfe,
  Skripte, der Finder, Listen für Google und Seiten, die nicht zum Generator passen.

## Warum so

**Warum nur eine Vorlage, und in Python:** Eine zweite pflegt niemand mit. Genau so fehlte auf 63 Karten die Bewertung.

**Warum „Zu Amazon" statt gar keinem Knopf:** Wer genau dieses Modell sucht, soll dort nach Preis und Lieferung sehen können. Wir
fordern nur nicht zum Kauf auf.

**Warum nach Anschluss:** Der Stecker entscheidet, ob ein Controller überhaupt passt. 26 Karten in einer Reihe beantworten das nicht.

**Warum die erste Wahl ganz oben:** Die Kacheln schoben die erste Karte am Handy um 450 bis 610 Pixel nach unten. Ein Streifen mit einem Modell bringt den
ersten Kaufknopf höher, als er vorher war.

## Verify

* `verify.py`: 132 Seiten, 276 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 85 neue Gegenproben für dieses Paket, zehn davon nach dem ersten Prüferlauf dazugekommen. Dabei wichen vier der älteren ab: Sie erwarteten den alten
  Wortlaut der Meldung. Nach der Anpassung laufen alle 85 wie erwartet.
* 652 Gegenproben aus den 13 älteren Sätzen. Acht wichen ab, eine davon war ein echter Fehler: Fehlte beim G8 Galileo oder beim X5 Lite die
  Handylänge, brach das ganze Gate ab. `gen_hubs.py` liest sie seit diesem Paket schon beim Laden, und `verify.py` lädt das Modul. Behoben.
  Die anderen sieben prüften Code oder Markup, das es nicht mehr gibt: drei sind gestrichen, vier angepasst. Diese Sätze liefen vor dem
  Prüferlauf. Drei davon, mit den meisten Berührungspunkten, liefen danach noch einmal: 140 Proben, alle wie erwartet.
* 279 Fälle in den drei Batterien (Links 129, Finder 113, Bestenliste 37), alle wie erwartet.
* 45.328 Texte mit genug Kontrast (116 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text
  am Rand (375 und 1280 px). 28 Generatoren ändern beim zweiten Lauf nichts.

**Was das Gate nicht sieht:** ob Amazons Bildserver das Foto ausliefert, ob eine Karte ohne die Klasse `pcard` eine Karte ist, ob Plus und
Minus auf einer Karte stimmen und ob die Sätze und Kachelnamen in `scripts/anschluss.py` selbst stimmen. Da vergleicht es nur, ob die Seite sie so zeigt.

## Prüfer

**Erster Lauf: blockiert.** Auf der Website fand der Prüfer keinen Blocker, aber zwei Zusagen über das Gate stimmten nicht, dazu drei Angaben im Protokoll und in P-1:

* Bei Gruppe und Lieferstatus fragte das Gate die Vorlage, statt selbst zu rechnen. Mit einem Fehler im Generator standen zwei Mars Gaming unter „Beides", bei
  grünem Gate. Jetzt liest es beides von der fertigen Karte ab.
* „Jedes Skript wird darauf geprüft, ob es Karten baut" stimmte nicht. Es suchte fünf Klassennamen, `pcard` war nicht dabei.
* Von 16 eingebauten Fehlern blieben vorher alle grün, jetzt sind 14 rot. Die zwei übrigen stehen oben unter „Was das Gate nicht sieht".

Aus den Hinweisen kommen der Filter im Finder (nur noch, was es regulär gibt) und die Antwort auf „Passt mein Handy?" unter Android.

**Zweiter Lauf: noch einmal blockiert, wegen einer Zahl.** Mit diesem Filter vergleicht der Finder 23 Controller. Startseite und Finder-Seite sagten weiter 27, und
`verify.py` war nur mit der 27 grün. Der Prüfer hat den Ersatz mitgeliefert, an 25 eigenen Fällen geprüft und **mit ihm freigegeben**. Wir haben ihn Zeile für Zeile
gelesen und unverändert übernommen. Aus seinem Hinweis zur Preisfrage im Finder („Oberklasse mit Hall-Effect-Sticks bis 190 Euro", der Backbone Pro hat keine) ist
eine neue Antwort geworden.

Selbst nachgerechnet hat er alle 210 Karten des ersten Stands (keine Abweichung), alle 36 Wege im Finder und die Zahl der verglichenen Modelle am laufenden Skript.
Nicht geprüft: andere Browser als Chrome, echte Geräte und ob Amazons Bildserver jedes Foto ausliefert.

## Offen

* Die drei Batterien (`besten_`, `finder_`, `links_batterie.py`) brauchen zusammen rund 40 Minuten und gehören nicht zum Deploy. Wer an
  Bestenliste, Finder oder Links arbeitet, startet sie selbst.
* Preis, Bewertung und Lieferstatus sind vom Abgleich am 06.10. Der Knopf „Kaufen" ist also so aktuell wie der. Die sechs Modelle, die es da
  nicht regulär gab, bleiben laut Yasin im Sortiment.
* Vier Testseiten sagen „Preis auf Amazon prüfen →" statt „Kaufen →". Erlaubt ist beides, einheitlich ist es nicht.

## Gelernt

* **Eine Probe, die niemand startet, prüft nichts.** Alle drei Batterien hatten einen Fall „unveränderte Kopie, muss grün sein", und er war
  rot: Die Kopien kamen ohne `brain/`, und seit dem Paket zur Verzögerung liest das Gate dort Belege. Andere Fälle suchten Texte, die
  frühere Pakete geändert hatten. Jetzt steht der Fall vorn, und ist er rot, bricht die Batterie ab.
* **Ein grüner Fall, der nichts ändert, beweist auch nichts.** Drei Fälle suchten einen Text, den es nicht mehr gab, und galten als bestanden.
* **Eine Zahl steckt in einer anderen.** „88 Bewertungen" steht auch in „888 Bewertungen". Die Prüfung sucht jetzt die ganze Zahl.
* **Eine Prüfung mit den Konstanten der Vorlage bestätigt deren Fehler.** „Kaufen" und „Keine Empfehlung" stehen deshalb in der Prüfung noch
  einmal, von Hand. Mit einer Funktion der Vorlage ist es dasselbe: Die Gruppen auf den Übersichten fragten zuerst `anschluss()` aus dem
  Generator, und die beiden Mars Gaming standen in der Probe des Prüfers wieder unter „Beides", bei grünem Gate.
* **Ein Gate, das einen Filter nachrechnet, hält die alte Zahl fest.** Seit der Finder weglässt, was es nicht regulär gibt, vergleicht er 23
  Controller. Startseite und Finder-Seite sagten weiter 27, und `verify.py` war nur mit der 27 grün. Dieselbe Zahl war schon im Oktober nach
  einem neuen Filter falsch. Jetzt misst das Gate am laufenden Finder.
* **Ein Preis, den niemand lesen kann, ist ein Fall.** Mit „auf Anfrage" als Preis stürzte die neue Übersicht ab und mit ihr das ganze Gate. Gefunden hat es
  die Batterie.
* **Texterkennung liest PS3 als PS5.** In den Juli-Abzügen steht beim MGP-BT2 „PS3". Was eine Aussage trägt, wird am Bild gelesen.
* **Wer oben etwas einfügt, misst, was nach unten rutscht.** Die Kacheln helfen beim Suchen, ohne den Streifen hätten sie den ersten Kaufknopf
  je nach Übersicht um 350 bis 515 Pixel nach unten geschoben.

# 2026-12-30 · Content · PS5 am Android-Handy: zwei Controller zum Einspannen, belegt durch Tests

## Was

`/blog/ps5-auf-dem-handy-spielen/` riet am Android-Handy bisher nur zum DualSense. Jetzt stehen dort zwei Controller zum Einspannen, die laut Tests mitmachen: der GameSir G8 Galileo und der
abxylute S8, unter Android erst im PS-Modus. Ein neuer Abschnitt `#ps-modus` zeigt mit zwei Zeichnungen, wie man ihn einschaltet.

Dazu: fünf statt vier Kaufkarten, zwei Zeilen mehr in der Tabelle, drei weitere Spiele aus Tests, Warnungen zum Razer Kishi V3 Pro und zum GameSir X5 Lite, die Zeile „PS5 am Handy?" auf drei
Produktseiten neu und auf zwei geändert. `/blog/gta-6-auf-dem-handy/`, `/blog/cloud-gaming-smartphone/` und `/blog/gamesir-oder-backbone/` sind nachgezogen.

## Wie

* **Zuerst der Beleg:** 13 Zeilen in `03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md`, jede Seite am 30.12.2026 selbst im Browser gelesen. Danach `WISSEN` und `AUF_DER_SEITE` in
  `scripts/remoteplay.py`, die Karten in `scripts/artikelkarten.py`, zuletzt der Text.
* **Wer was sagt:** G8 Galileo unter Android laut GamesRadar+ (Galaxy S22+) und CGMagazine, am iPhone laut GGRecon. 9to5Google beschreibt, wie man umschaltet. abxylute S8 laut XiaomiToday, getestet mit Android-Handys ohne Modell. Fürs iPhone steht es dort
  auch, von einem iPhone im Test aber nichts.
  Backbone Pro am iPhone laut Tom's Guide. Kishi V3 Pro unter Android laut Showmetech nicht. X5 Lite laut GadgetMatch nur über die App GameHub.
* **Zeichnungen:** beide aus den Produktfotos in Yasins Abzügen, die drei Spiele-Bilder sind allgemeine Motive, nichts aus den Spielen.

## Warum so

* Der Rat „nimm den DualSense" bleibt an erster Stelle: Er liegt bei der PS5 und steht auf Sonys Liste. Wer das Handy zwischen den Griffen haben will, hatte bei uns aber keinen Weg zum Kauf.
* **PS-Modus an jeder Karte:** Ohne ihn geht es unter Android nicht. Wer das erst nach dem Kauf merkt, schickt zurück.
* **PS-Modus je Handy:** Beim G8 Galileo ist er nur unter Android belegt (GamesRadar+, CGMagazine). GGRecon hat am iPhone PS5-Spiele gestreamt, nennt dabei aber weder App noch Modus. Das steht
  jetzt so auf der Seite.
* **Keine Farbe der Leuchte beim G8 Galileo:** Die Anleitung von GameSir nennt zu Weiß nur „Andere Geräte", nicht PlayStation.
* **Nicht verwendet:** das Logo von PS Remote Play auf Razers Seiten zu Kishi V3 und V3 Pro. Es widerspricht zwei Tests, und eine Herstellerangabe allein kommt nach §A5 nicht auf die Site.

## Verify

* **Gate §A6, neu in `remoteplay.py`:** Der Abschnitt `#ps-modus` erklärt genau die Controller, die ihn laut `WISSEN` brauchen, mit den Tasten aus der Belegzeile. Jede ihrer Kaufkarten sagt es,
  auch die ersten Kaufknöpfe über dem Text, die Karten „Für die PS5" im GTA-6-Artikel und die Karte im Cloud-Artikel. Nennt `WISSEN` für iPhone und Android verschiedene Tester, steht beim Handy der
  richtige, auf dem Schild und im Satz.
* **`artikelkarten.py`:** Hat ein Gerät im Artikel zwei Karten mit verschiedener Farbe, muss das Schild vorab sagen, welche gemeint ist („PS5: …").
* **PS-Modus nur fürs belegte Handy:** Das gilt jetzt überall, auf Karten, Schildern und Produktseiten, und die Notiz in `WISSEN` wird gegen die Belegzeile gehalten.
* 104 Proben aus zwei Prüfläufen: 74 von 76 eingebauten Fehlern werden gemeldet, die zwei übrigen stehen unter „Was das nicht sieht". 28 richtige Stände bleiben ohne Meldung. `verify.py`: 134 Seiten, 284 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen.

## Gelernt

* **„Nichts gefunden" heißt nur: noch nicht gefunden.** Zum G8 Galileo, unserem Testsieger, stand sieben Tage lang „nichts gefunden", dabei haben ihn drei Magazine mit der PS5 benutzt, nachzulesen
  seit Dezember 2023. Vor so einem Satz die Tests zum Gerät selbst lesen, nicht nur nach der App suchen.
* **Ein Tester sagt nur, was er schreibt.** Drei Stellen gingen weiter: „In Sonys App ging er bei PocketGamer nicht" (dort steht nur „nicht verträglich", kein Versuch), der PS-Modus am iPhone bei
  GGRecon und „fürs iPhone nur in einer Tabelle" bei XiaomiToday. Der Prüflauf hat sie gefunden. Beim Eintragen in die Belegdatei deshalb trennen: ausprobiert oder nur genannt, und mit welchem Handy.

* **Ein Gate braucht auch wahre Sätze als Probe.** Der zweite Prüflauf fand neben den Lücken zehn Fehlalarme, zum Beispiel bei „Ohne PS-Modus macht er unter Android nicht mit".

## Offen

* Der GameSir G8 Plus mit Bluetooth lief bei Tom's Guide am Pixel 7 Pro mit der PS5. Wir führen nur die Fassung mit USB-C (LOOP-STATE, Braucht Yasin).

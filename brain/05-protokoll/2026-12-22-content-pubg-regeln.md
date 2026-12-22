# 2026-12-22 · Content · Was die Spielregeln wirklich sagen

## Was

Auf 15 Seiten stand, was PUBG Mobile und Call of Duty: Mobile angeblich erlauben und verbieten. Keine
dieser Aussagen hatte eine Quelle, einige waren falsch:

| Stand da | Was die Quellen sagen |
|---|---|
| Trigger sind in PUBG Mobile erlaubt, „kein Bann-Risiko" | Im offiziellen Turnier braucht jedes Zusatzgerät eine Genehmigung. Für normale Matches fanden wir keine Regel. |
| Bluetooth-Controller werden erkannt und gesperrt | Dafür fanden wir keinen Beleg. |
| CoD Mobile sperrt Controller im Ranked-Modus | Das Gegenteil: Activision unterstützt Controller offiziell. |
| CoD Mobile ist „voll controller-kompatibel" | Es gibt eine feste Liste von Controllern. |
| Finger Sleeves sind „uneingeschränkt" erlaubt und bei Profis Standard | Keine Regel gefunden, kein Beleg für den Standard. |

**Der Artikel „Sind Trigger bei PUBG Mobile erlaubt?" ist neu:** vier Karten mit dem Stand für PUBG Mobile und
CoD Mobile, darunter die Regeln in einfachen Worten, am Ende die Quellen mit Link. Er sagt offen, dass wir
vorher etwas anderes geschrieben haben.

Nachgezogen sind 17 weitere Seiten: zwei Hubs, die Bestenliste, die Trigger-Kategorie, das Zubehör, drei
Produktseiten, sechs Ratgeber, die Blog-Übersicht, das Review des X5 Lite und die Startseite. Dazu der Text
eines Pins.

## Wie

* **Beleg:** `brain/03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md`, neun Quellen auf der Site.
* **Gate:** `scripts/spielregeln.py`, von `verify.py` aufgerufen. Ein Satz, der für ein Spiel oder Turnier etwas
  erlaubt, verbietet oder eine Sperre ankündigt, nennt seine Quelle im selben Satz oder sagt, dass wir keine
  Regel gefunden haben. Dazu 22 gesperrte Einzelsätze und die Pflicht, dass der Artikel seine Quellen
  verlinkt.
* **Gegenprobe:** Das neue `verify.py` meldet auf dem Stand davor 83 Fehler.

## Warum so

**Warum „offen" statt „vermutlich ja":** Wer sein Konto verliert, weil wir „ohne Risiko" geschrieben haben, hat
davon nichts. Ein ehrliches „wissen wir nicht" hilft mehr.

**Warum eine Regel und nicht nur gesperrte Sätze:** Dieselbe Behauptung stand in einem Dutzend
Formulierungen. Die nächste hätte wieder anders geklungen.

**Warum das FAQ zum gesperrten Controller weg ist:** Schon die Frage setzte die Sperre voraus.

## Verify

* 48 neue Gegenproben: alte Sätze auf anderen Seiten, neu erfundene Regelaussagen, entfernte Quellen, ein
  fehlendes oder blindes Prüfwerkzeug. Richtige Sätze müssen durchgehen. Dazu 176 Proben aus den vier Paketen
  davor. Alle wie erwartet.
* Breite: 113 Seiten bei 320 und 360 px, keine zu breit. Kontrast im Browser bei 375 und 1280 px: 36.213
  Texte, keiner unter der Grenze.
* 23 Generatoren schreiben beim zweiten Lauf nichts mehr. Alle sieben CI-Prüfungen grün, hier und mit den
  Versionen der CI (Python 3.12, node 22).

**Was das Gate nicht sieht:** ob die genannte Quelle das wirklich sagt, und Wörter, die nicht in seiner Liste
stehen. „Kein Problem im Ranked" käme durch. Ebenso ein Satz, der das Spiel nicht nennt („Ja, sie sind
erlaubt."), und jede Aussage darüber, ob ein Spiel Controller offiziell unterstützt.

**Wo es zu streng ist:** Es meldet auch harmlose Sätze, etwa „Fortnite ist im App Store wieder erlaubt." Dann
nennt der Satz seine Quelle oder wird anders gesagt.

## Prüfer

Ein Prüfer in frischem Kontext. Er hat den Artikel Satz für Satz gegen die Quellen gehalten und keinen Fehler
gefunden. Blockiert hat er trotzdem, denn vier andere Seiten widersprachen dem Artikel oder gingen zu weit:

* `was-ist-ein-smartphone-controller` empfahl Controller zuerst für PUBG. Die Seite war gar nicht im Paket.
* `usb-c-vs-bluetooth` riet auf einer Karte zu USB-C für PUBG, zwölf Zeilen unter unserem Satz, dass wir keine
  Unterstützung gefunden haben.
* `welche-spiele-controller` riet ohne Einschränkung zur Mapping-App. KRAFTON verbietet für PUBG Mobile nicht
  autorisierte Software.
* `geschenke-fuer-mobile-gamer` machte aus der Genehmigungspflicht bei PUBG Mobile eine Regel für jedes Turnier.
* Die Liste dessen, was das Gate nicht sieht, war unvollständig. Vier von fünf genannten Lücken sind jetzt zu,
  die fünfte steht oben.

Seine Texte sind wörtlich übernommen, auch acht Vorschläge, die nicht blockiert hätten. Auf den geprüften Stand
angewendet ergab das Paket, noch ohne diesen Abschnitt, dieselbe Prüfsumme wie seine getestete Kopie.

In der zweiten Runde blockierte noch ein Satz in `was-ist-ein-smartphone-controller`: Er schickte jemanden, der PUBG
spielt, zum Finder, der Controller empfiehlt, und behauptete, der Finder frage nach Spielen. Mit seinem Ersatztext
hat er freigegeben.

Noch offen: `controller-verbindet-nicht` und der Android-Hub nennen die Mapping-App ohne Hinweis auf PUBG Mobile.

## Gelernt

* **Sätze ohne Zahl sind die Lücke.** P-19 nannte die PUBG-Sperre schon als Aussage, die kein Gate prüft. Benannt
  war die Lücke, geprüft hat den Satz niemand.
* **Wer eine Aussage korrigiert, sucht auch die Empfehlungen, die auf ihr beruhten.** Ich hatte nach Wörtern wie
  „erlaubt" und „gesperrt" gesucht. „Besonders für Shooter (PUBG, …)" enthält keins davon.
* **Eine Aussage über fremde Regeln braucht die Regel.** Sie klingt wie Allgemeinwissen und wandert deshalb
  ungeprüft von Seite zu Seite, hier auf 15.

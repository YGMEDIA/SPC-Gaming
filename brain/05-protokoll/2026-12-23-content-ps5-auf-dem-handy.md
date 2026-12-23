# 2026-12-23 · Content · PS5 auf dem Handy spielen

## Was

**Neu:** `/blog/ps5-auf-dem-handy-spielen/`

| Baustein | Inhalt |
|---|---|
| Vier Kacheln | Was man braucht: Konsole, App, Internet, Controller. Jede springt zu ihrem Abschnitt |
| Einrichtung | Vier Bilder mit den Menüwegen für die PS5, dazu drei Schritte für die PS4 |
| Controller | Eine Tabelle: Was geht am iPhone, was an Android? Darunter vier Kaufkarten, auf jedem Schild steht, wer es sagt |
| Unser Sortiment | 15 der 28 Controller mit Stand und Quelle, die anderen 13 ehrlich als „nichts gefunden" |
| Portal oder Handy | Sechs Zeilen gegeneinander, mit Preis |
| Verzögerung | Vier Balken mit den Zahlen von GIGA, gemessen am Portal. Dass es keine fürs Handy gibt, steht daneben |
| Was Tester gespielt haben | Sechs Spiele, von „lief sehr gut" bis „matschiges Bild", jedes mit Name, Gerät und Monat. Darunter ein Test am iPhone, der nicht glatt lief |
| Rest | Unterwegs, die PS-Taste, fünf Pannen, sechs Fragen, 23 Quellen |

Das Titelbild ist eine eigene Zeichnung: ein Haus bei Nacht, unten läuft der Fernseher, oben spielt jemand im Bett am Handy.

**Links dorthin:** von der Startseite, aus den Artikeln zu GTA 6, Cloud Gaming und „Controller verbinden", vom Backbone One – PlayStation Edition und vom
GameSir G8 Plus.

**Berichtigt:** Auf der Karte in „GameSir oder Backbone" stand „Für PS5 Remote Play" ohne Quelle. Jetzt steht „laut Sony" dabei.

## Vorher geschaut

* Google schlägt vor: „ps5 auf handy spielen", „ps5 auf iphone spielen", „ps5 auf handy streamen", „ps remote play handy controller", „ps remote play
  handy hotspot", „ps5 handy als bildschirm". Wie oft danach gesucht wird, sagt das kostenlose Werkzeug nicht. In unserer Liste vom Juni steht nur „ps remote play
  android controller" mit 50 Suchen im Monat.
* Auf unserer Site stand dazu nur ein Abschnitt im Artikel zu GTA 6.
* Von unseren 28 Controllern nennt Sony einen. Zehn bewerben Händler mit Remote Play von der Konsole. Bei zweien davon steht in einer Rezension, dass es läuft,
  bei einem, dass es unter Android nicht geht.

## Wie

* **`scripts/remoteplay.py`** hält je Controller den Stand für iPhone und Android. Übersicht, Balken und Preiszeile werden daraus gebaut (`sync_remoteplay.py`).
* **Beleg:** `03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md`, mit einer Zeile für jeden der 28 Controller.
* **Gate §A6** in `verify.py`:
  * Die Übersicht auf der fertigen Seite stimmt mit der Belegdatei überein, und was es gerade nicht regulär gibt, trägt „derzeit".
  * Steht dort „laut TechRadar", steht TechRadar in der Belegdatei auch in der Zeile dieses Controllers. Fehlt ein neuer Controller in der Liste, sagt das Gate,
    welche Angabe es braucht.
  * Die Balken nennen die Zahlen aus der Zeile zu GIGA und haben denselben Maßstab. Die Preiszeile passt zu den Kaufkarten daneben.
  * **Auf jeder Seite:** Wer einen Controller mit PS Remote Play zusammen nennt, sagt, woher er das weiß. „Jeder Controller geht" ist immer falsch.
  * Die 23 Quellen des Artikels stehen unter Schutz.
  * Das Schild einer Kaufkarte nennt nur Handys, für die es belegt ist, und dazu, wer es sagt.

## Warum so

**Warum zuerst der DualSense:** Er liegt bei der PS5 und kostet nichts extra. Wer nur einspannen will, findet die Kaufkarten direkt darunter.

**Warum „laut Händler" ein Fragezeichen trägt:** Werbung ist kein Test. Beim Trust Mylox steht „Remote Play von PlayStation" im Angebot, und in einer Rezension, dass
es mit Android nicht geht.

**Warum die 13 ohne Fund genannt werden:** Danach wird gesucht. „Dazu haben wir nichts gefunden" ist eine Antwort, Schweigen wäre keine.

**Warum Zahlen vom Portal in einem Artikel über Handys:** Fürs Handy gibt es keine, die wir gefunden haben. Als Anhalt taugen sie, und genau so steht es da.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 67 neue Gegenproben für dieses Paket: 59 falsche Änderungen fallen auf, der unveränderte Stand und fünf richtige gehen durch. Bekommt ein Modell einen neuen
  Preis oder ist es vergriffen, stimmen Übersicht und Kaufkarten nach dem Neubau (zwei Proben).
* Frische Sätze über Controller und Remote Play: 56 von uns und 27 aus dem ersten Lauf des Prüfers werden richtig beurteilt. Von seinen 61 aus dem zweiten Lauf noch
  drei falsch: ein Fehlalarm („… ist offen") und zwei aus einer Lücke, die unten steht.
* 109 Gegenproben aus zwei älteren Sätzen, gelaufen vor der Prüfung, alle wie erwartet. Eine griff zuerst ins Leere: Sie suchte einen Link an seiner alten Stelle.
* 46.667 Texte mit genug Kontrast (117 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text
  am Rand (375 und 1280 px). 30 Generatoren ändern beim zweiten Lauf nichts.

**Was das Gate nicht sieht:**

* ob eine Quelle wirklich sagt, was daneben steht
* was außer der Quelle in einer Notiz steht, was sonst im Satz einer Kaufkarte steht, und die Tabelle „Welcher Controller macht mit?". Die ist von Hand
* auf dem Schild einer Kaufkarte ein Handy unter anderem Namen, zum Beispiel „iPhone und Galaxy"
* einen Satz, in dem zwischen „PS5" und „Remote Play" mehr als 100 Zeichen stehen
* „jeder" ohne das Wort Controller („jeder hier geht") oder mit einem Einschub („jeder in Deutschland verkaufte Controller")
* Sätze, die den Controller nicht beim Namen nennen („der hier geht auch"), und Umschreibungen ohne „PS", „PlayStation" oder „Sony"
* ob ein genannter Test noch gilt. Sony ändert die App, und die Tests sind von 2023 bis 2026
* die Preise des Portals. Sie stehen fest im Skript, mit der Quelle vom November 2026

## Prüfer

Ein Prüfer in frischem Kontext, zwei Läufe am 23.12.2026.

**Erster Lauf: BLOCKIERT**, obwohl alle Gates grün waren. Er las alle Quellen nach, dazu drei Seiten von Sony, die wir nicht genannt hatten, und fand sieben Fehler:

* Beim HELLCOOL führt unser Link zur Fassung mit Xbox-Tasten. Remote Play kann laut Händler nur die mit PlayStation-Tasten.
* „iPhone ab 15, laut TechRadar" beim Backbone One steht dort nicht. TechRadar nennt keine Generation.
* Beim Scuf Nomad war nur belegt, dass das Handy verbunden war, nicht, dass jemand ein PS5-Spiel gespielt hat.
* Im App Store steht „kompatible Controller", bei uns stand, sie gehen.
* „Sony nennt drei" war falsch, der DualSense Edge fehlte.
* Das Gate hielt drei seiner Zusagen nicht.
* Das Protokoll sagte, auf den Produktseiten stehe nichts zu PS Remote Play. Auf vier Seiten stand etwas.

**Zweiter Lauf: BLOCKIERT, Freigabe mit fertigen Ersetzungen.** Fünf Punkte waren weg, von zweien war ein Rest da: Beim Nomad klang ein Halbsatz weiter nach einem
gespielten Spiel, und „Jeder unserer 28 Controller geht mit PS Remote Play" ging durchs Gate. Dazu kamen fünf ungenaue Stellen in Protokoll, Belegdatei und Skript. Für
genau diese Ersetzungen galt die Freigabe, eine dritte Runde brauchte es nicht.

**Übernommen:** alles, auch die Hinweise. Die Patches des Prüfers haben wir gegengelesen und in unsere Quellen übertragen. Bevor dieser Abschnitt
dazukam, hatte der neu gebaute Stand dieselbe Prüfsumme wie seiner.

## Offen

* Keiner dieser Controller lag bei uns mit PS Remote Play auf dem Tisch. Das steht im Artikel. Ein eigener Versuch mit dem G8 Galileo und dem X5 Lite an Android
  würde die beiden wichtigsten Lücken schließen.
* Der neue Backbone Neo (PlayStation Edition, 120 € Listenpreis) ist genannt, aber nicht im Sortiment. Dafür brauchen wir einen Abzug von Amazon.
* Auf den Produktseiten steht nur bei HELLCOOL und Trust Mylox etwas zu PS Remote Play, dazu in den Tests zum Backbone One – PlayStation Edition und
  zum G8 Plus. Eine Zeile mit Link hierher auf den anderen wäre der nächste Schritt.

## Gelernt

* **Eine Suchmaschine ist keine Quelle.** Ihre Antwort nannte Sätze von GameSir zu PS Remote Play, die auf keiner der verlinkten Seiten stehen. Sie sind nicht drin.
* **Wer den eigenen Baustein mit dem eigenen Baustein vergleicht, prüft nichts.** Balken und Preiszeile waren zuerst nur gegen ihren Generator gestellt. Eine falsche Zahl
  im Skript wäre grün durchgelaufen. Jetzt liest das Gate die fertige Seite und die Belegdatei.
* **Eine Wortliste braucht Sätze, die sie nicht kennt.** Frische Sätze zeigten zuerst mehrere Lücken, zum Beispiel „Sonys Remote Play kennt den X2s". Auch beim Prüfer
  fiel sie zweimal durch, zuletzt an „Jeder unserer 28 Controller geht mit PS Remote Play". Beide Sätze stehen jetzt in der Falltabelle.
* **Eine Überschrift im Beleg ist kein Beleg.** „Mit PS5 Remote Play gespielt" stand in unseren Notizen, im Test stand nur „verbunden". Auf einer Kaufkarte ist das ein
  Unterschied. Seitdem gilt: erst den Wortlaut der Quelle lesen, dann das Schild schreiben.
* **Ein Schild ist kein Satzteil.** Aus „Nur Drittanbieter" wurde im Satz „derzeit nur drittanbieter". Aufgefallen ist es beim Ansehen.

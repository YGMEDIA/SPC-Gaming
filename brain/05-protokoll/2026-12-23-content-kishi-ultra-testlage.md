# 2026-12-23 · Content · Razer Kishi Ultra: Was sieben Tests sagen

## Was

Die zweite Seite nach P-27. Auf `/produkte/razer-kishi-ultra/` stand bisher, was Razer über den Kishi Ultra sagt. Jetzt steht da, was sieben Magazine nach dem
Spielen schreiben, gezählt, mit Namen und Link.

| Baustein | Inhalt |
|---|---|
| Zählung | Zwölf Punkte, von „Lädt das Handy beim Spielen, 7 von 7" bis „Vibriert nicht am iPhone, 2 von 7" |
| Zeichnung | Derselbe Controller mit iPad mini und mit Handy, im gleichen Maßstab. So sieht man, wie breit das Ganze wird |
| Streitpunkt | „Stört das Klicken der Tasten?" Sechs Magazine beschreiben sie: Dreien gefallen sie, zwei haben am Klicken etwas auszusetzen, eines legt sich nicht fest |
| Drei Alternativen | Kishi V3 (leichter), G8 Plus (Hall auch in den Sticks), X5 Lite (klein und günstig) |
| Fragen | Sieben statt drei: iPad mini, Hülle, Hall, Bluetooth, Vibration am iPhone, PS Remote Play, Vergleich mit dem Kishi V3 |

Neue Wege dorthin: eine Zeile in den Übersichten für iPhone, Android, Universal und Tablet, ein Satz auf der Razer-Seite, im Tablet-Artikel und im Duell mit dem G8
Plus, die Methodik auf `/redaktion/` und `/ueber-uns/`, dazu `llms.txt`.

**Nebenbei berichtigt:** In drei Artikeln und auf der Geschenke-Seite klang es, als bräuchte ein iPhone 14 immer Bluetooth, oder als bräuchte es immer Lightning. Beides
geht, der Backbone One in der PlayStation Edition hat Lightning.

## Wie

* Beleg: `03-research/raw/messwerte/2026-12-23-razer-kishi-ultra-tests.md`, mit 21 Themen, zu jedem steht dort, welcher Test was schreibt.
* `scripts/testlage.py` hat den Eintrag und zwei neue freiwillige Felder: `teilweise` (dieser Test ließ sich nur zum Teil lesen) und `zeichnung_notiz`.
* **Gate §A6 erweitert:** Steht in der Belegdatei „Nur zum Teil gelesen:", muss die Seite es sagen, und umgekehrt. Die Tablet-Übersicht gehört jetzt zu den Seiten,
  die auf die fremden Tests verweisen müssen.
* **Neue Regel in `scripts/stickdrift.py`:** Hat ein Controller weder Hall- noch TMR-Sticks, darf auf seiner eigenen Seite kein Satz behaupten, dass sie es hätten
  oder dass sie vor Drift schützen. Der Kishi Ultra hat Hall-Sensoren, aber nur in den Triggern. Der Satz „Gegen Stick-Drift schützen ihn die Hall-Sensoren in den
  Triggern" ging in der Gegenprobe vorher durch.
* „Günstiger als G8 Plus und Kishi V3" steht im Text. `verify.py` meldet, wenn die Preise das nicht mehr hergeben.
* Die sieben Quellen stehen unter Schutz.

## Warum so

**Warum TechRadar mitzählt, obwohl der Text bei uns abbricht:** Gezählt wird es nur dort, wo es einen Punkt im gelesenen Teil nennt. Die Zählung kann dadurch zu
niedrig sein, nie zu hoch. Das steht über der Zählung beim leeren Punkt. Unter der Liste der Tests steht, dass wir TechRadar nur zum Teil lesen konnten.

**Warum „Teuer zum Preis von damals":** Drei Tests nennen ihn teuer, bei 150 Dollar oder 170 €. Heute kostet er 63 €. Ohne den Zusatz wäre der Punkt falsch.

**Warum der Kishi V3 als Erstes empfohlen wird:** Wer nur am Handy spielt, zahlt beim Ultra für Größe, die er nicht braucht. Der V3 ist leichter und besser bewertet.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 66 neue Gegenproben für dieses Paket: 55 falsche Änderungen fallen auf, der unveränderte Stand und sechs richtige gehen durch. Zwei falsche gehen durch, beide
  Lücken stehen in `testlage.py`. Zwei ändern einen Preis: Danach bleibt auf der Seite nur Fließtext, den `preiswelle.py` nachzieht.
* 66 Gegenproben aus dem Satz zur Verzögerung, alle wie erwartet.
* 46.941 Texte mit genug Kontrast (117 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text
  am Rand (375 und 1280 px). 30 Generatoren ändern beim zweiten Lauf nichts.

**Was das Gate nicht sieht:** ob ein Test den Punkt wirklich nennt oder einer fehlt, und ob eine Zahl im Fließtext zum richtigen Punkt gehört. Dafür ist jeder Satz mit
einer Zahl ein zweites Mal gelesen, und jeder der sieben Tests gegen alle zwölf Punkte, wie es die Prüfung beim Scuf Nomad gezeigt hat. Die Zählung blieb, wie sie war.
Drei Punkte heißen seitdem genauer: „Sperrig oder schwer" (vorher auch „groß", das nennt PlayStation LifeStyle als Vorteil), „Kein eigener Akku, der Strom kommt vom
Handy" und „Beim Streamen hakte es".

## Prüfer

Ein Prüfer in frischem Kontext, zwei Läufe am 23.12.2026.

**Erster Lauf: BLOCKIERT**, obwohl alle Gates grün waren. Er las sieben Tests gegen zwölf Punkte, die Zählung stimmte. Fünf Texte daneben stimmten nicht:

* Gizmodo hat eine Note. Die 4 steht ohne Beschriftung im Kasten, die Skala mit fünf Sternen auf einer anderen Seite.
* Macwelt und Pocket Tactics urteilen zum Klicken der Tasten gemischt, bei uns stand nur die eine Hälfte.
* Kopfhörer mit Klinke waren als Grund gegen den Kishi V3 genannt. Der kann sie laut Razer auch.
* „Für ein iPhone 14 brauchst du Bluetooth" vergaß den Backbone One mit Lightning.
* Bei PS Remote Play schrieben wir „unter Android" dazu. Der Test nennt an der Stelle kein System.

**Zweiter Lauf: BLOCKIERT wegen eines Satzes, den wir beim Nachbessern neu geschrieben hatten**, Freigabe mit fertigem Ersatz. „Bei einem Controller mit Bluetooth spielt
der Stecker keine Rolle" stimmt beim EasySMX M15 nicht: Er kann Bluetooth, sein USB-C-Stecker sitzt aber fest im Rahmen. Die Prüfung zum leeren Punkt las außerdem
nur den Anfang des Satzes, der Grund dahinter hätte falsch sein können.

**Übernommen:** alles, auch die Hinweise. Für genau diesen Stand galt die Freigabe, eine dritte Runde brauchte es nicht. Danach kam nur der fertige PS5-Artikel darunter.

## Offen

* **Vibration am iPad mini:** Macwelt schreibt, sie fehle, Gamereactor beschreibt eine. Beides steht auf der Seite.
* **Gewicht und Spannweite** stehen nicht auf der Seite. TechRadar nennt 266 g, Macwelt 265 g, ein Amazon-Beleg fehlt uns (B0CXY4MWKR).
* Vier weitere Tests ließen sich nicht lesen: Android Authority, GamesRadar, Tom's Guide und Windows Central.
* Wie oft jemand nach „razer kishi ultra test" sucht, wissen wir nicht. Das Werkzeug gab keine Zahl her, nur Vorschläge, darunter viele Vergleiche.

## Gelernt

* **Ein halbes Urteil ist ein falsches.** Macwelt lobt das Feedback der Tasten und schimpft über den Lärm, auf der Seite stand nur der Lärm. Wer ein Urteil in einen
  Satz fasst, liest den Satz davor und den danach noch einmal.
* **Ein Preisurteil altert schneller als das Gerät.** „Teuer" galt für 150 Dollar. Wer fremde Urteile zählt, schreibt den Preis von damals dazu.
* **„Das zweite Modell braucht keinen neuen Code" stimmte fast.** So stand es im Protokoll zum Scuf Nomad. Gebraucht hat es zwei Felder und eine Prüfung mehr, weil
  ein Test nur zum Teil lesbar war. Der Rest lief ohne Umbau durch.

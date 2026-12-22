# 2026-12-22 · Content · Laden beim Spielen, Klinke, Hülle, Rücktasten und Abo: acht Controller an ihre Listings angepasst

## Was

Wir haben Controllern Schwächen angehängt, die sie laut Listing nicht haben. Belege sind Yasins
Amazon-Abzüge vom Juli 2026, je Aussage mit Seite in
`03-research/raw/amazon/2026-12-22-laden-huelle-ruecktasten.md`.

| Produkt | Stand bei uns | Laut Abzug |
|---|---|---|
| **Razer Kishi V3** | „Kein Pass-Through-Charging", vier Zusatztasten | Lädt über eine zweite USB-C-Buchse. Zwei Rücktasten, nicht vier. 175 g |
| **Razer Kishi V3 Pro** | „Lädt beim Spielen nicht", „feinere Sticks" als der V3 | Lädt ebenfalls. Dieselben TMR-Sticks, vier Zusatztasten, 266 g. Die Haptik läuft nicht am iPhone |
| **Backbone One (2. Gen)** | „Kein Pass-Through-Charging", „Kein Hüllen-Spielraum", Cloud-Gaming nur mit Abo | Lädt beim Spielen. Zu Hüllen sagt der Abzug nichts |
| **Backbone Pro** | „Kein Pass-Through-Charging", Abo „nötig", braucht das nackte Handy | Klinke, belegbare Rücktasten, Magnet-Adapter für Handys mit Hülle, ohne Abo nutzbar |
| **Backbone One PlayStation Edition** | „Kein Pass-Through-Charging" | Zu unserer ASIN gibt es keinen Abzug. Der Nachteil war unbelegt |
| **ASUS ROG Tessen** | „Kein Pass-Through-Charging" | 18 Watt Pass-Through, zwei Rückhebel, Hülle kann dranbleiben |
| **GameSir G8 Galileo** | „Dünne Hüllen OK", „Etwas schwer" | Belegbare Rücktasten. In einer Rezension passte schon eine 2 bis 3 mm dicke Hülle nicht. Kein brauchbares Gewicht |
| **GameSir X5 Lite** | „Turbo-Funktion eingebaut", „Kein 3,5-mm-Anschluss" | Weder Turbo noch Klinke kommen vor. Laut einer Rezension keine Vibration |

**Das ging an die Kaufempfehlungen.** Drei Seiten rieten zum G8 Galileo statt zum Kishi V3, unter
anderem weil nur der G8 das Handy beim Spielen lade: beide Testseiten und ihr Duell. Beide Geräte
können es. Der G8 Galileo gewinnt das Duell weiterhin, jetzt mit Gründen, die stimmen: 10 € weniger
und 705 statt 157 Bewertungen. Und der Text sagt dazu, dass der Kishi V3 mehr Sterne hat.

**Der Hüllen-Ratgeber ist neu geschrieben.** Vorher standen dort fünf Modelle ohne Quelle, und beim
Backbone Pro („Keine Hülle") war das Gegenteil richtig. Jetzt sind es dreizehn, und jede Zeile stützt
sich auf den Hersteller oder auf Rezensionen.
Backbone One und X5 Lite fehlen, weil ihre Abzüge zur Hülle schweigen. Das steht auch da.

**„Cloud-Gaming nur mit Backbone+" ist gestrichen.** Xbox Cloud Gaming läuft im Browser über
xbox.com/play, das Abo dafür verkauft Xbox und nicht Backbone.

**Aus dem G8-Paket mitgenommen:** `lastmod` in der Sitemap für jede Seite, deren Inhalt sich am
22.12. geändert hat. Änderungsdatum der bearbeiteten Ratgeber. Pin-Vorlage „5 Controller, die
auch ans Tablet passen" statt „Nur 5 von 28 Controllern passen ans Tablet". ShanWan als Controller mit Klammer. Die Bestenlisten nennen
„kabelgebunden" nicht mehr als Nachteil gegenüber einem Platz 1, der selbst am Kabel hängt.

**Nicht geändert:** Preise, Bewertungen, ASINs, Titel und Beschreibungen der Seiten unter
Meta-Freeze.

## Wie

Datenkern zuerst (`claim`, `Extra`, `Gew.` der beiden Kishi), dann die acht Testseiten, die
Duelle, die Ratgeber und die Karten, dann alle Generatoren und Syncs.

Neues Gate „Laden, Klinke, Huelle, Ruecktasten und Abo" in `verify.py`, gebunden an die ASIN der
acht Controller:

1. Die belegten Merkmale müssen auf der eigenen Testseite stehen.
2. „Kein Pass-Through", „lädt beim Spielen nicht" oder „ohne Klinke" ist rot, sobald der Satz eines
   der acht Modelle nennt oder auf seiner Testseite oder Karte steht. In den Duellen auch ohne Namen.
3. Wer „Cloud" und „Backbone+" in einen Satz schreibt, muss den Zusammenhang verneinen.
4. Jede Zeile der Hüllen-Tabelle hat im Gate eine ASIN, eine Einstufung und ein Muster für ihre
   Quelle oder ihre Grenze.

Dazu zwölf gesperrte Sätze und drei Schreibweisen im G8-Plus-Gate, die bisher durchliefen
(„2.4 GHz", „Low-Latency-Bluetooth", der Name mit geschütztem Bindestrich).

## Warum so

**Beim Kishi V3 widerspricht sich das Listing selbst.** Der Aufzählungspunkt nennt vier belegbare
Tasten, wortgleich mit dem Pro, die Tabelle zwei Rücktasten. Entschieden hat Razers Ankündigung
vom 12.06.2025: Die zwei Bumper für den Klauengriff gibt es erst am Pro. In der Tabelle des V3
stehen zwar auch zwei Bumper, das sind aber die normalen Schultertasten L1 und R1. Am 06.10. hatten
wir die Vier für beide Geräte als belegt behandelt, weil unsere eigenen Seiten sie nannten.

**Herstellerseiten entscheiden nur Widersprüche.** Sie nennen mehr als die Abzüge, zum Beispiel
eine Klinke am Kishi V3. Das steht nicht auf der Site, weil §A5 Produktdaten nur aus den Abzügen
erlaubt. Ob das so bleibt, entscheidet Yasin (LOOP-STATE).

**Die Klinken-Zeile ist aus zwei Duellen gestrichen** (Backbone One und Kishi V3, je gegen den G8
Galileo). Die Abzüge nennen für beide keine Klinke, Testberichte und Razer schon. „Keine Angabe"
neben einem „✓ Ja" hätte sich wie ein Nein gelesen.

**Warum der Backbone Pro nicht in der Tablet-Übersicht steht:** Sein Abzug nennt iPads und
Tablets, aber keine Klemmweite und kein Modell, das zwischen die Griffe passt. Er koppelt auch
per Bluetooth. Ob ein iPad mini hineinpasst, wissen wir nicht.

## Verify

* `verify.py` grün, dazu die sechs anderen CI-Gates, alle Generatoren und Syncs wiederholbar.
* **Das neue `verify.py` auf dem Stand davor: 121 Fehler.** Es findet also die meisten Fehler, die
  bis heute live waren, aber nicht alle: „Hülle muss immer ab" beim Backbone One und „beide dieselben
  vier frei belegbaren Zusatztasten" im Duell der beiden Kishi meldet es nicht.
* **56 Gegenproben, 0 abweichend:** 48 nachgemachte Fehler werden rot. Grün bleiben 8 Kontrollen: der
  unveränderte Stand, vier richtige Sätze, ein Satz über ein fremdes Modell und zwei falsche
  Sätze, die das Gate laut seinem eigenen Kommentar nicht erkennt.
* 113 Seiten bei 320 und 360 px ohne Überlauf.

**Was das Gate nicht kann:** eine Aussage finden, die anders formuliert ist („geht beim Spielen zur
Neige"); einen Satz zuordnen, der das Modell nicht nennt und auf einer fremden Seite steht;
Verneinung verstehen; die übrigen Controller prüfen; und sagen, ob der Abzug vom Juli noch stimmt.

## Gelernt

* **Die eigene Testseite ist kein Beleg.** Die vier Tasten des Kishi V3 galten als belegt, weil zwei
  Stellen unserer eigenen Seite sie nannten. Dass viele Seiten dasselbe sagen, zeigt nur, dass sie
  voneinander abgeschrieben sind.
* **Widersprechen sich Aufzählungspunkt und Tabelle desselben Listings, entscheidet eine zweite Quelle
  des Herstellers.** Aufzählungspunkte werden zwischen Geschwistermodellen kopiert.
* **Ein falscher Nachteil wandert weiter als ein falscher Vorteil.** Er wird zum Kaufgrund für das
  andere Gerät, und der steht dann in Duellen, Ratgebern und FAQ.
* **Ein Nachteil braucht denselben Beleg wie ein Vorteil.** Fällt er weg, muss ein echter an seine
  Stelle, sonst bricht §A6 (zwei echte Schwächen je Test).

## Prüfer

**Runde 1 (frischer Kontext): BLOCKIERT, zwölf Funde.** Laden, Klinke, Rücktasten und Abo hielten den
Bildern stand. Beanstandet hat er vor allem Sätze, die mehr sagten als ihr Beleg, und Rezensionen, die
in der Hüllen-Tabelle fehlten. Alle Ersatztexte sind wörtlich übernommen, dazu sechs seiner Vorschläge.
Der Stand war danach zeichengleich mit seiner korrigierten Kopie. Hinzu kamen nur dieser Abschnitt und
eine Gegenprobe.

* **Nur einen Teil der Stimmen zu nennen ist auch falsch.** Beim Turtle Beach Atom fehlte das Handy,
  das nicht passte, beim Kishi V3 die Hülle, die passte.
* **Ein Muster mit Wortgrenze übersieht zusammengesetzte Wörter.** `Turbo` fand „Turbo-Funktion"
  nicht, und genau so stand es auf der Seite. Die Gegenprobe benutzte eine Form, die es dort nie gab.
  Gegenproben gehören aus dem alten Text abgeschrieben, nicht erfunden.
* **„Es findet, was live war" ist eine Aussage über alle Fehler.** Gemessen waren es die meisten.

**Runde 2: FREIGABE.** Geprüft hat er den Unterschied, die sieben Gates, die 56 Gegenproben und noch
einmal die Rezensionen hinter seinen Ersatztexten. Danach kamen nur dieser Absatz, die Liste darunter
und die genauere Überschrift über dem ersten Punkt hinzu.

## Offen geblieben (Liste des Prüfers, für das nächste Paket)

* Duell Backbone One gegen G8 Galileo: „keine Hall-Effect-Sticks" beruft sich auf unsere eigene Seite,
  „138 g laut Datenblatt" auf ein Blatt, das wir nicht haben. Im selben Generator ist „Feinere
  TMR-Sticks" (Kishi V3 gegen V3 Pro) ohne Beleg.
* Hüllen-Tabelle: Es fehlen eine Rezension zum Kishi V3 Pro (am Foldable musste jede Hülle ab) und eine
  zum X2s (iPhone 15 Pro Max mit Hülle passt). Asus setzt hinter die Hüllen-Aussage ein Sternchen, die
  Fußnote dazu zeigt der Abzug nicht.
* Laden und Klinke des G8 Galileo sind nur durch Rezensionen belegt, nicht durch das Listing.
* Das Gate schweigt bei vier falschen Sätzen: „Ohne Backbone+ funktioniert Cloud-Gaming nicht.", „Dem
  Backbone Pro fehlt die Klinke.", „Der Kishi V3 hat vier zusätzliche Tasten.", „Beide Kishi haben kein
  Pass-Through." Und es meldet drei richtige: „Backbone+ hat mit Cloud-Gaming nichts zu tun.", „keine
  vier Zusatztasten, sondern zwei", „kein nacktes Handy".
* Belegdatei: Die Begründung, warum Modelle in der Tabelle fehlen, passt nicht zum Backbone Pro, und die
  Klinke verweist auf Quellen außerhalb von Amazon, ohne sie zu nennen.
* Test des Backbone One: „oder du kaufst sie dazu" kann klingen, als brauche man vorher den Game Pass.
  Klarer wäre „oder du kaufst sie einzeln".
* Der neue Hüllen-Ratgeber trägt den Datenstand Oktober 2026, geschrieben ist er im Dezember.

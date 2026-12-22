# 2026-12-22 · Content · Controller gegen ihr Listing: Plattform, Handylänge, Bauform

## Was

Der Controller-Finder empfahl iPhone-Nutzern in 6 von 12 Kombinationen den 8BitDo Ultimate
Mobile. Der läuft laut Listing nur mit Android. Der Fehler saß im Datenkern, und deshalb war jedes
Gate grün. Belege sind Yasins Amazon-Abzüge vom Juli 2026, mit Seite in
`03-research/raw/amazon/2026-12-22-controller-gegen-listing.md`.

| Vorher | Jetzt |
|---|---|
| 8BitDo Ultimate Mobile und ASUS ROG Tessen unter „iPhone", dazu VITURE-Edition, GameSir X3 Pro und Turtle Beach Atom unter „Universal" | Alle fünf nur unter Android. Der iPhone-Hub zeigt 22 statt 24 Controller, der Universal-Hub 21 statt 26 |
| Ultimate Mobile sei ein Mini-Gamepad, das das Handy nicht hält | Er nimmt Handys von 100 bis 170 mm zwischen die Griffe. Als Mini-Gamepad bleibt der abxylute M4 Snap-On |
| M4 Snap-On „faltbar" und nur „am iPhone" | Er hält per Magnet, auch an Android-Handys mit Aufkleber |
| Ob ein Handy hineinpasst, stand auf den meisten Seiten nicht | Zwölf Controller tragen `Handylänge`. Der Kasten „Passt das zu deinem Handy?" nennt sie und sagt, wie man misst |
| ShanWan „per Key-Mapping auch für Spiele ohne Controller-Support", HELLCOOL „wiederholt Stick-Drift-Klagen", Trust und Backbone mit „Potentiometer-Sticks", Atom „trotz Hall-Effect" | Gestrichen, kein Abzug sagt das |
| Hall-Effect-Sticks bei 11 Controllern | Bei 13: VITURE-Edition und X3 Pro nennen sie im Listing |

**Der Finder** empfiehlt den Ultimate Mobile jetzt in keiner der 12 iPhone-Kombinationen. Bei
„Kompakt & unterwegs" rechnet er mit dem echten Gewicht. Der 135 Gramm leichte X5 Lite kam dort nie
vor, jetzt steht er in 6 von 12. Bei „Egal / beides" nennt er nur noch Modelle, die an iPhone und
Android laufen: Vorher stand dort, am neuen Datenkern gemessen, in 9 von 12 Kombinationen eines, das
nur an einem von beiden läuft.

**Der Mini-Gamepad-Hub** hat eine Balkentabelle mit sieben Gewichten: alle Controller mit
`Gew.` im Datenkern, ab 3,8 Sternen und neu kaufbar. Statisch, ohne JavaScript. Die Gewichte der drei
Mars Gaming stehen in den Abzügen, sind aber noch nicht eingetragen.

**Der iPhone-Hub** empfahl noch Call of Duty: Warzone Mobile. Activision hat die Server am
17.04.2026 abgeschaltet.

Auf 49 Seiten hat sich der Inhalt geändert. Preise, Bewertungen und ASINs sind unberührt, ebenso die
Titel und Beschreibungen der Seiten unter Meta-Freeze. Ausnahme ist die `twitter:description` des
Mini-Hubs: Sie versprach Joystick-Aufsätze, die wir nicht führen.

## Wie

Datenkern zuerst (`worksOn`, `Handylänge`, `iPhone`, `Gew.`, `Sticks`, `claim`), dann `kompat.py`,
die Generatoren und die handgepflegten Seiten. Neu ist `scripts/gen_mini_hub.py`: Die Gewichtstabelle
des Mini-Hubs kommt jetzt aus dem Datenkern, mit `--check` wie beim Tablet-Hub.

Neue Gates in `verify.py`:

1. **`_LISTING`:** 19 Controller mit ASIN, Plattform, Handylänge und Gewicht. Weicht der Datenkern ab
   oder trägt ein Modell einen Wert ohne Eintrag, wird es rot.
2. **Prosa:** Ein Satz, der eines der fünf Android-Modelle und das iPhone nennt, muss den
   Zusammenhang verneinen oder eine Frage sein.
3. **Zähler:** Die Zahl über den Karten der drei Haupt-Hubs muss zu Karten und Datenkern passen.
4. **Gewichtstabelle:** Zeilen, Reihenfolge, Balken, Verbindung und Preis werden ein zweites
   Mal gerechnet.
5. **33 gesperrte Sätze** aus dem alten Stand.

Dazu die Lücken, die der Prüfer am Hüllen-Paket gefunden hatte: vier falsche Sätze, bei denen das
Gate schwieg, und drei richtige, die es meldete.

## Warum so

**Warum der Datenkern falsch war:** Alle Gates hielten Seiten gegen `products.json`. Keines fragte,
woher `products.json` das weiß. Bei der Verbindung des G8 Plus war es derselbe Fehler.

**Handylänge statt „passt an fast jedes Handy":** Das ist die Frage vor dem Kauf, und zwölf
Listings nennen dazu ein Maß, in Millimetern, Zentimetern oder Zoll. Der ShanWan in Weiß nennt im Text 17 und im Bild 18 cm. Der
Datenkern führt den kleineren Wert, die Seite nennt beide.

**Warum der ROG Tessen nicht unter „iPhone" bleibt:** Das Amazon-Feld sagt „Android, IOS", der Text
darunter „für Android-Smartphones". Entschieden haben die Produktseiten von Asus, sie nennen nur
Android.

**Das Gewicht des Backbone One** (138 g) stammt aus zwei Quellen außerhalb des Listings, dessen
Datenfeld nennt 300 g. Die Tabelle sagt das dazu. Er bleibt drin, weil sonst der bekannteste Name
fehlen würde.

**Rezensionen:** Mehrere Aussagen stammten von Käufern einer anderen Farbe. Wo das so ist, steht es
jetzt dabei.

## Verify

* `verify.py` grün. Das neue `verify.py` meldet auf dem Stand davor 100 Fehler.
* 51 neue Gegenproben (falscher Wert im Datenkern, falscher Satz auf fremden Seiten, verdrehte
  Gewichtstabelle, richtige Sätze als Gegenstück), dazu 98 aus den zwei Paketen davor: alle wie erwartet.
* 113 Seiten bei 320 und 360 px: keine zu breit. Kontrast im Browser bei 375 und 1280 px: kein Text
  unter 4,5:1.
* 23 Generatoren idempotent, sieben CI-Gates grün, auch mit Python 3.12 und node 22.

**Was die Gates nicht können:** prüfen, ob das Listing noch so lautet (Stand Juli 2026); Verneinung
verstehen; Aussagen erkennen, die anders formuliert sind; und Controller prüfen, die nicht in
`_LISTING` stehen. Das sind neun, zu sechs davon liegt ein Abzug vor.

## Prüfer

Ein Lauf in frischem Kontext, 388 Werkzeugaufrufe, 13 Funde, erst einmal blockiert. Plattform,
Handylängen und Gewichte hielten am Bild stand. Die Fehler lagen eine Ebene daneben, bei allem, was
sich auf die alten Werte stützte:

* **Finder:** Bei „Egal / beides" nannte er weiter Controller, die nur an einem System laufen.
* **Sätze, die durch die neue Zuordnung falsch wurden:** „Alle USB-C-Clip-Controller passen an
  iPhone 15" auf dem iPhone-Hub, „volle USB-C-Auswahl" im Artikel USB-C vs. Bluetooth, „mit zwei
  weiteren Modellen" beim Scuf Nomad, „Solider Allrounder" beim Ultimate Mobile.
* **ROG Tessen:** Beschreibung und zwei Schilder lobten ihn noch als Shooter-Spezialisten. Das steht
  in keinem Beleg, und die eigene Seite sagt, dass Call of Duty bei einem Käufer nicht lief.
* **Mini-Hub:** „Zu allen anderen Modellen haben wir keine belastbare Angabe" stimmte nicht, die drei
  Mars Gaming nennen ihr Gewicht. Damit trug auch „die leichtesten" nicht.
* **Zitate:** Zwei Rezensionen galten einer anderen Farbe, ohne dass es dabeistand. Eine Kritik am
  Ultimate Mobile (Stick-Drift) hatten wir abgeschwächt.
* **`verify.py`** brach bei einem Gewicht ohne Zahl ab, statt den Fehler zu melden.

Seine Ersatztexte stehen wörtlich im Stand, die Prüfsumme gleicht der Kopie, an der er sie
ausprobiert hat. Danach hat er nach eigenem Wort keinen Grund mehr zu blockieren. Nur diese Zeilen
und die Seitenzahl (49 statt 48) kamen später dazu.

**Offen, nicht blockierend:** Die Gewichte der Mars Gaming eintragen. Beim Ultimate Mobile fehlt der
Amazon-Hinweis „Häufig zurückgegebener Artikel". Das iPhone-Gate kennt „fehlt" und „meiden" nicht als
Verneinung. „iPhone, bis 50 €, Qualität" zeigt auf Platz 3 ein Modell für 78 €. Zwölf ältere
Robustheitsformen brechen `verify.py` noch ab.

## Gelernt

* **Ein Gate, das Text gegen den Datenkern hält, bestätigt auch einen falschen Datenkern.** Es
  braucht eine zweite Tabelle, die den Datenkern gegen die Quelle hält.
* **Amazon legt Rezensionen mehrerer Farben und Modelle zusammen.** „Farbe:" und „Stil:" unter
  dem Datum lesen, bevor ein Satz auf eine Produktseite geht. Und am Bild zählen: Aus einer
  Rezension waren im Entwurf zwei geworden.
* **Fällt eine Schwäche auf der Testseite weg, sucht man die Seiten, die sie zitieren.** Die
  Markenseite von GameSir berief sich auf einen Satz in „unserem Test", den es dort nicht mehr gab.
* **Ein neuer Kleinster macht alte Superlative falsch.** „Die kompakteste Lösung" stand noch bei den
  Klemm-Controllern, als der Hub längst den M4 führte.
* **`set -e` sieht keinen Abbruch hinter einer Pipe.** `gen_brand_sections.py` stoppte am eigenen
  Gate, der Bau lief weiter und wirkte fertig. Im Bauskript steht jetzt `PIPE_FAIL`.

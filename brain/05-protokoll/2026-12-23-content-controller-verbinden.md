# 2026-12-23 · Content · Controller mit dem Handy verbinden

## Was

**Neu geschrieben:** `/blog/controller-mit-handy-verbinden/`

* Zehn Kacheln: Man tippt auf seinen Controller und landet bei seiner Anleitung. Auf der Kachel steht schon, ob er am Handy geht und ab
  welcher Version.
* Anleitungen für DualSense, DualShock 4, Xbox, Switch Pro Controller und Joy-Con. Im Bild sind die Tasten markiert, die man hält.
* Bei der Xbox One zeigt ein Bild, woran man Bluetooth am Gehäuse erkennt, dazu eine Tabelle mit sechs Modellnummern.
* Zu jedem dieser Controller steht, wie er zurück an die Konsole kommt.
* Xbox 360, PS3 und Switch 2: ehrlich abgeraten, mit Grund.

**Neu geschrieben:** `/blog/controller-verbindet-nicht/`. Oben sechs Kacheln, „Was passiert bei dir?", jede springt zur Lösung. Dahinter wie
bisher fünf Ursachen und vier Sonderfälle, jetzt mit Quellen und den Menüwegen für iPhone und Android.

**Berichtigt:** Auf sechs Seiten war etwas „am häufigsten", „der häufigste Fehlkauf" oder „in den allermeisten Fällen" so, auf zwei weiteren
fuhr „die Mehrheit" mit GameSir besser und „praktisch jedes" Gamepad koppelte ohne Umwege. Gezählt hatte es niemand. Das steht dort nicht mehr.

**Repariert:** Auf der Android- und der Universal-Übersicht klebten Ratgebertext und Fragen am Handy am Bildschirmrand, und die letzte Karte
stieß unten an den Fuß der Seite. Beide Blöcke stehen dort direkt in `<main>`, ohne `.container`.

**Ergänzt:** Links auf die Anleitung von den Übersichten iPhone, Android und Universal und aus den Artikeln zu Call of Duty, GTA 6 und „Was ist
ein Smartphone-Controller".

## Vorher gemessen

* Der alte Verbinden-Artikel hatte fünf Links nach außen. Switch, Xbox 360, PS3 und Switch 2 kamen nicht vor. Kein Bild zeigte eine Taste.
* Der alte Hilfe-Artikel verlinkte nur eine Quelle, Samsung zur Automatischen Sperre. Er nannte „Android 10 bis 12 und iOS 14.5" als
  Faustregel für alle. Belegt ist je Controller eine andere Zahl.
* Google schlägt zu „controller mit handy verbinden" PS5, PS4, PS3, Xbox, Xbox One, Xbox 360, Xbox Elite und Switch vor, dazu Zusätze wie
  „iphone", „android", „samsung", „kabel" und „geht nicht". Wie oft danach gesucht wird, sagt das kostenlose Werkzeug nicht.
* Auf 116 Seiten bei 375 px gemessen, wo Text näher als 10 px am Rand steht: nur auf den zwei Übersichten oben.

## Wie

* **`scripts/konsolen.py`:** ab welcher Android- und iOS-Version jeder Controller geht, mit Beleg. Kacheln und Köpfe der Anleitungen werden an der
  fertigen Seite dagegen geprüft.
* **Zeichnungen:** Alle Controller sind selbst gezeichnet, ohne Logos. Jeder steht einmal als Vorlage in der Seite, Kachel und Anleitung holen ihn
  sich von dort. Kein Bild muss nachladen. Auch die zwei Titelbilder sind Zeichnungen, damit sinkt die Zahl der unbeschrifteten alten KI-Bilder
  von 14 auf 12.
* **Der Rand** der beiden Übersichten steht jetzt in `style.css` statt als Stil im Generator.
* **Gates, neu:**
  * **Versionen:** Steht irgendwo „Android 12" oder „iOS 14.5" neben einem Konsolen-Controller, muss die Zahl zu ihm gehören.
  * **Sprungziele (§B5):** Jeder Link mit `#` auf eine eigene Seite muss genau eine Stelle mit dieser id treffen.
  * **„Am häufigsten" ist eine Zahl (§A6):** nur noch mit „laut" im selben Satz. Das gilt auch für „in den allermeisten Fällen", „fast immer",
    „die Mehrheit" und „praktisch jeder".
  * Die Quellen beider Artikel stehen unter Schutz, vier Sätze ohne Beleg dürfen nicht zurück.

## Warum so

**Warum Kacheln:** Wer hier landet, hat genau einen Controller in der Hand. Die anderen neun interessieren nicht.

**Warum auch Controller auf der Seite stehen, die nicht gehen:** Danach wird gesucht. „Lohnt nicht, weil …" spart jemandem den Nachmittag.

**Warum beim Xbox-Controller am Kabel so wenig steht:** Samsung und Apple nennen für ihn nur Bluetooth. BGR beschreibt für die Xbox One ein Kabel
mit Adapter am iPhone, sagt aber nicht, ob es auch mit den Modellen ohne Bluetooth läuft. Genau das steht im Artikel. Dass neuere mit USB-C laut
BGR direkt ans iPhone 15 gehen, steht in den FAQ.

**Warum der Switch Pro Controller am Kabel fehlt:** Die Quellen widersprechen sich.

**Warum beim Update für zwei Geräte „Probier" steht:** Microsoft hat es 2021 für Tester angekündigt. Ob es bei allen ankam, haben wir nirgends gelesen.

## Verify

* `verify.py`: 132 Seiten, 276 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 655 Gegenproben an Kopien in 13 Sätzen, 56 davon neu für dieses Paket. Nach dem ersten Prüferlauf wichen elf ab. Eine davon war ein echter
  Fehlalarm: Die Regel zu „am häufigsten" erkannte „laut iFixit" nicht als Quelle, weil der Name klein beginnt. Zwei erwarteten eine ältere Fassung
  der Seite. Acht scheiterten an ihrem eigenen Testsatz, der einen Artikel über eine volle Minute Lesezeit hob. Nach der Korrektur laufen alle elf
  wie erwartet.
* Eine zwölfte fiel schon davor auf: Eine falsche Version, die nur im Schema stand, meldete das neue Gate nicht, weil der Satz den Controller nicht
  nannte. Seit dort „für den DualSense" steht, schlägt es an.
* 43.768 Texte mit genug Kontrast (116 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text am
  Rand (375 und 1280 px). 29 Generatoren ändern beim zweiten Lauf nichts.
* Kontrast, Breite, Generatoren und sechs der 13 Sätze (322 Proben) liefen auf dem Stand davor. Danach haben sich drei Gate-Skripte und zwei
  Protokolle geändert, keine Seite.
* Angesehen: beide Artikel bei 375 und 1280 px. Beim Laden verrutscht nichts (CLS 0).

**Was die Gates nicht sehen:**

* ob eine Quelle wirklich sagt, was daneben steht, und ob ein Bild die Taste an der richtigen Stelle zeigt
* eine Version ohne „Android" oder „iOS" direkt davor (die 11 in „Android 12 oder 11"), zwei Controller mit einer gemeinsamen Zahl (geprüft wird nur der letzte), und Xbox-Controller: Für
  sie kennen wir keine belegte Mindestversion
* ob der Abschnitt hinter einem Sprungziel der richtige ist
* „meist", „oft", „häufig", „fast alle", „in aller Regel" und jede andere Umschreibung von „am häufigsten"
* ein Sprungziel in einem Link ohne Anführungszeichen (`href=/blog/#x`) oder mit großem `HREF`
* Text am Bildschirmrand. Das misst nur ein Browser, `verify.py` läuft ohne

## Prüfer

**Erster Lauf: blockiert,** fünf Befunde und zehn Hinweise, alle übernommen. Die Befunde:

* Zurück an die Xbox: Im Artikel stand, man halte die Koppeltaste, bis das Logo ruhig leuchtet. Richtig ist, bis es schnell blinkt. Ruhiges Licht
  heißt, dass er verbunden ist.
* A und B tauschen geht unter Android laut Android Authority erst ab Android 17. Das stand nicht dabei.
* Sechs Quellen des Verbinden-Artikels standen nicht unter Schutz.
* In diesem Protokoll stand, der alte Hilfe-Artikel habe keine einzige Quelle gehabt. Er hatte eine.
* Häufigkeiten ohne Quelle standen auf sechs Seiten, nicht auf fünf.

Aus den Hinweisen kommen der Weg zum Entkoppeln am Galaxy, die Speicherplätze des DualSense, die Switch Lite und eine Antwort auf der Bestenliste,
die dem neuen Artikel widersprach (Xbox-Controller ohne Bluetooth).

Der Prüfer hat die Gates mit eigenen Sätzen getestet. Sie fingen 18 von 24 falschen Versionen, 11 von 18 Häufigkeiten ohne Quelle und 11 von 14
falschen Sprungzielen. Bei 21 richtigen schlug nichts an. Danach haben wir beide Wortlisten erweitert, um Schreibweisen wie „Android v11" und
„Dual Sense" und um „in neun von zehn Fällen". Was offen bleibt, steht oben.

## Offen

* In den FAQ der Übersichten stehen noch Sätze ohne Quelle: bei Android der Smart-TV und „Gesamtsieger", bei Universal „Testsieger". Das kommt mit den
  großen Produktkarten dran.
* Microsofts Hilfeseite lässt sich nicht automatisch lesen. Alles zur Xbox stammt von Apple, Samsung, Xbox Wire, iFixit, Wikipedia und Magazinen.

## Gelernt

* **Lies, unter welcher Überschrift ein Satz steht.** Samsung nennt USB-Kabel und automatisches Wiederverbinden nur beim Moga-Controller. Wir hatten
  beides der Xbox und der PS5 zugeschrieben, in zwei Artikeln. Gefunden hat es der Prüfer des Samsung-Pakets.
* **Teste ein Gate mit Sätzen, an die du beim Schreiben nicht gedacht hast.** Von 26 falschen Sätzen gingen beim ersten Versuch neun durch, darunter
  „DualSense: Android 11". Der Doppelpunkt trennte den Namen von der Zahl.
* **„Nichts zu breit" heißt nicht „sitzt richtig".** Unsere Messung bei 320 und 360 px fand den fehlenden Rand nicht, weil der Text genau so breit
  war wie der Bildschirm.

# 2026-12-23 · Content · Verzögerung mit Messwerten, Stick-Drift ohne Versprechen

## Was

**Neu geschrieben, jede fremde Angabe mit Quelle:**

* `/blog/usb-c-vs-bluetooth/`: Zuerst zeigt eine Zeichnung, welche Buchse dein Handy hat, dann kommt der passende Weg. Dazu
  sieben Controller, jeder am Kabel und per Bluetooth gemessen, als Balken.
* `/blog/hall-effect-erklaert/`: vier Gründe für Drift, zwei Zeichnungen vom Stick, was du selbst versuchen kannst, und alle 15
  Controller mit Hall oder TMR mit Foto, sortiert nach Handy.
* `/blog/hall-effect-vs-tmr/`: wie beide Sensoren messen, was belegt ist und was nur behauptet wird, in welcher Reihenfolge
  wir kaufen würden.

**Berichtigt:** `/blog/controller-mit-handy-verbinden/`, der Teil zum DualSense, jetzt nach Sonys Anleitung. Neu ist, wie du mit zwei
Tasten zwischen vier Geräten wechselst. Dazu ein Verzeichnis der Quellen.

**Auf 50 Seiten** stand, Hall-Sticks seien „driftfrei" oder ähnlich. Jetzt heißt es „beugt vor". Acht Kurztexte im Datenkern
sind mitgezogen.

**Drei Titelbilder** sind eigene Zeichnungen. Zwei waren Werbebilder von GameSir, eins war erzeugt und zeigte einen Stick, den es so
nicht gibt.

**Fußzeile:** „Echte Testkriterien: Latenz, Hall-Effect, Ergonomie" heißt jetzt „Klare Kriterien: Sticks, Anschluss, Passform".
Die Latenz messen wir nicht.

## Vorher gemessen

| Stand auf der Site | Belegt ist |
|---|---|
| Ein Kabel braucht rund 1 ms (USB-C-Artikel) | 3 bis 11 ms. Die eine Millisekunde ist der Takt, in dem der PC fragt |
| Bluetooth braucht 8 bis 15 ms (USB-C-Artikel) oder 20 bis 60 ms mehr (Android-Übersicht) | 6 bis 15 ms, bei sechs von sieben 1 bis 10 ms mehr als am Kabel, beim siebten weniger |
| „praktisch kein Input-Lag", „latenzfrei" auf zwölf Seiten | Kein Controller reagiert ohne Verzögerung |
| Der DualSense wird am Kabel schneller | Gamepadla hat am Kabel 11 ms gemessen, per Bluetooth 6 |
| Der DualSense merkt sich nur eine Verbindung | Sony nennt vier Plätze |
| Hall-Sticks können nicht driften (149 Sätze auf 50 Seiten) | Der Schleifkontakt fehlt. Feder, Kunststoff und Schmutz bleiben |
| „Im Blindtest merken die meisten Spieler …" (TMR-Artikel) | Einen Blindtest gab es nicht |

Zum 8BitDo Ultimate Mobile, der Hall-Sticks hat, klagt eine Rezension vom März 2026 über verzögerte Tasten und Stick-Drift. Den
Drift nennt jetzt der Hall-Artikel, beides steht auf den zwei Kaufkarten dieses Modells.

## Wie

* **`scripts/verzoegerung.py`:** Messwerte und Grafik an einer Stelle. Balken und Zahlen werden an der fertigen Seite
  zurückgelesen.
* **`scripts/sync_hall_liste.py`:** baut die Liste im Hall-Artikel aus `products.json`. Was es gerade nicht gibt, steht hinten, unter
  3,8 Sternen steht „Keine Empfehlung".
* **Zeichnungen** im Artikel sind Vektorgrafik im HTML (Stick mit Schleifer, Stick mit Magnet, Hall-Platte, TMR-Schichten). Die
  Bausteine `.bild-paar` und `.gegen` liegen in `style.css`.
* **Gates, neu:**
  * Wo Millisekunden zu Controller, Kabel oder Bluetooth stehen, nennt derselbe Absatz oder dieselbe Tabellenzeile Gamepadla, NVIDIA
    oder eine Messung, und die Zahl steht im Skript. Jeder Messwert dort muss auch in der Belegdatei stehen, in der richtigen Spalte.
    Ob eine Zahl beim richtigen Gerät steht, sieht das Gate nur in der Grafik. Eine Zahl ohne Einheit dahinter sieht es nicht.
  * „Ohne Input-Lag" und „latenzfrei" sind verboten, auch als „ohne merkliche Verzögerung", „keine Latenzen" oder „lagfrei", außer
    jemand berichtet es oder der Satz verneint es. Beides gilt auch für Titel, Suchtext, Schema und `llms.txt`.
  * Steht im selben Teilsatz wie „Drift" etwas Absolutes (nie, kein, ohne, schließt aus, dauerhaft …), ist das ein Fehler. Erlaubt
    sind Fragen, ehrliche Verneinungen („ganz ausgeschlossen ist Drift nicht") und Sätze, die das Versprechen jemand anderem
    zuschreiben. Die Formen stehen in der Falltabelle des Skripts.
  * Die Hall-Liste enthält genau die Modelle aus dem Datenkern. „13 Controller", „2 Controller", „ab 28 €" und „ab 78 €" in den beiden
    Artikeln werden nachgerechnet.
  * Die Quellen von vier weiteren Seiten stehen unter Schutz (`_QUELLEN_JE_SEITE`).
  * Fünf falsche Sätze dürfen nicht zurückkommen.

## Warum so

**Warum die Beschreibung des Hall-Artikels trotz Sperre geändert ist:** Die Seite gehört zu den zehn, deren Titel und
Beschreibung seit August fest sind. In der Beschreibung stand aber „verhindern Stick-Drift dauerhaft". Wahrheit geht vor
Sperre (§A6). Geändert ist nur dieser Satz, Titel und Überschrift sind geblieben.

**Warum „meist etwas schneller" und nicht „schneller":** Sieben Controller, einer davon andersherum, alle am PC. Mehr geben die
Messungen nicht her. Dass am Handy niemand gemessen hat, steht im Artikel.

**Warum nur Tasten und keine Sticks:** Gamepadla schreibt an die meisten Stick-Werte, dass die Methode älter ist und über 1 ms
danebenliegen kann.

**Warum iFixit einen Hinweis trägt:** iFixit erklärt TMR am besten und verkauft TMR-Sticks. Beides steht im Artikel.

**Warum Zeichnungen:** Ein Foto vom Inneren eines Sticks haben wir nicht, und ein erzeugtes war schon einmal falsch.

## Verify

* `verify.py` GRÜN, 0 Fehler, 0 Warnungen: 131 Seiten, 273 JSON-LD-Blöcke, 42 Produkte.
* 115 Seiten bei 320 und 360 px, 230 Messungen: nichts zu breit. Kontrast bei 375 und 1280 px: kein Text unter der Grenze.
* Gegenproben, bei denen ein Fehler absichtlich eingebaut wird: Auf dem Stand vor der Prüfung liefen alle zwölf Reihen mit 578
  Proben, fünf wichen ab. Dort suchte die Probe einen Satz oder eine Meldung, die es seit diesem Paket nicht mehr gibt. Die Gates
  waren in Ordnung, die fünf Proben sind angepasst und einzeln wiederholt. Nach den Korrekturen des Prüfers liefen vier Reihen noch
  einmal (Verzögerung, Kaufkarten, Call of Duty, GTA 6), die eigene erweitert von 49 auf 66: 214 Proben, alle wie erwartet.
* 28 Skripte zweimal hintereinander: Beim zweiten Mal ändert sich nichts.
* Die sieben Gates der Veröffentlichung sind grün, mit der Python-Version von hier und mit der von GitHub.

**Was die Gates nicht sehen:** Umschreibungen ohne das Wort Drift („hält ewig"), eine Antwort, die den Drift nicht noch einmal nennt („Drift?
Fehlanzeige."), Behauptungen zur Geschwindigkeit ohne Zahl, ob eine genannte Quelle das wirklich sagt, und ob ein Händler die Sticks richtig
beschreibt. Die Listen dazu stehen oben in den drei Skripten. Dazu kommen Werbesätze, in denen selbst eine Verneinung
steht: „Latenzfrei spielst du nicht nur zu Hause", „Kein anderer Stick ist so immun gegen Drift".

## Prüfer

Ein Prüfer in frischem Kontext hat blockiert, mit sieben Funden und 17 Hinweisen. Alle sind übernommen.

* **Zwei Gates prüften weniger, als dieses Protokoll versprach.** Der Prüfer dachte sich 63 falsche Sätze über Drift aus, 52 kamen
  durch. Bei der Verzögerung waren es 49 von 61. Beide Skripte sind von ihm neu gefasst. Jetzt fallen alle 172 falschen Sätze aus
  seinen Listen auf, keiner der 91 ehrlichen wird gemeldet.
* **Ein vertippter Messwert blieb unbemerkt,** wenn er im zweiten Bluetooth-Modus stand oder Kabel und Bluetooth vertauscht waren.
  Beides ist jetzt ein Fehler.
* **Die Anleitung zum DualSense führte zurück aufs Handy.** „Dieselben zwei Tasten" wählt wieder den Platz des Handys. Sony verlangt
  die Taste des Geräts, zu dem man will.
* **Gameswelt belegte nicht, wofür es dastand:** Der Satz zum Strom steht dort im Absatz über Hall. Zu TMR sagt der Artikel dazu nichts.
* **„Am PC" fehlte bei der Zahl,** und die 12 ms des 8BitDo Pro 3 gelten nicht fürs iPhone. Dort steht sein Schalter auf DInput.
* Dazu ein Fehler im Bau: Das Paket hätte das fertige Protokoll des vorigen Pakets überschrieben.

Weil die Korrekturen vom Prüfer stammen, hat sie danach jemand anderes geprüft: 8BitDo, PlayStation Blog, Gameswelt und PC Games an der
Quelle, die Rezension zum Ultimate Mobile am Bild, die zwei Gates mit 51 neuen Sätzen. Zwei davon las das Drift-Gate falsch
(„resistent gegen Stick-Drift" kam durch), das ist behoben.

**Zweiter Lauf: Freigabe.** Gegenüber dem Baum mit seinen Korrekturen fand der Prüfer drei Dateien geändert: das Drift-Gate, die
Constitution und dieses Protokoll. Berichtigt ist die Zahl der Gegenproben, eine Reihe war doppelt gezählt. Mit 93 falschen und 80
ehrlichen Sätzen hat er die Ausnahmen beider Gates angegriffen: 49 falsche kamen durch, meist weil im Satz eine Verneinung stand, die
nicht dem Versprechen galt. Eine strengere Fassung beider Gates findet auf unseren Seiten nichts.

## Offen

* **Der Rest von `/blog/controller-mit-handy-verbinden/`** hat noch keine Quellen, vor allem der Teil zu den Xbox-Controllern.
* **Pinterest:** Der Pin zu Hall-Sticks nennt 11 statt 13 Modelle, sein Bild ist das alte erzeugte Titelbild. Steht bei Yasin in
  LOOP-STATE.
* Die Dateien der drei alten Titelbilder liegen noch in `assets/img/`.
* **`/redaktion/` nennt „Stick-Drift nach Dauertest?" als Kriterium.** Keine Seite berichtet das Ergebnis eines solchen Tests. Ob es ihn gab, weiß nur
  Yasin. Der Prüfer schlägt vor: „Stick-Qualität (Hall-Effect, TMR oder Schleifkontakt? Klagen über Drift?)".

## Gelernt

* **Zwei eigene Seiten, zwei Zahlen: Dann stimmt keine.** 8 bis 15 ms auf der einen, 20 bis 60 ms auf der anderen, beide ohne Quelle.
  Ein Vergleich der eigenen Zahlen untereinander hätte gereicht.
* **Der Takt der Abfrage ist nicht die Verzögerung.** „1.000 Hz" klingt nach einer Millisekunde. Es sagt nur, wie oft gefragt wird.
* **Ein Versprechen steckt in der Kurzform.** Im Artikel stand die Technik ordentlich erklärt, auf 50 Seiten daneben blieb davon
  „driftfrei". Geprüft gehört das kurze Wort, nicht der lange Text.
* **Ausnahmen gehören zum Beleg.** Der DualSense passt nicht ins Bild vom schnellen Kabel. Gerade deshalb steht er in der Grafik.
* **Ein Gate aus einer Wortliste findet die Sätze, die sein Autor kennt.** Der Prüfer dachte sich 124 falsche Sätze aus, 101 kamen
  durch. Seitdem gilt: Solche Gates prüft jemand anderes mit eigenen Sätzen, falschen und ehrlichen.

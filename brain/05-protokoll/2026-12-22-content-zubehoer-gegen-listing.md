# 2026-12-22 · Content · Zubehör gegen sein Listing

## Was

Alle 14 Zubehörteile sind gegen Yasins Amazon-Abzüge gelesen. Das Schlimmste stand seit der Aufnahme auf der Site:

| Stand da | Was stimmt |
|---|---|
| Zwei Ozkak-Produkte zeigten jeweils das Foto des anderen | Fotos getauscht |
| Black Shark: hält „per MagSafe oder Clip" | Er hält nur per Magnet, das Kabel liegt nicht bei |
| Razer-Kühler passt an iPhone und Android | Unsere Ausführung ist für Android, 67 bis 88 mm breit |
| Der kleine Ozkak geht mit dünner Hülle | Der Händler schließt Hüllen aus |
| Der Tablet-Griff empfahl als besseren Ersatz einen Griff fürs Handy | Fürs Tablet haben wir keinen Ersatz, der Kasten nennt keinen mehr |
| „Trigger ab 9 €" | Das 9-Euro-Set ist nicht lieferbar. Ab 10 € |
| „Bestseller" auf zwei Sleeve-Karten, keine Warnung auf Karten unter 3,8 Sternen | „#1 Empfehlung" aus den Daten, „Keine Empfehlung" unter 3,8 Sternen |

**Neu auf der Site:** eine Grafik zur Handydicke bei Triggern, eine zur Halterung bei Kühlern, eine zum Preis pro
Hülse bei Sleeves. Der Ratgeber „Helfen Gaming Finger Sleeves wirklich?" ist neu geschrieben und stützt sich auf
Rezensionen und eine Studie. Die Karten der drei Kategorieseiten kommen jetzt aus dem Datenkern und zeigen die
Bewertung.

**Umfang:** 36 Seiten mit geändertem Inhalt, 20 davon mit neuem Titel oder neuer Beschreibung. Keine der 20 steht auf
der Liste der eingefrorenen Metas in LOOP-STATE.

## Wie

* **Beleg:** `brain/03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md`, je Produkt mit Seite im PDF und
  Datum der Rezension.
* **Datenkern:** beim Zubehör stehen jetzt durchgehend `Für`, `Nicht für`, `Hülle`, `Kabel` und `Montage`, soweit der
  Händler dazu etwas sagt. Sie erscheinen auf der Produktseite, in den Grafiken und im Warnkasten.
* **Generatoren:** `gen_zubehoer_sections.py` baut Karten und Grafiken der Kategorieseiten, `gen_pages.py` nennt im
  Warnkasten nur Ersatz fürs selbe Gerät.
* **Gate:** `scripts/zubehoer_pruefung.py`, von `verify.py` aufgerufen. Die Tabelle `LISTING` bindet ASIN, Hauptfoto,
  Geräte und Merkmale aneinander. Grafiken und Karten rechnet das Modul selbst noch einmal nach, ohne den
  Generator. Dazu 45 gesperrte Einzelsätze.
* **Gegenprobe:** Auf dem Stand davor meldet das neue `verify.py` 218 Fehler, davon 136 aus dem Modul.

## Warum so

**Warum das Foto an die ASIN gebunden ist:** Vertauschte Fotos findet kein Vergleich von Texten. Aufgefallen sind sie
erst, als die Hauptfotos neben den Abzügen lagen.

**Warum „Keine Empfehlung" auf der Karte steht:** Bisher stand die Warnung auf den Kategorieseiten nur im Text und in
der Tabelle unter den Karten, nicht neben dem Kaufknopf.

**Warum jede Empfehlung des Black Shark den Magneten nennt:** Er ist der einzige Kühler, den wir empfehlen. Ohne
Magnetring oder Magnetaufkleber hält er nicht am Handy, das sagt das Listing selbst.

**Warum Titel und Beschreibung der Kühler-Seite geändert sind:** STATUS vom 01.11. bat, beide nicht anzufassen, weil
`/zubehoer/handy-kuehler/` damals die meisten Impressionen hatte. Beide versprachen aber einen Test, den es nicht gibt.
In GSC-Lauf 9 steht die Seite nicht mehr unter den ersten zehn. Lauf 10 zeigt, ob sich etwas bewegt.

**Warum der Sleeves-Artikel keinen Test verspricht:** Wir haben keinen gemacht. Er sagt, was Käufer schreiben, und
wo sie sich widersprechen.

## Verify

* `verify.py` grün mit 0 Fehlern und 0 Warnungen. Alle sieben CI-Gates grün, mit den lokalen Versionen und mit denen
  der CI.
* 270 Gegenproben, 46 davon zu diesem Paket, keine Abweichung. Zwei Proben zielten auf Sätze, die sich mit diesem Paket
  geändert haben, eine davon erst durch die Korrektur des Prüfers. Beide sind angepasst und liefen danach allein durch.
* 23 Generatoren ein zweites Mal gelaufen, keiner ändert etwas.
* 113 Seiten bei 320 und 360 Pixeln, keine ist zu breit. Dieselben Seiten bei 375 und 1.280 Pixeln, kein gemessener
  Text liegt unter der Kontrastgrenze.

**Was das Gate nicht sieht:** ob `LISTING` richtig abgeschrieben ist, und ob ein Satz zum Listing passt, der kein
Merkmal nennt. Den Hinweis auf Magnet und Hülle prüft es nur bei zwei Produkten, nur als Wort und nur an Links.

## Prüfer

Prüflauf in frischem Kontext, zwei Durchgänge.

**Erstes Urteil: blockiert.** Elf Funde, alle in den Texten. Die schwersten: Beim AK28 fehlte die Kritik an Hitze, Akku
und Verbindung, beim AK77 die gerissenen Gummikappen und geteilte Meinungen zur Wirkung. Geschenke- und Setup-Ratgeber
empfahlen ohne Bedingung. `/geschenke/` versprach mehr, als dort steht. Vier Sätze in diesem Protokoll und in LOOP-STATE
stimmten nicht.

Alle elf sind im Wortlaut des Prüfers übernommen. Der Beweis ist die Prüfsumme: Seine Skripte und unser Patch ergeben
denselben Stand. Dazu kamen fünf kleine Änderungen aus seinen Beobachtungen.

**Zweites Urteil: freigegeben.** Keiner der elf Funde steht noch irgendwo, die fünf Änderungen stimmen, nichts Neues ist
falsch geworden. Alle sieben Gates liefen bei ihm mit beiden Python-Versionen grün.

**Kommt mit dem nächsten Kühler-Paket:** Die Produktseite des Razer-Kühlers nennt beim Black Shark nur den Magnetring, nicht
den Magnetaufkleber. Das ist strenger als nötig, nicht falsch.

## Offen

* Auf `/produkte/` und `/marken/razer/` fehlt beim Zubehör unter 3,8 Sternen das Abzeichen „Keine Empfehlung". Die Bewertung
  fehlt auf `/produkte/` bei 10 von 14 Zubehör-Karten, vor diesem Paket bei 8.
* Die Nutzungsbedingungen von KRAFTON, die wir auf `/controller/android/`, beim Tablet-Griff von Ozkak und in zwei
  Ratgebern nennen, stammen aus der koreanischen Ausgabe. Das steht bisher nur im Trigger-Artikel. Kommt mit dem
  Artikel zu Call of Duty Mobile dran.
* Der Kühler-Ratgeber behauptet Kühlwirkung ohne Quelle. Drei Tests mit Messwerten sind gefunden, das ist das
  nächste Paket.

## Gelernt

* **Bilder gehören mit in den Abgleich.** Zwei Produktfotos waren vertauscht, seit es die Seiten gibt.
* **Eine Bedingung gehört zur Empfehlung.** „Der beste Kühler" war in den Zahlen richtig und für jeden ohne
  Magnetring falsch. Auch die Produktseite nannte den Magnetring nicht, sie versprach eine Klammer.
* **Beim Aufschreiben der Belege noch einmal alle Rezensionen lesen.** Dabei fielen vier kritische Stimmen auf, die
  auf den fertigen Seiten fehlten, darunter ein Black Shark, der nach einer Stunde ausfiel.

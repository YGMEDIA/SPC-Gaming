# 2026-12-29 · Content · Controller für die neuen iPhones, dazu das faltbare iPhone Duo

## Was

Seit dem 18.09.2026 gibt es das iPhone 18 Pro und 18 Pro Max, seit dem 23.10.2026 das faltbare iPhone Duo. Auf der Website stand davon fast nichts, und bei acht Controllern
hieß es ohne Ausnahme „Passt an: iPhone ab 15". Am Duo stimmt das aufgeklappt nicht: Quer gehalten sitzt der Anschluss dort an der langen Unterkante, der Stecker der Controller
aber im rechten Griff.

* **`/blog/controller-iphone-15-16-usb-c/` ist neu geschrieben:** 16 iPhones vom 15 bis zum 18 Pro Max mit den Maßen von Apple, dazu als Balken, wie viel Platz neun Controller
  lassen. Danach vier Dinge, an denen es hakt: Hülle, Kamera, das dünne iPhone Air und das Spiel selbst.
* **`/blog/controller-iphone-duo/` ist neu:** vier Zeichnungen im selben Maßstab zeigen, wann der Stecker trifft. Dazu, was Tester mit fünf
  Controllern am Duo erlebt haben, warum der rechte Griff auf die Seitentaste drückt (mit Zeichnung), welche Spiele das große Display füllen und warum am Scharnier Vorsicht gilt.
* **Auf 15 Produktseiten** steht im Kasten „Passt an" ein Satz zum Duo: neun mit Stecker, sechs Klemmen mit Bluetooth. Er kommt aus den Maßen, nicht von Hand. Beim
  abxylute M4 stand schon da, dass er nicht für faltbare Handys gedacht ist. Bei den übrigen steht nichts: Sie sind für Android gedacht, oder wir kennen ihre Klemmweite nicht.
* **iPhone-Übersicht, Startseite, Blog, Gaming-Phones und Finder** führen zu den Artikeln. Auf der Startseite stehen iPhone und Samsung Galaxy als zwei Bildkacheln nebeneinander.
* **Zwei neue Zeichnungen,** eine je Artikel. Die im iPhone-Artikel ersetzt ein erzeugtes Foto ohne Beschriftung.
* **Nebenbei:** Auf den Bestenlisten lag am Desktop das Produktfoto über dem Schild mit dem Platz. Jetzt liegt das Schild oben.

| iPhone-Artikel am Handy, 375 px | vorher | jetzt |
|---|---|---|
| Erster Kaufknopf | 2.272 | 1.357 |
| iPhones mit Maßen | 0 | 16 und das Duo |

## Wie

* `scripts/iphone.py` hält die Maße einmal und baut daraus Umrisse, Tabellen, Balken und Zeichnungen. `scripts/sync_iphone.py` setzt sie ein und läuft in `nachziehen.py` mit.
* `kompat.duo_satz()` schreibt den Satz auf den Produktseiten. `anschluss.AUSNAHME` setzt ihn unter die Gruppe „iPhone 15 und neuer" auf der Übersicht.
* **Belege:** Maße, Rezensionen und fremde Texte stehen mit Adresse und Fundstelle in `03-research/raw/messwerte/2026-12-29-iphone.md`. Praxistests mit
  Griffen am Duo gibt es auf YouTube. Sechs Videos stehen dort mit Datum und Stelle, im Artikel in eigenen Worten.
* **Von den fünf getesteten Controllern führen wir einen,** den Backbone Pro, und der ist zurzeit nicht lieferbar. Die anderen vier nennt der Artikel ohne Kaufknopf. Abzüge vom 8BitDo
  Ultimate Mobile für Xbox und vom GameSir G8 Plus mit Bluetooth stehen in LOOP-STATE unter „Braucht Yasin".

## Verify

* **Gate §A5:** `iphone.befunde()` hält jedes Maß gegen die Belegdatei, liest Balken und Zeichnungen aus der fertigen Seite zurück, prüft Aufzählungen, gerechnete Abstände, Preise und
  Anzahlen und sucht auf allen Seiten nach Maßen, die nicht zu dem genannten iPhone gehören.
* **Zwei Prüfer in frischem Kontext haben zuerst blockiert,** einer die Texte (zehn Punkte), einer die Technik (sechs). Beispiele: Der Artikel schickte Duo-Besitzer in den Finder, der
  ihnen zuerst Controller mit Stecker nannte. „Neun Controller" zählte nur, was gerade lieferbar ist, sagte das aber nicht. Im Finder und auf der iPhone-Übersicht fehlte „quer".
* **Im zweiten Durchgang** gab die Technik frei, die Texte blieben blockiert: Der Artikel sagte, einen Test mit Griffen am Duo kenne niemand. Es gab mehrere, als Video. Daraus ist der
  Abschnitt mit den Praxistests geworden. Aus der Technik kamen Namen in den Regeln dazu: Die Zahl stimmte auch dann, wenn der Satz sie dem falschen Controller gab.
* **Im dritten Durchgang** fand der Prüfer der Texte, dass sich die Seitentaste doch sperren lässt. Der Artikel hatte das Gegenteil aus einem Video übernommen. Apple beschreibt den Weg im
  Handbuch, jetzt steht er als Anleitung mit drei Schritten im Artikel.
* **Danach haben beide freigegeben.** Übernommen sind ihre Vorschläge zur Anleitung und zu zwei Regeln in `iphone.py`, die übrigen stehen in LOOP-STATE.
* **Gegenprobe:** 123 eingebaute Fehler werden rot, 17 erlaubte Änderungen bleiben grün. Dazu die Proben des zweiten Prüfers: Controller nicht mehr lieferbar, Länge geändert, neuer
  Controller mit Bluetooth, neues iPhone, neuer Preis.
* **Ansicht im Browser** bei 375, 768 und 1280 px: nichts ragt über den Rand, alle Bilder laden, der Sprung zum Scharnier-Abschnitt landet frei unter der Kopfzeile.

## Gelernt

* **Ein neues Gerät macht einen alten Satz falsch, ohne dass jemand die Seite anfasst.** „iPhone ab 15" war bis zum 23.10.2026 richtig. Erscheint ein Handy, gehört die erste Frage
  nicht dem neuen Artikel, sondern den Seiten, die schon etwas darüber behaupten.
* **„Noch niemand" ist eine Aussage über die eigene Suche, nicht über die Welt.** Zwei Websuchen hatten nur Texte gefunden, die Tests standen auf YouTube. Wer schreibt, dass es etwas
  nicht gibt, sucht vorher auch Videos ab und schreibt dann „kennen wir nicht".
* **„Geht nicht" aus einem Test ist eine Fundstelle, kein Beweis.** Wer im Video keinen Schalter findet, sagt, es gebe keinen. Bevor so ein Satz auf die Site kommt, beim Hersteller nachlesen.
* **Die Länge ist nicht alles.** Sechs Klemmen gehen weit genug auf, und trotzdem kann der Griff stören: Am offenen Duo sitzt die Seitentaste dort, wo er klemmt. Das stand in keinem
  Datenblatt, gezeigt haben es erst die Tests.
* **Eine Liste erlaubter Zahlen ist keine Prüfung.** Die zweite Fassung des Gates kannte alle richtigen Zahlen, aber nicht ihren Platz. Rund 40 Prozent der falschen Werte blieben grün,
  weil sie anderswo im Artikel stimmen. Jetzt hängt jede Zahl an ihrem Satz (`ZAHLEN`), und eine Zahl ohne Regel ist ein Fehler. Von allen ausgetauschten Zahlen bleibt keine mehr grün.
* **Eine Prüfung, die nichts findet, kann blind sein.** `audit_prosa.py` las Preise mit `\s*€`, im HTML steht oft `&nbsp;€`. 287 Preise auf 76 Seiten hatte es nie gesehen. Dieselbe
  Lücke hatten sechs Regeln in `verify.py` und alle drei Muster in `preiswelle.py`. Falsch war keiner der Preise. Beim Nachsehen fiel auf, dass auch der Name „Trust GXT 735G" fehlte.
* **Selbsttests brauchen feste Testdaten.** Sie liefen auf dem echten Datenkern und wurden rot, sobald ein Controller nicht mehr lieferbar war. Jetzt steht eine kleine Liste erfundener
  Geräte in `galaxy.PROBE`.
* **Aufräumen kann Belege kosten.** `mess_bilder.py` löschte beim Messen zweier neuer Bilder zehn Einträge zu Amazon-Bildern, die niemand nachmessen kann. Maße fremder Bilder bleiben
  jetzt stehen.

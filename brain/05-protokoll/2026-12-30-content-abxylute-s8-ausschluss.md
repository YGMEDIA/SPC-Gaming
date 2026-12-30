# 2026-12-30 · Content · Der abxylute S8 passt laut Angebot nicht an jedes Galaxy

## Was

Der Samsung-Artikel empfahl den abxylute S8 seit dem 23.12.2026 fürs aufgeklappte Galaxy Z Fold7. Ein Bild in seinem eigenen Angebot führt genau dieses Handy unter „Unvereinbar“, dazu das
Galaxy S25 Ultra, drei Xiaomi Ultra, das iPad Air mit 11 Zoll und alles mit Android vor Version 10. Das Bild stand die ganze Zeit auf unserer Produktseite.

* **Samsung-Artikel:** Direkt-Antwort, Grafik-Abschnitt, Fold-Abschnitt, zwei Fragen und die Kaufkarte nennen den Ausschluss. Fürs Z Fold7 steht jetzt der 8BitDo Ultimate Mobile vorn: Ein Käufer
  lobt dort den festen Halt.
* **Produktseite des S8:** Der Kasten „Passt nicht an“, die Merkmale, die Nachteile und die Frage zur Größe nennen die Liste.
* **Kaufkarte des S8 in den Artikeln,** beide Geschenke-Seiten und der Artikel zum iPhone Duo: dort ebenfalls.
* **Überall, wo ein Kaufknopf ist (zweite Runde, nach dem Prüfer):** Im Finder war der S8 für Android „Bester Match", ohne ein Wort zum Ausschluss. Jede große Produktkarte zeigt jetzt „Nicht für: …",
  im Finder und auf sechs Übersichten, dazu die schmale Zeile oben in sieben Artikeln. Das gilt auch für drei Zubehörteile, die das Merkmal schon hatten.
* **Im Kopf der Produktseite:** Am Handy klebt „Kaufen" schon auf dem ersten Bild unten, der Kasten „Passt nicht an" kommt erst danach. Unter dem Einleitungssatz steht jetzt „Nicht für: …", auch bei
  drei Zubehörteilen. Die Tabelle im Finder nennt nur Namen, der Absatz davor sagt es jetzt dazu.
* **Geschenke:** „Nur ans Galaxy S25 Ultra, ans Galaxy Z Fold7 und an einige Xiaomi Ultra passt er nicht" war falsch, das Bild nennt auch Android vor Version 10. Der Satz steht für Leute, die das
  Handy nicht kennen. Jetzt steht „Android 9 oder älter" dabei und kein „nur" mehr.
* **S26 Ultra und Z Fold8 Ultra:** Das Bild nennt sie nicht, sie sind praktisch so groß wie die ausgeschlossenen. Der Samsung-Artikel rät, vorher beim Händler nachzufragen.

## Wie

* `kompat.ausschluss()` und `ausschluss_kurz()` geben das Merkmal an `produktkarte.karte()` und `artikelkarten.vorab()` weiter.
* `products.json`: Der S8 hat das Merkmal „Nicht für“. Bisher gab es das nur beim Zubehör. `kompat.kompat()` macht daraus „Passt nicht an: laut Angebot …“.
* Beleg: `03-research/raw/amazon/2026-12-22-kaufkarten-belege.md`, Zeile zum S8.

## Warum so

* **Die Rezension bleibt stehen.** Jemand spielt am Z Fold7 mit dem S8 und ist begeistert. Das Angebot sagt etwas anderes. Beides steht jetzt nebeneinander, mit dem Rat, sich nicht darauf zu verlassen.
* **Die übrigen Angebote:** Alle 116 Galeriebilder von 40 Produkten sind durchgesehen. Eine solche Liste hat nur der S8.

## Verify

* **Gate §A5:** `galaxy.ausschluss_fehler()` liest auf jeder Seite die Absätze, die einen Controller und ein Galaxy aus seinem „Nicht für“ nennen. Fehlt dort „laut Angebot nicht“, „schließt … aus“ oder
  „Unvereinbar“ für dieses Handy, ist das ein Fehler. Auch ein „nur“ in so einem Satz ist einer, wenn das Angebot mehr ausschließt.
* Auf jeder Kaufkarte und in jeder schmalen Zeile müssen die ersten zwei Geräte stehen, auf der großen Produktkarte die ganze Liste. `verify.py` meldet auch, wenn das Merkmal aus dem Datenkern
  verschwindet.
* `produktkarte.kopf_befunde()` hält den Seitenkopf jeder Produktseite gegen das Merkmal.
* **Gegenprobe:** 28 eingebaute Fehler werden rot, zwei erlaubte Fassungen bleiben grün.
* **Was es nicht sieht:** andere Marken als Samsung im Fließtext, und einen Satz, der den S8 empfiehlt, ohne ein Handy zu nennen.

## Gelernt

* **Ein Angebot besteht auch aus Bildern.** Die Texterkennung lief über die Abzüge, die Galeriebilder stehen dort nur klein. Wer ein Produkt aufnimmt, liest jedes Bild in voller Größe
  (Constitution §A5).
* **Eine Länge in Millimetern sagt nur, dass es nicht zu lang ist.**
* **Eine Bedingung gehört an den Kaufknopf, nicht nur in den Text (P-24).** Artikel und Produktseite waren richtig, der Finder hätte das Gerät trotzdem jemandem mit einem S25 Ultra empfohlen.

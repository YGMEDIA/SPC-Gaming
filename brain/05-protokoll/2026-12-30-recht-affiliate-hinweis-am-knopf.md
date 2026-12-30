# 2026-12-30 · Recht · „Affiliate-Link" an jedem Kaufknopf

## Was

Wer auf einen Kaufknopf tippt, sieht jetzt direkt daneben, dass es ein Affiliate-Link ist.

| | vorher | jetzt |
|---|---|---|
| Seiten mit Kaufknopf | 96 | 98 |
| davon Hinweis nur im Footer | 20 | 0 |
| weitester Abstand auf den übrigen | 347 Wörter | 18 Wörter |

Die 20 Seiten waren vor allem die Übersichten: Startseite, Hubs, Bestenlisten, Produktliste. Dort sitzen die meisten Knöpfe.

## Wie

* **Produktkarte:** `produktkarte.karte()` schreibt unter die beiden Knöpfe „Affiliate-Link zu Amazon". `karten_befunde()` verlangt die Zeile.
* **Kaufkarte im Artikel und Streifen „Unsere erste Wahl":** „Affiliate-Link" steht klein unter dem Preis, der Knopf rechts daneben. Kein Platz geht verloren.
* **Duelle:** ein gemeinsamer Hinweis unter den beiden Knöpfen im Siegerkasten, auf `/vergleich/` neben dem Knopf.
* **Deal-Liste:** unter jedem „Preis prüfen".
* **Empfehlung vorab im Artikel:** Auch hier steht er jetzt unter jedem Knopf. Der gemeinsame Hinweis unter der Liste lag bei 320 px rund 600 px hinter dem ersten Knopf.
* **Finder:** Die Karten kommen aus dem Lager auf der Seite und bringen den Hinweis mit. Die Ersatzkarte in `finder.js` hat ihn jetzt auch.

## Warum so

* **Kein Gericht hat gesagt, dass ein Footer nicht reicht,** jedenfalls haben wir kein solches Urteil gefunden. Zwei Urteile gehen aber in die Richtung, dass der Hinweis dort stehen muss, wo geklickt wird:
  * OLG Köln, 16.12.2020, 6 W 102/20: Ein Einkaufswagen neben dem Link sagt nicht, dass er Werbung ist ([Händlerbund](https://ohn.haendlerbund.de/recht/urteile-entscheidungen/134234-affiliate-link-kennzeichnung-einkaufswagen-symbol)).
  * OLG München, 30.10.2025, 29 U 2633/24 e: Der Anreißer zu einem Artikel mit Affiliate-Links brauchte dort einen Hinweis. Offen blieb, ob das auch gilt, wenn der Artikel seine
    Links selbst klar kennzeichnet (Rn. 64, [Bayern.Recht](https://www.gesetze-bayern.de/Content/Document/Y-300-Z-GRURRS-B-2025-N-38058)).
* **Ob unsere Anreißer (Blogkarten) selbst einen Hinweis brauchen,** klärt die anwaltliche Abnahme (§C4). Das ist keine Rechtsberatung.
* **„Affiliate-Link" statt „Anzeige":** Das Wort steht schon auf jeder Produktseite, im Footer und auf der Hinweis-Seite. Zwei Wörter für dieselbe Sache verwirren.

## Verify

* **Gate §C2:** `scripts/kaufknopf.py`, aufgerufen von `verify.py`. Ein Hinweis zählt nur, wenn man ihn sieht, wenn er im selben Block steht und wenn er höchstens 30 Wörter entfernt ist. Der Hinweis der
  Nachbarkarte zählt nicht. Baut JavaScript einen Knopf, muss der Hinweis in derselben Vorlage stehen, auch bei einem Skript in der Seite.
* **Gegentest:** acht Fälle in `links_batterie.py`, dazu 15 in der Falltabelle des Moduls.
* Angesehen bei 320, 375 und 1280 px.

## Gelernt

* **Eine Pflichtangabe gehört dorthin, wo die Entscheidung fällt.** Dieselbe Lehre wie beim Ausschluss des abxylute S8: Der stand auch erst nur im Text.
* **Ein gemeinsamer Hinweis hat kein gutes Ende.** Unter der Liste sieht ihn nicht, wer oben tippt. Über der Liste lag er beim dritten Knopf 83 Wörter weg. Am Knopf stimmt der Abstand immer.
* **Eine neue Anordnung macht alte Regeln wirkungslos.** Aus der Zeile mit dem Knopf wurde ein Raster, und `flex` in der Regel fürs Handy hätte wirkungslos dagestanden. Gefunden beim Lesen des Stylesheets, kein Gate sieht das.

## Offen

* Amazon verlangt von Partnern einen festen Satz („Als Amazon-Partner verdiene ich an qualifizierten Verkäufen"). Er steht bei uns nirgends wörtlich. Er kommt dazu, sobald klar ist, ob das Konto noch besteht (LOOP-STATE,
  Braucht Yasin).

# 2026-12-29 · Design · Produktliste mit vier Kacheln und vier Gruppen

## Was

Auf `/produkte/` landet fast die Hälfte der Besucher von ChatGPT, 16 von 34 seit Juli. Zehn weitere kamen direkt auf einen Trigger. In der Liste stand der erste Trigger hinter allen
28 Controllern, und kein Link führte dorthin.

* **Oben vier Bildkacheln:** Controller, Trigger, Finger Sleeves, Handy-Kühler, je mit Anzahl und Einstiegspreis. Ein Tipp springt zur Gruppe.
* **Darunter vier Gruppen** mit Überschrift, einem Satz und dem Weg zur ausführlichen Übersicht. Unsere Empfehlung steht in jeder Gruppe vorn und trägt das Schild.
* **Der Filter ist am Handy zugeklappt.** Vorher stand er vor den Produkten.
* **Beim Kühler steht dabei,** dass wir von den drei Modellen nur eins empfehlen.
* **Über den Controllern steht die Folge:** zuerst unsere Bestenliste, dann nach Sternen, ganz unten, was es gerade nicht regulär gibt.

| Am Handy, 375 px | vorher | jetzt |
|---|---|---|
| Erster Trigger zu sehen | nach 11.932 Pixeln, 16 Bildschirme | nach einem Tipp, mit Preis und Kaufknopf |
| Erste Karte, Oberkante | 1.018 | 997 |
| Erster Kaufknopf | 1.319 | 1.298 |

Titel, Beschreibung und Hauptüberschrift sind gleich geblieben, mit ihnen schickt ChatGPT die Leute her.

## Wie

* `scripts/sortiment.py` (neu) baut Kacheln, Überschriften und Folge. Zahlen, Preise und Schilder kommen aus dem Datenkern, beim Zubehör dieselben Schilder wie auf der
  Kategorieseite. `gen_hubs.py` setzt es ein.
* Die Überschrift einer Gruppe ist eine eigene Zeile im Kartenraster. `produkte.js` blendet sie aus, wenn aus der Gruppe nichts übrig ist oder jemand nach Preis oder Name
  sortiert, denn dann läuft die Folge über alle Gruppen. Bleiben zwei von sieben übrig, zählt sie mit.
* Tippt jemand auf eine Kachel, deren Gruppe gerade weggefiltert ist, wird der Filter zurückgesetzt. Sonst ginge der Tipp ins Leere. Aus der Adresse verschwindet er auch
  (`?typ=controller`), sonst wäre er beim Neuladen wieder da. `utm_source` bleibt stehen.
* Auf dieser Seite springt der Browser ohne sanftes Rollen. Bis zu den Triggern sind es 11.000 Pixel, und unterwegs lüden die Fotos aller Controller.

## Warum so

* **Eine Seite statt vier:** ChatGPT nennt die Adresse `/produkte/`. Wer dort ankommt, soll auf dieser Seite finden, was er sucht. Die Kategorieseiten bleiben für alle, die
  mehr wissen wollen, und sind je Gruppe verlinkt.
* **Eigene Zeilen im Raster statt vier Raster:** So sortiert und filtert dasselbe Skript wie vorher, und ohne JavaScript steht alles da.

## Verify

* **Gate §A1** in `verify.py`: `sortiment.befunde()` liest die fertige Seite und ordnet die Produkte selbst zu. Geprüft werden Anzahl, Einstiegspreis, Sprungziel, Zuordnung,
  Empfehlung vorn, der Satz „empfehlen wir nur eins", höchstens 200 Wörter vor dem ersten Kaufknopf, die Folge der Controller gegen den Satz darüber und ob jeder Weg zu einer Seite
  mit genau diesen Produkten führt. `skript_befunde()` meldet, wenn auf der Seite etwas fehlt, wonach `produkte.js` sucht. Dazu der Vergleich mit dem Generator.
* **Gegenprobe:** 39 eingebaute Fehler werden rot, fünf erlaubte Änderungen bleiben grün. Acht Änderungen im Datenkern: Die alte Seite fällt auf, die neu gebaute ist grün.
* **Prüfer in frischem Kontext:** beim ersten Mal blockiert, siehe „Gelernt". Dazu sieben kleinere Funde, alle behoben.
* **Im Browser** bei 320, 375, 600, 768, 940 und 1.280 Pixeln: Art, Gerät, Marke, Suche, Preis, Kachel bei aktivem Filter, `?typ=controller`, `#trigger` als Adresse, leeres
  Ergebnis, Zurück-Knopf.
* `nachziehen.py` zweimal, der zweite Lauf ändert nichts.

## Gelernt

* **Ein Satz über die Folge muss bis zur letzten Karte stimmen.** Da stand „zuerst die Bestenliste, dann nach Sternen", und hinter dem Modell mit 3,9 Sternen kam eins mit 4,4, weil
  es gerade nicht lieferbar ist. Das Gate verglich die Folge nur mit dem Generator, nicht mit dem Satz. Den hinteren Teil des Satzes schreibt jetzt der Generator aus den Daten.
* **Vorher und nachher an derselben Kante messen.** Einmal war es der Name auf der Karte, einmal die Karte selbst. Aus 21 Pixeln wurden so 56.
* **Der Zurück-Knopf stellt ein Auswahlfeld wieder her, die Liste aber nicht.** Da stand „Preis aufsteigend" über unserer Folge. `autocomplete="off"` am Auswahlfeld behebt es.
* **Die Regel zur Kennzeichnung erzeugter Bilder kennt die Kacheln nur in einem bestimmten Aufbau.** Der Hinweis gehört deshalb in den Generator, zusammen mit den Bildern.
* **Eine Kachelreihe, die am Handy passt, kann am Tablet den ganzen Bildschirm füllen.** Zwischengrößen gehören in jede Sichtprüfung.

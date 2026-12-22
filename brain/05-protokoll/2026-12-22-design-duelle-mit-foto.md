# 2026-12-22 · Design · Duelle und ähnliche Modelle mit Foto

## Was

Ein Duell zweier Controller zeigte keinen der beiden. Die Übersicht `/vergleich/` bestand aus zehn Textkarten und
nannte keinen Sieger. Unter „Ähnliche Modelle" standen Zeichen statt Fotos, und die Auswahl schlug Modelle vor, vor
denen wir an anderer Stelle warnen.

| Seite | Was neu ist |
|---|---|
| `/vergleich/` | Ein großes und sechs kleine Duelle, je mit zwei Fotos, Preis, Bewertung, Sieger und Urteil. Darunter die vier Bestenlisten als Podest |
| 7 Duell-Seiten | Im Kopf beide Geräte mit Foto, Bewertung, Preis, Lieferstatus und Kaufknopf |
| 42 Produktseiten | „Ähnliche Modelle" mit Foto, nach einer Regel statt nach Reihenfolge oder von Hand |
| 7 Produktseiten, 3 Marken-Hubs | Karten zu jedem Duell, in dem ein Gerät der Seite antritt |
| 10 Altmodell-Seiten | Dieselben Foto-Karten, die Auswahl bleibt von Hand |
| Übersicht, 3 Bestenlisten, 5 Duelle | Titel neu, bei acht auch der Suchtext, bei sieben die Einleitung, ohne Gedankenstriche |
| 12 Testseiten | „Pros & Cons" heißt jetzt „Vor- und Nachteile" |

**Umfang:** 67 Seiten mit geändertem Inhalt, 9 davon mit neuem Titel oder neuer Beschreibung. Alle neun liegen unter
`/vergleich/`, keine steht auf der Liste der eingefrorenen Metas in LOOP-STATE. Auf der Startseite ändert sich nur die
Spanne der Lesezeiten.

## Vorher gemessen

* **Karten:** Auf den 29 Seiten unter `/produkte/` lagen 7 von 87 Karten unter 3,8 Sternen, weitere 12 zeigten ein
  Modell, das nicht regulär lieferbar war. Kein Hinweis auf keiner. Der Kern nahm die ersten drei der Rubrik.
* **Duell-Links:** 8 von 14 auf den Produktseiten, 5 von 12 auf den Marken-Hubs. Backbone Pro gegen Kishi V3 Pro war
  nur von der Übersicht aus zu erreichen. Fünf der sieben Duelle stehen nicht im Google-Index (Lauf 9).
* **Zwei Bestenlisten versprachen Falsches:** Android „Bluetooth-Gamepads von GameSir, Razer & 8BitDo" (kein Razer,
  kein Bluetooth in der Liste), Budget „ShanWan" (nicht in der Liste).
* **Kaufknopf ohne Ware:** Die Duell-Seite forderte zum Kauf des Backbone Pro auf und schrieb daneben, dass es ihn
  nicht gibt.

## Wie

* `scripts/fotokarte.py`: Foto, Name, Preis, Bewertung, Lieferstatus für jede kleine Karte. Das Foto steht im HTML,
  in der kleinen Fassung, die `main.js` schon für die großen Karten nimmt.
* `scripts/aehnliche.py`: die Regel. Gleiche Art, gleiche Handys, lieferbar, ab 3,8 Sternen, davon die drei im Preis
  nächsten. Der Satz über den Karten nennt sie. Beim iPhone zählt der Anschluss mit: Lightning passt bis zum iPhone 14,
  USB-C ab dem iPhone 15. Zubehörkarten sagen, woran das Teil nicht passt.
* `scripts/duelle.py`: wer antritt und wer gewinnt, gelesen aus `gen_vergleich.VERGLEICHE`. Keine zweite Liste.
* `sync_aehnliche.py` und `sync_duelle.py` setzen die Blöcke in handgepflegte Seiten, `gen_pages.py` und
  `gen_longtail.py` in die erzeugten.
* **Gate:** in `verify.py`. Der Stand gegen den Generator, und unabhängig davon die Eigenschaft am fertigen HTML:
  Foto, Preis, Name, Bewertung und Lieferstatus gehören zum Produkt, der Sieger steht auf der richtigen Seite, das
  Podest zeigt die ersten drei der Liste, jeder Vorschlag ist lieferbar, ab 3,8 und passt an dieselben iPhones. Dazu die
  Kopftexte der Bestenlisten gegen die Geräte der Liste.
* **Gegenprobe:** Auf dem Stand davor meldet das neue `verify.py` 340 Fehler: 129 Karten ohne Produktfoto, dieselben
  129 ohne Bewertung, 42 Produktseiten ohne den neuen Block, 14 in den Köpfen der Duell-Seiten, 13 fehlende
  Duell-Links, fünf Zubehörkarten ohne ihre Bedingung, drei falsche Versprechen in den Kopftexten, den Kaufknopf ohne
  Ware und vier kleinere.

## Warum so

**Warum eine Regel statt Auswahl von Hand:** Die 13 Testseiten hatten handverlesene Karten. Eine davon zeigte den
Backbone Pro, den es nicht gibt. Eine Auswahl von Hand stimmt am ersten Tag.

**Warum der Sieger nur auf der Übersicht steht:** Auf der Produktseite ist die Karte ein Wegweiser. Ein Schild
„Sieger" auf der Seite des Verlierers ohne das Urteil daneben wäre halb erzählt.

**Warum das Urteil ungekürzt auf der Karte steht:** Sein letzter Satz nennt meist, wann der andere besser passt.

**Warum „vs." zwischen den Fotos und Zahlen auf einer Linie:** Man vergleicht zwei Dinge nur, wenn sie auf gleicher
Höhe stehen. Das Raster richtet Name, Bewertung und Preis beider Seiten aus, auch wenn ein Name umbricht.

## Verify

* `verify.py` grün: 129 Seiten, 0 Fehler, 0 Warnungen. Alle sieben CI-Gates grün, auch mit den Versionen der CI.
* 381 Gegenproben, 0 abweichend, 48 davon zu diesem Paket.
* 25 Generatoren ein zweites Mal gelaufen, kein Unterschied.
* 113 Seiten bei 320 und 360 Pixeln, keine zu breit. 38.111 Texte gemessen, keiner unter der Kontrastgrenze.

**Was das Gate nicht sieht:** ob Amazons Bildserver das Foto ausliefert, ob zwei Controller sich in der Hand ähneln,
und Sätze wie „günstig und trotzdem gut".

## Prüfer

Ein Prüfer in frischem Kontext hat alle 126 Karten auf den 42 Produktseiten nachgerechnet und im ersten Durchgang
blockiert, mit sieben Funden. Die wichtigsten:

* **Falscher Anschluss:** 18 Karten auf 13 Seiten zeigten am iPhone ein Gerät mit dem anderen Stecker, also Lightning
  neben USB-C. `ios` in `worksOn` unterscheidet das nicht, das Gate auch nicht.
* **Gate zu nah am Generator:** Es verglich die Seite mit `fotokarte.py`. Wäre der Baustein falsch gewesen, hätte es das
  bestätigt. Seitdem liest es Preis, Name und Bewertung selbst aus dem Datenkern.
* **Zwei Sätze im Vault** behaupteten mehr, als stimmte.

Seine beiden Patches sind wörtlich übernommen. Zweiter Durchgang: **Freigabe**. Nicht prüfbar waren die Fotos selbst, sie
kommen von Amazon.

## Offen

* Die großen Karten auf den Hubs laden ihr Foto weiter erst mit JavaScript.
* Nur eine der sieben Duell-Seiten sagt im Kopf, an welche Handys beide Geräte passen (G8 Galileo gegen Kishi V3).
  Auf den anderen sechs steht der Kaufknopf jetzt dort, der Hinweis gehört dazu.
* Auf `/produkte/` und `/marken/razer/` fehlt beim Zubehör unter 3,8 Sternen das Abzeichen „Keine Empfehlung", und auf
  `/produkte/` zeigen 10 von 14 Zubehör-Karten keine Bewertung.
* Der Knopf heißt auf Karten vergriffener Produkte überall sonst noch „Kaufen".

## Gelernt

* **Eine Karte ist ein Vorschlag.** Auch die kleine unten auf der Seite. Also gilt für sie dieselbe Schwelle wie für
  eine Empfehlung im Text.
* **„Für iPhone" ist keine Angabe.** `ios` in `worksOn` steht bei Lightning und bei USB-C. Wer Geräte danach
  zusammenstellt, schlägt auf der Seite eines Lightning-Controllers zwei vor, die an kein passendes iPhone gehen. Das hat
  erst der Prüflauf gefunden.
* **Kopftexte altern leise.** Titel und Suchtext schreibt jemand einmal, die Liste darunter ändert ein Generator.
  Google zeigt den Suchtext, nicht die Liste.

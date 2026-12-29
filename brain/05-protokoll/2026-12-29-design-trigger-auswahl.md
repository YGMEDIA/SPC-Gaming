# 2026-12-29 · Design · Trigger-Seite sagt oben, welcher zu wem passt

## Was

Zehn der 34 Besucher von ChatGPT landen auf einem Trigger. Welcher an welches Handy passt, stand auf `/zubehoer/trigger/` hinter sieben Karten.

* **Oben drei Zeilen mit Kaufknopf,** je Wunsch eine: Lädt dein Handy beim Spielen, für Handys mit Hülle, nur Schießen und Zielen. Dazu Foto, Zahl der Auslöser, Maß, Sterne und
  Preis.
* **Wer am Tablet spielt,** erfährt gleich darunter, dass es bei uns nur ein Set gibt und dass wir es mit 3,7 Sternen nicht empfehlen.
* **Der Hinweis zum Turnier** steht jetzt als Absatz unter den Zeilen, vorher als gelber Kasten vor den Produkten.
* **Auf den sieben Trigger-Seiten und den drei Kühler-Seiten** führt ein Link vom Kasten „Passt an" zu der Grafik, die alle Modelle nach demselben Maß zeigt.
* **Auf `/produkte/`,** aus der letzten Prüfung von dort: Wer einen Filter von Hand abwählt, nimmt ihn auch aus der Adresse. Vorher war er nach dem Neuladen wieder da.

| `/zubehoer/trigger/` am Handy, 375 px | vorher | jetzt |
|---|---|---|
| Erster Kaufknopf | 1.093 | 762 |
| Maße des ersten Triggers | 1.040 | 764 |

## Wie

* `scripts/triggerwahl.py` (neu) wählt nach Regeln aus dem Datenkern, nicht nach festen Namen. Ist ein Gerät nicht mehr lieferbar oder fällt es unter 3,8 Sterne, rückt in der
  Auswahl das nächste nach. Findet sich keins, fehlt die Zeile. Der Baustein ist derselbe wie bei der Empfehlung vorab in den Artikeln (P-28).
* **Der Rest der Seite rückt nicht immer mit:** Weiter unten stehen Sätze von Hand. Ist zum Beispiel das Set für Handys mit Hülle nicht mehr lieferbar, hält
  `gen_zubehoer_sections.py` an und nennt den Satz, der nicht mehr stimmt. Bis ihn jemand ändert, bleibt die Seite alt und `verify.py` rot. Das ist so gewollt.
* `kompat.WEG` nennt den Link unter dem Kasten.

## Verify

* **Gate §A5/§A6:** `zubehoer_pruefung.wahl_fehler()` rechnet an der fertigen Seite noch einmal selbst, welches Gerät in welche Zeile gehört, und vergleicht Maß, Hülle, Auslöser,
  Preis, Sterne, ASIN, Foto und Link. Es prüft auch den Satz zum Tablet und höchstens 200 Wörter vor dem ersten Kaufknopf.
* **Gegenprobe:** 19 eingebaute Fehler werden rot, drei erlaubte Änderungen bleiben grün. Bei sechs Änderungen im Datenkern (nicht lieferbar, unter 3,8, neuer Preis) fällt die
  alte Auswahl auf, und die neu gebaute ist grün.
* **Der unabhängige Prüflauf hat blockiert:** Die neuen Sprungziele waren `h3`, Abstand zur klebenden Kopfzeile hatten nur `h2`. Wer tippte, sah die Überschrift nicht. Danach
  sind alle Sprungziele der Website bei 375 und 1280 px gemessen, ein drittes war schon länger falsch (`/blog/ps5-auf-dem-handy-spielen/#app`). `verify.py` rechnet das jetzt
  für jedes Sprungziel nach (§B5).
* **Drei Lücken, die er dabei fand, sind zu:** eine feste Amazon-Adresse im Kaufknopf (§A3), ein Gedankenstrich in `triggerwahl.py` und eine fehlende id in `produkte.js`, wenn
  sie in doppelten Anführungszeichen steht. Ein Preis mit „ca." ist kein Fehlalarm mehr.
* **Der zweite Lauf gibt frei.** Alle 102 Sprungziele sind bei 375 und 1280 px frei. Seine drei Vorschläge sind übernommen: Die letzte Angabe im Block zählt, `data-href`
  verdeckt keine feste Adresse mehr, und eine Auswahl aus zwei Textstücken in `produkte.js` ist kein Fehlalarm.

## Gelernt

* **Ein Sprung ist erst geprüft, wenn jemand geklickt hat.** Dass es das Ziel gibt, prüft `verify.py` seit dem 23.12. Dass man es danach auch sieht, prüfte niemand.
* **Ansehen findet, was kein Gate misst.** Das Schild „#1 Empfehlung" ragt oben aus der ersten Karte und verdeckte am Handy die letzte Zeile des Absatzes darüber. Alle Prüfungen
  waren grün, aufgefallen ist es erst im Bild. Jetzt sind dort 21 Pixel Luft.
* **Eine Prüfung auf einen genauen Satz übersieht die Ablehnung mit alten Zahlen.** Steigt das Tablet-Set auf 3,9, stand auf der Seite weiter „Mit 3,7 Sternen empfehlen wir ihn
  nicht", und die erste Fassung fand das richtig. Gefragt wird jetzt zuerst, ob abgelehnt wird, dann nach der Zahl.

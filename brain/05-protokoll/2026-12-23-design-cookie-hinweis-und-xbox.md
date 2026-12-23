# 2026-12-23 · Design · Cookie-Hinweis am Handy kleiner, GTA 6 mit Bluetooth-Controller für die Xbox

## Was

**Cookie-Hinweis:** Beim ersten Besuch am Handy lag er über der halben Seite. Jetzt ist er bei 320 bis 480 Pixeln Breite 25 bis 34 Prozent niedriger, der Text ist Wort für Wort derselbe.

| Bild | vorher | jetzt |
|---|---|---|
| 320 × 568 | 328 Pixel, 58 % | 230 Pixel, 40 % |
| 375 × 660 | 307 Pixel, 47 % | 212 Pixel, 32 % |
| 390 × 740 | 286 Pixel, 39 % | 212 Pixel, 29 % |
| quer, 667 × 375 | 230 Pixel, 61 % | 157 Pixel, 42 % |
| quer, 844 × 390 | 167 Pixel, 43 % | 157 Pixel, 40 % |

Bei 375 × 660 sieht man auf der Startseite damit zwei der drei Zeilen der Überschrift, vorher keine. Auf allen 13 Testseiten ist die Einleitung ganz zu sehen. Das Foto
darunter verdeckt der Hinweis weiter, am meisten sieht man beim Backbone Pro: die oberen 29 Pixel.

**GTA 6, „Für die Xbox":** Zuerst steht jetzt der Trust GXT 735G, auch in der Zeile oben. Xbox nennt für Remote Play einen Bluetooth-Controller, und die beiden Modelle
dort hatten keins. Der GameSir X5 Lite fällt an dieser Stelle weg.

## Wie

* Nur CSS: Die beiden Knöpfe stehen nebeneinander, gleich breit und 44 statt 39 Pixel hoch. Die Ränder sind schmaler, die Schrift hat 13 statt 13,5 Pixel. Das gilt bis
  640 Pixel Breite und auf jedem Bild bis 430 Pixel Höhe, also auch quer.
* Beim Trust am Abzug gelesen: Der Händler nennt „Remote Play von PlayStation und Xbox". Ein Käufer spielt am iPhone 16 über Xbox Cloud Gaming. L2 und R2 sind laut
  einem anderen einfache Tasten, das steht auf der Karte dabei. Belege in `03-research/raw/spiele/`.
* **Eine Schwäche des Trust fehlte bisher:** In manchen Android-Spielen ging er bei einem Käufer nicht, ein Xbox-Controller über Bluetooth dort schon. Das steht jetzt auf der Karte
  und auf seiner Produktseite.
* **Große Schrift:** Passen die beiden Knöpfe nicht nebeneinander, rutscht der zweite unter den ersten.

## Warum so

* **Am Hinweis ist nichts gekürzt:** Er sagt, wer misst und wozu. Eine Einwilligung gilt nur „in informierter Weise" (DSGVO, Art. 4 Nr. 11).
* **Ein Fragezeichen am Trust, kein Haken:** Dass Remote Play an der Xbox mit ihm geht, sagt nur der Händler.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* Den Hinweis im Browser gemessen: auf vier Seiten bei drei Hochformaten, auf der Startseite dazu bei drei Querformaten, am Tablet und am Desktop. Tablet und
  Desktop sind unverändert.
* 7 neue Gegenproben (Trust nicht lieferbar, unter 3,8 Sternen, neuer Preis, fremde ASIN), alle wie erwartet. Eine achte zeigt eine Lücke: Den Satz zu Bluetooth im
  Absatz prüft kein Gate.
* 176 Gegenproben aus drei älteren Sätzen (GTA 6, Empfehlung vorab, Kaufbox), keine weicht ab. Breite, Rand und Kontrast auf 117 Seiten ohne neuen Befund.

## Prüfer

Der Prüfer der beiden Pakete davor, ein Lauf am 23.12.2026: **BLOCKIERT, mit fertigem Ersatz.** An der Website stimmte alles, falsch waren zwei Sätze in den Unterlagen:

* Laut Belegdatei nannte der Händler bei allen drei Geräten Remote Play mit der Xbox. Das tut nur der Händler des Trust.
* Dieses Protokoll versprach auf den Testseiten den Anfang des Fotos. Auf 11 von 13 verdeckt ihn der Hinweis ganz.

Sein Ersatz ist wörtlich übernommen, damit war das Paket ohne weitere Runde frei. Er maß den Hinweis in 24 Bildgrößen, las den Abzug des Trust am Bild und dazu die Seiten von
Xbox und Digital Trends. Aus seinen Hinweisen stammen die Schwäche des Trust auf der Karte und der Umbruch der Knöpfe bei großer Schrift.

**Nach seinem Lauf dazugekommen:** dieselbe Schwäche auf der Produktseite des Trust, wo sie ihm auch fehlte, das Wort „Käufer" auf der Karte und der Nachtrag zu Googles
Testwerkzeug im Protokoll davor.

## Deploy

Live seit dem 23.12.2026, 18:13 Uhr, im dritten Anlauf. Alle Prüfungen waren jedes Mal grün. Zweimal fand GitHub das eben hochgeladene Paket nicht. Solange stand die Seite
unverändert auf dem Stand davor. Fünf Seiten und `style.css` danach mit den Dateien verglichen, alle gleich. Ursache und Vorschlag stehen in `04-loops/deploy-loop.md` und in LOOP-STATE.

## Offen

* Der Hinweis liegt am Handy weiter über „Jetzt Controller finden" und über der Leiste mit Preis und Kaufknopf, bis jemand gewählt hat.
* Ein Gate gibt es dafür nicht. Wie hoch der Hinweis ist, weiß erst ein Browser.
* **Zwei Pin-Vorlagen passten nicht mehr zu ihren Seiten** (Spieleliste und Pannenhilfe, beide am 23.12. neu geschrieben). In `gen_pins.py` sind sie nachgezogen. Die Pins auf
  Pinterest sagen noch das Alte, sie zu tauschen braucht Yasins Ja (LOOP-STATE).

## Gelernt

* **Den ersten Besuch sieht man selbst nie:** Wer einmal gewählt hat, bekommt den Hinweis nicht mehr zu sehen, und auch unser Werkzeug für die Bilder blendet ihn aus.

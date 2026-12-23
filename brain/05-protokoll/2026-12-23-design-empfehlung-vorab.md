# 2026-12-23 · Design · Empfehlung vorab, Startseite und Zubehör mit Produkten weiter oben

## Was

In den Artikeln stand der erste Kaufknopf im Median hinter 677 Wörtern, auf der Startseite hinter 513. Wer eine Antwort suchte und kaufen wollte, musste am Handy
sechs bis sieben Bildschirme weit scrollen.

| Seite | Vorher | Jetzt |
|---|---|---|
| 17 Artikel, Pixel bis zum ersten Kaufknopf am Handy (375 × 812, Median) | 5.468 | 1.287 |
| dieselben Artikel, Wörter davor (Median) | 764 | 137 |
| Startseite, Pixel am Handy | 5.134 | 1.228 |
| Startseite, Pixel am Rechner (1280 breit) | 3.422 | 1.435 |
| Startseite, Wörter davor | 513 | 134 |
| `/zubehoer/`, Kaufknöpfe | 0 | 4 |

**Artikel:** Unter der Direkt-Antwort steht eine schmale Zeile je Gerät: Foto, Name, an welche Handys es passt, Bewertung, Preis, Knopf. Ein bis drei Geräte,
alle aus den Kaufkarten desselben Artikels. „Mehr dazu" führt zu den Karten, die sagen, warum. Zwei Artikel bekommen statt der Zeile nur einen Link: Beim PUBG-Artikel
kommt erst das Risiko einer Sperre, bei der Pannenhilfe erst die Hilfe. Vier Artikel haben ihre Karten schon früh genug.

**Startseite:** Nach dem Hero kommen die Bestseller, dann der Finder, dann die Kategorien. Neu sind drei Duelle mit Fotos und die Budget-Liste („Zwei Favoriten, eine
Entscheidung"). Entfallen sind die Reihe „Die Modelle im Überblick" (drei Fotokarten zu Tests, zwei der Modelle stehen bei den Bestsellern), der Kasten
„Unentschlossen?" mit drei Textlinks und die zweite Zahlenleiste unter „Touch-Steuerung kostet dich Spiele". Ihre Zahlen (42 Modelle, 13 Tests, 0 €) stehen weiter im
Hero, am Handy sind sie dort ausgeblendet: 42 und 13 nennt der Satz darüber, „0 € kostenlos" der Finder-Kasten. Der Hero ist kürzer: Das Schild „Testsieger 2026
bekannt" und der Satz „Unabhängige Tests, echte Vergleiche, kein Marketing-Blabla" sind weg. Dadurch steht der Knopf „Jetzt Controller finden" am Handy (375 × 660)
ganz im ersten Bild, vorher begann er 40 Pixel darunter.

**Zubehör-Übersicht:** Unter den vier Kacheln steht aus jeder Kategorie eine Karte: das lieferbare Modell mit der besten Bewertung. Darüber steht, dass wir nach den
Sternen bei Amazon gewählt haben und nicht nach einem eigenen Test, darunter der Hinweis zu Triggern bei Turnieren von PUBG Mobile.

**GTA-6-Artikel berichtigt:** Für die Xbox standen dort G8 Galileo und X5 Lite mit grünem Haken. Die beiden Käufer schreiben aber vom Spielen aus der Cloud, und GTA 6
kommt aus der Cloud nicht aufs Handy. Jetzt steht dort ein Fragezeichen: Remote Play nennt nur der Händler. Neu ist auch, was Xbox selbst verlangt, nämlich Bluetooth.

## Wie

* `artikelkarten.VORAB` nennt je Artikel die Überschrift der Zeile und die Geräte. Schild, Preis, Bewertung, Handys und Knopf kommen aus den Kaufkarten und aus
  `products.json`. `sync_artikelkarten.py` schreibt den Block, beim Preis-Artikel `gen_preisfrage.py`.
* `artikelkarten.OHNE_VORAB` nennt jeden Artikel ohne Zeile, mit Grund. Ein neuer Artikel braucht einen Eintrag in einem von beiden.
* Die Duelle auf der Startseite schreibt `sync_duelle.py`, wie auf `/vergleich/`. Ist ein Gerät ausverkauft, rückt das nächste Duell aus der Reihe nach. Die Karten auf `/zubehoer/` schreibt `gen_zubehoer_sections.py`.
* **Gate (P-28)** in `verify.py`: Vor dem ersten Kaufknopf eines Artikels stehen höchstens 320 Wörter, auf der Startseite und auf `/zubehoer/` höchstens 200. Geprüft
  wird die fertige Seite, unabhängig vom Generator: Preis, Bewertung, Handys, Knopf und dass „Mehr dazu" zur Überschrift über den Kaufkarten führt. Auf `/zubehoer/`
  müssen es die ersten Karten der vier verlinkten Seiten sein.

## Warum so

**Warum nur ein bis drei Geräte:** Die Zeile soll die Antwort nicht ersetzen. Wer mehr will, tippt auf „Mehr dazu".

**Warum aus den Kaufkarten:** Eine zweite Empfehlung mit eigenem Text würde der ersten irgendwann widersprechen.

**Warum manche Hinweise von Hand sind:** Im Datenkern läuft der Backbone One an iPhone und Android, bei der PS5 aber nur am iPhone. Wo ein Artikel enger ist als
der Datenkern, sagt die Zeile das Engere, so im PS5- und im Tablet-Artikel. In drei Artikeln steht auf dem Schild oben etwas anderes als auf der Karte weiter unten:
Bei GTA 6 fehlt oben die Überschrift der Karte, bei der PS5 steht das Handy schon in der Zeile darunter, und im Cloud-Artikel ist das Schild gekürzt, am Handy (375 Pixel)
bräche es sonst um.

**Warum das Schild im Hero weg ist:** Es kündigte an, was direkt darunter steht, und kostete am Handy den Platz für den Knopf.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 63 neue Gegenproben für dieses Paket: 52 falsche Änderungen fallen auf, der unveränderte Stand und sechs richtige gehen durch. Bei vieren ändert sich der
  Datenkern, danach wird alles neu gebaut. Ein neuer Preis steht dann von selbst in der Zeile. Ist der Backbone One oder der G8 Galileo ausverkauft, rückt auf der
  Startseite das nächste Duell nach. Ist der einzige empfohlene Kühler ausverkauft, fällt seine Karte auf `/zubehoer/` weg. Steht ein ausverkauftes Gerät in der
  Zeile eines Artikels, wird das gemeldet, den Ersatz wählt ein Mensch.
* 273 Gegenproben aus fünf älteren Sätzen (Kaufkarten, Duelle, GTA 6, PS5, Kaufbox), alle wie erwartet. Drei wurden an den neuen Stand angepasst: Zwei suchten den alten Text der
  Xbox-Karte, eine trug ein Modell ein, das inzwischen einen eigenen Eintrag hat.
* Im Browser: 47.685 Texte mit genug Kontrast bei 375 und 1280 Pixeln, keine Seite zu breit bei 320 und 360, kein Text am Rand bei 375 und 1280.
* Alle 30 Generatoren lassen den fertigen Stand unverändert.

**Was das Gate nicht sieht:** wie viele Pixel es am Handy sind, das misst nur ein Browser. Ob die gewählten Geräte die besten für den Artikel sind. Und ob eine Zeile
Tablets verspricht, die das Angebot nicht nennt.

## Prüfer

Ein Prüfer in frischem Kontext, zwei Läufe am 23.12.2026.

**Erster Lauf: BLOCKIERT**, obwohl alle Gates grün waren. Er rechnete alle 40 Zeilen in den 17 Artikeln nach, las die Artikel und klickte 48 Kaufknöpfe. Fünf Funde:

* GTA 6: „Xbox: läuft laut Käufer am iPhone" mit grünem Haken. Der Käufer spielte aus der Cloud, und von dort kommt GTA 6 nicht aufs Handy.
* Das Gate zählte die Wörter nur bis zur Zeile statt bis zum Knopf. Führte „Mehr dazu" zur falschen Überschrift, blieb es grün.
* Wäre der G8 Galileo ausverkauft, blieben auf der Startseite nur zwei Duelle. Jetzt gibt es ein sechstes zum Nachrücken.
* Zwei Stellen im Protokoll stimmten nicht: wo die Direkt-Antwort am Handy steht und was auf der Startseite entfallen ist.

**Zweiter Lauf: FREIGABE.** Er setzte sechs Geräte einzeln auf ausverkauft, es blieben immer drei Duelle. Die beiden neuen Quellen zur Xbox las er selbst. Zwei Sätze in diesem
Protokoll stimmten noch nicht: warum die Schilder in drei Artikeln anders lauten, und dass der Cookie-Hinweis den Knopf schon vorher verdeckt habe. Beide stehen jetzt so da,
wie er sie berichtigt hat.

**Sein Vorschlag für danach:** Xbox verlangt Bluetooth, und im Sortiment gibt es mit dem Trust GXT 735G ein Modell, das es hat. Das ist ein eigener Schritt.

## Offen

* Beim ersten Besuch liegt am Handy (375 × 660) der Cookie-Hinweis über dem Knopf „Jetzt Controller finden", er ist 307 Pixel hoch. Zu sehen war der Knopf
  dort auch vorher nicht: Er lag 40 Pixel unter dem Bildrand. Bei 375 × 812 lag er schon vorher unter dem Hinweis.
* `/black-friday/`, `/gaming-phones/` und `/vergleich/` haben weiter keinen Kaufknopf.
* Das Wort „Testsieger" steht weiter an vielen Stellen, auch in der Karte im Hero. Ob es trägt, hängt daran, wie die 13 Modelle getestet wurden. Das kann nur Yasin
  sagen.
* Ob mehr Leute klicken, zeigt erst GA4 (`affiliate_click`). Vorher und nachher lassen sich dort je Seite vergleichen.

## Gelernt

* **Wer oben etwas einfügt, misst, was nach unten rutscht.** Die Direkt-Antwort steht in allen 17 Artikeln genau da, wo sie vorher stand, die
  Zeile kommt danach. Ganz im ersten Bild war sie schon vorher nirgends: Am Handy (375 × 812) beginnt sie in 12 von 17 Artikeln darunter.
* **Wer Abschnitte umsortiert, misst ihre Abstände neu.** Eine Regel in `style.css` nimmt dem zweiten von zwei Abschnitten den Abstand nach oben, gedacht für zwei auf
  demselben Grund. Nach dem Umstellen traf sie zwei Abschnitte mit eigener Fläche, und eine Überschrift klebte an der Trennlinie. Die Regel fragt jetzt nach der Fläche.
* **Eine Zeile ohne ihre Überschrift kann falsch werden.** Im GTA-6-Artikel steht auf der Kaufkarte nur „Steht auf Sonys Liste". Klar wird das durch die
  Überschrift darüber, „Für die PS5". In der Zeile oben fehlt sie, deshalb nennt das Schild dort die Konsole.
* **Wer eine Aussage nach oben holt, liest ihren Beleg noch einmal.** Auf der Kaufkarte stand unter „Xbox-Streaming läuft am iPhone" der Satz dazu, dass der Käufer Xbox
  Cloud Gaming meint. In der Zeile oben blieb nur „Xbox: läuft laut Käufer am iPhone", und darüber „Zum Streamen von der Konsole". Gemerkt hat das erst der Prüfer.

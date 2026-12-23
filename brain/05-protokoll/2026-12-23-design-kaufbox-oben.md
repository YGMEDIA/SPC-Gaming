# 2026-12-23 · Design · Preis und Kaufknopf im ersten Bild jeder Produktseite

## Was

Auf allen 42 Produktseiten kam der Kaufknopf am Handy erst nach fünf bis zehn Bildschirmen. Jetzt sieht man Preis und Knopf, ohne zu
scrollen. Ausnahme: Bei den 10 Modellen ohne Kaufempfehlung nennt die Leiste am Handy statt des Preises den Grund, der Preis folgt in der
Box darunter.

| Wo | Was neu ist |
|---|---|
| Handy und Tablet, bis 920 px | Unter der Überschrift steht die Kaufbox mit Foto, Preis und Bewertung. Am unteren Rand bleibt eine Leiste mit Preis, Sternen und Knopf stehen, vom ersten Bild an |
| Rechner, ab 921 px | Die Kaufbox beginnt neben der Überschrift statt darunter und läuft beim Lesen mit |
| 10 Modelle ohne Kaufempfehlung: sechs gibt es nicht regulär, fünf liegen unter 3,8 Sternen, eins davon beides | Der Hauptknopf führt zu den ähnlichen Modellen, die Leiste sagt warum: „Nicht verfügbar", „Nur Drittanbieter", „Keine Empfehlung". Zu Amazon führt der zweite Knopf |
| 10 Altmodelle | Foto, Preis und Bewertung der besten Alternative statt nur eines Links |
| 13 Testseiten | Gleicher Aufbau wie die übrigen Seiten. Vorher brachte jede ihr eigenes Layout mit, drei zeigten dasselbe Foto zweimal, vier sagten „Preis auf Amazon prüfen" statt „Kaufen" |

Die Texte der Seiten sind gleich geblieben. `lastmod` bleibt deshalb stehen: Dass ein Knopf umzieht, ist kein neuer Inhalt. Weggefallen ist
der Link „← Alle Produkte" oder „← Alle Controller" unter der alten Kaufbox. Beide Ziele stehen in der Navigation oben oder im Pfad.

## Vorher gemessen

Alle 42 Produktseiten und 10 Altmodelle im Browser. Statt der Amazon-Fotos war ein Muster mit 600 × 420 Pixeln geladen. Mit einem
quadratischen Foto lag der Knopf vorher noch tiefer.

| | Vorher | Jetzt |
|---|---|---|
| Handy 375 × 660, Oberkante des Kaufknopfs | im Median 5.303 px, also acht Bildschirme tief (3.943 bis 7.032) | 598 bis 604 px, auf 52 von 52 Seiten im ersten Bild |
| Handy 360 × 640 | nicht gemessen | 578 bis 584 px, 52 von 52 |
| Rechner 1280 × 800, Knopf | im Median 890 px, auf keiner der 42 Seiten ganz im ersten Bild | 497 bis 587 px, 52 von 52 |
| Rechner 1280 × 800, Preis | auf 8 von 42 ganz im ersten Bild | auf allen, 429 bis 519 px |
| Verschiebung beim Laden (CLS) | bis 0,019 | 0 auf allen Seiten |

Das Handy ist mit 660 Pixeln Höhe gerechnet, nicht mit 812: So viel bleibt, wenn die Adresszeile steht.

## Wie

* `scripts/kaufbox.py` baut Foto, Knöpfe und Leiste. `gen_pages.py` und `gen_longtail.py` nutzen es, `scripts/sync_kaufbox.py` setzt es in die 13
  Testseiten ein.
* `<main class="produkt">` hat genau vier Kinder: Kopf, Kaufbox, Inhalt, Leiste. Alles andere macht `style.css`, ohne JavaScript.
* Es ist immer nur ein Hauptknopf zu sehen. Der in der Box verschwindet nur dort, wo die Leiste steht (`:has()`). Ein Browser, der das nicht
  kennt, zeigt beide.
* Quer gehalten ist das Handy zu flach für eine Leiste, die stehen bleibt. Dort hat die Box ihren Knopf wieder, er beginnt 93 bis 212 px
  unter dem ersten Bild.
* Am Rechner klebt die Box unter dem Kopf. In einem niedrigen Fenster ragte der Hauptknopf dabei unter den Rand (Full-HD bei 200 Prozent
  Zoom lässt rund 960 × 480 Pixel). Deshalb ist das Foto bis 690 px Fensterhöhe flacher, und bis 630 px fehlt es.
* Das Foto trägt `fetchpriority="high"` und lädt nicht verzögert, denn es steht jetzt ganz oben. 15 Fotos, auf denen das Gerät quer liegt, füllen
  die Breite (`BREIT`), alle anderen sind ganz zu sehen.
* **Gate P-26** in `verify.py`: Reihenfolge der vier Kinder, Preis und Bewertung in der Leiste, Ziel des Knopfs, der Grund bei Modellen ohne
  Empfehlung, das Sprungziel, das Foto, Name und Preis in der Box. Dazu die Kaskade in `style.css`, gerechnet an jeder Breite und Höhe, an
  der ein @media-Block beginnt oder endet: Immer hat die Box oder die Leiste den Hauptknopf, und wo die Leiste stehen bleibt, nur sie.

## Warum so

**Warum eine Leiste und nicht nur die Box oben:** Unter Überschrift und Foto beginnt der Knopf der Box am Handy erst unter dem Rand. Die
Leiste ist vom ersten Bild an da und bleibt beim Lesen.

**Warum „Alternativen" statt „Zu Amazon":** Bei einem Modell, von dem wir abraten, ist der lauteste Knopf sonst ein Widerspruch zum Text daneben.
Wer trotzdem dorthin will, hat den zweiten Knopf.

**Warum alles in `style.css`:** Die 13 Testseiten hatten den Aufbau je einmal im eigenen `<style>`. Eine Regel, die an 13 Stellen steht, ändert
niemand an allen 13.

## Verify

* `verify.py`: 132 Seiten, 276 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 60 neue Gegenproben für dieses Paket, dazu 27 eigene Fälle aus frischen Texten und Stilregeln, die beim Bau des Gates noch nicht vorkamen. Alle wie
  erwartet.
* 225 Gegenproben aus vier älteren Sätzen. Drei wichen ab, keine davon war ein Fehler der Seite: Eine erwartete den alten Wortlaut einer
  Meldung, eine rief `sync_kaufbox.py` noch nicht auf, eine setzte ihren Absatz an eine Stelle, an der jetzt keiner stehen darf. Angepasst.
* 37 Fälle der Bestenlisten-Batterie, alle wie erwartet. Sie und die vier älteren Sätze liefen vor dem zweiten Prüferlauf, die 60 und die 27 danach
  noch einmal.
* 45.394 Texte mit genug Kontrast (116 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text
  am Rand (375 und 1280 px). 29 Generatoren ändern beim zweiten Lauf nichts.

**Was das Gate nicht sieht:** ob die Box im Browser wirklich im ersten Bild steht. Ein sehr langer Name in der Box schiebt den Knopf am Rechner
nach unten, eine lange Überschrift nicht. Am Handy schiebt sie die Box nach unten, die Leiste bleibt. Die Kaskade rechnet nur mit `display`,
`visibility`, `opacity`, `position`, `bottom` und `overflow`. Was einen Knopf anders überdeckt, aus dem Bild rückt oder auf null schrumpft
(etwa `transform`, `left`, `z-index`, `height`, `clip-path`), sieht nur ein Browser, und ineinander geschachtelte Regeln liest die Prüfung
nicht. Ob ein Foto in `BREIT` gut beschnitten ist, sieht nur ein Mensch.

## Prüfer

**Erster Lauf: blockiert.** An den 52 Seiten fand der Prüfer keinen blockierenden Fehler, aber zwei Zusagen des Gates hielten nicht, und fünf Angaben im
Protokoll stimmten nicht:

* „Es darf keine Bildschirmgröße geben, auf der weder Box noch Leiste einen Knopf zeigt": Eine gelöschte Zeile in `style.css`, und am Handy war auf vier
  von vier Seiten kein Hauptknopf mehr da, bei grünem Gate. Von 18 Stilfehlern übersah es 11, von 10 Fehlern an den Testseiten 9.
* Der Median „vorher" war ohne geladene Fotos gemessen (5.123 statt 5.303 px).
* Der wichtigste Hinweis: Bei 200 Prozent Zoom an einem Full-HD-Bildschirm war auf keiner Seite der Hauptknopf ganz zu sehen. Drei Zeilen in
  `style.css` lösen das.

**Zweiter Lauf: noch einmal blockiert, wegen zweier Sätze im Protokoll.** Beide versprachen zu viel, einer davon ging auf den ersten Patch des Prüfers
zurück:

* „Beide Skripte kommen jetzt damit zurecht" galt für 27 von 42 Modellen. Beim Backbone Pro und bei den 14 Zubehör-Modellen stürzte eins der beiden
  Skripte ohne Bewertung weiter ab.
* „Immer hat die Box oder die Leiste den Hauptknopf": Drei angehängte Stilregeln, und auf 52 von 52 Seiten fehlte er, bei grünem Gate. Von 35 neuen
  Fehlern übersah die Prüfung 22, jetzt sind es 7.

Der Prüfer hat den Ersatz mitgeliefert und **mit ihm freigegeben**. Wir haben ihn Zeile für Zeile gelesen und unverändert übernommen. Preis der strengeren
Prüfung: Sie meldet auch zwei von 29 harmlosen Regeln.

Selbst nachgemessen hat er alle 52 Seiten in acht Größen, 148 Klicks auf Amazon-Knöpfe und die Texte der 13 Testseiten: Kein Absatz, Bild oder
strukturiertes Datum ging verloren. Nicht geprüft: Safari, Firefox, echte Geräte, ein echter Screenreader und was in GA4 ankommt.

## Offen

* Ob der Umzug mehr Klicks bringt, zeigt erst GA4. Die Knöpfe der Leiste tragen die Klasse `kl-knopf`, daran lassen sie sich bei ausgehenden
  Klicks unterscheiden.
* Beim ersten Besuch liegt der Cookie-Hinweis über der Leiste, bis jemand wählt.
* Die Startseite hat ihren ersten Kaufknopf am Handy bei rund 5.100 px, die Blogartikel im Median bei rund 4.700.

## Nebenbei

* **Der Deploy des Verbinden-Artikels war gescheitert**, und niemand hatte nachgesehen: Prüfungen grün, aber GitHub fand das eben hochgeladene
  Paket nicht. Den Schritt neu zu starten machte es schlimmer, danach lagen zwei gleichnamige Pakete im selben Lauf. Ein frischer Lauf mit
  `gh workflow run deploy.yml --ref main` ging durch. Steht jetzt im deploy-loop.
* **Das Paket „Große Produktkarten" kam in zwei Commits.** `git add` brach an zwei Dateien ab, die schon mit `git rm` entfernt waren. Der erste
  Commit (844baa2) enthielt deshalb nur deren Löschung, eine halbe Minute später folgten mit 5757b7d die 155 übrigen Dateien. GitHub brach den
  Deploy des ersten ab, live war der halbe Stand nie. Der Commit läuft jetzt nur noch, wenn `git add` ohne Fehler durch ist.
* **Bing wusste von den letzten Paketen nichts.** Der letzte notierte IndexNow-Ping war vom 1. November. Am 23.12. sind alle 114 Adressen gemeldet.
* **Ein Modell ohne Bewertung hätte zwei ältere Skripte abgebrochen** (`gen_zubehoer_sections.py`, `zubehoer_pruefung.py`). Aufgefallen ist es, weil eine
  Gegenprobe genau das versucht: Die Leiste sagt dann „Noch keine Bewertung bei Amazon". Bei den 28 Controllern laufen jetzt beide durch.
  Bei den 14 Zubehör-Modellen schreibt `gen_zubehoer_sections.py` weiter nichts und sagt, bei welchem Modell die Bewertung fehlt, denn die
  Übersichten vergleichen nach Sternen.
* **Nach einer Preisänderung laufen auch `sync_kaufbox.py` und `gen_longtail.py`.** Beide stehen jetzt in der Reihenfolge des preis-loop und in der
  Kette von `besten_batterie.py`. Die Altmodelle zeigen Preis und Sterne ihrer besten Alternative, ohne den Schritt blieben sie alt.

## Gelernt

* **Gepusht ist nicht live.** Nach jedem Push gehört das Ergebnis des Laufs angesehen, erst dann ist das Paket fertig.
* **Das erste Bild am Handy ist 660 Pixel hoch, nicht 812.** Der erste Entwurf zeigte Preis und Knopf in der Box und passte auf 812 Pixel. Mit
  Adresszeile war beides unter dem Rand.
* **Wer eine Klasse umbenennt oder umzieht, sucht nach dem, was sie prüft.** Das Foto-Gate verglich die ganze Adresse und meldete 27 Fehler, obwohl
  nur die Größe anders war. Es vergleicht jetzt das Bild.
* **Gemessen wird mit geladenen Fotos.** Ohne sie stand der Knopf am Rechner auf zwei Seiten scheinbar im ersten Bild, und am Handy lag er im
  Median 180 Pixel zu hoch. Ein Foto weit unten lädt erst, wenn jemand dorthin scrollt, das gilt auch für die Messung.
* **Ob ein Knopf zu sehen ist, entscheidet die Kaskade und nicht eine einzelne Regel.** Die erste Fassung der Prüfung suchte in `style.css` nach drei
  bestimmten Zeilen und übersah 11 von 18 Fehlern. Die zweite rechnete mit `css_kaskade.py` und übersah 22 von 35 neuen, vor allem Regeln über
  Geschwister (`.section + .kauf-leiste`) und ein `overflow` an `<main>`, in dem die Leiste nicht mehr klebt. Jetzt sind es 7, sie fallen
  alle unter „Was das Gate nicht sieht".

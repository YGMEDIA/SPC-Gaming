# 2026-12-23 · Content · Scuf Nomad: Was zehn Tests sagen

## Was

„scuf nomad test" wird 700-mal im Monat gesucht. Unsere Seite dazu hatte Daten, aber keine Erfahrung: Wir hatten den Nomad nie in der Hand. Jetzt zeigt
`/produkte/scuf-nomad/`, was zehn Magazine schreiben, gezählt, mit Namen und Link.

| Baustein | Inhalt |
|---|---|
| Zählung | Zehn Punkte mit Punktreihen, von „Sticks mit Hall-Sensoren, 8 von 10" bis „Tasten liegen unter dem rechten Stick, 4 von 10". Darunter die Namen |
| Urteile | Jeder Test mit Link, Tag und Fazit in unseren Worten. Wo der Hersteller das Gerät gestellt hat und der Test es sagt, sagen wir es auch |
| Zeichnung | Vorder- und Rückseite, selbst gezeichnet, mit fünf Nummern zum Nachschlagen |
| Android | Vier Magazine haben es probiert, mit vier Ergebnissen. Unser Schluss: kein Verlass |
| Drei Alternativen | Kaufkarten: G8 Galileo (lädt das Handy), abxylute S8 (kabellos für weniger), X5 Lite (klein und günstig) |

Unter der Überschrift steht „Zehn Tests ausgewertet, selbst nicht getestet".

Fünf neue Wege führen dorthin: eine Zeile über den Karten der iPhone-Übersicht, der Hüllen-Artikel (mit neuer Zeile und Antwort), der Backbone-One-Test
(neue Frage) und die Methodik auf `/redaktion/` und `/ueber-uns/`, dazu `llms.txt`. In „USB-C oder Bluetooth" stand der Link schon, dort kam ein Satz zu
Android dazu.

## Wie

* `scripts/testlage.py` hält je Modell die Tests, die Punkte und die Kürzel, wer sie nennt. Zahlen, Punktreihen, Titel und Überschrift werden daraus gerechnet.
  Zeichnung und Streitpunkt sind freiwillig, ein zweites Modell braucht keinen neuen Code.
* Der Beleg liegt in `03-research/raw/messwerte/2026-12-23-scuf-nomad-tests.md`. Er trägt die Tabelle „Auf der Seite gezählt".
* **Gate §A6** in `verify.py`: Es liest die fertige Seite und rechnet gegen die Belegdatei, nicht gegen das Modul. Geprüft werden volle und leere Punkte, „8 von
  10", die Namen, jeder Link, Tag und Note, wer das Gerät vom Hersteller hatte, die Zahl der Tests in Titel, Überschrift, Beschreibung und Text, die zwei Sätze
  direkt über der Zählung (wir hatten das Modell nicht, was ein leerer Punkt heißt), und dass keine fremde Note im Schema steht. Steht auf einer anderen Seite,
  wie viele Magazine etwas sagen, muss es eine Zahl aus der Belegdatei sein. Wo alle gemeint sind, muss es die Gesamtzahl sein. Das erkennt es an den üblichen
  Wendungen wie „Das sagen zehn Magazine" oder „(zehn Tests)".
* Die zehn Quellen stehen unter Schutz, die Hüllen-Zeile hat ihren Beleg in `_HUELLE`.
* Nebenbei: Auf 28 anderen Produktseiten steht in `og:title` und `twitter:title` jetzt `&amp;` statt `&`. Der ganze Titel läuft dort nun durch `esc()`, vorher nur der Name.

## Warum so

**Warum zählen statt zusammenfassen:** „Die meisten loben die Sticks" kann jeder schreiben. „8 von 10, und zwar diese" lässt sich nachprüfen.

**Warum die leeren Punkte erklärt sind:** Zwei leere Punkte heißen nicht, dass zwei Tests widersprechen. Sie schreiben nur nichts dazu. Das steht über der Zählung.

**Warum keine eigene Note daraus:** Ein Durchschnitt aus „95 von 100", „4 von 5" und „empfehlenswert" wäre erfunden.

**Warum eine Zeichnung:** Fotos von Magazinen oder vom Hersteller dürfen wir nicht zeigen, und ein erzeugtes Bild hat auf einer Produktseite nichts verloren.

## Verify

* `verify.py`: 132 Seiten, 276 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 64 neue Gegenproben für dieses Paket: 56 falsche Änderungen fallen auf, der unveränderte Stand und 7 richtige Änderungen gehen durch. Nach den Nachträgen des
  Prüfers wich zuerst eine ab, und das lag an der Probe: Sie setzte „sieben" als falsche Zahl ein, inzwischen war das eine gültige.
* 182 Gegenproben aus vier älteren Sätzen, alle wie erwartet.
* 45.640 Texte mit genug Kontrast (116 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und 360 px), nirgends klebt Text
  am Rand (375 und 1280 px). 29 Generatoren ändern beim zweiten Lauf nichts.

**Was das Gate nicht sieht:** ob ein Test den Punkt wirklich nennt oder einer fehlt, ob ein Punkt in der richtigen Spalte steht, ob ein Urteil oder ein Ergebnis mit
Android richtig wiedergegeben ist, und ob eine Zahl im Fließtext zum richtigen Punkt gehört. Eigene Erfahrung erkennt es nur an den üblichen Wendungen. Dafür haben
wir jede Zeile der Zählung ein zweites Mal am Wortlaut gelesen und eine geändert: GameStar führt „zwei Zusatztasten" auf, schreibt aber nicht, dass sie hinten
sitzen. Bei den Rücktasten zählt GameStar deshalb nicht mit. Der Prüfer hat danach alle zehn Tests gegen alle zehn Punkte gelesen und fünf fehlende Einträge
gefunden: Gamereactor bei den Rücktasten, TechRadar bei „Liegt bequem in der Hand", TechRadar und Android Central bei den kleinen Tasten, Macwelt bei der Lage
der Tasten.

## Prüfer

Ein Prüfer in frischem Kontext, zwei Läufe am 23.12.2026.

**Erster Lauf: BLOCKIERT**, obwohl alle Gates grün waren. Er las jeden der zehn Tests selbst gegen alle zehn Punkte und fand fünf fehlende Einträge in vier Zeilen
(oben aufgezählt). Dazu zwei falsche Angaben in der Belegdatei (Gamereactor und die Rücktasten, das Handy von GamingTrend), eine falsche Zahl im Protokoll (fünf neue
Wege, nicht sechs) und zwei Zusagen, die das Gate nicht hielt: Eine erfundene Note ging durch, und von 22 erfundenen Sätzen über einen eigenen Test bemerkte es fünf.

**Übernommen:** alles, auch die neun Hinweise. Das Gate meldet jetzt erfundene Noten in Ziffern, einen falschen Hinweis auf ein gestelltes Gerät, den Hinweis an der
falschen Stelle und eine fehlende Erklärung des leeren Punkts. Dass es eigene Erfahrung nur an üblichen Wendungen erkennt, steht nun dabei. Die Nummer 3 der Zeichnung
sitzt am rechten Griff. Die fünf Nachträge haben wir vor der Übernahme noch einmal am Wortlaut geprüft.

**Zweiter Lauf: FREIGABE.** Zählung, Belegdatei und Seite stimmen überein, die drei seitdem geänderten Stellen auch. Der Prüfer setzte an allen sieben Stellen, an denen
alle Tests gemeint sind, fünf falsche Zahlen ein, alle 35 fielen auf.

## Offen

* Zum iPhone 17 sagt keiner der zehn Tests etwas, alle sind von Juli 2024 bis Januar 2025. Das steht auf der Seite.
* Kundenbewertungen haben wir nicht gelesen. Für den Nomad liegt kein Abzug von Amazon vor.
* 14 weitere Controller haben nur einen Kurzcheck. Wo es mindestens drei fremde Tests gibt, lohnt derselbe Aufbau.
* Der Knopf auf den Karten heißt weiter „Zum Kurzcheck", auch beim Nomad.

## Gelernt

* **Eine Zahl aus fremden Texten liest man zweimal.** Beim ersten Durchgang stand GameStar bei den Rücktasten, weil zwei belegbare Tasten nun einmal hinten sitzen.
  Geschrieben hat es das Magazin nicht.
* **Beim zweiten Lesen sucht man, was fehlt.** Alle fünf Fehler, die der Prüfer fand, waren Lücken, kein Eintrag stand zu viel da. Wer nur die Kürzel nachliest, die
  schon dastehen, findet sie nicht. Deshalb liest man jeden Test gegen alle Punkte, nicht nur jeden Punkt gegen seine Tests.
* **Eine Zahl, die an vielen Stellen steht, rechnet man oder bewacht sie.** Titel, Überschrift und der Link in der iPhone-Übersicht kommen aus den Daten. In den
  übrigen Texten steht die Zahl von Hand, auf der Seite selbst (Beschreibung, Antworten) und auf anderen Seiten. Kommt ein elfter Test dazu, nennt das Gate jede
  Stelle, die noch zehn sagt.

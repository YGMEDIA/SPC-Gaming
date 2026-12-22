# 2026-12-22 · Content · Handy-Kühler mit Messwerten statt Behauptungen

## Was

Der Kühler-Ratgeber und die Übersicht behaupteten Wirkung ohne Quelle: 5 bis 10 Grad weniger durch günstige Lüfter, „die
ersten 20 bis 30 Minuten laufen butterweich", „Peltier kühlt deutlich stärker". Jetzt stehen im Ratgeber die Ergebnisse
aus sechs Tests, mit Link zu jedem.

| Seite | Was neu ist |
|---|---|
| `blog/handy-kuehler-sinnvoll` | Neu geschrieben. Temperaturkurve aus Call of Duty: Mobile, Balken zur Leistung im Dauertest, vier weitere Tests als Karten, ein Selbsttest in drei Schritten, Nachteile mit Zahlen |
| `/zubehoer/handy-kuehler/` | Neuer Abschnitt „Was bringt ein Handy-Kühler?" mit drei Kacheln, drei Antworten in den Fragen neu |
| `controller/android/gamesir-x3-pro-review` | „Löst Überhitzungsprobleme" ist weg, ebenso „hält das Handy bei langen Sessions kühl" im Datenkern. Neuer Abschnitt zum eingebauten Kühler, sieben belegte Nachteile mehr, fünf Fragen |
| `produkte/gamesir-x3` | Messwerte aus drei Tests, zwei neue Fragen, Links zu den Tests |
| Trigger-Übersicht, AK77, Razer-Kühler | „deckt also die Kühlfrage gleich mit ab" und „gegen Überhitzung" sind weg, dafür gab es keine Messung. Beim Black Shark steht jetzt auch der Magnetaufkleber |
| Altmodell-Seiten | Ein nicht lieferbares Modell heißt nicht mehr „aktuell kaufbar" oder „Beste Alternative" |
| Kategorieseiten im Zubehör | Drei Karten füllen am Rechner jetzt die ganze Zeile |

**Die Kernaussage:** Ein Kühler lohnt sich, wenn das Handy beim Spielen heiß wird und dann ruckelt. Ruckelt nichts,
bringt er kaum mehr Bilder pro Sekunde.

**Umfang:** 21 Seiten mit geändertem Inhalt. Der Suchtext ist auf drei davon neu (Ratgeber, X3 Pro, X3), der Titel nur auf
dem Ratgeber. Zwei weitere Seiten im Zubehör ändern sich nur im Markup.

## Wie

* **Beleg:** `brain/03-research/raw/messwerte/2026-12-22-handy-kuehler.md`, je Test mit Werten, Lücken und dem, was nur
  aus dem Zusammenhang hervorgeht.
* **Zahlen an einer Stelle:** `scripts/messwerte.py` führt die Messwerte und baut daraus Kurve, Balken und Kacheln, als
  HTML und CSS ohne JavaScript. Unter der Kurve steht dieselbe Reihe als Tabelle. `messwerte.py --schreiben` setzt die
  Grafiken im Ratgeber neu, die Kacheln schreibt `gen_zubehoer_sections.py`.
* **Gate:** `verify.py` ruft `messwerte.befunde()` auf. Kurve, Tabelle und Balken müssen auf der fertigen Seite
  Zeichen für Zeichen so stehen, wie das Skript sie baut, bei den Kacheln stimmen Überschrift, Werte, Satz und Quelle.
  Jede Zahl in Ziffern zur Kühlwirkung braucht im selben Absatz einen Namen und gehört zu einem dort genannten Test. Dazu 22
  gesperrte Einzelsätze und eine Prüfung, ob die „Beste Alternative" auf den Altmodell-Seiten lieferbar ist.
* **Gegenprobe:** Das neue Gate auf dem Stand davor meldet 59 Fehler: 52 gesperrte Einzelsätze, vier zur Lieferbarkeit
  auf Altmodell-Seiten, drei aus `messwerte.py`.

## Warum so

**Warum sechs fremde Tests:** Wir haben keinen eigenen gemacht, das steht auch auf der Seite. Einer allein trägt nicht:
Die Kurve kommt von einem einzigen Handy.

**Warum „fast 60" ohne genaue Zahl:** Digital Trends nennt keine Einzelwerte zur Bildrate im Spiel. Eine 60 wäre
genauer, als es der Test hergibt.

**Warum zum X3 Pro keine Messreihe dasteht:** Mit und ohne Kühler haben wir zu ihm keine gefunden, nur zum Vorgänger. Das
steht dort so.

**Warum der X3 Pro fürs iPhone nicht empfohlen wird:** Zwei Tests zählen es auf, keiner schreibt, dass er es ausprobiert
hat. Das Listing nennt als Plattform nur Android, sagt in einem Stichpunkt aber „iPhone Controller". Der Datenkern bleibt
bei Android, und die Seite sagt das so.

## Verify

* `verify.py` grün: 129 Seiten, 0 Fehler, 0 Warnungen. Alle sieben CI-Gates grün, auch mit den Versionen der CI.
* 333 Gegenproben, 0 abweichend, 63 davon zu diesem Paket.
* 23 Generatoren ein zweites Mal gelaufen, kein Unterschied.
* 113 Seiten bei 320 und 360 Pixeln, keine zu breit. 36.925 Texte gemessen, keiner unter der Kontrastgrenze.

**Was das Gate nicht sieht,** steht vollständig oben in `scripts/messwerte.py`. Das Wichtigste: ob `WERTE` richtig
abgeschrieben ist, ob eine Zahl im Satz das Richtige bedeutet, Zahlwörter („zehn Grad"), Titel, Suchtext und Schema.

## Prüfer

Ein Prüfer in frischem Kontext hat alle sechs Tests geöffnet und die Messwerte verglichen. Keiner war falsch
abgeschrieben. Trotzdem hat er im ersten Durchgang blockiert, mit neun Funden. Die wichtigsten:

* **Vorspann und Suchtext:** Das Ergebnis eines Tests stand dort so, als hätten es alle sechs gefunden.
* **X3 Pro:** „Im Listing steht das iPhone nicht" war falsch, ein Stichpunkt nennt es. Und eine Rezension nannte nicht
  die Tasten laut, sondern ein „es", das sie nicht erklärt.
* **Notebookcheck:** Es fehlte, dass Asus das Testgerät gestellt hat.
* **Gate:** „laut" und „nennt" gingen als Name einer Quelle durch, Bereiche mit Bindestrich („50-70") blieben ungeprüft.
* **Dieses Protokoll** behauptete an mehreren Stellen mehr, als geprüft war.

Seine Texte und sein Patch sind wörtlich übernommen, die Empfehlungen auch. Nachprüfung des neuen Stands: **Freigabe**.
Nicht prüfbar waren Android Authority, GameRevolution, Amazon und Werte, die bei Garumax und Macwelt nur in Bildern
stehen.

## Offen

* Lüfter gegen Peltier am selben Handy: keinen Test gefunden. Der Ratgeber sagt das.
* Zwei Quellen zum X3 und X3 Pro lehnen automatische Abrufe ab (Android Authority, GameRevolution).

## Gelernt

* **Eine Zahl braucht einen Namen.** „5 bis 10 Grad" klang gemessen und war es nicht. Seit es die Regel gibt, dass
  neben jeder Zahl steht, wer gemessen hat, fällt so ein Satz auf.
* **Kühler heißt nicht schneller.** Der auffälligste Wert (zehn Grad weniger) kam aus einem Spiel, in dem sich die
  Bildrate kaum änderte. Beide Zahlen gehören nebeneinander.
* **Beim Nachschlagen auch die Kritik mitnehmen.** Zum X3 Pro nannten der Abzug und ein Test mehrere Mängel, auf
  unserer Seite stand keiner davon.

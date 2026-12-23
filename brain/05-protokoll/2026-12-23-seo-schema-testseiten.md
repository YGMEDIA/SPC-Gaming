# 2026-12-23 · SEO · Das Schema der Testseiten sagt, was auf der Seite steht

## Was

Im Schema, also in den Angaben für Suchmaschinen, war bei den 13 Testseiten einiges falsch oder leer:

| Befund | Seiten |
|---|---|
| eine Note von „smartphone-controller.com", es war die Zahl von Amazon | 9 |
| kein Preis und keine Verfügbarkeit | 6 |
| keine Beschreibung | 11 |
| kein Bild | 1 |

Jetzt steht auf allen 13 dasselbe Muster: Name, Marke, Bild, Preis, Verfügbarkeit, die Direkt-Antwort, wer getestet hat, dazu die Vor- und Nachteile von der Seite.
Google kann Vor- und Nachteile bei redaktionellen Tests direkt in der Suche zeigen, auch auf Deutsch
([Anleitung zu Produkt-Snippets](https://developers.google.com/search/docs/appearance/structured-data/product-snippet), gelesen am 23.12.2026).

## Wie

* `scripts/testschema.py` baut und prüft es, `scripts/sync_testschema.py` setzt es. Beide lesen den Datenkern und die Seite, im Skript steht kein Wert von Hand.
* Es läuft in `nachziehen.py` mit. Die Ausnahme in P-17 (Note von Hand nachtragen) entfällt.
* **Gate §A4:** `review` steht nur auf Testseiten, ohne Note, mit dem Namen aus „Getestet von …". Vor- und Nachteile werden aus der fertigen Seite ein zweites Mal
  gelesen, auf einem anderen Weg als beim Bauen. Eine Rezension an anderer Stelle im JSON-LD ist auf jeder Seite ein Fehler. Mikrodaten liest das Gate nicht.
* Acht Gedankenstriche auf vier Testseiten sind raus (§D), zwei davon standen in Sätzen, die jetzt im Schema stehen.

## Warum so

* **Keine Note:** Neun Seiten zeigen nur die Sterne von Amazon. Eine Zahl, die andere vergeben haben, ist nicht unser Urteil. Googles Beispiel für Vor- und
  Nachteile kommt ohne Note aus. Vier Seiten zeigen eine eigene Note von 10. Auch sie bleibt draußen, denn §A4 lässt keine 10er-Skala zu.
* **Kein `review` unter `/produkte/`:** Diese Geräte haben wir nicht getestet.
* **Ein eigenes Skript:** `sync_product_values.py` tauscht einen Wert, der genau einmal dasteht. Fehlt er oder steht er zweimal da, lässt es die Seite, wie sie ist.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 30 neue Gegenproben, alle wie erwartet: Falsche Angaben im Schema fallen auf, und nach einer Preiswelle stehen Preis, Sterne und Bestand von selbst richtig da.
  Eine fand vorher einen Fehler: Auskommentierte Punkte landeten im Schema. Acht gehen auf den Prüfer zurück und wären auf dem Stand davor rot.
* 21 Gegenproben zu `nachziehen.py`, dazu `links_batterie.py` (129 Fälle) und `besten_batterie.py` (37 Fälle), keine weicht ab. Die beiden Batterien liefen vor den
  Änderungen aus der Prüfung.

## Prüfer

Der Prüfer des Pakets davor, ein Lauf am 23.12.2026: **BLOCKIERT, mit fertigem Ersatz.** Die 13 Seiten stimmten. Er verglich Schema, Seite und Datenkern an 433 Stellen und
las alle 13 selbst, ohne Abweichung. Das Gate hielt aber weniger, als es zusagte:

* Eine Note unter `review` fiel nicht auf, wenn das Skript eine `id` trug, wenn die Rezension an einer App hing oder wenn sie für sich allein stand.
* Ein Zeilenumbruch in einem Punkt klebte zwei Wörter zusammen.
* Eine zweite Liste mit Vorteilen, die zu einem anderen Gerät gehört, wäre als unser Vorteil im Schema gelandet.

Sein Ersatz für das Gate ist unverändert übernommen, damit war das Paket ohne weitere Runde frei. Aus seinen Hinweisen: `audit_prosa.py` nennt jetzt die Zeile im Text statt der
im Schema. Ein unlesbarer Preis und ein fehlender Bestand werden mit Seite und Grund gemeldet.

**Zwei Fehlalarme sind bekannt:** Eine zweite CSS-Klasse an einem Punkt und zwei Tester in der Zeile „Getestet von …" machen das Gate rot, obwohl die Seite stimmt.

## Offen

* **Die Sterne von Amazon im Schema (braucht Yasin):** Google schreibt in den
  [Richtlinien zu Rezensions-Snippets](https://developers.google.com/search/docs/appearance/structured-data/review-snippet), man solle keine Bewertungen anderer
  Websites übernehmen. Unsere 42 Produktseiten tragen sie unter `aggregateRating`. Stehen lassen riskiert eine Maßnahme von Google, herausnehmen kostet mögliche
  Sterne in der Suche. Empfehlung: herausnehmen. Auf der Seite selbst bleiben sie, dort steht „bei Amazon" dabei.
* **Eine Rezension ohne Note und ohne Datum:** Googles Seite zu Rezensions-Snippets führt die Note als Pflichtangabe. Fehlen darf sie laut derselben Seite, wenn Autor
  und Datum dastehen, und unsere Testseiten nennen kein Datum. Googles Beispiel für Vor- und Nachteile hat beides nicht. **Nachtrag vom selben Tag, nach dem
  Deploy:** Googles Testwerkzeug nimmt es an. G8 Plus, G8 Galileo und Turtle Beach Atom haben je fünf gültige Elemente und keinen Fehler, vorher waren es fünf, vier und vier.
  Beim G8 Plus stehen der Tester und alle elf Punkte in den erkannten Werten.
* **Ob Google die Vor- und Nachteile zeigt,** entscheidet Google.

## Gelernt

* **Ein Gate, das nur fragt, ob eine Zahl auf der Seite steht, fragt nicht, wem sie gehört.** Die 4,1 stand sichtbar da, also war alles grün.
* **Wer nur austauscht, was da ist, meldet nicht, was fehlt.** Sechs Seiten ohne Preis im Schema fielen erst auf, als das Schema neu gebaut wurde.

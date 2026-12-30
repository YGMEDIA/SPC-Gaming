# 2026-12-30 · SEO · Keine Sterne von Amazon mehr in den Daten für Google

## Was

Im Schema, also in den Angaben für Suchmaschinen, standen auf allen 42 Produktseiten die Sterne von Amazon unter `aggregateRating`. Sie sind weg. Auf den Seiten selbst
stehen sie weiter, auf jeder mindestens einmal mit „Amazon" daneben. In der Tabelle der 13 Testseiten heißt die Zeile jetzt „Amazon-Bewertung" statt „Bewertung".

## Wie

* `gen_pages.py` (29 Seiten unter `/produkte/`) und `testschema.py` (13 Testseiten) schreiben sie nicht mehr. `sync_product_values.py` gleicht sie nicht mehr ab.
* **Gate §A4, jetzt andersherum:** `verify.py` verlangte bisher die richtige Skala, `testschema.py` verbietet die Sterne jetzt auf jeder Seite, im JSON-LD und in Mikrodaten.
* An jedem Product muss `offers` oder `review` stehen. Beides zusammen haben die 13 Testseiten, die 29 anderen haben `offers`.

## Warum so

* **Googles Regel:** In den [Richtlinien zu Rezensions-Snippets](https://developers.google.com/search/docs/appearance/structured-data/review-snippet) steht, man solle keine Bewertungen anderer Websites
  übernehmen. Unsere Zahlen sind alle von Amazon.
* **Der Preis dafür:** Unter unseren Treffern können keine Sterne mehr erscheinen. Bei einem Verstoß kann Google einer Seite aber alle erweiterten Treffer streichen, also auch Preis und Verfügbarkeit.
* **Yasins Ja:** Die Frage lag seit dem 23.12. bei ihm, mit der Empfehlung, sie herauszunehmen. Antwort am 30.12.: „mach bitte alles selber".

## Verify

* `testschema.py` meldete vor dem Umbau 55 Stellen (42 Seiten, 13 davon doppelt, weil auch das Gebaute nicht mehr passte), danach keine.
* Fünf neue Fälle in der Falltabelle: Sterne am Product, leer am Product, als eigener Block, als Mikrodaten, und sichtbare Sterne im Text, die erlaubt bleiben.
* `verify.py`: 134 Seiten, 284 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Alle Prüfungen aus `deploy.yml` sind grün.
* **Googles Testwerkzeug,** Schema des G8 Galileo als Code eingegeben, bevor es online ging: vier gültige Elemente (Produkt-Snippets, Händlereinträge, Navigationspfade, Rezensions-Snippets), kein Fehler. Unsere
  eigene Rezension ohne Note bleibt also gültig.

* **Prüflauf in frischem Kontext:** Freigabe. Alle 134 Seiten alt gegen neu verglichen, geändert waren genau die 42. Aus den neun Hinweisen kamen dazu: Das Gate findet Schema-Blöcke jetzt
  auch mit weiteren Angaben im Tag, Sterne in RDFa und in kaputtem JSON, und es bricht nicht mehr ab, wenn ein Block mit einer Liste beginnt.

## Gelernt

* **Ein Gate kann eine falsche Sache richtig machen.** Es prüfte Skala und Anzahl, aber nie, ob die Zahl überhaupt dorthin gehört. Dieselbe Lehre wie am 23.12. bei der Note unter `review`.

## Offen

* Der Bericht „Rezensions-Snippets" in der Search Console wird kleiner, das ist gewollt (`gsc-loop.md`, Checkliste).

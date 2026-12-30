# 2026-12-30 · Content · Der abxylute M4 passt nicht an faltbare Handys, das steht jetzt am Knopf

## Was

Das Angebot zum abxylute M4 schließt faltbare Handys aus. Unsere Produktseite sagte das im Text, an den Kaufknöpfen stand es nicht. Jetzt steht „Nicht für: faltbare Handys" auf jeder Produktkarte, im
Kopf der Produktseite und auf beiden Kaufkarten in den Artikeln.

**EasySMX M15:** Das Angebot beantwortet die Frage, welche Handys nicht passen. In unserem Abzug ist sie zugeklappt. Die Produktseite sagt das jetzt und rät, dort nachzusehen.

## Wie

* `products.json`: Der M4 hat das Merkmal „Nicht für". Alles Weitere kommt aus den Generatoren.
* `gen_finder.py`: Schließt ein Angebot nur eins aus, steht dort nicht mehr „zum Beispiel".
* Beleg: `03-research/raw/amazon/2026-12-22-kaufkarten-belege.md`, Zeilen zum M4.

## Warum so

* **Ein Ausschluss gehört an den Knopf (P-24).** Beim abxylute S8 haben wir das am selben Tag gelernt. Der M4 war der zweite Fall.
* **Die übrigen Angebote:** Alle Abzüge sind nach „nicht kompatibel", „nicht geeignet" und „nicht empfohlen" durchgesehen. Sonst fehlt kein Ausschluss.

## Verify

* Die Regel vom S8 schlug bei beiden Kaufkarten des M4 von selbst an, bis der Satz dort stand.

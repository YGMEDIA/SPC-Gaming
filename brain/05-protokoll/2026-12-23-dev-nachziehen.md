# 2026-12-23 · Dev · Alle Seiten nachziehen, ein Befehl statt 26

## Was

`python3 scripts/nachziehen.py` lässt die 26 Skripte laufen, die nach einer Änderung an `products.json` oder am Datenstand dran sind, in der richtigen Reihenfolge.
Das dauert zwei bis vier Sekunden.

Bisher stand die Reihenfolge an fünf Stellen, und jede war unvollständig:

| Stelle | Skripte |
|---|---|
| Verfassung §D | 2 von 26 |
| `04-loops/preis-loop.md` | 5 von 26 |
| P-17 | 8 von 26 |
| `scripts/links_batterie.py` | 12 von 26 |
| `scripts/besten_batterie.py` | 21 von 26 |

Wer sich an eine davon hielt, ließ Seiten auf dem alten Preis stehen. `verify.py` meldet das zwar, nennt dann aber jedes Skript einzeln.

## Wie

* Die Reihenfolge steht nur noch in `nachziehen.py`. `besten_batterie.py` und `links_batterie.py` rufen es auf, der preis-loop, P-17 und die Verfassung verweisen darauf.
* **Die Übersichten kommen vor den Produktseiten,** weil `hublinks.py` aus ihren Karten liest, wo ein Gerät steht. Andersherum fehlte einem neuen Gerät nach dem ersten
  Lauf der Link auf seine Übersicht.
* **Der Seitenkopf läuft mit** (`sync_header.py`): Er nennt den Datenstand, und der ändert sich mit jeder Preiswelle.
* **Gate §A1:** Jedes Skript `gen_…`, `sync_…` oder `bump_…` steht dort in der Reihenfolge oder mit Grund bei den Ausnahmen. Sonst wird `verify.py` rot.
* Meldet ein Skript etwas, laufen die anderen weiter. Am Ende steht, was offen ist.
* **Sieben Fälle in `links_batterie.py` repariert.** Fünf richtige Änderungen wurden rot, weil ihr Einschub vor `</main>` stand, wo auf einer Testseite seit der Kaufbox nichts mehr
  stehen darf (P-26). Eine sechste griff nicht mehr, ihre Zeile baut seit heute `kaufbox.py`. Ein falscher Fall wurde aus einem fremden Grund rot: Er bog einen Link im
  Seitenkopf um statt im Block.
* Nebenbei zwei Texte: Im Tablet-Artikel stand „lospielen". Der Finder-Kasten auf der Startseite versprach die Top 3 „mit Begründung", der Finder zeigt aber Karten mit
  Bewertung und Preis. Jetzt steht dort das.

## Warum so

**Warum es nicht beim ersten Fehler abbricht:** So war es zuerst. In der Probe „Backbone One ausverkauft" meldete ein Skript mitten in der Reihe eine Stelle, die ein
Mensch entscheiden muss. Danach lief nichts mehr. Wie viel das ausmacht, zeigt die Welle mit vier Geräten unter „Offen": Bricht der Lauf bei der ersten Meldung ab,
zählt `verify.py` 550 Fehler. Läuft der Rest weiter, sind es 165, und nach `preiswelle.py` und dem zweiten Lauf 49.

**Was ein Mensch entscheiden muss:** Ein ausverkauftes Gerät, das ein Artikel mit Begründung empfiehlt, tauscht kein Skript aus. Es wird gemeldet.

## Verify

* `verify.py`: 133 Seiten, 279 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 21 neue Gegenproben, alle wie erwartet: Am unveränderten Stand ändert der Lauf nichts, nach einem neuen Preis ändert der zweite Lauf nichts mehr, und geht ein
  Skript kaputt, wird es genannt und der Rest läuft. Vier davon stammen aus der ersten Prüfung und wären auf dem Stand davor rot.
* `besten_batterie.py` und `links_batterie.py` rufen jetzt `nachziehen.py` auf: 37 und 129 Fälle, keiner falsch.

**Was das Gate nicht sieht:** ob ein Skript etwas liest, das erst ein späteres schreibt. Das zeigt ein zweiter Lauf, er darf nichts mehr ändern. Auch falsche Argumente
(`gen_pages.py` ohne `--regen`), Skripte mit anderem Namen und Skripte in einem Unterordner sieht es nicht.

## Prüfer

Ein Prüfer in frischem Kontext, zwei Läufe am 23.12.2026.

**Erster Lauf: BLOCKIERT**, obwohl alle Gates grün waren. Er fuhr 336 Fälle, für jedes der 42 Geräte acht Änderungen. Drei Funde:

* Der Seitenkopf lief nicht mit. Nach einem neuen Datenstand stand auf 117 Seiten noch der alte.
* Wechselte ein Gerät die Plattform, brauchte es bei 15 von 42 einen zweiten Lauf, bis jede Seite stimmte. Jetzt kommen die Übersichten zuerst.
* Fünf Aussagen in Protokoll und Vault stimmten nicht, darunter die, die Reihenfolge stehe nur noch an einer Stelle. Die Verfassung nannte noch zwei Skripte.

**Zweiter Lauf: FREIGABE.** Er zählte die Tabelle oben und die Zahlen der Preiswelle nach und ließ die neun angefassten Batteriefälle einzeln laufen. Python 3.12 und beide
Batterien im Ganzen hat er nicht geprüft, die liefen bei mir.

## Offen

* **Was nach einer Preisänderung von Hand bleibt,** hängt vom Gerät ab. In der Kopie gemessen, mit `nachziehen.py`, `preiswelle.py` und noch einmal `nachziehen.py`:
  * Nur der abxylute S8 wird billiger: keine Meldung mehr.
  * Der GameSir G8 Galileo bekommt einen neuen Preis und eine neue Bewertung: 24 Meldungen.
  * GameSir X5 Lite, Razer Kishi V3, Backbone One (2. Gen) und GameSir G8 Plus bekommen neue Preise, drei davon auch neue Bewertungen: 49 Meldungen.
  Übrig sind vor allem Differenzen, Überschriften mit Preis, Titel und Beschreibungen. `preiswelle.py` könnte mehr davon übernehmen.

## Gelernt

* **Eine Liste an fünf Stellen ist fünfmal falsch.** Kam ein neues Skript dazu, zog höchstens ein Teil der Listen nach. `sync_kaufbox.py` stand am Ende in zwei von fünf.
* **Rot allein beweist nichts.** Ein Fall zählt erst, wenn die Meldung zu seinem Namen passt.
* **Ein Werkzeug probt man an dem Fall, der wehtut.** Der Preis allein lief sofort durch. Erst das ausverkaufte Gerät zeigte, dass der Abbruch die Seite halb fertig ließ.

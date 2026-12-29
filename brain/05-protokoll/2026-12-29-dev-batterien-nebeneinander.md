# 2026-12-29 · Dev · Die drei Batterien prüfen sechs Fälle zugleich

## Was

`links_batterie.py`, `finder_batterie.py` und `besten_batterie.py` bauen zusammen 279 Fehler und erlaubte Änderungen ein und sehen nach, ob `verify.py` richtig urteilt. Bisher kam
ein Fall nach dem anderen dran.

| | vorher | jetzt |
|---|---|---|
| Fälle gleichzeitig | 1 | 6 |
| Ein Fall im Schnitt | rund 21 Sekunden | rund 5 Sekunden |
| Alle 279 Fälle | rund anderthalb Stunden, hochgerechnet | 24 Minuten, gemessen |
| Im Ordner weiterarbeiten | ging nicht, jeder Fall kopierte den Stand von eben | geht, alle Fälle kopieren denselben Abzug |

## Wie

* `scripts/batterie.py` (neu) macht am Anfang einen Abzug des Ordners, gibt jedem Fall seine eigene Kopie davon und lässt so viele zugleich laufen, wie der Rechner halbe Kerne
  hat. Die Zeilen kommen in der Reihenfolge der Tabelle heraus.
* Die Fälle laufen mit niedriger Priorität. Wer am Rechner arbeitet, hat Vorrang.
* Zuerst läuft die Nullprobe allein. Ist die unveränderte Kopie rot, endet der Lauf, wie bisher.
* Die Tabellen mit den Fällen sind unverändert.

## Verify

* **Der Verteiler** an künstlichen Fällen: Reihenfolge, eigene und frische Kopie je Fall, ein abstürzender Fall zählt als falsch, rote Nullprobe beendet den Lauf.
* **Mit einem `verify.py`, das immer grün sagt,** melden `finder_batterie.py` und `besten_batterie.py` alle 85 und alle 25 Fälle, die rot werden müssten, und keinen anderen. Mit
  einem, das immer rot sagt, brechen alle drei nach der Nullprobe ab.
* **Mit dem echten `verify.py`:** alle 279 Fälle richtig beurteilt. Links 129 Fälle in 11:42 Minuten, Finder 113 in 9:04, Bestenlisten 37 in 3:29. Zeitweise lief ein Prüfer mit,
  allein am Rechner geht es eher schneller.

## Gelernt

* **Gleichzeitig heißt auch: Der Rechner ist voll.** Während der Prüfer elf Läufe hatte und ich sechs, lag die Last bei 50 auf zwölf Kernen. Seitdem die niedrige Priorität.

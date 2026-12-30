# 2026-12-30 · Content · Der Tag zur PS5-Zeile, „iPhone ab 15" in den Duellen und beim Backbone Pro

## Was

* **Tag auf der Produktseite:** Die Zeile „PS5 am Handy?" endet auf allen 18 Seiten mit „Nach Belegen gesucht haben wir zuletzt am 23. Dezember 2026.", bei sechs Controllern am 30. Dezember.
* **Plattformen im Duell:** Dort steht jetzt dasselbe wie auf der Produktkarte, also „iPhone ab 15", wenn der Stecker USB-C ist, und „kleine Tablets" statt „Tablet". Der Haken steht nur noch bei dem, der alles
  kann, was der andere kann, und noch etwas. Geht der Sieger mit einem iPhone nicht, mit dem der Verlierer geht, sagt es die Gegenrede. Das betrifft heute kein Duell.
* **Backbone Pro:** Seine Seite versprach jedes iPhone, weil er Bluetooth kann. Der USB-C-Stecker sitzt aber fest im Griff, und das Angebot nennt nur das iPhone 15 und neuere. Jetzt steht auf der Produktseite,
  auf allen Karten und im Duell „iPhone ab 15". Als ähnliche Modelle stehen dort jetzt drei, die auch per USB-C ans iPhone passen. Auf der Markenseite ist der Satz weg, mit Bluetooth gebe es beim Pro einen
  zweiten Weg. Zwölf Seiten haben sich geändert.
* **Pflichtsatz:** Die Prüfung liegt in `scripts/pflichtsatz.py` und liest jede CSS-Regel, die den Satz, seinen Absatz, den Kasten oder den Footer treffen kann, auch im `<style>` einer Seite.

## Warum so

* §A6 verlangt den Tag für alles, was sich ändern kann. „Nach Belegen gesucht" und nicht „nachgesehen": Was der Händler sagt, stammt aus den Abzügen vom Juli.
* Der Tag je Controller steht in der Belegdatei, am Ende der Zeile. Ohne Angabe gilt der Tag aus ihrem Kopf.
* Ob der Backbone Pro ein älteres iPhone wenigstens per Bluetooth annimmt, ist nicht belegt. Weder das Angebot noch die Liste im Apple Store nennt eins, und keiner von vier gelesenen Tests hat es ausprobiert.
  Fundstellen: `../03-research/raw/messwerte/2026-12-29-iphone.md`, „Backbone Pro und iPhones mit Lightning".

## Verify

* **Gate §A6:** `remoteplay.py` hält den Tag auf der fertigen Seite gegen die Belegdatei.
* **Gate §A5:** Das Feld `iPhone` ist an die ASIN gebunden. Steckt ein Controller per USB-C am Handy, muss die Produktkarte „iPhone ab 15" sagen.
* **Gate §C2:** `pflichtsatz.py`. Erlaubt ist genau, was in `AUSSEHEN` steht, im Zweifel gilt eine Regel als Treffer. Was es nicht sieht, steht oben im Skript.
* 68 Proben: 54 eingebaute Fehler werden gemeldet, 14 richtige Stände nicht. Haken und iPhone-Satz sind über alle 756 Fälle aus zwei unserer Controller nachgerechnet.
* 31 Regeln, die den Satz verstecken sollen: 28 meldet `pflichtsatz.py`, zwei mit falschem Hintergrund meldet §A7, ein Klassenname mit Backslash bleibt unentdeckt. Von 24 normalen Regeln werden fünf zu
  Unrecht gemeldet, zum Beispiel ein Footer, der im Druck fehlt. Keine davon steht heute im CSS.
* Vier Fälle sind dauerhaft in `links_batterie.py`.
* `verify.py`: 134 Seiten, 284 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen.

## Gelernt

* **Bluetooth heißt nicht „jedes iPhone".** Sitzt ein Stecker fest im Griff, entscheidet er. Beim EasySMX M15 stand das seit dem 22. Dezember im Datenkern, beim Backbone Pro nicht, und kein Gate hat gefragt.
* **Aufgefallen ist es erst, als ein Satz es aussprach.** „Mit einem iPhone 14 oder älter geht der Kishi V3 Pro nicht, der Backbone Pro per Bluetooth schon" war aus zwei Feldern abgeleitet und stand nur im Entwurf.
  Auch ein abgeleiteter Satz gehört vor dem Veröffentlichen gegen das Angebot gelesen.
* **Bei CSS vom Element aus prüfen, nicht vom Namen der Klasse.** Zwei Fassungen suchten Regeln mit `foot-affiliate`. `.site-footer strong { display: none }` hätte den Satz auf 118 Seiten versteckt, und das Gate wäre
  grün geblieben.

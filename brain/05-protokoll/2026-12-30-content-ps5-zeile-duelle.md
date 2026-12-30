# 2026-12-30 · Content · „PS5 am Handy" in allen sieben Duellen

## Was

Jede Vergleichstabelle unter `/vergleich/<a>-vs-<b>/` hat eine Zeile „PS5 am Handy": je Handy ein Zeichen und dahinter, wer es sagt, mit Link zur Übersicht im PS5-Artikel. Beispiel
Backbone One gegen G8 Galileo: Am iPhone gehen laut Tests beide, unter Android nur der G8 Galileo, und der im PS-Modus. Dieses Duell hat dazu einen Absatz „Und für die PS5?".

Auf der Testseite des G8 Galileo steht eine neue Frage: „Geht der GameSir G8 Galileo mit der PS5?".

## Wie

* `remoteplay.duell()` schreibt die Zelle aus `WISSEN`, `gen_vergleich.py` setzt sie in die Tabelle. Ist zu beiden Controllern nichts belegt, fällt die Zeile weg.
* **Vorbehalte** aus der Notiz stehen in der Zelle in Klammern, zum Beispiel „(gespielt am Android-Tablet)" beim G8 Plus. Die Rezension dazu kam vom Tablet, das sagen jetzt auch die Übersicht im
  Artikel und die Produktseite. Jedes Stück einer Notiz steht in `VORBEHALT` oder in `OHNE_ZEILE`, ein neues fällt also auf.
* **Backbone Pro und Mars Gaming MGPXPRO:** Der Händler wirbt mit Remote Play von der Konsole, die PlayStation nennt er nicht. Das steht jetzt in der Notiz, und `remoteplay.py` hält sie gegen die
  Belegzeile.
* `remoteplay.nachteil()` ergänzt „Was gegen den Sieger spricht", je Handy ein Stück, an dem der Verlierer besser dasteht. Das trifft heute ein Duell, den Kishi V3 Pro gegen den Backbone Pro. Sagt nur der
  Händler etwas, steht dort „kennen wir dazu keinen Test".
* **Unter der Tabelle steht der Tag**, an dem wir die Tests gelesen haben (`GELESEN`), wie es §A6 für alles verlangt, was sich ändern kann.

## Warum so

* Die Duelle liest, wer sich zwischen zwei Geräten entscheidet. Ob die PS5 mitmacht, unterscheidet die Paare, stand dort aber nirgends.
* Kein grünes Feld für den Besseren: Die Zeichen stehen schon am Handy, und „nur mit Umweg" ist kein Vorteil.
* Die Gegenrede zählt nicht Handys, sondern vergleicht jedes für sich. Beim Zählen blieb still, wenn der eine am iPhone besser ist und der andere unter Android.

## Verify

* **Gate §A6:** `remoteplay.duell_fehler()` liest Zeile und Gegenrede von der fertigen Seite und hält sie gegen `WISSEN`, ohne die Funktionen, die sie schreiben. In der Gegenrede zählt der ganze
  Satz, nicht nur die Stelle mit dem Namen.
* 53 Proben: 45 eingebaute Fehler werden gemeldet, acht richtige Stände nicht. Dazu alle 378 Paare unserer Controller, jeder einmal als Sieger: keine Meldung.
* `verify.py`: 134 Seiten, 284 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen.

## Gelernt

* **Ein Gate, das nur ein Wort sucht, prüft den Satz nicht.** Die erste Fassung suchte in der Gegenrede „Remote Play". Fünf Fehler im Prüflauf (Namen vertauscht, Handys vertauscht, falscher Tester, „nicht" wird
  zu „mit Umweg", ein Handy dazu) blieben grün. Jetzt wird je Controller gelesen, was dasteht.
* **Auch ein Händler wird nur mit dem zitiert, was er schreibt.** Der Prüflauf fand „mit dem Backbone Pro nur laut Händler". Im Angebot steht Remote Play von der Konsole, die PlayStation nennt dort
  nur eine Rezension.
* **„(2. Gen)" ist kein Satzende.** Der Satzteiler in `remoteplay.py` schnitt dort ab und fand dann im Rest keine Quelle.
* **Eine Regel gilt auch für eine Tabellenzeile.** Der Tag fehlte in den Duellen, der Prüflauf fand es in der dritten Runde. Auf den Produktseiten fehlt er bei „PS5 am Handy?" noch (LOOP-STATE).

## Offen

* **Der Tag fehlt auf 17 Produkt- und Testseiten** in der Zeile „PS5 am Handy?". Dort führt bisher nur der Link zum Artikel, der ihn nennt.
* **In den Duellen steht bei „Plattformen" nur „iPhone"**, auch wenn ein Controller erst ab iPhone 15 passt.
* Der Absatz im Duell und die Antwort auf der Testseite sind von Hand. Das Gate prüft dort nur, dass eine Quelle genannt ist (Liste „Was das nicht sieht" in `remoteplay.py`).

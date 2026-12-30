# 2026-12-30 · Design · Kaufknöpfe auf `/vergleich/` und `/black-friday/`

## Was

Auf beiden Seiten stand kein einziger Kaufknopf.

* **`/vergleich/`:** Unter jedem der sieben Duelle steht der Knopf des Siegers, zum Beispiel „G8 Galileo für 68 € kaufen", darüber, an welche Handys er passt.
* **`/black-friday/`:** Aus der Tabelle mit sieben Zeilen Text ist eine Liste mit 13 Geräten geworden, die zehn aus unserer Bestenliste und drei Teile Zubehör. Jede Zeile zeigt Foto, Regulärpreis,
  Deal-Schwelle auf einem grünen Preisschild und den Knopf „Preis prüfen". Der Backbone Pro ist nicht lieferbar, er behält seine Schwelle und bekommt keinen Knopf.

| Seite | Kaufknöpfe vorher | jetzt | Wörter vor dem ersten |
|---|---|---|---|
| `/vergleich/` | 0 | 7 | 133 |
| `/black-friday/` | 0 | 12 | 135 |

## Wie

* `duelle._paar()` setzt Karte und Knopf in einen gemeinsamen Rahmen. Der Knopf steht unter der Karte, weil sie selbst ein Link ist.
* `scripts/sync_deals.py` ist neu. Es nimmt die Reihenfolge aus `gen_bestenliste.py` und die Preise aus `products.json` und rechnet jede Schwelle: 20 Prozent unter dem Regulärpreis, auf ganze Euro
  gerundet. `nachziehen.py` ruft es auf.
* Der Text auf `/black-friday/` spricht von der Liste statt von der Tabelle. Dass hier keine laufenden Angebote stehen, sagt er jetzt vor der Liste.

## Warum so

* **Der Knopf gehört dem Sieger.** Wer das Urteil gelesen hat, soll das empfohlene Gerät nicht erst suchen müssen. Den Verlierer kaufen kann man auf der Seite des Duells.
* **„Preis prüfen" statt „Kaufen".** Die Seite sagt, ab wann ein Angebot gut ist. Der nächste Schritt ist der Blick auf den Preis von heute, und den kennen wir nicht.
* **Ein Skript statt einer Tabelle von Hand.** Am 06.10.2026 waren sechs von sieben Schwellen falsch, weil den Regulärpreis ein Skript nachzog und die Schwelle niemand.

## Verify

* **Gate §A5:** `verify.py` liest die Regel aus dem Text der Seite und rechnet jede Zeile nach. Dazu Name, Sterne, Preis, ASIN, Foto, Knopf und die Handys. Ein Knopf steht nur bei Geräten, die wir
  empfehlen.
* **Gate P-24:** Jedes Duell auf `/vergleich/` führt zur ASIN des Siegers. Der Text am Knopf muss Wort für Wort stimmen.
* **Gegentest:** 18 Fälle in `links_batterie.py`, neun davon ändern ein Skript und lassen die Seite neu schreiben. 17 werden rot, und zwar an der Regel, für die sie gedacht sind. Der 18. muss grün
  bleiben: ein Gerät, das es nur noch gebraucht gibt.
* **Zweite Runde nach dem Prüfer:** „Nur gebraucht" hätte das Gate dauerhaft rot gemacht. „iPhone" statt „iPhone ab 15" wäre durchgegangen, weil es nur nach dem Wort sah. Bei stark vergrößerter Schrift
  lagen Preisschild und Knopf übereinander. Kennt der Datenkern nur einen ungefähren Preis, fehlt das Gerät jetzt in der Liste, statt dass das Skript abbricht.
* Angesehen bei 320, 375 und 1280 px. Bei 320 px lagen Preisschild und Knopf zuerst übereinander. Nebeneinander stehen Name, Preis und Knopf erst ab 800 px, weil sie mit großer Schrift darunter nicht
  passen.

## Gelernt

* **Eine Seite, die rechnet, was sich lohnt, braucht den Weg zum Preis.** Die Tabelle nannte die Schwelle, und dann endete die Seite.
* **„Enthält das Wort" ist keine Prüfung.** Ein halber Satz kann das Gegenteil sagen. Wo der Text feststeht, wird er ganz verglichen.

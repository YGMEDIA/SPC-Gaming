# 2026-12-30 · Dev · Die Sitemap nennt den Tag, an dem sich eine Seite geändert hat

## Was

In `sitemap.xml` steht zu jeder Seite, wann sie zuletzt geändert wurde (`lastmod`). Google entscheidet damit, was es neu liest, aber nur, solange der Tag verlässlich stimmt. Bis heute trug ihn
jemand von Hand ein: 103 von 116 Seiten standen auf dem 23.12., 43 davon zu Unrecht. Darunter waren `/produkte/`, die Trigger-Seite und beide Produktseiten von heute.

* Die 43 Seiten haben jetzt den Tag ihrer letzten Textänderung, aus der Git-Historie gerechnet: zwei den 29.12., 41 den 30.12.
* Der Prüfer fand eine 44.: `/datenschutz/` stand auf dem 06.10., der Text ist vom 21.12.
* `scripts/sync_lastmod.py` trägt den Tag ab jetzt selbst ein.

## Wie

* Verglichen wird der lesbare Text in `<main>` mit dem letzten Commit. Ab einem Prozent der Wörter, mindestens fünf, gilt die Seite als geändert. Ein neuer Preis im JSON-LD zählt immer.
* `nachziehen.py` ruft das Skript zuletzt auf, es braucht den fertigen Text.
* Ohne Git oder ohne ersten Commit tut es nichts, also auch nicht in einer Kopie und nicht auf der Festplatte.

## Warum so

* **Nicht jede Änderung zählt.** Fußzeile, Kopfzeile, Klassen und Bilder lassen den Tag stehen. Stünde nach jedem Umbau an der Fußzeile auf allen 116 Seiten derselbe neue Tag, wäre er nichts mehr
  wert.

## Verify

* **Gate §B:** `verify.py` meldet jede Seite, deren Text gegenüber dem letzten Commit neu ist und deren Tag der alte blieb.
* **Gegenprobe:** 13 Fälle in einem eigenen kleinen Git-Ordner, alle wie erwartet: neuer Absatz, neuer Preis, neue Seite, nur Fußzeile, nur Klassen, nur Skript, ohne Git.
* **Was es nicht sieht:** Änderungen, die schon committet sind, und verschobene Absätze.

## Gelernt

* **Was von Hand nachgetragen werden muss, wird vergessen.** Der Tag fehlte gerade auf den Seiten, an denen am meisten passiert war.

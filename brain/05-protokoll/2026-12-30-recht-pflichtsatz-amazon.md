# 2026-12-30 · Recht · Amazons Pflichtsatz auf jeder Seite

## Was

Im Footer jeder Seite steht jetzt „Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.", größer und heller als der Rest des Hinweises. Auf `/affiliate-hinweis/` steht er
oben als eigener Absatz. Vorher stand auf 118 Seiten nur eine eigene Fassung, und dem Pflichtsatz nahe kam nur das Impressum.

## Wie

* Quelle ist `buildFooter()` in `main.js`, dazu die drei Generatoren mit eigener Kopie. `sync_footer.py` hat 118 Seiten gesetzt.
* **Gate §C2:** `verify.py` verlangt den Satz auf jeder Seite, nicht nur als Kommentar, und in `style.css` mindestens 13 px, auch auf dem Handy. Für den Absatz und den Satz sind dort nur die
  Angaben erlaubt, die in `verify.py` stehen. So fällt jeder Weg auf, ihn auszublenden, zu verschieben oder mit einer genaueren Regel zu verkleinern. Nicht gesehen werden die Farbe und
  alles über dem Absatz.
* `/affiliate-hinweis/`: Der Titel trug den Namen der Website doppelt und einen Gedankenstrich, beides ist weg.

## Warum so

* Amazon verlangt den Satz oder einen früher erlaubten ähnlichen „klar und deutlich" auf der Website. Wir nehmen den heutigen Wortlaut. Den Abschnitt zitiert
  [TermsFeed](https://www.termsfeed.com/blog/disclaimer-amazon-associates/), die deutsche Fassung nennt [Blogmojo](https://www.blogmojo.de/amazon-partnerprogramm/), beide gelesen am 30.12.2026. Amazons eigene Seite können
  wir nicht lesen.
* Der Satz ersetzt „Affiliate-Link" an den Kaufknöpfen nicht (§C2, `kaufknopf.py`).

## Verify

* 17 Proben: 16 eingebaute Fehler werden gemeldet, der richtige Stand nicht. Zum Beispiel: Der Satz fehlt, steht nur im Kommentar, trägt `hidden` oder einen anderen Wortlaut, ist zu klein oder
  durchsichtig, oder der ganze Absatz ist nur am Handy ausgeblendet.
* `verify.py`: 134 Seiten, 284 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen.

## Gelernt

* **Bei „sichtbar" das Erlaubte aufzählen, nicht das Verbotene.** Die erste Fassung kannte vier Wege, den Satz zu verstecken. Der Prüflauf fand vier weitere, zum Beispiel über den Absatz darum.

## Offen

* Der Satz setzt ein offenes PartnerNet-Konto voraus. Bleibt es zu, muss er wieder raus (LOOP-STATE, Braucht Yasin).

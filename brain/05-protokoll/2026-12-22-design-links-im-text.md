# 2026-12-22 · Design · Links im Text erkennt man

## Was

217 Links auf 58 von 113 Seiten sahen aus wie der Text um sie herum: gleiche Farbe, gleiche
Stärke, kein Strich. Am meisten auf den Markenseiten und im Tablet-Hub, also dort, wo der Text zu den
Testseiten führt. Jetzt ist jeder Link, der in einem Satz steht, blau und unterstrichen. Im Browser
nachgemessen ist keiner übrig.

Mit der Maus darauf wird der Strich dicker. Im roten Warnkasten behält der Link die Farbe des Textes und
bekommt nur den Strich, denn Blau hätte dort 4,13:1 statt 4,5:1.

Brotkrumen, Knöpfe und Karten bleiben, wie sie waren. Texte, Preise und Linkziele sind unverändert.

## Wie

* **Ursache:** `a { color: inherit; text-decoration: none; }` in `style.css` gilt überall. Nur der
  Artikeltext hatte eine Gegenregel, die übrigen Seiten nicht.
* **Regel:** `:where(main) :where(p, li, td, dd, …) a:where(:not([class]))`, nach P-20. Sie wiegt so viel wie
  ein nacktes `a`, jede Klasse gewinnt dagegen.
* **Gate:** `scripts/stil_pruefung.py` stellt jetzt drei Fragen statt zwei. Die dritte: Steht ein Link in
  `<main>` in einem Block, der auch Wörter außerhalb von Links hat, muss er unterstrichen sein. 15 Fälle
  in der Falltabelle.

## Warum so

**Warum nicht nur blau:** Blau neben dem Grau unserer Texte unterscheidet sich kaum in der Helligkeit
(1,24:1). Wer Farben schlecht sieht, erkennt den Link nicht. Der Strich hilft allen.

**Warum das Gate anders zählt als die Messung:** Im Browser habe ich gezählt, was gar nicht zu
erkennen war. Das Gate verlangt den Strich von jedem Link im Satz, auch wenn er schon blau war. So kann
eine neue Seite mit einem blauen Link ohne Strich nicht durchrutschen.

## Verify

* 27 neue Gegenproben: Regel weg, Link ohne Strich in Absatz, Liste, Tabelle, Kasten und Autorenzeile. Knöpfe, Karten
  und reine Linklisten müssen durchgehen. Dazu die 42 Proben des letzten Pakets. Alle wie erwartet.
* Breite: 113 Seiten bei 320 und 360 px, keine zu breit. Kontrast im Browser: 36.033 Texte, keiner unter der Grenze.
* 23 Generatoren schreiben beim zweiten Lauf nichts mehr. Alle sieben CI-Prüfungen grün, hier und mit den
  Versionen der CI (Python 3.12, node 22).
* Unsichtbare Links im Browser: 217 → 0. 178 davon standen in Absätzen, Listen und FAQ, 34 in der Autorenzeile,
  5 im roten Warnkasten.

**Was das Gate nicht sieht:** reine Linklisten ohne eigene Wörter, Links außerhalb von `<main>`, Regeln unter
`@media` und alles, was erst JavaScript baut.

## Prüfer

Ein Prüfer in frischem Kontext, eine Runde. Er hat blockiert und die Korrektur fertig geprüft mitgeliefert:

* Die Zahl 178 auf 35 war zu niedrig. Unsere Zählung ließ die Autorenzeile und den roten Warnkasten aus.
* `.note-warn a` hätte jede Knopfklasse im roten Kasten überstimmt. Der Ort steht jetzt in `:where()`.
* Zwei Sätze versprachen mehr Prüfung, als das Gate leistet, und eine genannte FAQ-Probe gab es nicht.

Alle Korrekturen sind wörtlich übernommen, die Prüfsumme ist dieselbe wie bei seinem geprüften Stand. Er hat dafür
die berechneten Stile auf 113 Seiten bei 375 und 1280 px verglichen: Nur Links ändern sich, keine Seitenhöhe.

Offen, kein Fehler auf der Seite: Einen durchsichtigen Strich erkennt das Gate nicht. In Safari und Firefox hat
niemand nachgesehen.

## Gelernt

* **Ein Linkgraph sagt, ob ein Link da ist, nicht, ob ihn jemand sieht.** Alle Prüfungen der internen
  Verlinkung zählten diese Links mit. Aufgefallen ist es erst beim Ansehen der Bildschirmfotos.

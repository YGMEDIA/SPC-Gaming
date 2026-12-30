# 2026-12-30 · Dev · Jede Zahl im Samsung-Artikel hängt an ihrem Satz

## Was

`scripts/galaxy.py` kannte für den Samsung-Artikel nur eine Liste erlaubter Zahlen. Eine falsche Zahl ging durch, wenn sie bei einem anderen Handy stimmt. Jetzt hat jede
Zahl vor mm und cm im Fließtext eine Regel: der Satz, in dem sie steht, und der eine Wert, der dort stehen muss.

## Wie

* `ZAHLEN` in `galaxy.py`: Satzstück mit `#` an der Stelle der Zahl, dazu eine Rechnung aus `MODELLE` und `products.json`. Vorbild war `iphone.py`.
* `bindung()` prüft und streicht jede gebundene Zahl. Bleibt eine übrig, hat sie keine Regel, und das ist ein Fehler.

## Verify

* **Gegenprobe:** 54 Zahlen im Artikel, zusammen gegen 11.503 falsche Werte getauscht. Vorher blieben 1.356 grün, jetzt keiner.
* **Was es nicht sieht:** Zahlen ohne Einheit dahinter.

## Gelernt

* **Eine Liste erlaubter Zahlen prüft nur, dass eine Zahl irgendwo stimmt.** Je länger die Liste, desto mehr Falsches geht durch.

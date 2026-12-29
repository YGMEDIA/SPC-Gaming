# 2026-12-29 · System · Gearbeitet wird auf dem Rechner, die Festplatte bekommt Kopien

## Was

Yasin: „arbeite bitte hier in diesem ordner weiter push dann fertig alles in git hoch und in den order auf det festplatte". Der Arbeitsordner ist jetzt `~/Desktop/SPC`, ein frischer Klon
von GitHub. Der Ordner auf der Festplatte bekommt fertige Stände mit `python3 scripts/platte.py --los`.

## Warum

Am 29.12. um 20:43 Uhr ist der Rechner abgestürzt, mitten in `git add` auf der Platte. Der Absturzbericht nennt beides:

* **Prozess:** `git` („Panicked task … git").
* **Treiber:** `com.paragon-software.filesystems.ntfs` 247.0.17, als einzige Erweiterung im Backtrace. Die Platte ist mit NTFS formatiert, macOS beschreibt sie nur mit diesem
  Zusatz. Der Fehler: „Mutex to destroy still has waiters", eine Sperre wurde abgebaut, auf die noch jemand wartete.

Dabei ging `.git/index` verloren, Gits Liste der bekannten Dateien. Alle Dateien und die Historie waren heil (jede Datei mit dem letzten Commit verglichen, `git fsck` ohne Befund).

## Wie

* `platte.py` startet auf der Platte kein Git. Es fragt den Klon, welche Dateien sich seit dem Stand der Platte geändert haben, und kopiert sie nacheinander. Jede wird zurückgelesen.
* Die Historie zieht es mit: ein Paket mit den neuen Objekten, eine frische Liste und zuletzt die Zeiger. Der Ordner bleibt also ein vollständiges Repo.
* Es überschreibt statt umzubenennen, weil beim Absturz genau die Datei verschwand, die Git gerade per Umbenennen ersetzte.
* Es bricht ab, bevor es schreibt, wenn hier etwas offen ist oder wenn dort jemand eine der Dateien geändert hat. Neue Dateien auf der Platte meldet es.

## Verify

* 23 Proben an einer Nachbildung auf dem Rechner: nicht hochgeladen, nicht committet, fremde Änderung, eigener Zwischenstand, gelöschte Datei, Binärdatei mit Umlaut im Pfad,
  Abbruch mittendrin, Klon auf einer Platte, Platte fehlt. Danach sieht Git in der Nachbildung nichts Offenes, und `git fsck` ist ohne Befund.
* `verify.py` grün.

## Gelernt

* **Vor dem Commit prüfen, wo man steht.** Ein Projekt unter `/Volumes` kann auf einem Dateisystem liegen, das Git nicht verträgt. `mount` zeigt es in einer Zeile.
* **Der Umbau vom 18.07. machte nur die Website dicht.** `brain/` steht auf der Site nicht mehr, im öffentlichen Repo auf GitHub aber schon. Aufgefallen ist es erst beim Klonen. Steht in
  LOOP-STATE, die Entscheidung liegt bei Yasin.

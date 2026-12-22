# 2026-12-22 · Site · Black-Friday-Seite: Schwellen, die ohne Termin gelten

## Was

`/black-friday/` kündigte für den 27.11.2026 belegte Live-Preise an, im Kopf, im Hinweiskasten,
im Abschnitt „So nutzt du diese Seite", im FAQ, im Schema und in `llms.txt`. Eingetragen
wurde nichts. 25 Tage später stand die Ankündigung noch da.

Die Seite ist jetzt zeitlos. Die Schwellen-Tabelle bleibt, sie rechnet mit den
Regulärpreisen aus `products.json` und gilt für jeden Sale. Titel, Überschrift, Einleitung,
Fallen und FAQ sind neu geschrieben.

* Die FAQ-Frage „Wird diese Seite am Black Friday aktualisiert?" (Antwort: „Ja") ist weg.
  An ihrer Stelle steht „Wie waren die Preise am Black Friday 2026?" mit der ehrlichen
  Antwort: Wir hatten es angekündigt und nicht getan.
* „Etablierte Modelle bekommen oft echte, moderate Rabatte" ist raus. Dafür gab es nie einen
  Beleg.
* „Unter 3,8 Sternen kaufen wir auch mit Rabatt nicht, die Gründe stehen in jedem unserer
  Reviews" verlinkte auf die Bestenliste. Jetzt steht da, was dort zu finden ist.

## Wie

Nächster Termin ist der 26. November 2027, der Tag nach dem vierten Donnerstag im November.
`verify.py` rechnet ihn nach, im sichtbaren Text und im Schema, und den Cyber Monday drei
Tage später gleich mit: falscher Tag gibt einen Fehler, ein vergangener Termin eine Warnung.

## Warum so

**Seite behalten statt löschen.** Die Tabelle ist nützlich, und ihr einziger Bezug zum
Datum war die Ankündigung. Die Adresse bleibt für das nächste Jahr.

**Warnung statt Fehler beim vergangenen Termin.** Ein Fehler würde am 27.11.2027 jeden
Commit sperren, auch einen, der mit der Seite nichts zu tun hat.

## Verify

`verify.py` grün, dazu die sechs anderen CI-Gates. Elf Gegenproben wie erwartet: falscher
Tag überall, nur sichtbar und nur im Schema, falscher Cyber Monday, zweiter falscher Termin
im Vorspann, fehlender Termin, vergangener Termin (Warnung), richtiger Termin 2028, Schwelle
zwei Euro daneben, Regel ohne Prozentzahl, unveränderte Seite. Angesehen auf Desktop und Handy.

**Erster Prüflauf: BLOCKIERT** (wegen Teil zwei des Designs, mit dem die Seite zusammen
geprüft wurde). An dieser Seite: Das Gate las nur den sichtbaren Text und den Cyber Monday
gar nicht, die Beschreibung war ein Zeichen zu lang, „vier Wochen" waren 25 Tage. Behoben.
**Zweiter Lauf: frei.** Termin und Cyber Monday werden im Text, in den Metas und im Schema
geprüft, auch für 2028 und 2030. Offen und nicht blockierend: Die Kurzform „27. Nov. 2027"
liest das Gate nicht. Sie kommt heute auf keiner Seite vor.

## Gelernt

**Eine Ankündigung mit Datum ist eine Aufgabe mit Fälligkeit.** Sie gehört mit dem Datum in
`LOOP-STATE.md`, sonst erinnert sich niemand. Diese stand nur auf der Seite selbst.

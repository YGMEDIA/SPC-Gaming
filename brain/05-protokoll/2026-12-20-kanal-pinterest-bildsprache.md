# 2026-12-20 · Kanal · Pinterest, Satz B: Bildsprache und sechs Fragen-Pins

## Was

Yasins Auftrag: weitere Pins, immer auf Deutsch, „mehr mit coolen emotionalen Bildern,
also so schönen ästhetischen Bildern". Dazu die Frage, ob ich ChatGPT auf seinem Rechner
benutzen kann, um Bilder generieren zu lassen.

Ergebnis:

* **Vorlage B** in `scripts/gen_pins.py`: Foto oben (1000x790) in voller Stärke, Text
  darunter auf Navy. Löst Vorlage A ab, ohne sie zu ersetzen (die sechs Pins von Satz A
  stehen live auf Pinterest und bleiben reproduzierbar).
* **Sechs neue Pins**, alle veröffentlicht und auf dem Profil nachgeprüft. Damit stehen
  zwölf Pins auf `de.pinterest.com/smartphonecontroller`.
* **Fünf neue Zahlen am Datenkern:** `n_hall` 11, `p_hall_billig` 28, `p_ctrl_min` 23,
  `p_ctrl_max` 190, `p_min_alles` 7. BELEGE prüft jetzt 14 Werte.
* Commit `31c8642`.

| Pin | Titel | Pinnwand | Ziel |
|---|---|---|---|
| de2-lohnt | Lohnt sich ein Handy-Controller wirklich? | Controller | /blog/was-ist-ein-smartphone-controller/ |
| de2-spiele | Welche Handyspiele unterstützen einen Controller? | Controller | /blog/welche-spiele-controller/ |
| de2-hall | 11 von 28 Controllern haben Hall-Effect-Sticks | Controller | /blog/hall-effect-erklaert/ |
| de2-verbindet | Controller verbindet sich nicht mit dem Handy? | Controller | /blog/controller-verbindet-nicht/ |
| de2-preis | Was kostet ein guter Handy-Controller? | Controller | /blog/was-kostet-ein-handy-controller/ |
| de2-geschenk | Geschenke für Mobile Gamer, ehrlich sortiert | Zubehör | /blog/geschenke-fuer-mobile-gamer/ |

## Wie

**Der Umweg zuerst, weil er lehrreich war.** Ich habe mit KI-Bildern angefangen: vier
Motive über den Canva-Connector erzeugt (Sofa bei Nacht, Handy im Griff von vorn,
Thumbstick-Makro, Frust auf dem Boden). Alle vier waren gut. Danach war das
Canva-Kontingent leer. Also in Yasins Chrome zu ChatGPT, wo er mit Plus angemeldet ist:
dort war das Bildkontingent ebenfalls erschöpft, Reset laut ChatGPT gegen 20:27.

Der Versuch, die vier fertigen Canva-Bilder in Vollauflösung herauszubekommen, scheiterte
doppelt: der Connector liefert nur 133x200-Thumbnails zurück, und `create-design` (der
Weg über ein Design zum Export) braucht dieselben AI-Credits, die schon aufgebraucht
waren. Ein Blick in Yasins Canva-Uploads zeigte nur sein anderes Geschäft, nicht die
generierten Bilder. An der Stelle habe ich den Weg abgebrochen.

**Dann der Blick ins Repo, der alles entschied.** `assets/img/blog/` enthält zwölf
Keyvisuals, 1600x900, und sie sind genau das, was Yasin beschrieben hat: dunkles Navy,
blaues Streiflicht, teils oranger Akzent, durchgehend eine Bildsprache. Das Problem war
nie das Material, sondern was Satz A damit gemacht hat.

**Die Rechnung hinter Vorlage B.** Satz A legte das Keyvisual randfüllend hinter einen
Navy-Schleier von 72 bis 96 Prozent. Das musste so sein: ein 1000x1500-Pin aus einer
1600x900-Vorlage verlangt 167 Prozent Hochrechnung, das wird weich, und der Schleier
kaschierte das mit. Vorlage B teilt den Pin. Das Panel ist 1000 breit und 790 hoch, die
Quelle wird dafür auf 88 Prozent verkleinert, nicht vergrößert. Es bleibt scharf, es
beschneidet seitlich 29 Prozent, und das Foto ist sichtbar statt zugedeckt.

**Themenwahl aus drei Quellen, nicht aus dem Bauch.** Die Fragencluster der
KeywordTool-Recherche vom selben Tag („are mobile controllers worth it" dreimal, „what
mobile games have controller support" sechsmal), der größte echte Nachfragecluster der
Search Console (hall effect joystick 9, hall effect controller 7, hall joystick 6, zusammen
22 Impressionen) und der Pinterest-Klassiker Geschenkeratgeber. Jedes Ziel ist eine Seite,
die es gibt; alle sechs URLs vor dem Hochladen einzeln mit HTTP 200 geprüft.

## Warum so

**Warum keine KI-Bilder, obwohl sie schon fertig waren.** Weil die vorhandenen besser
passen. Sie sind konsistent zueinander, sie gehören der Marke, sie liegen in nutzbarer
Auflösung vor, und sie sind dieselben Bilder, die der Leser nach dem Klick auf der
Zielseite wiedersieht. Ein KI-Motiv wäre hübsch und beliebig gewesen.

**Warum Vorlage A bleibt.** Die sechs Pins aus Satz A sind veröffentlicht. Würde ich die
Vorlage einfach umbauen, ließe sich nicht mehr rekonstruieren, wie das Live-Material
entstanden ist. `pins()` und `pins2()` stehen deshalb nebeneinander.

**Warum die Zahlen trotzdem am Datenkern hängen.** Unverändert aus Satz A: ein Pin, der
„23 bis 190 Euro" behauptet, ist nach dem nächsten Preis-Update still falsch, und kein
Gate liest je ein Bild. `gen_pins.py --check` bricht ab, bevor ein veralteter Pin
gerendert wird.

**Warum die KI-Kennzeichnung offen bleibt.** Der Pin-Builder hat eine Checkbox „Als
KI-modifiziert markieren". Die Herkunft der Keyvisuals ist mir nicht belegt, und es ist
eine Offenlegung auf öffentlichem Material. Nicht gesetzt, Entscheidung liegt bei Yasin.

## Verify

* `python3 scripts/verify.py` → **GRÜN**, 129 Seiten · 265 JSON-LD-Blöcke · 42 Produkte, 0/0
* `python3 scripts/gen_pins.py --check` → 14 Werte, 0 Befunde
* Alle zwölf gerenderten PNGs mit `sips` gemessen → 1000x1500
* Alle sechs Ziel-URLs einzeln → HTTP 200
* Profil `_created` nach dem Hochladen ausgelesen → alle zwölf Pins gelistet, Titel korrekt,
  Umlaute korrekt
* Pinnwand-Zuordnung je Pin aus der Bestätigung „Gemerkt auf …" abgelesen

## Gelernt

1. **Erst zählen, was da ist, dann zukaufen.** Ich habe vier KI-Bilder erzeugt und zwei
   Dienste leergefahren, bevor ich in `assets/img/blog/` geschaut habe. Dort lagen zwölf
   bessere. Der Auftrag lautete „schönere Bilder", die Ursache war aber ein Layout, das
   vorhandene schöne Bilder zudeckte. Diagnose vor Fix gilt auch für Gestaltung.

2. **Volltextsuche ist keine Zählung.** `'hall' in json.dumps(produkt)` ergab 12 von 28
   Controllern mit Hall-Effect. Richtig sind 11. Der Razer Kishi Ultra führt
   `["Trigger", "Hall-Effect"]`, also Hall-Effect-Trigger, keine Sticks.
   `/blog/hall-effect-erklaert/` sagte die ganze Zeit „Elf der 28" und hatte recht; ich
   hätte beinahe eine korrekte Seite „korrigiert". Zählen geht über das Strukturfeld
   (`specs[][0] == 'Sticks'`), nie über den Volltext. Steht jetzt als Kommentar an der
   Zählfunktion in `gen_pins.py`.

3. **Bildgeneratoren sind kontingentiert und damit kein Produktionsweg.** Canva war nach
   vier Bildern leer, ChatGPT Plus am selben Abend ebenfalls. Was täglich reproduzierbar
   sein muss, darf nicht an einem fremden Kontingent hängen. Der eigene Renderer über
   headless Chrome hat kein Limit.

4. **Der Canva-Connector gibt Bilder nur als 133x200-Thumbnail zurück.** Für 1000x1500-Pins
   unbrauchbar, und der Ausweg über `create-design` + `export-design` verlangt dieselben
   AI-Credits. Wer dort Vollauflösung braucht, braucht einen anderen Weg.

5. **Pinterest-Pin-Builder, Bedienmuster.** Element-Referenzen sterben bei jeder Navigation,
   ein `find` auf der neu geladenen Seite registriert sie unter denselben Nummern wieder.
   Danach läuft ein kompletter Pin (Upload, Titel, Beschreibung, Link, nach oben scrollen,
   Veröffentlichen) in einem einzigen Batch. Das Scrollen ist nötig, weil das Klicken ins
   Beschreibungsfeld die Seite verschiebt und der Veröffentlichen-Knopf sonst daneben
   getroffen wird. Umlaute lassen sich in diese Felder direkt tippen.

6. **Freier Raum im Pin fällt erst im Bild auf.** Die erste Fassung ließ zwischen Unterzeile
   und Fußleiste 300 Pixel Navy stehen und wirkte unfertig. Die Kopfgruppe mit
   `margin:auto 0` zwischen Foto und Fuß zu zentrieren hat es gelöst. Pins vor dem
   Hochladen ansehen, nicht nur rendern.

---

## Nachtrag am selben Abend: KI-Kennzeichnung auf allen zwölf Pins

**Was.** Yasin hat bestätigt, dass die Keyvisuals in `assets/img/blog/` KI-generiert sind.
Daraufhin bei allen zwölf veröffentlichten Pins „Als KI-modifiziert markieren"
eingeschaltet. Das Label „KI-modifiziert" steht jetzt sichtbar auf jedem Pin.

**Wie.** Der Schalter sitzt nicht nur im Pin-Builder, sondern auch im Bearbeiten-Dialog
eines veröffentlichten Pins: Pin öffnen, Drei-Punkte-Menü, „Pin bearbeiten", Schalter,
„Merken". `/pin/<id>/edit/` als URL funktioniert nicht, das leitet auf die normale
Pin-Ansicht um.

Die Unter-Checkbox „Dieser Pin enthält eine KI-generierte Person oder Stimme" bleibt aus.
Sie ist ohnehin deaktiviert, und auf unseren Motiven ist weder eine Person noch eine
Stimme.

**Verify.** Pro Pin die Rückmeldung `Checkbox checked (previous: unchecked)`
beziehungsweise der Schalter im Bild vor dem Speichern, danach das Label „KI-modifiziert"
auf dem Pin nachgesehen. Die drei Pins, bei denen der Speichern-Klick über Koordinaten
lief, zusätzlich einzeln nachgeprüft. Pinnwand-Zählung danach: 12 Pins gesamt, 9 auf
„Handy Controller Test und Vergleich", 3 auf „Mobile Gaming Zubehör".

**Gelernt, und das ist der eigentliche Punkt.**

7. **Koordinaten-Klicks in einem Blind-Batch sind unzuverlässig, sobald sich das Layout
   bewegt.** Ich habe drei Pins in einem Rutsch abgearbeitet. Bei einem saß der Dialog
   zehn Pixel tiefer (die Beschreibung ist unterschiedlich lang), der Klick ging daneben,
   der Pin wurde ohne Label gespeichert. Beim nächsten war die Seite noch nicht geladen,
   der Dialog ging gar nicht auf, und der Speichern-Klick landete im Vorschlagsfeed
   daneben. Folgenlos, aber nur mit Glück: an der Stelle sitzen fremde Pins mit
   Merken-Knopf. Geprüft und ausgeschlossen über die Pin-Zahl der Pinnwände.

8. **Richtig ist `find` plus `form_input` mit Ref.** `form_input(ref, true)` setzt einen
   Zustand statt ihn umzuschalten, meldet den vorherigen Wert zurück
   (`previous: unchecked`) und braucht keine Koordinate. Der Speichern-Knopf ist über
   `find` als `button "Merken" in "Löschen Merken"` eindeutig, im Unterschied zum
   gleichnamigen Merken-Knopf der Pin-Ansicht. Damit lief der Rest ohne einen Fehlgriff.
   Regel fürs nächste Mal: Koordinaten nur, wenn kein Ref erreichbar ist, und nie
   mehrere Schritte blind hintereinander, die etwas speichern.

# 2026-12-21 · Site · Die Fusszeile steht jetzt im HTML

## Was

Yasins Auftrag: „geh die Seite noch mal durch, optimier, bring mehr Leben, Reichweite,
Traffic, Design rein." Erster Teil ist die Reichweite, und dort lag der größte Fehler
nicht im Inhalt, sondern im Unterbau: **Die Link-Spalten der Fusszeile gab es nur mit
JavaScript.** Im ausgelieferten HTML bestand der Fuss aus dem Affiliate-Hinweis und der
Rechtszeile. Jetzt stehen fünf Link-Spalten mit 29 Links statisch auf allen 112 echten
Seiten; die ganze Fusszeile trägt 34 Links auf 33 verschiedene Ziele (vorher 4).

## Wie

1. **Search Console selbst gelesen (Lauf 9,** Rohdaten:
   `brain/03-research/raw/gsc/2026-12-21.md`). 28 Tage: 0 Klicks, 54 Impressionen,
   Position 50,9. Indexierung: 61 indexiert, 135 nicht. Von den 111 indexierbaren Seiten
   stehen 50 nicht im Index, 38 davon hat Google nie abgerufen.
2. **Den statischen Linkgraphen gemessen** (ohne JavaScript, Weiterleitungen nicht als
   Quelle). Erstes Ergebnis sah nach einem Fehler im Messskript aus: `/ueber-uns/` mit null
   eingehenden Links, Hubs in Tiefe 3. Gegenprobe an `index.html`: kein Messfehler. Die
   Startseite verlinkte statisch 27 andere Seiten, drei Seiten waren gar nicht erreichbar
   (`/kontakt/`, `/ueber-uns/`, `/suche/`), sechs lagen drei Klicks tief (darunter
   `/gaming-phones/`, `/geschenke/`, `/controller/mini-gamepad/`).
3. **Zusammenhang gezählt statt behauptet:**

   | Eingehende Links | Seiten | nicht im Index | Anteil |
   |---|---|---|---|
   | 0 bis 2 | 24 | 17 | 71 % |
   | 3 bis 5 | 29 | 15 | 52 % |
   | 6 bis 10 | 27 | 14 | 52 % |
   | 11 und mehr | 31 | 4 | 13 % |

4. **Umbau.** `buildFooter()` in `main.js` bleibt die einzige Quelle. `sync_footer.py`
   liest jetzt die GANZE Vorlage (bisher nur Hinweis und Rechtszeile) und schreibt sie in
   alle Seiten und die drei Generator-Literale. Statisch fehlt genau eine Zeile: der Link
   „Cookie-Einstellungen", der ohne JavaScript nichts tut. Das Script bricht ab, wenn die
   Vorlage etwas enthält, das es nicht sicher übersetzen kann (zweiter `${…}`-Ausdruck,
   geschweifte Klammer, Prozentzeichen, Backslash, fehlende Pflichtangabe), und endet mit
   Exit 1, wenn einer Seite das Fusszeilen-Element fehlt.
5. **Fünf Spalten statt vier,** nach dem, was fehlte: Tablet-Hub, Mini-Gamepads, die drei
   Bestenlisten unter `/vergleich/`, Finder, Kühler, Gaming Phones, Geschenke, „Alle
   Marken", Kontakt. Die Spaltentitel sind `<p class="foot-h">` statt `<h4>`: eine
   Überschrift, die auf jeder Seite gleich lautet, gehört nicht in die Gliederung der Seite.
   Auf dem Handy bleiben zwei Spalten (bisher eine).

## Warum so

**Warum der Fuss und nicht mehr Links im Inhalt:** Der Fuss ist der einzige Ort, der auf
jeder Seite steht. Ein Ziel dort bekommt 111 eingehende Links auf einen Schlag. Links im
Inhalt bleiben trotzdem das stärkere Signal, sie kommen als eigenes Paket (Duelle auf den
Produktseiten).

**Warum zwei Marken-Seiten fehlen:** `/marken/ipega/` und `/marken/mocute/` sind
`noindex`-Seiten („Seite umgezogen"). Ein Verweis im Fuss stünde 112-mal auf eine Seite,
die nicht in den Index soll.

**Was das NICHT löst:** Der G8-Galileo-Test hat 40 eingehende Links und wurde trotzdem
verworfen, der X2s-Test hat 18 und wurde nie abgerufen. Die interne Verlinkung erklärt
einen Teil. Den Rest erklärt die Domain: Position 50, keine Signale von außen. Das ist
Yasins Feld (Reddit, Gutefrage), Outreach ist gestrichen.

## Verify

* Alle sieben CI-Gates grün (verify 0 Fehler, 0 Warnungen), 21 Generatoren und Syncs idempotent und baumstabil.
* Linkgraph vorher: Tiefe 0/1/2/3 = 1/27/75/6, drei Seiten unerreichbar. Nachher:
  1/42/68/0, unerreichbar nur noch `/suche/` (noindex, gewollt). Tablet-Hub, Gaming
  Phones, Geschenke und die drei Bestenlisten: je 111 eingehende Links. Die Startseite
  verlinkt 42 andere echte Seiten statt 27 (gezählt: verschiedene `<a href>`-Ziele, ohne
  Weiterleitungen und `noindex`).
* Im Browser: Desktop sechs Spalten ohne Überlauf, Handy zwei Spalten ohne Überlauf.
  Statisch 34 Links, mit JavaScript 35 (der eine mehr ist „Cookie-Einstellungen").

**Drei neue Gates in `verify.py`:**

1. **Der Waisen-Zähler liest keine JS-Dateien mehr.** Probe: Link nur in `main.js` (die
   alte Lage) ergibt genau 1 Fehler für `/ueber-uns/`. Vorher war das grün.
2. **Ziele in Kopf- und Fusszeile.** Erlaubt sind vier Schreibweisen, verglichen am Wert,
   wie er im Attribut steht: `/pfad/` oder eine Datei, `#anker`, `mailto:`/`tel:`,
   `https://` mit einer fremden Domain in Kleinbuchstaben. Eine eigene Seite muss es
   geben, sie muss ausgeliefert werden und darf keine Weiterleitung und kein `noindex`
   sein. Was `deploy.yml` ausschließt, zählt in `verify.py` nicht mehr als Seite, auch
   nicht als Linkquelle im Waisen-Zähler. Steht am rsync-Aufruf etwas anderes als
   `--exclude` mit einem einfachen Namen (Buchstaben, Ziffern, `_`, `.`, `-`), ist das ein
   Fehler.
3. **Mit und ohne JavaScript dasselbe.** `scripts/kopf_fuss_probe.js` führt `main.js` in
   node aus, einmal für jede Seite, und `verify.py` vergleicht das Ergebnis mit der
   statischen Fassung: Verweise (Ziel, Text, Reihenfolge) und den Text drumherum. Genau
   zwei Verweise dürfen nur mit JavaScript da sein, der Blog-Knopf und
   „Cookie-Einstellungen". Die Probe ist kein Browser; was sie nicht nachstellt, steht in
   ihrem Kopf. Deshalb gilt dazu eine Regel an der Quelle: `main.js` fasst Kopf und Fuss an
   genau vier Zeilen an, jede weitere ist ein Fehler (`_ANFASSER`). Fehlt node, ist das
   eine Warnung mit den Worten „node fehlt", und die CI macht daraus einen Abbruch.

**Gemessen** (jede Probe am ganzen Ablauf: Quelle ändern, Syncs laufen lassen,
`verify.py`; Fehlerzahl je Probe im Anhang `2026-12-21-site-statischer-fuss-proben.md`):

* **101 Proben aus den ersten drei Fassungen.** Drei haben ein anderes Ergebnis als in
  der dritten Fassung, alle drei gewollt: W10 (die einzige Quelle verlinkt über die
  ausgeschriebene eigene Domain) ist jetzt rot, weil diese Schreibweise nicht mehr zählt.
  P13b und P21 (eine zweite Liste wird gebaut und nicht benutzt) sind jetzt grün, weil am
  Ergebnis nichts anders ist; wird sie benutzt, ist es rot (V17).
* **119 neue Proben** (vierte bis achte Fassung), davon 33 grün: Kontrollen und
  benannte Grenzen. Alle wie erwartet.
* **49 Formen des fünften Prüfers**, mit seinen Skripten: 48 rot, grün nur die
  unveränderte Kontrolle.
* **43 Fälle aus dem dritten Prüflauf**, mit den Skripten des Prüfers (in einem war
  eine Zeile zu reparieren: Sie leerte die Datei, bevor sie sie las). 35 rot, 8 grün. Die
  acht: vier Kontrollen (N9c, N9g, N11k, F3), F1 und F2 (die Seite ist indexierbar, grün
  ist richtig), N12 (eine verschachtelte Funktion, die am Ergebnis nichts ändert) und N16
  (die Zielseite leitet per JavaScript weiter, benannte Grenze). Wo (die einzige Quelle
  trägt `rel="nofollow"`) meldet keinen Waisen-Fehler, ebenfalls benannte Grenze.
* **93 Funktionsproben** an der Regel für die Schreibweise, **18** an der Erkennung von
  Weiterleitung und `noindex` (`hublinks.stub_art`), 0 falsch.
* Bestand: Über alle 129 HTML-Dateien zählen die alte und die neue Regel dieselben
  4344 Quelle-Ziel-Paare. Keine HTML-Datei ändert sich gegenüber der dritten Fassung.

**Was die Gates nicht können** (ausführlich am Gate in `verify.py`):

* Fremde Ziele werden nicht verfolgt. Eine Adresse, die erst ein anderer Server auf uns
  umleitet (`github.io`, ein URL-Kürzer), läuft durch.
* Geprüft werden `<a>` und `<area>`, nicht `<form action>`, `<link href>` oder ein Knopf
  mit `onclick`. Ob es zu einem `#anker` die `id` gibt, prüft niemand.
* `noindex` und Weiterleitung werden an den `<meta>`-Tags der Zielseite erkannt. Nicht:
  Weiterleitung per JavaScript, `robots.txt`, HTTP-Kopf, `unavailable_after`.
* Der Lauf in node ist kein Browser. Er kennt einen Zustand (keine gespeicherte
  Einwilligung, keine Fensterbreite, kein Klick) und führt nur `main.js` aus. Holt sich
  `main.js` die zwei Elemente auf einem anderen Weg als über ihre Namen (`querySelector`,
  `document.body`), sehen es weder Probe noch Regel. Ebenso eine Bedingung an einer
  Eigenschaft von `document.body`, an `this` außerhalb von strict mode oder an dem Ereignis,
  das ein Horcher bekommt. Bilder und andere Attribute als `href` (`class`, `rel`, `target`,
  `aria-…`) vergleicht er nicht.
* Gelesen wird mit `html.parser`, und Python 3.12 (CI) liest kaputtes Markup anders als
  3.14. Der eine bekannte Fall, `<!-->`, ist verboten.
* Der Waisen-Zähler zählt einen eingehenden Verweis, nicht die Erreichbarkeit von der
  Startseite, und er beachtet `nofollow` nicht.

**Nebenwirkung, die die Gates gefangen haben:** Der Satz „Unsere Empfehlungsschwelle liegt
bei 3,8 Sternen" steht jetzt auf jeder Seite, und das Prosa-Audit meldete 51-mal „3,8
Sterne gehört zu keinem Produkt". Ausgenommen ist der Satz nur MIT SEINEM WERT aus
`produktdaten.A6_SCHWELLE` (`ist_empfehlungsschwelle()`). Probe: Schwelle in `main.js` auf
4,0 ergibt 47 Fehler, „3,8 Sterne" ohne den Schwellensatz bleibt rot.

## Prüfung (frischer Kontext)

**Erster Lauf: BLOCKIERT, zwei Gründe.** Die Site selbst war in Ordnung (sieben Gates,
Fusszeile zeichengleich auf 113 Dateien, Linkgraph, Eimer-Tabelle).

* B1: „Startseite statisch 33 auf 49 Ziele" war mit keiner einzelnen Zählweise nachmessbar.
  Die zwei Zahlen stammten aus zwei Mustern, und die 33 enthielt vier Einträge, die keine
  Verweise sind. Mit einem HTML-Parser nachgezählt: 42 statt 27.
* B2: Das Gate für die Ziele las die Links mit einem Regex, der eine Schreibweise kannte.
  Sechs übliche andere liefen grün durch. Neu gebaut mit HTML-Parser und Gegenzählung,
  die Kopfzeile ist seither mitgeprüft.

**Zweiter Lauf: BLOCKIERT, ein Grund.**

* B3: Vier Stellen behaupteten, die Schreibweise des Links sei egal. Sechs Formen blieben
  grün (nav-Eintrag in doppelten Anführungszeichen, zwei `href`, eigene Domain mit Port,
  mit Benutzerteil und als `https:/pfad`, `<area href>`).

**Dritter Lauf: BLOCKIERT, vier Gründe,** alle von derselben Art. Zahlen, Bestand und Gates
hat der Prüfer bestätigt.

* B4: „Genau eine Form, jede andere ist rot" stimmte nicht. Das Gate rechnete die Adresse
  erst um und prüfte dann nur den Pfad; `http://www.…`, ein falscher Port und unsichtbare
  Zeichen im Host liefen durch.
* B5: Beide Sync-Scripts lasen eine auskommentierte Kopie von `buildHeader()` oder
  `buildFooter()`, wenn eine davorstand, statt der echten Funktion.
* B6: `max-image-preview:none` galt als `noindex`, eine indexierbare Seite damit als Stub.
* B7: Die Grenzen-Liste war in einem Punkt falsch und ließ drei gemessene Lücken aus:
  Markup in einem `label`, `\/` im Ziel, ein Vergleich mit `<` in der Vorlage. In allen
  dreien stand mit JavaScript etwas anderes da als ohne.

**Was daraus gebaut wurde.** Nicht noch mehr Leseregeln. Die dritte Fassung wollte am
Quelltext von `main.js` beweisen, dass statische und interaktive Fassung gleich sind, mit
150 Zeilen Regeln in `sync_header.py`. B5 und B7 sind vier Wege daran vorbei. Jetzt wird
`main.js` ausgeführt und das Ergebnis verglichen; die Leseregeln sind wieder raus. Für B4
gilt der Weg des Prüfers: den rohen Wert gegen die erlaubten Formen halten. Für B6 wird
die Angabe an Kommas geteilt und Wort für Wort verglichen. Aus den nicht blockierenden
Punkten miterledigt: Die Gates zu Kopf- und Fusszeile nehmen Seiten nur noch über das
`<meta>`-Tag als Weiterleitung aus, nicht mehr über das Wort im Text (neun ältere Stellen
stehen im LOOP-STATE); der Gedankenstrich wird auch in der Fassung mit JavaScript gesucht.

**Vierter Lauf: BLOCKIERT, drei Gründe.** Die Fusszeile selbst war in Ordnung: in Chrome auf
allen 113 Seiten mit und ohne JavaScript dieselben Verweise und Texte.

* B8: Die Probe übersah, was `main.js` nach einem `then` oder `await`, in `window.onload`
  oder hinter `try/catch` schreibt, und auf die Frage nach einer unbekannten
  Browser-Funktion antwortete sie still mit nein. In ihrem Kopf stand das Gegenteil.
* B9: „Wird ausgeliefert" war nur für Dateien geprüft, nicht für Seiten.
* B10: Acht falsche Sätze, darunter zwei Zahlen: 50 von 111 Seiten, nicht von 112
  (`/suche/` ist `noindex`), und 71 statt 68 Prozent im untersten Eimer.

**Was daraus gebaut wurde.** Der Prüfer hat einen erprobten Patch geliefert, er ist die
Grundlage. Darüber hinaus sollte die Probe nur noch Fragen beantworten, deren Antwort in
`umgebung` steht. Das stimmte nicht überall, siehe B11.
Für Seiten liest `verify.py` die Ausschlussliste dort, wo die Seitenliste entsteht.

**Fünfter Lauf: BLOCKIERT, vier Gründe.** An der Seite selbst war nichts falsch. Der Prüfer
hat 40 eigene Formen in `main.js` eingebaut: Alle blieben grün, in Chrome zeigten 36 davon
eine andere Fusszeile.

* B11: Die Probe antwortete weiter still mit nein, zum Beispiel auf `in` an den zwei
  Elementen, auf Fragen an `document.documentElement` und auf `Object.hasOwn(window, …)`.
* B12: Verspätetes blieb in Kombination ungesehen: ein Horcher, der erst nach einem `await`
  angemeldet wird, oder zwei Fristen in umgekehrter Reihenfolge.
* B13: Durch die fünfte Fassung neu kaputt: Eine Zuweisung an eine nicht deklarierte Variable
  fiel nicht mehr auf. Im Browser bricht daran der Rest des Skripts ab, auf Testberichten
  samt Affiliate-Links.
* B14: Drei falsche Sätze, darunter „zählt nirgends mehr als Seite". Das galt nur für
  `verify.py`, und andere rsync-Filter als `--exclude` las es gar nicht.

**Was daraus gebaut wurde.** Der Prüfer hat wieder einen erprobten Patch geliefert. Sein Kern
ist keine bessere Probe, sondern die Regel an der Quelle (`_ANFASSER`). Dazu bekam die Probe
die fehlenden Antworten, und der rsync-Aufruf sollte nur noch so aussehen dürfen, wie das
Gate ihn liest. Beides war noch nicht ganz dicht, siehe B15 und B16. Die Texte behaupten
nicht mehr, dass die Probe alles sieht: In ihrem Kopf steht eine Liste, was sie nicht
nachstellt.

**Sechster Lauf: BLOCKIERT, vier Gründe.** An der Seite selbst war wieder nichts falsch.

* B15: Fragen an `document.documentElement.dataset` und `console` bekamen weiter still ein
  Nein. Über `dataset` nennt eine Seite `main.js` schon heute ihre Adresse. Ein zweites
  Attribut dieser Art hätte die Kopfzeile mit JavaScript verändert, und kein Gate
  hätte es gemerkt.
* B16: `--exclude={geschenke,suche}`, eine übliche Kurzschreibweise in bash, las das Gate als
  einen einzigen Namen. Beide Seiten wären nicht ausgeliefert worden, und der Link in der
  Fusszeile hätte ins Leere gezeigt.
* B17 und B18: Zwei falsche Sätze in den Kommentaren, einer über Horcher, einer darüber,
  wovon der Vergleich noch abhängt.

**Was daraus gebaut wurde.** Wieder der erprobte Patch des Prüfers. Hinter `--exclude` ist nur
noch ein einfacher Name erlaubt; vorher zählte das Gate auf, welche Zeichen falsch sind. Eine
direkte Frage an `dataset` oder `console` wurde laut. Ganz dicht war das noch nicht, siehe B19.

**Siebter Lauf: BLOCKIERT, drei Gründe.** An der Seite selbst war wieder nichts falsch.

* B19: Wer `dataset` aufzählt (`{ ...dataset }`, `Object.keys`, `for … in`) oder mit
  `Object.hasOwn` fragt, bekam weiter still ein Nein. Mit einem zweiten Attribut an der Seite
  zeigte Chrome einen Verweis mehr in der Kopfzeile, und alle Gates blieben grün.
* B20: Zwei Wege standen nicht in der Liste der offenen: `this` in einer Funktion ohne strict
  mode und das Ereignis, das ein Horcher bekommt.
* B21: Hier stand, über `dataset` sage eine Seite, welcher Menüpunkt aktiv ist. Das Attribut
  tragen nur `/` und `/controller/`, und auf beiden ist kein Menüpunkt aktiv.

**Was daraus gebaut wurde.** Der Patch des Prüfers, im Code unverändert. Auch Aufzählen und
`hasOwn` sind jetzt laut. Bekannt offen sind und stehen in der Liste: `this` außerhalb von
strict mode, das Ereignis, das ein Horcher bekommt, und ein `import()`, dessen Fehler `main.js`
abfängt. Dazu zwei Hinweise: Ein `--exclude`, das in `deploy.yml` nur in einem Kommentar
stand, nahm eine ausgelieferte Seite aus der Prüfung. Und das Wort „rsync" in einem
Schrittnamen zählte als zweiter Aufruf. Beides ist behoben.

**Achter Lauf:** FREIGABE. Die drei Funde sind behoben, jeder geänderte Satz stimmt. Selbst
gerechnet hat er die sieben Gates, auch mit den Versionen der CI, und die 13 neuen Proben. Die
älteren Proben, die Angriffe und die Generatorläufe hat er in den Ausgaben gelesen. Nicht
geprüft: der Deploy unter Ubuntu mit GNU rsync.

## Gelernt

1. **Ein Link, den nur JavaScript baut, ist kein Link.** P-12 hatte das am 30.09. für
   Kopfzeile und Pflichtangaben gelöst und die Link-Spalten des Fusses übersehen, weil das
   Gate nur fragte „ist das Element leer?". Es war nicht leer.
2. **Ein Zähler, der JS-Dateien mitliest, zählt Wunschdenken.** Der Waisen-Zähler hielt
   `/ueber-uns/` für verlinkt, weil die Adresse in `main.js` stand.
3. **Ein Messergebnis, das wie ein Skriptfehler aussieht, zuerst an einer Seite von Hand
   gegenprüfen.** Hier war es der Befund.
4. **Was in den Fuss wandert, steht auf jeder Seite** (P-12, „Nebenwirkung einplanen"):
   Diesmal traf es das Prosa-Audit. Ausnahmen an den Wert binden, nicht an den Satz.
5. **Wer ein Gate probt, variiert die FORM des Fehlers, nicht nur sein Ziel.** Meine ersten
   vier Proben hielten, weil ich sie in der Schreibweise gebaut hatte, die der Regex kennt.
6. **Zwei Zahlen aus zwei Zählweisen sind kein Vorher-Nachher** (P-13).
7. **„Egal" ist keine Messung.** Eine Aussage über ein Gate nennt ihre Proben und ihre
   Grenzen, sonst ist sie eine Vermutung. Und die Grenzen-Liste wird gemessen wie ein
   Befund: Zweimal stand darin etwas aus dem Gedächtnis, das nicht stimmte.
8. **Das Richtige verlangen, statt das Falsche aufzuzählen.** Drei Fassungen lang musste
   das Gate eine falsche Form kennen, um sie zu fangen, und jeder Prüflauf fand eine, die
   es nicht kannte. Bei der Ausschlussliste des Deploys habe ich denselben Fehler danach
   noch einmal gemacht (B16), bei `dataset` ein drittes Mal (B19: eine Schreibweise der Frage
   geschlossen, nicht die Frage).
9. **Das Ergebnis messen, statt es aus der Quelle zu beweisen.** Ein Vertrag zwischen zwei
   Fassungen wird geprüft, indem man beide herstellt und vergleicht. Der Satz stand seit
   dem 04.10. im Kopf von `finder_probe.js`, ich habe ihn drei Fassungen lang nicht auf
   dieses Gate angewandt. Der Umbau hat `sync_header.py` von 293 auf 141 Zeilen gebracht.
10. **Zum dritten Mal am selben Punkt zu scheitern heißt, der Ansatz ist falsch,** nicht
    die Sorgfalt. Nach dem zweiten Lauf hätte ich den Ansatz wechseln müssen.
11. **Eine Attrappe, die auf Unbekanntes mit nein antwortet, misst einen anderen Weg als
    der Browser.** Sie muss laut werden, wenn sie etwas nicht weiß.
12. **Wird das Nachstellen nie fertig, die Quelle einschränken.** Zwei Fassungen lang wurde
    die Probe browserähnlicher, und jeder Prüflauf fand den nächsten Weg vorbei. Eine Regel
    von vier Zeilen an `main.js` schließt mehr Wege als alle Ergänzungen davor.
13. **Fertige Arbeit gehört in einen Commit, nicht in einen Temp-Ordner.** Am 22.12. hat
    ein Neustart des Rechners alle Arbeitskopien geleert, auch die von fünf vorbereiteten
    Folgepaketen. Sie ließen sich aus den Sitzungsprotokollen zurückholen, mit Aufwand.
    Ein Paket wird fertig gemacht, geprüft und gepusht, bevor das nächste beginnt.

## Offen

* **Indexierung beantragen** für die wichtigsten nicht indexierten Seiten: Das ist ein
  Klick in Yasins Search Console und braucht sein Ja.
* Duelle sind weiter schwach verlinkt (1 bis 5 eingehende Links, fünf der sieben nicht im
  Index). Eigenes Paket: Produkt- und Testseiten verlinken die Duelle, in denen sie
  vorkommen.
* Sitemap: 105 von 111 `lastmod` stehen auf 2026-10-06.
* `sync_header.py` trägt eine eigene Vorlage neben `buildHeader()`. Suchfeld, Bildmarke,
  Symbole und die Markierung der aktiven Seite stehen deshalb nur mit JavaScript da
  (Design-Paket).
* `gen_vergleich.neue_seite()` schreibt Asset-Pfade ohne `?v=`; 73 Seitentitel tragen einen
  Gedankenstrich; neun ältere Stellen in `verify.py` erkennen Weiterleitungen am Wort. Alle
  drei stehen im LOOP-STATE.

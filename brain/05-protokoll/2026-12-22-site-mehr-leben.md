# 2026-12-22 · Site · Mehr Leben: Fotos auf der Startseite, neue Kopfzeile, leichtere Bilder

## Was

Yasins Auftrag: „geh auch mal die Seite so noch mal durch, optimier und bring da mehr Leben,
Reichweite, Traffic, Design rein." Teil eins (Reichweite) war die statische Fusszeile. Das
hier ist Teil zwei, was man sieht.

| | vorher | jetzt |
|---|---|---|
| Kopfzeile auf dem Handy | 246 px, 30 % des Bildschirms | 131 px, beim Scrollen 101 px |
| Sprung beim Laden (Desktop, 14 Seitentypen) | 0 bis 0,091 | 0 bis 0,007 |
| Eigene Bilder der Startseite (Handy) | 5 Bilder, 3.483 KB | 7 Bilder, 545 KB |
| Eigene Bilder der Blog-Übersicht | 5.685 KB | 2.811 KB |
| Seiten ohne markierten Navigationspunkt | 103 von 113 | 20 (für sie gibt es keinen passenden Punkt) |
| Suche auf dem Handy | keine | Lupe in der Kopfzeile |

**Startseite.** Rechts im ersten Bildschirm steht ein Foto, davor die Testsieger-Liste. Ihre
Zeilen führen jetzt zu den Tests, vorher waren sie nur Text. Der Abschnitt „Touch-Steuerung
kostet dich Spiele" zeigt zwei helle Fotos statt zweier dunkler PNG, „Zocken, wo du gerade
bist" ein Foto statt eines Produktbilds. Auf dem Handy stehen die drei Zahlen nebeneinander
statt untereinander. Die sechs Kategorie-Karten stehen in zwei Dreierreihen, vorher blieb
eine allein übrig.

**Kopfzeile, alle Seiten.** Die blaue Leiste zeigt auf dem Handy ihre drei Aussagen
nacheinander statt untereinander, eine Runde lang, dann steht sie. Beim Scrollen läuft sie
aus dem Bild, Logo und Navigation bleiben. `data-active` am `<header>` wird jetzt gelesen,
bis dahin markierte die Navigation auf 103 von 113 Seiten nichts.

**Schmale Handys.** Bei 320 px Breite ließ sich jede Seite seitlich schieben. Überall war die
Kopfzeile schuld, auf zehn Seiten zusätzlich eine breite Tabelle (alle sieben Duelle, Black
Friday, Preisartikel, Kishi V1; bis 370 px). Jetzt passt jede Seite: 113 Seiten bei 320 und 360 px
gemessen, keine breiter als der Bildschirm.

**Handy im Querformat.** Das Foto steht dort neben dem Text. Darüber lag die Überschrift unter dem
Bildschirmrand (422 px bei 390 px Höhe, jetzt 224).

**Texte.** „500 Suchen/Monat", „5.000 Suchen/Monat DE", „500/Monat" und viermal
„meistgesucht" waren Zahlen und Aussagen aus der Keyword-Planung, dazu ein Satz über
„Suchanfragen" im GameSir-Artikel. Keine davon war auf der Seite belegt. An ihrer Stelle
steht, was ein Besucher wissen will („4 Sets im Vergleich", „Marke unseres Testsiegers").

**Rangfolge.** Startseite und `/controller/` nannten den Kishi V3 als Platz 2,
`/controller/beste/` begründet dort den X5 Lite. Jetzt gilt überall die Reihenfolge der
Bestenliste (`gen_bestenliste.LISTEN`).

**Nebenbei gefunden:** Das Vorschaubild des Geschenke-Artikels im Blog verwies noch auf die
`.svg`, die am 20.12. durch ein `.jpg` ersetzt wurde. Gefunden vom neuen Bild-Gate.

## Wie

1. **Höhe aus dem CSS statt aus dem Inhalt.** Die statische Kopfzeile trägt nur den
   Schriftzug, `main.js` setzt Bildmarke und Suchfeld dazu. Solange die Höhe aus Inhalt und
   Innenabstand kam, waren beide Fassungen verschieden hoch, und jede Seite sprang.
2. **Fotos als WebP und JPEG in zwei Breiten** (480 und 800 px), der Browser wählt. Das Foto
   im ersten Bildschirm lädt mit Vorrang, alle anderen erst beim Scrollen. Erzeugt mit
   `cwebp -q 80` und `sips` aus `SPC-Gaming-Visuals/pins/`.
3. **Produktbilder der Karten in 480 statt 1.500 px.** Der Bildserver des Katalogs liefert
   die Größe über ein Kürzel im Dateinamen. `main.js` setzt es beim Einblenden ein,
   `products.json` bleibt unverändert. Kommt das kleine Bild nicht, lädt das große.
4. **Die Probe aus dem Fusszeilen-Paket musste mitlernen.** `kopf_fuss_probe.js` ließ an der
   Kopfzeile nur `innerHTML` zu und brach ab, sobald `main.js` `data-active` las. Sie bekommt
   jetzt die `data`-Merkmale jeder Seite mitgegeben.

## Warum so

**Kein Einblenden beim Scrollen.** Es war fertig gebaut, geprüft und in den Plan
geschrieben. Dann stand es beim Nachlesen in §A7: „kein Scroll-Fade-in (bewusste
Entscheidung 08.07.)". Der Auftrag „mehr Leben" hebt das nicht auf, also ist es wieder raus.
Neu ist das Gate dahinter.

**Erzeugte Fotos, aber beschriftet.** §A7 will Emotion über echte Testfotos. Die gibt es
noch nicht. Yasins Wunsch nach emotionalen Bildern ist mehrfach und ausdrücklich. Deshalb:
ja, mit Beschriftung im Bild, ohne bestimmtes Produkt und nie auf Produkt- oder Testseiten.
So steht es jetzt im Gesetz, für jedes neue Bild. Die 17 älteren erzeugten Bilder tragen
keine Beschriftung; das Gesetz nennt sie verletzt, ändern soll es Yasin. Die Ausnahme hängt an
der Seite und am Dateinamen ohne Breite und Endung: Ein erzeugtes Bild mit neuem Namen ist ohne
Beschriftung auch auf einer alten Seite rot.

**Die alten PNG bleiben liegen.** Keine Seite nutzt sie mehr. Vorschaudienste und Pinterest
haben ihre Adressen gespeichert, löschen würde dort Lücken reißen.

## Verify

* `verify.py` grün, dazu die sechs anderen CI-Gates, auch mit den Versionen der CI (Python
  3.12, node 22). 21 Generatoren und Syncs dreimal gelaufen, 0 Befunde.
* **116 Gegenproben, alle wie erwartet**, davon 11 grüne Kontrollen: feste Höhen der
  Kopfzeile, Wechsel der Leiste, Einblenden beim Scrollen, fehlende Bilder, Foto im ersten
  Bildschirm, Beschriftung und Ort erzeugter Fotos, Rangfolge, Suchvolumen, `data`-Merkmale
  in der Probe, fehlende Dateien.
* Produktbilder: 42 von 42 Adressen werden verkleinert, 10 Sonderfälle richtig.
* Angesehen: 14 Seitentypen je am Desktop (1440 px) und auf dem Handy (375 px), dazu 768 und
  1024 px, Handy im Querformat und die Startseite ohne JavaScript.
* Im echten Arbeitsstand noch einmal im Browser (Startseite bei 1440 und 375 px, iPhone-Hub und
  Blog bei 375 px): kein kaputtes Bild, keine Meldung in der Konsole, nichts breiter als das
  Fenster, die Seitenhöhe bleibt beim Scrollen gleich. Amazons Bildserver liefert die kleinen
  Fassungen wirklich: Im iPhone-Hub kamen 24 von 25 Produktbildern 480 px breit an.

**Was die Gates nicht können** (steht auch an ihnen): Sie haben keinen Browser. Eine Regel
mit anderem Selektor oder im `<style>` einer Seite kann die festen Höhen aufheben. Ein Einblenden,
das von Hand am Scroll-Ereignis hängt, erkennen sie nicht, ein Suchvolumen in anderen Worten auch
nicht. Als erzeugt gilt jede eigene Bilddatei außerhalb weniger benannter Orte; der gemischte Ordner
`ratgeber/` bleibt ungeprüft, und ein neues Bild unter einem alten Namen fällt nicht auf,
auch nicht mit anderer Breite oder Endung. Ob
eine Beschriftung zu sehen ist, wissen sie nicht. Die Breite auf schmalen Handys
misst kein Gate, nur ein Lauf von Hand.

## Prüfläufe

**Erster Lauf: BLOCKIERT, fünf Gründe.** Zahlen und Messungen hat er bestätigt.

* Das neue Gesetz verlangte eine Beschriftung für alle erzeugten Bilder, 17 ältere tragen
  keine. Und §C3 erlaubte erzeugte Bilder gar nicht. Beides steht jetzt so da, wie es ist.
* `verify.py` brach an vier Stellen ab, wenn eine Datei fehlte oder kaputt war, statt es zu melden.
* Die neuen Gates fingen weniger, als ihre Kommentare sagten: `height: max-content`, eine
  Leiste ganz ohne Verzögerung, `ViewTimeline`, ein Foto mit zweiter Klasse, „500
  monatliche Suchanfragen". Jetzt verlangt jedes die richtige Form, statt falsche zu suchen.
* Sieben falsche Angaben, darunter „eine Datei, die es nie gab" und 130 statt 131 px.

**Zweiter Lauf: BLOCKIERT, sieben Stellen.** Fast immer versprach ein Text mehr, als stimmte.

* „Jetzt passt sie" galt für zehn Seiten nicht. Gemessen war es auf zehn Seitentypen, nicht auf
  allen Seiten.
* Die Ausnahme für alte Bilder galt für ganze Seiten statt für die 17 Motive. Ein neues Bild ohne
  Beschriftung blieb dort grün.
* Das Scroll-Verbot kannte zwei neue CSS-Eigenschaften nicht und las nur eine CSS-Datei und einen
  Ordner mit Skripten.
* Zwei Kommentare an den Gates versprachen mehr, als gelesen wird („jede Regel", „Attribute").
* Der Kommentar zur Fotohöhe war in beiden Teilen falsch, und das Querformat war wirklich schlechter
  als vorher.
* Drei Zählfehler in den Notizen.

Dazu aus den Hinweisen: Das Gate zur Rangfolge liest jetzt auch die Sortiernummer, die ItemList und
die Namen im ersten Bildschirm, und die Lupe sagt immer, was der nächste Tipp tut.

**Dritter Lauf: BLOCKIERT, zwei Stellen.** An der Seite selbst fand er nichts Falsches.

* Das Gate für erzeugte Bilder kannte eine Liste von Ordnern, in denen sie liegen. Ein neues Bild in
  einem neuen Ordner blieb grün, ebenso eines, dessen Name auf eine Zahl endet
  (`black-friday-2027.jpg`): Die Zahl galt als Bildbreite. Jetzt ist die Liste umgedreht, und als
  Breite zählen nur 480, 640, 800 und 1200.
* „Jede Datei gibt es" galt nur für Adressen, die mit `/` beginnen. Relative löst das Gate jetzt auf.

Drei Hinweise sind mit umgesetzt: „500 je Monat", ein umbenanntes `@keyframes` und Sortiernummern,
die ganz fehlen.

**Vierter Lauf: BLOCKIERT, freigegeben mit sieben Ersetzungen.** Vier Sätze und zwei Kommentare
sagten „Dateien" oder „eine der vier Breiten", wo das Gate den Namen ohne Breite und Endung
vergleicht. Und eine eigene Adresse ohne Protokoll (`//smartphone-controller.com/…`) lief am
Gate vorbei. Der Wortlaut des Prüfers ist unverändert übernommen, der Baum hatte danach genau
die Prüfsumme des freigegebenen Stands. Nur diese Zeilen und der Browser-Absatz kamen dazu.

## Gelernt

* **Vor dem Bauen das Gesetz lesen, nicht danach.** Ein Tag Arbeit am Einblenden war
  umsonst. Ein Gesetz ohne Gate wird übersehen, auch von dem, der es aufgeschrieben hat.
* **Zwei Fassungen desselben Elements brauchen eine gemeinsame Höhe.** Sonst springt die
  Seite, und keine Prüfung des Inhalts findet es (Patterns P-12, Punkt 6).
* **Zahlen aus der Planung gehören nicht auf die Seite.** Suchvolumen hilft uns beim
  Entscheiden. Ein Besucher liest „500 Suchen/Monat" und weiß nicht, was das soll.
* **„Gemessen auf zehn Seitentypen" ist keine Aussage über alle Seiten.** 113 Seiten zu messen dauert
  mit vier Browsern nebeneinander keine Minute.
* **Eine Ausnahme so eng fassen wie ihr Grund.** Der Grund waren 17 Motive, die Ausnahme waren 18
  ganze Seiten.
* **Aufzählen, was erlaubt ist, nicht, was verboten ist.** Eine Liste der Orte für erzeugte Bilder
  veraltet mit dem nächsten Ordner. Eine Liste der Ausnahmen wird rot, sobald etwas Neues dazukommt.
* **Ein neues Gesetz zuerst am Bestand messen.** Sonst ist es am Tag seiner Geburt gebrochen,
  und niemand weiß es.
* **Eine Rangfolge steht an einer Stelle.** Drei Seiten mit drei Reihenfolgen nehmen jeder
  einzelnen die Begründung.

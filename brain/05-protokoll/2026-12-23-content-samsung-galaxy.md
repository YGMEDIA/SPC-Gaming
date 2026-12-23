# 2026-12-23 · Content · Controller fürs Samsung Galaxy

## Was

**Neu:** `/blog/controller-samsung-galaxy/`

* Maße von 39 Galaxy-Handys und drei Tablets, alle von Samsungs eigenen Seiten. Als Tabelle, und acht Geräte als Umriss im selben
  Maßstab.
* Die elf lieferbaren Android-Controller, zu denen das Angebot eine Klemmweite nennt, als Balken. Daneben steht, wie viel Platz beim
  längsten Handy für die Hülle bleibt.
* Drei Dinge, an denen es hakt: Hülle, Kamera und die Automatische Sperre.
* Sechs Kaufkarten. Auf dem Schild steht das Handy aus der Rezension.
* Z Fold, Z Flip und Galaxy Tab, dazu das Koppeln von Xbox- und PS5-Controllern.

**Berichtigt:** Auf der Android-Übersicht stand, mit Samsung DeX oder Game Booster liefen Controller „besonders rund". Dafür gab es keine
Quelle. Jetzt steht dort der Link zum Artikel.

**Ergänzt:** `/blog/controller-verbindet-nicht/` nennt die Automatische Sperre. Die Startseite führt mit einem Streifen unter den
Kategorien zum Artikel, der Hüllen-Artikel, der Tablet-Artikel und `/gaming-phones/` mit einem Link im Text.

**Datenkern:** Der Razer Kishi V3 Pro hat jetzt eine Handylänge, „bis 210 mm" (Angebot vom 08.07.2026, Seite 4). Bisher fehlte sie, weil dort nur
die Obergrenze steht. Beim abxylute S8 gilt eine reine Obergrenze schon lange.

## Vorher gemessen

* 15 Seiten nannten ein Samsung, keine davon ein Maß.
* Google schlägt zu „controller samsung galaxy" mehr als zehn Modelle vor, darunter S25 Ultra, A55, Z Fold 7 und Tab A11. Eine Seite dazu hatten
  wir nicht.
* Die 32 Modelle der S- und A-Reihe sind 146,0 bis 168,0 mm lang. Jeder der elf Controller reicht so weit, der GameSir X2s genau.
  Die Frage „Ist mein Galaxy zu lang?" hat also fast immer dieselbe Antwort. Deshalb geht es im Artikel vor allem um das, woran es
  wirklich hakt.

## Wie

* **`scripts/galaxy.py`:** 49 Zeilen mit Maßen, jede mit der Samsung-Seite, von der sie kommt. Daraus baut das Skript Umrisse, Balken und
  Tabellen. Die Klemmweiten liest es aus `products.json`.
* **`scripts/sync_galaxy.py`** setzt die drei Bausteine in den Artikel.
* **Das Titelbild** ist eine eigene Zeichnung: vier Handys, davor ein ausziehbarer Controller.
* **Gates, neu:**
  * Jede Zeile muss mit demselben Maß und derselben Quelle in der Belegdatei stehen. Umrisse, Balken und Tabellen werden an der fertigen
    Seite zurückgelesen.
  * Passt ein Modell der S- oder A-Reihe nicht mehr in jeden der elf Controller, wird es laut. Ebenso, wenn eine von vier Aufzählungen im
    Text nicht mehr stimmt: für welche Controller das Z Fold8 zu kurz ist, bei welchen es knapp wird, welche an ein Tab A9 reichen, zu
    welchen das Angebot keine Untergrenze nennt.
  * Im Artikel darf jede Zahl vor mm oder cm nur ein Maß, eine Klemmweite oder der Platz dazwischen sein. Auf der ganzen Site gilt: Steht sie
    im selben Satz oder in derselben Tabellenzeile wie ein Galaxy-Modell, muss sie zu diesem Modell gehören oder eine Klemmweite sein. „Z Fold 7",
    „Fold7" und „S25 Plus" zählen mit, ebenso Sätze mit „ca." und „165,3-mm-Handy". Ein Galaxy, das wir noch nicht führen, hat kein Maß, auch wenn
    „Galaxy" nicht davorsteht („S21 FE", „Samsung A15", „XCover7"). Trennt ein Komma zwei Modelle, gehört jede Zahl zu ihrem Teil. Nicht gelesen
    werden dort ganze Zahlen unter 100 mm und Kommazahlen unter 4 mm.
  * „39 Galaxy-Handys", „elf Controller mit Klemmweite" und „32 Modelle der S- und A-Reihe" werden überall nachgezählt, wo sie so dastehen.
  * Das alles gilt auch für Titel, Suchtext, Bildtexte, Schema und `llms.txt`.
  * Die Quellen beider Artikel stehen unter Schutz, der Satz zu DeX darf nicht zurückkommen.
* **Zwei Gates vom vorigen Paket sind strenger:** `stickdrift.py` und `verzoegerung.py` ließen Werbesätze durch, in denen selbst eine Verneinung
  steht („Latenzfrei spielst du nicht nur zu Hause"). Die neue Fassung ist vom Prüfer jenes Pakets. Hier lief sie gegen 53
  eigene Sätze: Vorher kamen neun falsche durch, mit seiner Fassung sechs, nach ein paar ergänzten Wörtern noch zwei. Zwei falsche Alarme sind weg.

## Warum so

**Warum „der Länge nach":** Ob ein Handy wirklich sitzt, hängt auch an Hülle, Kamera und Stecker. Das rechnet keine Tabelle aus.

**Warum Handys auf den Schildern stehen:** Zu jedem gibt es eine Rezension, am Bild nachgelesen. Der Artikel sagt dazu, dass es einzelne
Erfahrungen sind und keine Messungen von uns.

**Warum die Automatische Sperre nur ein Versuch ist:** Samsung schreibt, dass sie Befehle über das USB-Kabel blockiert. Bei den Maximalen
Einschränkungen warnt Samsung USA allgemein vor Problemen mit Zubehör. Controller nennt keine Quelle. Der Artikel sagt deshalb, dass man sie
zum Testen ausschaltet und danach wieder einschaltet.

**Warum nichts zu „Pause USB Power Delivery" im Artikel steht:** Die Funktion hält das Handy beim Laden kühler. Mit Controllern bringt sie
keine Quelle in Verbindung.

**Warum zum offenen Fold so wenig steht:** Wir kennen dazu eine Rezension, der Controller war kostenlos, und die Fotos von Android Central. Beides steht
dabei. Zu zwei weiteren Controllern am Fold7 schreiben Käufer nicht, ob es offen war. Auch das steht dort.

## Verify

* `verify.py`: 132 Seiten, 276 JSON-LD-Blöcke, 42 Produkte, 0 Fehler, 0 Warnungen. Die sieben Prüfungen des Deploys sind grün, mit dem Python
  auf diesem Mac und mit 3.12.
* 655 Gegenproben an Kopien in 13 Sätzen, 60 davon neu für dieses Paket, auf dem Stand vor dem zweiten Prüferlauf: 654 wie erwartet. Bei der
  einen (ein kaputter Eintrag in `products.json`) brach `galaxy.py` ab. `verify.py` nannte das Produkt, meldete die Maße aber als ungeprüft.
  Behoben.
* Danach haben sich drei Gate-Skripte geändert, drei Sätze im Artikel, vier Zeilen in der Belegdatei und dieses Protokoll. Damit liefen die
  abweichende Probe und die beiden Sätze zu diesen Gates noch einmal (127 Proben): alle wie erwartet. Zuletzt kam eine Regel in
  `stickdrift.py` dazu (dritter Lauf). Mit ihr liefen die 19 Proben zu Stick-Drift ein weiteres Mal: alle wie erwartet.
* An den fertigen Seiten: 42.704 Texte mit genug Kontrast (116 Seiten bei 375 und 1280 px), keine Seite breiter als der Bildschirm (320 und
  360 px), 29 Generatoren ändern beim zweiten Lauf nichts.
* Angesehen: der Artikel bei 375 und 1280 px. Beim Laden verrutscht nichts (CLS 0).

**Was die Gates nicht sehen:**

* ob eine Rezension wirklich sagt, was auf der Karte steht (das steht nur in der Belegdatei)
* ein falsches Maß, das zufällig auch eine Klemmweite ist („Das S25 ist 168 mm lang"), im Artikel auch das Maß eines anderen Handys, wenn keines
  danebensteht („150 bis 168 mm")
* ein Maß ohne Einheit
* einen zweiten Satz ohne Modellnamen („Es ist 165,1 mm lang")
* welches Maß gemeint ist: „Das Z Fold8 ist zugeklappt 161,4 mm lang" bleibt grün, die Zahl gehört zum aufgeklappten
* zwei vertauschte Klemmweiten („GameSir G8 Plus (ab 130 mm) und die beiden ShanWan (ab 125 mm)") und zwei vertauschte Maße ohne Komma dazwischen
  („Das S26+ misst 163,6 mm und das S26 Ultra 158,4 mm")
* alte Modelle, wenn „Galaxy" fehlt („Ein S9 ist 147,7 mm lang", „Das Note 20"). S8 und M15 allein sind bei uns Controller
* manche Schreibweise mit Bindestrich („Samsung-S25", „Galaxy-S9", „S25-Modell")
* im Artikel die meisten ganzen Zahlen unter 100 mm, sie kommen irgendwo als Breite, Dicke oder Platz vor
* die vier Aufzählungen und den Satz zu DeX in anderen Worten
* bei Drift und Verzögerung Werbung in anderen Worten: „Mit Kabel ist Latenz kein Thema", „Die Latenz liegt bei null", „Tschüss, Stick-Drift"

**Rot, obwohl es stimmt:** ein iPhone oder Pixel mit seinem Maß im selben Satz, ein Unterschied mit Komma („15,9 mm länger als das
S25"), eine ganze Reihe („Die Galaxy S25-Serie misst 146,9 bis 162,8 mm") und eine Klemmweite, die nicht in `products.json` steht. Dann zwei Sätze
daraus machen. Rot bleibt ein fremdes Handy, das wie ein Galaxy heißt („Oppo A98").

## Prüfer

**Erster Lauf: blockiert,** vier Befunde und 13 Hinweise, alle übernommen:

* Im Artikel stand, zum aufgeklappten Z Fold7 im Controller gebe es kein Foto. Android Central zeigt welche.
* USB-Kabel und automatisches Wiederverbinden stehen bei Samsung nur beim Moga-Controller. Für den PS5-Controller ist Sony die Quelle.
* Elf statt zehn Controller nennen eine Klemmweite. Beim Kishi V3 Pro steht im Angebot nur die Obergrenze.
* Das Maß-Gate ließ viele Schreibweisen durch.

**Zweiter Lauf:** Das Maß-Gate übersah ein Modell, das wir nicht führen, wenn „Galaxy" nicht davorsteht (18 von 27 Sätzen kamen durch), und zwei
neue Ausnahmen im Drift-Gate ließen sieben Werbesätze durch, die vorher auffielen. Beides ist behoben. Gezählt hat der Prüfer danach mit eigenen
Sätzen:

| Gate | falsche Sätze | davon übersehen | richtige Sätze | davon rot |
|---|---|---|---|---|
| Maße | 96 | 3, alle oben genannt | 61 | 0 |
| Drift | 38 | 7 (vorher 11) | 28 | 2 |
| Verzögerung | 29 | 7 (vorher 19) | 19 | 2 |

Eine Gegenlesung mit 62 weiteren Sätzen fand noch einen Werbesatz, der vorher auffiel und jetzt durchkam („Vor Drift schützt kein Controller in
dieser Preisklasse besser"). Auch der ist wieder rot.

**Dritter Lauf:** Dieselbe Ausnahme ließ noch mehr durch, zum Beispiel „Vor Drift schützt kein Controller unter 50 € besser" und „… kein Stick wie
dieser". Von 18 solchen Sätzen kamen zwölf durch, live war es einer. Die Ausnahme sucht jetzt im ganzen Teilsatz nach einem Vergleich, seitdem kommt
wieder nur der eine durch.

## Offen

* Neue Galaxy-Modelle nachtragen, wenn sie erscheinen. Steht in LOOP-STATE.
* Zu Razer Kishi V3, Kishi Ultra und Trust GXT 735G nennt das Angebot keine Klemmweite. Razer nennt seine auf der eigenen Seite. Ob
  Herstellerseiten als Quelle zählen, entscheidet Yasin.

## Gelernt

* **Auch das Foto in einer Rezension kann erzeugt sein.** Zum Z Fold7 zeigt eine Rezension den abxylute S8 am aufgeklappten Handy. Im Bild steht
  klein „AI-generated content". Als Beleg zählt seitdem nur, was jemand schreibt (§A5).
* **Eine Reihenfolge ist keine Maßangabe.** Samsung druckt mal Höhe, Breite, Dicke und mal Breite, Höhe, Dicke. In der Belegdatei steht deshalb
  der Wortlaut neben den sortierten Zahlen.
* **Erst rechnen, dann schreiben.** Der Artikel war als Tabelle „Modell gegen Controller" gedacht. Die Rechnung ergab überall „passt", also wäre
  sie nutzlos gewesen.

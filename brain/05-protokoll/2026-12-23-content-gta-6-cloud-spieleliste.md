# 2026-12-23 · Content · GTA 6 auf dem Handy, Cloud Gaming und Spieleliste neu

## Was

**Neuer Artikel** `/blog/gta-6-auf-dem-handy/`. Das Spiel ist am 19.11.2026 erschienen, eine Handy-Version gibt es nicht.
Mit einer PS5 oder Xbox Series X|S geht es trotzdem. Der Artikel zeigt je Konsole vier Schritte, welcher Controller dazu
passt, woran es unter Android hakt und dass „GTA 6 APK" eine Fälschung ist.

**Neu geschrieben:**

* `/blog/cloud-gaming-smartphone/`: vier Wege mit Kosten, Spielzeit, Tempo und Controller, dazu eine Grafik zum Internet.
* `/blog/welche-spiele-controller/`: 23 Spiele, für iPhone und Android je eine Angabe, bei jedem Spiel mit Quelle.

**Startseite:** Das blaue Band nennt GTA 6 und zeigt eine eigene Zeichnung statt eines Produktfotos. Der Magazin-Block hat
einen großen Beitrag und vier kleine, alle mit Bild.

**Kaufkarten:** 14 in den drei Artikeln. Damit hat jeder der 21 Artikel welche, `OHNE_KARTEN` ist leer.

**Auf anderen Seiten berichtigt:** Backbone One – PlayStation Edition („Perfekt für PS5 Remote Play" hieß: Sony nennt ihn
dafür), G8 Plus (Schwäche unter Android ergänzt), Scuf Nomad, Trust GXT 735G (PS Remote Play laut einer Rezension nur am iPhone),
GameSir oder Backbone, iPhone 15 und 16, Konsolen-Controller verbinden, Controller verbindet nicht, Trigger bei PUBG Mobile,
die Übersichten für iPhone und Android.

Titel und Beschreibung haben nur die zwei neu geschriebenen Artikel gewechselt, beide stehen nicht auf der Sperrliste.

## Vorher gemessen

Die beiden alten Artikel nannten keine einzige Quelle. Beim Nachsehen fiel auf:

| Stand auf der Site | Stimmt |
|---|---|
| Genshin Impact geht unter Android nur mit einer Zusatz-App | Seit Version 5.5, März 2025, geht es ohne |
| Fortnite gibt es am iPhone nur aus der Cloud | In der EU seit August 2024 im Epic Games Store |
| PS Remote Play gibt es offiziell nur auf iOS | Sony bietet die App für beide an |
| Xbox Cloud Gaming braucht Game Pass Ultimate | Alle drei Stufen haben es, seit November 2026 mit Stundengrenze. Einiges geht ohne Abo |
| Google Play hat eine Kategorie „Controller-Unterstützung" | Es ist der Hinweis „Gamepad" |
| „Die komplette Konsolen-Bibliothek" (Startseite) | Kein Dienst hat alles, GTA 6 kommt nicht aus der Cloud aufs Handy |
| Beim Scuf Nomad ist die Verzögerung spürbar | GameStar und GamingTrend bemerkten im Test keine nennenswerte |

**Warum GTA 6:** Die Suchvorschläge in Deutschland kennen „gta 6 auf handy", „kann man gta 6 auf dem handy spielen" und
„gta 6 remote play". Ein Suchvolumen dazu haben wir nicht gemessen.

## Wie

* **Spieleliste:** Tabelle und Regel in `scripts/spiele.py`, `sync_spiele.py` setzt Überblick, Karten und die Liste
  „welches Spiel nennt deinen Controller". Fünf Stufen: ja, mit Haken, berichtet, nein, nichts gefunden.
* **Bilder:** Drei Titelbilder als Vektorgrafik selbst gezeichnet, Ordner `assets/img/zeichnung/`. Kein KI-Foto, kein
  Bild aus einem Spiel, keine Marke. Zwei alte Köpfe mit fremden Marken (Apfel und „SAMSUNG", eine Lobby wie in Fortnite)
  sind damit nirgends mehr eingebunden.
* **Tag statt Monat:** Unter diesen drei Artikeln steht der Tag. „Stand Oktober 2026" ist der Stand der Preise und passte
  nicht zu einem Spiel vom November.
* **Gates, neu:**
  * Jedes Spiel hat eine Angabe für iPhone, eine für Android und mindestens eine fremde Quelle. Geprüft an der Tabelle
    und noch einmal an der fertigen Seite.
  * Die Frage „Welche iPhone-Spiele unterstützen Controller nativ?" auf der iPhone-Übersicht darf kein Spiel nennen, das
    laut Tabelle am iPhone nicht auf „Ja" steht. Den übrigen Text dort prüft niemand.
  * Ein grüner Haken auf einer Kaufkarte darf kein Spiel nennen, das laut Tabelle unklar ist oder nicht geht. Gelesen wird
    das Schild, nicht der Satz darunter. Ob es am iPhone oder nur unter Android geht, prüft das Gate nicht.
  * Beide kennen die 23 Spiele der Tabelle und neun Kurznamen (`KURZ`). Ein anderes Spiel, etwa Free Fire, fällt nur auf den
    Karten der Spieleliste auf.
  * In drei Artikeln und auf der Seite zum Scuf Nomad stehen 34 Quellen unter Schutz, darunter alle Seiten von Activision,
    Sony, Xbox und NVIDIA (`_QUELLEN_JE_SEITE`). Verschwindet eine ganz von der Seite, wird es rot. Steht sie unten noch bei
    den Quellen, fällt ein fehlender Link im Text nicht auf.
  * Was im FAQ-Schema steht, steht auch auf der Seite. Geprüft sind 82 Seiten mit 293 Fragen. Einen Fehler gab es heute nicht.
  * Steht ein Tag unter der Überschrift, ist es der aus dem Schema.
  * Zwölf widerlegte Sätze dürfen nicht zurückkommen.
  * Bluetooth auf Kaufkarten, Vorschlag aus der letzten Prüfung: Bei einem Gerät ohne Bluetooth fällt das Wort jetzt
    auf, sobald es anders als in „Bluetooth hat er nicht" vorkommt.
  * Steht im Datenkern „iPhone 15+", wie beim EasySMX M15, muss die Karte „iPhone ab 15" sagen, auch wenn das Gerät
    Bluetooth hat. Bisher sah das Gate nur Geräte ohne Bluetooth, gefunden hat es eine eigene Probe. Den festen Stecker selbst
    kennt es nicht: Beim Backbone Pro fehlt die Angabe im Datenkern, dort bliebe es still. Er steht heute auf keiner Kaufkarte.
* **Produktseiten können Quellen zeigen:** `quellen=[…]` in `gen_content.py`. Zuerst beim Scuf Nomad, der sich auf zwei fremde
  Tests stützt.

## Warum so

**Warum zuerst „nimm den Controller, den du hast":** Für Android nennt Sony nur die eigenen Controller und einen von
Backbone. Wer hier einen zum Einspannen kauft und die App reagiert nicht, schickt ihn zurück und glaubt uns nie wieder.

**Warum „nichts gefunden" eine eigene Stufe ist:** Bei Genshin Impact und Diablo Immortal steht im App Store nichts von
Controllern, und beide unterstützen sie. Schweigen ist kein Nein.

**Warum ein Händler als „nennt" auf der Karte steht:** Das abxylute S8 wirbt mit PS Remote Play, unter Android bestätigt es
bei uns niemand. Deshalb steht dort ein Fragezeichen und kein Haken.

**Warum Zeichnungen:** Ein KI-Foto neben einem echten Spiel sieht aus wie ein Bildschirmfoto davon. Eine Zeichnung nicht.

## Verify

* `verify.py` GRÜN, 0 Fehler, 0 Warnungen: 131 Seiten, 273 JSON-LD-Blöcke, 42 Produkte.
* 115 Seiten bei 320 und 360 px, 230 Messungen: nichts zu breit. Kontrast bei 375 und 1280 px: kein Text unter der Grenze.
* Gegenproben, bei denen ein Fehler absichtlich eingebaut wird: 524 auf dem Stand vor der zweiten Prüfung. Eine wich ab, dort
  schlug das Gate an und nur mein erwartetes Wort war falsch. Nach der Korrektur liefen die vier Sätze noch einmal, deren
  Gates sie berührt: 196 Proben. Eine suchte noch den Satz von vor der Korrektur; angepasst lief sie wie die anderen durch.
  Ein früherer Lauf hatte eine echte Lücke gefunden, den EasySMX M15 ohne Hinweis aufs iPhone. Sie ist zu.
* 27 Skripte zweimal hintereinander: Beim zweiten Mal ändert sich nichts.
* Die sieben Gates der Veröffentlichung sind grün, mit der Python-Version von hier und mit der von GitHub.

**Was die Gates nicht sehen:** ob eine Quelle heute noch dasselbe sagt, und ob ein Satz sie richtig wiedergibt. Dafür gibt
es die Belegdatei `03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md`.

## Prüfer

Ein Prüfer in frischem Kontext, zwei Runden, beide Male erst blockiert.

* **Runde 1:** fünf Funde und 18 Hinweise, alle übernommen. Darunter waren iOS 17.6 statt 17.4 für Fortnite und Genshin Impact, das
  unter Android auch per USB läuft.
* **Runde 2:** fünf Funde und zehn Hinweise. Zwei Funde betrafen Kaufkarten: „Mit dem Game Pass getestet" klang nach einem
  eigenen Test, und „Welches Handy, steht dort nicht" stützte sich auf Rezensionen, die auf dem Abzug abgeschnitten sind.
  Drei betrafen dieses Protokoll: Es versprach mehr, als die Gates prüfen.
* Den Korrekturvorschlag aus Runde 2 samt den Hinweisen 1 bis 8 haben wir unverändert übernommen, damit hatte der Prüfer keinen
  Einwand mehr. Weil die Sätze von ihm stammen, hat sie danach jemand anderes gelesen: die drei Rezensionen am Bild, die
  Webseiten an der Quelle. Die Hinweise 9 und 10 kommen mit dem nächsten Paket.

## Offen

* **Preise und Stunden** bei Xbox und NVIDIA im Februar 2027 nachsehen.
* **GTA 6 aus der Cloud am Handy:** Nennt Xbox oder Sony eines Tages das Handy, stimmen mehrere Stellen nicht mehr. Welche,
  steht am Ende der Belegdatei. Einmal im Monat nachsehen.
* **Yasin:** `/redaktion/` und `/ueber-uns/` sagen, die 13 Testmodelle seien wochenlang auch in Cloud-Gaming-Sitzungen gelaufen.
  Der Cloud-Artikel sagt „Ausprobiert haben wir die Dienste damit nicht". Eins von beiden stimmt nicht. Auf beiden
  Seiten steht auch, die Testmodelle liefen in PUBG Mobile. Unser PUBG-Artikel sagt: offiziell nicht mit Controller, und rät ab.
* **Bei Google Play haben wir nichts nachgesehen,** die Seiten waren nicht lesbar.
* Die Dateien der zwei alten Titelbilder liegen noch in `assets/img/hero/`.
* **Scuf Nomad:** Nach „scuf nomad test" suchen laut Keyword-Liste 700 Menschen im Monat. Zwei Tests liegen jetzt vor.

## Gelernt

* **Eine Angabe ohne Quelle altert unbemerkt.** Was zu Genshin Impact dort stand, war einmal richtig. Mit Quelle und Tag
  daneben sieht man, wann man nachsehen muss.
* **Erst suchen, dann „nichts gefunden" schreiben.** Honkai: Star Rail und Wuthering Waves standen im Entwurf schon unter
  „keine Angabe", weil der App Store schweigt. Eine Suche je Spiel hat beide gerettet.
* **Ein Artikel von vor dem Update sagt nichts über die Zeit danach.** Pocket Tactics schrieb zwei Wochen vor dem Update, Genshin
  Impact nehme unter Android nur kabellose Controller. Android Police schrieb danach: Per USB geht es auch.
* **Zwei Quellen, die voneinander abschreiben, sind eine.** Für Fortnite am iPhone nannte ComputerBase iOS 17.4, dieselbe Zahl wie
  Epics Hilfe. WinFuture fiel am selben Tag auf, dass der Store in Wahrheit 17.6 verlangt.
* **Auch eine Warnung braucht einen Beleg.** Beim Scuf Nomad rieten wir von Shootern ab, weil Bluetooth zu langsam sei. In
  zwei Tests störte das nicht, gestört haben die zu lockeren Sticks.

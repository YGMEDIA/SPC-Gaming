# 2026-12-22 · Content · abxylute S8: falsche Bauform korrigiert, viertes Tablet-Modell

## Was

Unsere Seite zum abxylute S8 beschrieb ein anderes Gerät als das, das der Link verkauft.
Sie nannte ihn ein „klassisches Gamepad ohne Klemme" und führte den fehlenden Handy-Halter
als Schwäche. Yasins eigener Amazon-Abzug vom 08.07.2026 zeigt zwei ausziehbare Griffe mit
einem Gerät dazwischen und nennt Tablets bis 216 mm beziehungsweise 8,8 Zoll.

| Stelle | Vorher | Jetzt |
|---|---|---|
| `/produkte/abxylute-s8/` Fließtext | „Als reiner Bluetooth-Controller hat er keinen Telefon-Halter integriert" | „Das Gerät sitzt zwischen zwei ausziehbaren Griffen", mit Maß und Quelle |
| dort: Schwächen | „Kein integrierter Handy-Halter (separater Ständer nötig)" | Tablet-Grenze · nur Bluetooth (kein Durchladen, etwas mehr Verzögerung) · weckt die Switch 2 laut einer Rezension nicht · Vibration laut Kundenstimmen gemischt |
| dort: FAQ und FAQPage-Schema | „Der S8 ist ein klassisches Gamepad ohne Klemme" | „Passt mein Handy oder Tablet in den S8?" |
| `/controller/universal/` Text, FAQ, Schema | S8 unter „Klassische Gamepads … brauchen einen Handy-Ständer" | S8 unter den Teleskop-Controllern |
| `/controller/android/` Text | „klassische Gamepads (8BitDo, Mars Gaming) mit Handy-Halterung" | nur der MGP-BT2, der 8BitDo Ultimate 2C hat keine |
| `products.json` | `claim` ohne Bauform, `worksOn` ohne `tablet` | `claim` nennt Griffe und 8,8 Zoll, `worksOn` mit `tablet` |
| `/controller/tablet/` | drei Modelle, 652 Wörter | vier Modelle, 768 Wörter, beide Maße des S8 ohne Auslegung |
| `blog/controller-fuer-tablet/` | fünf falsche Aussagen | elf Textstellen nachgezogen, siehe unten |
| Pinterest-Pin `de-tablet` (Vorlage in `gen_pins.py`) | „Nur 3 von 28 Controllern passen ans Tablet" | 4 von 28, Untertitel neu. **Der veröffentlichte Pin ist noch der alte**, siehe „Offen" |
| `/blog/was-kostet-ein-handy-controller/` | oben im Preis komme „vor allem Baubreite" dazu | gestrichen: Das günstigste Modell in unserer Tablet-Übersicht kostet 46 € |
| `/blog/controller-iphone-15-16-usb-c/` (FAQ, Schema) | „ein iPad passt nicht in die Halterung" | kleine bis 8 oder 8,8 Zoll passen, ein normales iPad nicht |
| `/blog/was-ist-ein-smartphone-controller/` | Clip-Controller sei „ein reines Smartphone-Gerät" | einzelne Modelle passen an ein kleines Tablet |
| iPhone-Hub, `/produkte/8bitdo-lite-2/`, `/produkte/ipega-pg-9083s/` | S8 als „Gamepad", Tablets nur mit Ständer | S8 als Controller, kleine Tablets nimmt er selbst auf |
| Turtle Beach Atom | kein Gewicht (am 21.12. gestrichen) | `Gew.: 181 g` mit Beleg, Testseite „ca. 181 g" |

Die offene Frage aus LOOP-STATE („Braucht Yasin", seit 01.11.: `tablet` nachtragen oder
iPad aus dem `claim` nehmen) ist damit durch den Beleg entschieden, nicht durch mich.

Dazu ein Fund außerhalb des Auftrags: **Drei Generatoren mit eigenen Prüfungen liefen in
keinem Gate** (`gen_tablet_hub.py`, `gen_zubehoer_sections.py`, `gen_pins.py`). Geschlossen,
siehe „Gelernt".

## Wie

1. **Beleg gelesen** (`03-research/raw/amazon/2026-12-21-juli-abzuege.md`): PDF gerendert,
   Zitate am Bild gegengelesen. Die Texterkennung allein machte aus „181,44 Gramm" eine
   „8.44".
2. **Als Patch-Skripte gegen eine Kopie gebaut** und nach den Design-Paketen eingespielt.
3. **`gen_content.py`:** Eintrag des S8 neu geschrieben. Quellen: der Abzug (Griffe, Maß,
   Plattformen, 256 g, 1000 mAh, Kundenstimmen zu Vibration und Switch 2) und der Datenkern
   (Preis, Bewertung, Verbindungsfeld). Eine Aussage steht in keinem von beiden: „Bluetooth hat
   grundsätzlich etwas mehr Verzögerung als ein Kabel". Sie kommt aus unserem eigenen Ratgeber
   `usb-c-vs-bluetooth`; mehrere Kunden schreiben, dass sie davon nichts merken.
4. **`gen_tablet_hub.py`:** dritter Lade-Zustand `NUR_FUNK` (das Gerät hängt gar nicht am
   Anschluss, „lädt durch: ja/nein" passt auf so ein Modell nicht), Kurzname für den
   Fließtext, eigener Absatz für den Fall „der günstigste ist der bestbewertete", Abbruch
   bei Gleichstand an der Spitze. Beim S8 nennt der Hub beide Zahlen und sagt dazu, dass die
   Amazon-Produktseite nicht verrät, was sie messen.
5. **Tablet-Ratgeber von Hand:** neun Ersetzungen an elf Textstellen (zwei FAQ-Antworten
   stehen sichtbar und im Schema). Gezählt:
   - **Zwei Aussagen hat der S8 falsch gemacht:** „günstiger mit ausdrücklicher
     Tablet-Angabe ist nur der Razer Kishi Ultra" (Text, FAQ, Schema) und „verbinden bei
     uns zwei Modelle" (eine Stelle).
   - **Drei waren schon vorher falsch:** „darunter gibt kein Hersteller Tablet-Eignung an"
     (dritte Schreibweise einer am 01.11. korrigierten Aussage, damals übersehen), „Kishi V3
     und V3 Pro führen das iPad mini" (der Beleg vom 30.09. verneint das für den V3,
     derselbe Artikel drei Absätze später auch) und „von Razer ist hier nur ein Modell die
     belegte Wahl" (der Kishi Ultra nennt Tablets bis 8 Zoll ebenfalls, der Artikel sagt
     es einen Absatz weiter selbst).
   - **Ergänzt, nicht korrigiert:** das Fazit („bis etwa 8 Zoll", jetzt mit den 8,8 Zoll
     des S8) und die FAQ zum Teleskop-Controller (sichtbar und Schema). Dazu das
     Änderungsdatum im Schema.
   „Stand Oktober 2026" in der Autorenzeile bleibt: Die Angabe meint den Datenstand des
   letzten Amazon-Abgleichs und ist per Gate daran gebunden.
6. **Gates in `verify.py`:** sechs Einträge in der Liste widerlegter Sätze; auf der S8-Seite
   keine Wörter mit Klemme, Halter, Ständer oder Gamepad und keine anderen Tablet-Maße als 216 mm
   und 8,8 Zoll; auf allen Seiten kein „klassisches Gamepad" im Satz mit dem S8, und steht dort
   eine Zollzahl, muss 8,8 dabei sein; die Zahl „… Modelle mit driftfreien Sticks und Tablet-Freigabe" aus dem Datenkern;
   der Aufruf der drei Generatoren im Prüfmodus. Was sie nicht können, steht im Kommentar: eine
   falsche Bauform in anderen Worten bleibt unerkannt, ebenso eine zweite, falsche Zollzahl
   neben den 8,8.

## Warum so

**Warum `tablet` nachtragen und nicht das iPad streichen:** Das Listing nennt Tablets im
Titel, im dritten Bullet mit Maß und im A+-Bereich. Der Widerspruch im Datenkern war ein
fehlendes Tag, keine zu weit gehende Aussage.

**Warum der `claim` neu ist:** Er trägt jetzt die Eigenschaft, die das Produkt von einem
Gamepad unterscheidet. Der Größen-Beleg des Tablet-Hubs zeigt trotzdem auf die Produktseite,
weil nur sie beide Zahlen trägt (216 mm und 8,8 Zoll). Dass es die Zahlen des Abzugs sind,
prüft `verify.py`.

**Warum beide Maße auf Produktseite und Tablet-Hub stehen:** Das Bullet schreibt „216 mm/8,8 Zoll",
und 216 mm sind 8,5 Zoll. Ob die Zollangabe die Bildschirmdiagonale meint, sagt der Abzug
nicht. Wir geben beide Zahlen mit „laut Amazon-Produktseite" wieder, statt eine auszulegen.

**Warum Preis und Bewertung nicht angefasst wurden:** Der Juli-Abzug nennt 45,99 € und
4,4 (249). Der Datenkern trägt 46 € und 4,3 (273) vom 06.10., also den neueren Stand.

**Warum „kein Durchladen" trotz Schweigen des Listings:** Es folgt aus dem Verbindungsfeld
(nur Bluetooth, kein Stecker am Gerät) und ist im Generator an genau dieses Feld gebunden:
Steht dort je etwas mit USB, bricht er ab.

**Warum die Bauform-Wörter an die Seite gebunden sind und nicht repoweit verboten:** Für
ein echtes Gamepad ohne Halterung wären sie richtig. Verboten ist die Aussage über dieses
Produkt.

**Warum die Zahl im Ratgeber gerechnet wird:** Der Satz stand am 01.11. auf „genau ein
Modell" (es waren zwei) und wäre jetzt wieder falsch geworden (es sind drei). Ein
verbotener Wortlaut fängt die nächste Zahl nicht.

**Warum das Atom-Gewicht „181 g" heißt:** Der Abzug nennt 181,44 Gramm. Der Wert ist auf
das Hundertstel 6,4 Unzen, also ein umgerechneter Katalogwert. Die Testseite schreibt
deshalb „ca.", der Chip folgt der Hausregel der anderen Gewichte.

**Warum der GameSir G8 Plus NICHT mitkorrigiert ist:** siehe „Offen".

## Verify

- `verify.py`: **GRÜN**, 0 Fehler, 0 Warnungen. Alle sieben CI-Gates grün. Idempotenzprobe
  22 Skripte, 0 Befunde.
- **Gegenproben, je in einer Wegwerfkopie**, am 22.12. auf dem heutigen Stand wiederholt:

| Probe | Erwartet | Ergebnis |
|---|---|---|
| Kontrolle, nichts geändert | grün | grün |
| S8-Seite wieder „ohne Klemme" | rot | 2 Fehler, Bauform-Gate |
| `tablet` aus `worksOn` des S8 | rot | 7 Fehler, darunter das eigene |
| Ratgeber „zwei Modelle" statt „drei" | rot | 1 Fehler, Zahl-Gate |
| Ratgeber: Satz umformuliert | rot | 1 Fehler („Gate liefe leer") |
| Ratgeber: „nur der Razer Kishi Ultra" zurück | rot | 1 Fehler |
| Universal-Hub: alter Satz zurück | rot | 4 Fehler (Seite und Generator) |
| G8 Plus als „nur Funk" eingetragen | rot | **erst grün**, nach dem Fix 1 Fehler |
| Größen-Beleg des S8 auf Text, den es nicht gibt | rot | **erst grün**, nach dem Fix 1 Fehler |
| Verbindungsfeld des S8 auf BT+USB-C | rot | 11 Fehler, darunter das eigene |
| Atom-Tabelle 185 g | rot | 1 Fehler, Gewichts-Gate |
| Gleichstand an der Spitze | rot | **erst grün**, nach dem Fix 1 Fehler |
| Tablet-Hub von Hand: „fünf der 28" | rot | 1 Fehler, neues Generator-Gate |
| Zubehör-Seite von Hand geändert | rot | 1 Fehler, neues Generator-Gate |
| `gen_tablet_hub.py` fehlt | rot | 1 Fehler |
| Atom-Gewicht im Datenkern 199 g | rot | 7 Fehler |
| Pin-Vorlage sagt wieder „3 von 28" | rot | 1 Fehler |
| `gen_pins.py` fehlt | rot | 1 Fehler |
| S8-Seite: „Keine Klemme fürs Handy" | rot | 1 Fehler |
| S8-Seite: „ein klassisches Gamepad, das Handy steht daneben" | rot | 1 Fehler |
| S8-Seite: Tablets bis 10,8 Zoll | rot | 1 Fehler |
| Universal-Hub: „Klassische Gamepads wie der abxylute S8" | rot | 1 Fehler |
| Tablet-Ratgeber: S8 bis 10,8 Zoll | rot | 1 Fehler |
| Tablet-Hub: Hinweis zu den zwei Zahlen gestrichen | rot | 1 Fehler |
| S8-Seite: „10,8-Zoll-Tablets", mit Bindestrich | rot | 1 Fehler (nach dem zweiten Prüflauf ergänzt) |
| S8-Seite: „26,1 cm" | rot | 1 Fehler (ebenfalls) |
| S8-Seite: „26,1cm" ohne Leerzeichen | rot | 1 Fehler (nach dem dritten Prüflauf ergänzt) |
| Tablet-Ratgeber: S8 „bis 9 Zoll, nicht nur 8,8 Zoll" | grün | grün, das ist die benannte Grenze |
| Tablet-Ratgeber: „für klassische Spiele der abxylute S8" | grün | grün, kein Fehlalarm |

- **Angesehen** in Chrome, Desktop und Handy: `/controller/tablet/` und
  `/produkte/abxylute-s8/`.
- **Nicht geprüft:** der heutige Stand des Listings (kein Zugriff auf Amazon).

## Gelernt

1. **Eine Seite kann falsch sein, während jedes Gate grün ist.** Alle Gates prüfen, ob die
   Seite zum Datenkern passt. Für die Bauform hatte der Datenkern kein Feld, der Fehler saß
   in Prosa, der keine Zahl widersprach. Gefunden hat ihn nur der Blick in den Beleg. Die
   übrigen Abzüge sind deshalb auch gelesen, die Befunde stehen im Beleg-Ordner.
2. **„Der Prüfmodus existiert" heißt nicht „ein Gate ruft ihn auf".** Einige Gegenproben
   blieben grün: `gen_tablet_hub.py` trägt Beleg-Zwang, Aussagen-Gate und Drift-Gate, aber
   kein Gate startete ihn, und `--check` endete auch bei Abweichung mit 0. Dasselbe bei
   `gen_zubehoer_sections.py`. Am 04.10. war genau das bei `gen_preisfrage.py` passiert,
   die Lehre wurde für einen Generator gezogen statt für alle. Jetzt ist es eine Liste. Und sie
   war beim ersten Anlauf unvollständig: `gen_pins.py` fand erst der Prüfer. Gezählt wird mit
   `grep -l -- --check scripts/*.py`, nicht aus dem Gedächtnis.
3. **Eine grüne Gegenprobe ist ein Befund, kein Tippfehler in der Probe.** Die erste
   Vermutung war, die Mutation greife nicht. Sie griff, das Gate fehlte.
4. **Ein neues Produkt in einer gerechneten Seite ändert Sätze, die niemand angefasst
   hat.** „Eins der drei Modelle koppelt sich auch kabellos", „hier gehen Preis und Bewertung also
   zusammen", „in verschiedenen Maßen": Jeder dieser Sätze hing an der Menge. Der Generator hat
   sie mitgezogen, der von Hand geschriebene Ratgeber nicht. Und die Folgen enden nicht auf der
   eigenen Seite: Der Prüfer fand sie auf einem Pinterest-Pin, im Preisartikel und in zwei
   weiteren Ratgebern. Die Suche nach einer Zahl reicht dafür nicht. Gesucht werden muss nach
   dem, was die Zahl begründet („oben kommt Baubreite dazu").

## Prüfung (frischer Kontext)

**Erster Prüflauf: blockiert, sechs Funde.** Der Kern stimmte (Angaben zum S8 und Atom-Gewicht am
Bild bestätigt, alle Gates grün). Falsch waren die Folgen an anderen Stellen: die Pin-Vorlage samt
zweier veröffentlichter Pinterest-Texte, ein Satz über klassische Gamepads im Universal-Hub
(der 8BitDo Ultimate 2C hat keine Halterung und spielt nicht an Switch und PlayStation), „Baubreite"
im Preisartikel, die ausgelegten 8,8 Zoll im Tablet-Hub, zwei Ratgeber, die jedes iPad
ausschlossen, und zwei falsche Angaben in diesem Protokoll. Alles davon ist nachgezogen, dazu die
nicht blockierenden Hinweise: strengere Bauform-Wörter, die Verzögerung vorsichtiger formuliert,
die Kundenstimme zur Switch 2. Selbst gefunden, gleiche Klasse: iPhone-Hub und zwei Archivseiten.

**Zweiter Prüflauf: blockiert, fünf Textpunkte.** Die Angaben zum S8 stimmten. Falsch waren ein
Satz im Android-Hub (dieselbe Verwechslung wie im Universal-Hub), der Verweis auf den
Größen-Beleg und die Beschreibung des Zoll-Gates in diesem Protokoll, zwei Zuschreibungen in
STATUS und Patterns samt einem Zitat, und in Teil 2 der Abzüge fehlten die drei
Mars-Gaming-Gamepads. Alles nachgezogen. Aus den Hinweisen übernommen: Maße mit Bindestrich und
in Zentimetern fallen jetzt auf, die Kundenstimme zur Switch 2 steht im Beleg.

**Dritter Prüflauf: blockiert, nur noch Quellenangaben.** Seite und Gates waren in Ordnung. In den
zwei Belegdateien stimmten eine Zählung (fünf statt drei Stimmen ohne Verzögerung) und die
Fundstellen zu zwei Mars-Gaming-Modellen nicht: „drittes Bullet" war das fünfte, und die
Produktbeschreibung des MGPXPRO nennt Bluetooth gar nicht. Berichtigt, am Bild nachgelesen.

**Vierter Prüflauf: blockiert, drei Sätze.** Zwei Artikel nannten den S8 den günstigsten
Controller fürs Tablet und 46 € den Einstiegspreis. Das stimmt nur für unsere Übersicht, denn
das Listing des X5 Lite (36 €) nennt ebenfalls das iPad mini. Die Sätze sagen jetzt, worauf sie
sich beziehen.

**Fünfter Prüflauf: freigegeben.** Eine Protokollzeile („Tablet-Breite gibt es ab 46 €") trug noch
den alten Fehler, der Ersatz ist wörtlich übernommen und per Prüfsumme nachgewiesen. Ein Hinweis
geht ins nächste Paket: Änderungsdatum des Tablet-Ratgebers und `lastmod` in der Sitemap.

## Offen

**GameSir X5 Lite: ein fünftes Modell fürs Tablet (erledigt, siehe `2026-12-22-content-g8-plus-mars-gaming.md`).** Eine Grafik im Listing nennt „Android
Tablet" und „iPad Mini 6/7", die Klemme reicht laut Aufzählung bis 213 mm. Gefunden hat es der
Prüfer des nächsten Pakets (G8 Plus), dort wird es eingetragen. Bis dahin beziehen sich „vier
Modelle" und „am günstigsten" auf unsere Tablet-Übersicht, und so steht es auch in den Artikeln.

**Pinterest:** Auf dem Pin „Nur 3 von 28 Controllern passen ans Tablet" und in der Beschreibung
der Pinnwand („drei passen ans Tablet") steht seit diesem Paket eine überholte Zahl. Beides liegt
im Pinterest-Konto und ist Yasins Entscheidung, siehe LOOP-STATE.

**GameSir G8 Plus: unsere ASIN ist die MFi-Variante (Type-C), die Seiten beschreiben die
Bluetooth-Variante.** Belegt durch den Juli-Abzug (Titel „Mfi Phone Controller",
Modellnummer „GameSir G8 MFI", Lieferumfang „Type-C Anschluss", Klemmbereich 125 bis
215 mm). Datenkern (`BT+USB-C`, „kabelgebunden und kabellos"), Tablet-Hub und
Tablet-Ratgeber („Bluetooth-Gamepad plus Ständer für große Tablets") passen dazu nicht.
Die Korrektur der Aussagen ist das nächste Daten-Paket. **Braucht Yasin:** ob zusätzlich
die Bluetooth-Variante (eigenes Listing, eigene ASIN) ins Sortiment soll.

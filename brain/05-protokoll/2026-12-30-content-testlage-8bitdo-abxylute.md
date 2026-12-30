# 2026-12-30 · Content · Was fünf Tests zum 8BitDo Ultimate Mobile und vier zum abxylute S8 sagen

## Was

Zwei Modelle, die wir nicht getestet haben, zeigen jetzt gezählt, was Magazine über sie schreiben (P-27). Es sind die Seiten drei und vier dieser Art, nach dem Scuf Nomad und dem Razer Kishi Ultra.

* **`/produkte/8bitdo-ultimate-mobile/`:** GameStar, Retro Handhelds, Pocket Gamer, Loot Level Chill und Pocket Tactics. Streitpunkt: „Läuft der 8BitDo Ultimate Mobile am iPhone?“, sechs Fälle.
* **`/produkte/abxylute-s8/`:** Pocket Tactics, XiaomiToday, EnosTech und console-portable.fr. Streitpunkt: „Taugen die Trigger des abxylute S8?“, vier Fälle.
* Beide Seiten haben zwei eigene Zeichnungen, neue Fragen und Antworten und drei Kaufkarten für alle, zu denen das Modell nicht passt.
* In der Übersicht Android stehen beide in einer Zeile, ebenso S8 und Scuf Nomad bei iPhone und S8 und Kishi Ultra bei Tablets.

**Dabei gefunden und berichtigt:**

* **8BitDo und iPhone:** Auf der Site stand mehrfach „nur für Android gebaut“ und „vom Hersteller nicht vorgesehen“. Belegt war nur, dass das Angebot bei Amazon kein iPhone nennt. 8BitDo führt ihn
  inzwischen in der eigenen Liste für Apple-Geräte, und bei GameStar lief er an einem iPhone SE 3. Produktseite, Markenseite, Kaufkarten und Artikel sagen jetzt „laut Angebot“.
* **abxylute M4 nur mit Hülle:** Ein Galeriebild im Angebot rät davon ab, ihn ohne Hülle zu benutzen, damit nichts herunterfällt. Der Text im selben Angebot erlaubt beides. Das steht jetzt auf der
  Produktseite, an der Kaufkarte und im Hüllen-Artikel.

**Vom Prüfer gefunden und vor dem Hochladen behoben:**

* **S8, iPhone und Xbox Game Pass:** Der Artikel über Cloud Gaming empfahl den S8 „für Handys ohne USB-C“ mit dem Schild „Händler nennt den Game Pass“. In der Tabelle von XiaomiToday geht der Game Pass
  damit am iPhone nicht. Es steht jetzt an seinem Kaufknopf im Artikel und auf der Produktseite unter „Für wen“, bei den Schwächen und in drei Antworten.
* **Koppeln an der Switch:** Dort gibt es keine Bluetooth-Einstellungen. Jetzt steht der Weg über das HOME-Menü da ([Nintendo](https://www.nintendo.com/de-at/Support/Fehlersuche/Nintendo-Switch-Pro-Controller-synchronisieren-1497998.html)).
  Das Angebot nennt nur die Tasten, wofür sie gut sind, schreibt XiaomiToday.
* **Kunststoff:** Pocket Tactics bemängelt beim S8 nur die Trigger. Der Punkt zählt jetzt einmal statt zweimal, dafür ist „Stabil gebaut“ neu: alle vier.
* **8BitDo:** Amazons Hinweis „Häufig zurückgegebener Artikel“ fehlte. Alle 44 Abzüge sind darauf durchsucht, er steht bei drei Geräten, und jetzt sagen es alle drei Seiten. Der Akku stand nur bei den
  Stärken, zwei Tests führen ihn oder die Ladezeit als Minuspunkt.
* **M4 und Hülle:** Der Rat fehlte im Mini-Gamepad-Hub.

**Nachgezogen im nächsten Commit, aus den Vorschlägen des Prüfers:**

* **iPhone-Übersicht:** Für iPhone 14 und älter stand dort als Beispiel nur der S8. Jetzt steht der Trust GXT 735G daneben, und beide Stellen sagen, dass der Xbox Game Pass mit dem S8 am iPhone nicht geht.
* **S8-Seite:** Wer am iPad mini mit Game Pass spielt, fand unter den drei Alternativen keine passende. Der GameSir X5 Lite sagt jetzt, dass sein Angebot das iPad mini 6 und 7 nennt.

## Wie

* `testlage.TESTLAGEN`: zwei Einträge. Neu sind `OHNE_TAG` (Test ohne Datum), `HERKUNFT` (vom Händler, selbst gekauft) und `zeitraum_soll()`.
* `testlage.hinweis(*modelle)` macht aus mehreren Modellen eine Zeile.
* `kompat.IPHONE_OFFEN`: Geräte, bei denen Angebot und Hersteller verschieden viel versprechen. Sie bekommen weder „Passt an“ noch „Passt nicht an“, sondern einen Satz, der es erklärt.
* `testlage`: Feld `dazu`, ein Absatz unter den zwei Listen für alles, was eine Zählung nicht zeigt: Jemand sieht es anders, zwei Texte gleichen sich, der Preis von damals.
* Belege: `03-research/raw/messwerte/2026-12-30-8bitdo-ultimate-mobile-tests.md` und `2026-12-30-abxylute-s8-tests.md`, alle neun Tests ganz gelesen.

## Warum so

* **`worksOn` bleibt beim 8BitDo auf Android.** Der Datenkern folgt dem Angebot (§A5). Nennt ein neuer Abzug das iPhone, kommt `ios` dazu (LOOP-STATE, Braucht Yasin).
* **EasySMX M15 bleibt draußen:** nur ein echter Test gefunden, drei sind das Minimum.
* **TechRadar zählt nicht zu den fünf.** Dort lief die Fassung für Xbox, die wir nicht führen. Beim Streitpunkt steht es dabei.

## Verify

* **Gate §A6:** `testlage.py` hält Zeitraum, fehlende Tage und die Herkunft des Testgeräts gegen die Belegdatei.
* **Gate §A5:** `verify.py` meldet Sätze, die den 8BitDo Ultimate Mobile ohne Absender auf Android festlegen, auch „ein reiner Android-Controller“ und „nicht mit dem iPhone kompatibel“. Auf der S8-Seite
  braucht ein Maß aus einem fremden Test dessen Namen im selben Satz oder Listenpunkt. Auf der 8BitDo-Seite sind nur 100 und 170 mm erlaubt.
* Testzahlen zum S8 prüft `testlage.py` jetzt auch dort, wo er „abxylute S8“ heißt, also auf allen anderen Seiten.
* Noten fremder Tests in der Testliste zählen nicht mehr als Sternwert unseres Produkts, überall sonst schon.
* **Gate §A5, Game Pass:** Jeder Satz, der den S8 und den Xbox Game Pass nennt, sagt die Grenze dazu. Auf seiner Seite und seinen Kaufkarten gilt das für jeden Satz mit „Game Pass“.
* **Gate §A6, Preis von damals:** Der Betrag unter der Zählung steht in der Belegdatei hinter demselben Magazin.
* **Gegenprobe:** 21 eingebaute Fehler werden rot, eine erlaubte Fassung bleibt grün. Zu den zwei letzten Regeln zehn weitere Fälle, davon zwei erlaubte.
* **Was es nicht sieht:** einen Satz über den 8BitDo ohne seinen Namen auf einer fremden Seite, falsche Monate bei den Streitfällen, eine fremde Note in der FAQ und Zahlen in den Zeichnungen. Steht im selben
  Satz ein Gerät, das wirklich nur mit Android läuft, meldet die Regel auch wahre Sätze.

## Gelernt

* **Eine Grenze gehört dem, der sie nennt.** „Nur für Android“ war das Angebot, nicht der Controller (Constitution §A5).
* **Auch ein „ja“ braucht das Gerät dazu.** „Händler nennt den Game Pass“ stimmte, galt aber nur am Android-Handy. Steht eine Karte für iPhone und Android, prüft der Satz beide.
* **Zwei Tests können ein Text sein.** XiaomiToday und EnosTech beschreiben das Gerät Absatz für Absatz gleich. Gezählt werden sie einzeln, darunter steht, dass man sie als eine Stimme nehmen soll.
* **Ein Test mit Datum altert auch.** Drei der fünf Tests schließen das iPhone aus, die zwei neuesten Quellen nennen es. Beim Streitpunkt steht deshalb der Monat dabei.

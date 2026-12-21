# 2026-12-21 · Content · Fünf Gewichtsangaben ohne Beleg entfernt, Gate dahinter

## Was

Vier Testseiten nannten ein Produktgewicht, das nirgends belegt war: nicht in
`products.json`, nicht unter `03-research/raw/amazon/`. Eine Seite widersprach sich dabei
selbst. Alle fünf Angaben sind raus, und `verify.py` hält Gramm-Angaben ab jetzt gegen den
Datenkern.

| Seite | Stand vorher | Jetzt |
|---|---|---|
| GameSir X3 Pro | Nachteil „Schwer (250 g)" | Punkt entfernt |
| Turtle Beach Atom | Tabelle „Gewicht ca. 181 g" **und** Vorteil „Leicht (140 g)" | beides entfernt |
| Backbone Pro | Vorteil „Sehr leicht (160 g)" | Punkt entfernt |
| Backbone One PS | Vorteil „Ultrakompakt (138 g)" | „Ultrakompakt" |

## Wie

1. **Erst der Versuch, zu prüfen statt zu streichen.** Der offene Punkt in LOOP-STATE bot
   beides an. Der Aufruf des ersten Listings in Chrome endete mit „Claude cannot access this
   site. Don't retry it or try this site another way." Das ist eine Sperre, keine Störung.
   Ich habe sie nicht umgangen (kein zweiter Browser, kein Skript).
2. **Dann die vorhandenen Belege.** Die Beleg-Dateien vom 30.09. und 06.10. nennen für
   keines der Produkte ein Gewicht.
3. **Dann gemessen statt der Liste vertraut.** Alle Gramm-Angaben auf allen 129 Seiten plus
   `llms.txt`, je gegen den Datenkern. Ergebnis: auf den 42 Detailseiten 5 ungedeckte Zahlen,
   außerhalb 52 sichtbare Angaben und eine im FAQ-Schema von `/controller/mini-gamepad/`
   (das Gate liest beides, also 53), alle gedeckt.

## Warum so

**Streichen statt stehen lassen**, weil §A5 keine Produktangabe ohne Beleg zulässt und eine
der Seiten nachweislich eine falsche Zahl zeigte (181 g und 140 g können nicht beide
stimmen). Vorbild ist der 06.10.: Die Gewichte von G8 Galileo und G8 Plus gingen raus, weil
sie einer Vergleichsseite widersprachen.

**Die Gegenrichtung aus §A5 trifft hier nicht:** Sie verbietet, eine BELEGTE Zahl zu
streichen, weil man den Beleg nicht gefunden hat. Diese fünf stehen ausschließlich auf den
vier Seiten selbst. Es gibt keinen zweiten Ort im Repo, der sie trägt.

**Wo das Adjektiv die Gewichtsaussage ist, geht der ganze Punkt.** „Leicht", „Sehr leicht"
und „Schwer" ohne Zahl wären dieselbe unbelegte Behauptung in weicherer Form. „Ultrakompakt"
bleibt, es beschreibt die Bauform, nicht das Gewicht.

**Zwei Stufen im Gate**, weil der fünfte Fund eine einstufige Regel durchlaufen hätte: 138 g
ist das belegte Gewicht des Backbone One (2. Gen) und stand auf der Seite des Backbone One
PS. „Irgendwo im Datenkern gedeckt" hätte das durchgewinkt.

## Verify

* `verify.py` grün, 129 Seiten, 266 JSON-LD-Blöcke, 0 Fehler, 0 Warnungen.
* Sechs Proben in einer Kopie des Baums, vorher Kontrolle „Kopie ohne Eingriff ist grün":
  1. „Schwer (250 g)" kehrt zurück → 1 Fehler, aus dem Gewichts-Gate
  2. 138 g auf der Seite des Backbone One PS → 1 Fehler (Stufe 1, der fünfte Fall)
  3. 999 g in einem Blogartikel → 1 Fehler (Stufe 2)
  4. 160 g nur in der Meta-Description → 1 Fehler
  5. ohne Eingriff → 0 Fehler
  6. „5G", „2,4 GHz", „30 gratis", „4 g" → 0 Fehler
* Deckungsraum der zweiten Stufe: 4 von 581 Werten zwischen 20 und 600 Gramm (0,7 %). Über
  5 % meldet das Gate sich selbst als wertlos.
* §A6 hält: Der X3 Pro führt nach dem Streichen noch drei Nachteile.

## Gelernt

1. **Eine Liste offener Punkte ist eine Behauptung über den Bestand.** „Vier Stellen" stand
   seit Oktober im LOOP-STATE. Gemessen waren es fünf. Die fünfte war die einzige, die wie
   belegt aussah.
2. **Die zweite Datenquelle ist weg.** Seit dem 30.09. habe ich Amazon selbst gelesen. Das
   geht seit heute nicht mehr, und in der Constitution steht jetzt, dass man es nicht
   umgeht. Der Vollabgleich, der „Anfang November" fällig war, hängt damit an Screenshots.
3. **Stufe 2 prüft die Zahl, nicht die Zuordnung.** Das steht im Gate-Kommentar und hier,
   damit niemand das Gate für stärker hält, als es ist.

## Prüfung (frischer Kontext)

**Freigabe.** Der Prüfer hat in eigenen Kopien gemessen, nicht nachgelesen: eigener Zähler
über 129 Seiten und alle Textdateien (80 Gramm-Angaben am alten Stand, 5 ungedeckt; jetzt
75 und 0), die sechs Proben reproduziert, 219 Defektformen von `products.json` (216 sauber
rot, kein Traceback, kein Hänger), alle sieben CI-Gates grün.

Zwei Dinge hat er an meinem Messaufbau beanstandet, beide zu Recht:

* **Die „52" war mit der falschen Textfunktion gezählt** (sichtbarer Text). Das Gate liest
  auch das FAQ-Schema, dort steht die 53. Angabe. Oben korrigiert.
* **Kontrolle 6 bescheinigt ein Loch als richtiges Verhalten.** „4 g" ist kein
  Nicht-Gewicht, sondern eine Gewichtsschreibweise, die das Gate nicht sieht (einstellig).
  „5G", „2,4 GHz" und „30 gratis" sind als Kontrolle in Ordnung, „4 g" nicht.

**Offen, nicht blockierend** (Warteschlange im LOOP-STATE, eigenes Paket):

1. Schreibweisen, die das Gate nicht sieht: „0,25 kg", „250-Gramm-Brocken", „250-g-Klasse",
   „250 gramm", „250 G", „1.250 g", „9 g", „135.4 g", „135,45 g", Unzen. Der Erkenner
   sollte breit sein und nur der Vergleich streng.
2. Träger, die es nicht sieht: Zeilenumbruch zwischen Zahl und Einheit in Attributen und
   `llms.txt`, Attribute in einfachen Anführungszeichen, ein numerisches `weight` im Schema.
3. Stufe 1 macht ein BELEGTES Fremdgewicht auf einer Detailseite rot („Zum Vergleich: der
   X5 Lite wiegt 135 g"), und die Meldung schickt den Autor zum Streichen. Das ist gewollt
   streng, steht aber nirgends als Grenze mit auslösendem Satz.
4. Stufe 2 macht jede Gramm-Zahl rot, die kein Produktgewicht ist (Handygewicht, Traglast).
5. Eine Bild-ID der Form `81g-d2mMISL` in einer Adresse würde als „81 g" gelesen. Im
   Datenkern steht `81G-d2mMISL`, einen Großbuchstaben entfernt.
6. Die zehn Longtail-Datenblätter unter `/produkte/` fallen nur unter Stufe 2.
7. Ein falsches Gewicht in einer KARTE läuft durch alle Gates (Chip von Hand in die
   X3-Pro-Karte auf `/controller/android/`). Karten tragen `data-product`, die Zuordnung
   ließe sich dort prüfen.
8. Ab 30 verschiedenen Gewichten im Datenkern meldet der Selbstalarm das Gate als wertlos.
   Bekommt die Mehrheit der Produkte ein Gewicht, muss vorher die Zuordnungsprüfung stehen.
9. **Unbelegte Gewichtsaussagen OHNE Zahl stehen weiter auf der Site:** „Etwas schwer" in
   der G8-Galileo-Karte auf `/controller/`, Backbone „leichter" und beim Gewicht „vorn" in
   `/blog/gamesir-oder-backbone/` und `scripts/gen_pins.py`, obwohl die einzigen zwei
   belegten Zahlen den X5 Lite (135 g) unter dem Backbone One (138 g) zeigen. Dazu
   `gamesir-t4-pro`, `8bitdo-lite-2`, `easysmx-m15`, `ozkak-trigger-set`.
10. Von den vier Gewichten im Datenkern trägt nur eines ein Listing-Zitat (X5 Lite
    135,4 g). 138 g, 256 g und 56 g stehen seit vor dem 30.09. ohne Zitat dort.
11. Karten folgen dem Datenkern nicht von selbst: nach einem neuen `Gew.` braucht es
    `sync_new_products.py --refresh`, und auch dann fehlt der Chip auf `/marken/gamesir/`.
12. `brain/04-loops/preis-loop.md` nennt den Chrome-Weg weiter als Standard-Beschaffung.
13. Zwei Formfehler im Datenkern bleiben still grün: spec-Paar `[1, 2]` und
    `[None, "138 g"]`.

**Nicht geprüft** hat er: Lauf unter Python 3.12 und Node 22 wie in CI, den Deploy, die
Darstellung im Browser, die Sachrichtigkeit der Gewichte gegen Amazon.

## Nachtrag am selben Tag: es gibt doch Belege

„Die Beleg-Dateien nennen für keines der Produkte ein Gewicht" stimmt für die
Beleg-DATEIEN unter `brain/03-research/raw/amazon/`. Es stimmt nicht für den Bestand:
Unter `SPC-Gaming-Visuals/PDF/` liegen 44 Abzüge von Amazon-Produktseiten vom 07. und
08.07.2026, die niemand ausgewertet hatte. Der Abzug des Turtle Beach Atom nennt
„10,21 x 13,26 x 4,19 cm; 181,44 Gramm": die gestrichenen „ca. 181 g" waren also richtig,
die „140 g" falsch. Für X3 Pro und Backbone Pro stehen dort nur Platzhalter- bzw.
Verpackungswerte. Die Auswertung kommt als eigenes Paket mit Beleg-Datei, dieses hier
bleibt, wie es geprüft wurde.

## Offen (braucht Yasin)

* Sollen die Gewichte zurück, reicht je ein Screenshot der Produktdetails: B0DCVZWNMY ·
  B0DQM23MLZ bzw. B0GN92GV2Z · B0BHH8DT37. Für den Atom (B0BDXSWZMF) braucht es keinen
  mehr, siehe Nachtrag.
* Der abxylute-S8-Widerspruch (iPad im `claim`, kein `tablet` in `worksOn`) bleibt offen.
  Er braucht Titel und Feature-Bullets von B0FJ1GGMMZ.

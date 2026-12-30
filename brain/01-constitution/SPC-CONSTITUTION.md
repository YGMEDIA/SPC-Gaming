# SPC CONSTITUTION

> Die Gesetze von smartphone-controller.com. Aus dem echten Live-Projekt extrahiert (Juni–Juli 2026).
> Wenn neuer Code/Content gegen ein Gesetz verstößt, ist entweder die Arbeit falsch oder das Gesetz veraltet. Beides wird hier entschieden, nicht im Vorbeigehen.
> Marker: **[bewiesen]** = das Repo erfüllt es heute nachweislich · **[Soll, verletzt]** = offener Befund und direkter Arbeitspunkt.

---

## TEIL A · Site-Gesetze

### §A1 · products.json ist die einzige Produkt-Wahrheit [bewiesen]
42 Produkte (gemessen 02.10.2026; hier stand bis dahin 40, waehrend §A6 in derselben Datei schon 42 nannte), alle Preise/Specs/ASINs/Detail-Links leben dort. HTML wird generiert (gen_pages.py, gen_hubs.py) oder per Script gesynct. Divergenz zwischen JSON und HTML ist ein Befund (Historie: 7 fehlende Preise, 6 Preis-Abweichungen — behoben 11.07.).

### §A2 · Statik zuerst — GEO-Gesetz [bewiesen]
Jede Seite zeigt ihren vollen Inhalt ohne JavaScript (KI-Crawler führen kein JS aus). JS filtert und sortiert, was schon dasteht. **Eine Produktkarte baut es nicht mehr [bewiesen 23.12.2026]:** Bis dahin setzte JavaScript auf 210 Karten das Foto ein, und seine Karten zeigten etwas anderes als die im HTML. verify.py prüft Foto und Angaben auf der fertigen Seite und jedes Skript darauf, ob es Karten baut.
**Das gilt auch für Verweise (21.12.2026):** Ein Link, den nur JavaScript baut, ist für Crawler kein Link. Die Link-Spalten der Fusszeile standen bis zu diesem Tag nur in `main.js`; statisch waren drei Seiten unerreichbar und sechs lagen drei Klicks tief. Seitdem schreibt `sync_footer.py` die ganze Fusszeile ins HTML, und der Waisen-Zähler in verify.py liest keine JS-Dateien mehr: Verlinkt ist, was im ausgelieferten HTML steht.

### §A3 · Affiliate-Link-Automation [bewiesen]
Links entstehen ausschließlich in main.js aus `data-asin` → `amazon.de/dp/[ASIN]?tag=ygmedia-21`, mit `rel="nofollow sponsored noopener"`. Buttons im HTML tragen nie harte Amazon-URLs. Tag-Änderung = eine Stelle.

### §A4 · Schema = sichtbare Wahrheit [bewiesen]
Jeder Wert im Schema (Preis, Verfügbarkeit, Vor- und Nachteile) steht sichtbar im Seitentext.
**Sterne von Amazon stehen in keinem Schema als Bewertung [Yasins Ja, 30.12.2026].** Google schreibt zu Rezensions-Snippets, man solle keine Bewertungen anderer Websites übernehmen. `aggregateRating` ist deshalb auf jeder Seite verboten, auch in Mikrodaten (`testschema.py`). Sichtbar bleiben die Sterne, auf jeder Produktseite mindestens einmal mit „Amazon“ daneben. Bis dahin trugen es alle 42 Produktseiten, und das Gate verlangte dafür sogar die richtige Skala.
**Zusatz [bewiesen 20.07.]:** Ein Product-Schema trägt IMMER `offers` oder `review`, sonst meldet Google einen kritischen Produkt-Snippets-Fehler (GSC-Mail WNC-10030322: 10 Longtail-Datenblätter mit "ehrlichem" Minimal-Product). Gibt es dafür keine belegbaren Daten (§A5), dann KEIN Product-Schema (Breadcrumb + FAQ genügen). Maschinell erzwungen in verify.py.
**Unter `review` steht unser Test, ohne Note [bewiesen 23.12.2026].** Nur die 13 Testseiten tragen es: wer getestet hat, dazu die Vor- und Nachteile Wort für Wort von der Seite. Neun Seiten gaben dort die Sterne von Amazon als unsere Note aus, und jedes Gate war grün, weil die Zahl ja auf der Seite stand. Gebaut und geprüft in `scripts/testschema.py`.

### §A5 · Produktdaten nur mit Beleg [bewiesen]
Amazon blockt jeden programmatischen Zugriff (web_fetch 403, CDN-curl 403). Quelle für Preise/Ratings/Verfügbarkeit sind ausschließlich Yasins Screenshots; Bild-URLs kommen per Rechtsklick → Grafikadresse. Jede Datenänderung trägt ihr Screenshot-Datum in STATUS. Nie verfügbare Produkte werden entfernt, nicht schöngeredet (Historie: iPega, Mocute, RedMagic).
**Zweite zulässige Quelle [Yasins Anweisung 30.09. und 06.10.2026]:** Claude liest die Produktseiten selbst im Browser („geh selber mit chrome auf amazon und mach alles selber"). Es gilt derselbe Maßstab wie für Screenshots: jede Angabe als wörtliches Zitat mit ASIN in einer dateierten Beleg-Datei unter `03-research/raw/amazon/`, und bei Widersprüchen entscheiden TITEL und FEATURE-BULLETS, nicht Fremdempfehlungen im selben DOM. Zusätzlich gelesen werden `#ASIN` und `canonical` — so ist am 06.10. aufgefallen, dass unser Backbone-Pro-Link auf eine andere ASIN umleitet.
**Die zweite Quelle ist seit dem 21.12.2026 technisch gesperrt.** Der Aufruf von amazon.de in Chrome endet mit „Claude cannot access this site. Don't retry it or try this site another way." Das ist eine Sperre des Werkzeugs, keine Störung: nicht wiederholen, nicht über einen anderen Browser, ein Skript oder einen Unteragenten umgehen. Bis sie aufgehoben ist, gilt wieder nur Quelle eins (Yasins Screenshots). Was sich ohne Listing nicht entscheiden lässt, wandert nach „braucht Yasin" mit der genauen Liste der benötigten Screenshots.
**Yasins Abzüge liegen im Projekt [22.12.2026]:** Unter `SPC-Gaming-Visuals/PDF/` stehen 44 Vollseiten-Abzüge von amazon.de vom 07. und 08.07.2026, für 39 der 42 Produkte. Das ist Quelle eins. Bevor etwas als „nicht prüfbar" nach „braucht Yasin" wandert, wird dort nachgesehen. Zwei Regeln fürs Lesen: Zahlen am gerenderten Bild ablesen (die Texterkennung machte aus „181,44 Gramm" eine „8.44"), und Preise oder Bewertungen aus dem Juli nie über einen neueren Stand im Datenkern schreiben. Für Bauform, Maße und Verbindung ist der Abzug der Beleg, nicht unsere eigene Produktseite: Die S8-Seite nannte ein Gerät mit ausziehbaren Griffen ein „Gamepad ohne Klemme", und kein Gate konnte das sehen, weil der Datenkern dafür kein Feld hat.
**Ein Gate gegen den Datenkern ersetzt keinen Beleg [bewiesen 22.12.2026].** Der G8 Plus stand als „BT+USB-C" in `products.json`, unsere ASIN ist die Variante mit nur USB-C. Alle Gates waren grün, weil sie 17 Seiten gegen denselben falschen Wert hielten; eines verlangte die falsche Aussage sogar. Deshalb: Eine Aussage über Bauform, Anschluss oder Verträglichkeit braucht einen Abzug, und ein Gate dafür hängt an der **ASIN**, nicht am Namen. Wechselt die ASIN, wird es laut.
**Quellen außerhalb von Amazon entscheiden nur Widersprüche [22.12.2026].** Widersprechen sich Titel oder Aufzählungspunkte und die technische Tabelle desselben Listings, entscheidet eine zweite Quelle des Herstellers. Beispiel Kishi V3: Der Aufzählungspunkt nennt „4 frei belegbare Tasten", wortgleich mit dem Pro, die Tabelle zwei. Razers Ankündigung führt die zwei zusätzlichen Bumper nur beim Pro. Was nur eine Herstellerseite nennt und kein Abzug, kommt nicht auf die Site. Ob das so bleibt, entscheidet Yasin.
**Der Datenkern hat eine Belegtabelle [bewiesen 22.12.2026].** Plattform, Handylänge und Gewicht von 19 Controllern stehen mit ASIN in `_LISTING` (`verify.py`), der Datenkern wird dagegen geprüft. Anlass: Fünf reine Android-Controller standen unter „universal", und der Finder empfahl einen davon iPhone-Nutzern, bei grünem Gate. Wer dort einen Wert nachträgt, legt erst den Beleg unter `03-research/raw/amazon/` ab.
**Ein Angebot besteht auch aus Bildern [bewiesen 30.12.2026].** Ausschlüsse und Bedingungen stehen oft nur in den Galeriebildern, nicht in Titel, Aufzählung oder Texterkennung. Beim abxylute S8 schließt das zweite Bild Galaxy S25 Ultra und Z Fold7 aus, wir hatten ihn eine Woche lang fürs Fold empfohlen. Wer ein Produkt aufnimmt oder ein Gerät dazu nennt, liest vorher jedes Bild in voller Größe. Was der Händler ausschließt, kommt als „Nicht für“ in `products.json`.
**Eine Grenze gehört dem, der sie nennt [bewiesen 30.12.2026].** „Nur für Android“ stand über den 8BitDo Ultimate Mobile auf mehreren Seiten, belegt war nur, dass das Angebot kein iPhone nennt. Der Hersteller nennt es inzwischen, und ein Magazin hatte ihn an einem. Eine Einschränkung heißt deshalb „laut Angebot“, „laut Hersteller“ oder „laut einem Test“. Der Datenkern verspricht weiter nur, was ein Abzug zusagt.
**Ein Produktfoto ist eine Produktaussage [bewiesen 22.12.2026].** Zwei Ozkak-Trigger zeigten seit ihrer Aufnahme das Foto des anderen, und kein Vergleich von Texten konnte das finden. Beim Zubehör hängen Hauptfoto, ASIN, Geräte und Merkmale jetzt aneinander (`LISTING` in `scripts/zubehoer_pruefung.py`), und kein Bild gehört zu zwei Produkten. Wer ein Produkt aufnimmt, legt Foto und Abzug nebeneinander. Nennt ein Listing zwei Werte für eine Grenze, trägt der Datenkern den engeren, und der Text nennt beide.
**Wessen Rezension ist das? [bewiesen 22.12.2026]** Amazon legt Rezensionen mehrerer Farben und Modelle zusammen. Unter dem Datum stehen „Farbe:", „Stil:" oder „Größe:"; gehört die Stimme zu einem anderen Modell, kommt sie nicht auf die Seite. Gehört sie zu einer anderen Farbe, sagt die Seite die Farbe dazu oder dass sich die Farben ihre Bewertungen teilen. Eine Rezension heißt „laut einer Rezension", und gezählt wird am Bild. **Ein Foto in einer Rezension kann erzeugt sein [bewiesen 23.12.2026]:** Im Bild steht dann klein „AI-generated content". Es belegt nichts, es zählt nur der Text.
**Gewichte stehen unter Gate [bewiesen 21.12.2026]:** Eine Gramm-Angabe kommt mit Beleg in `products.json` (`claim` oder `specs`) oder gar nicht auf die Seite. Fünf Angaben auf vier Testseiten hatten keinen Beleg, eine Seite widersprach sich selbst (Turtle Beach Atom: 181 g in der Tabelle, 140 g in der Pro-Liste). `verify.py` prüft zweistufig: auf der eigenen Detailseite zählt nur das eigene Gewicht, überall sonst das Gewicht irgendeines Produkts im Datenkern. Die zweite Stufe prüft die Zuordnung Zahl zu Produkt nicht; ihr Deckungsraum wird gemessen (heute 4 von 581 Werten).
**Verfügbarkeit ist ein Datenfeld, keine Formulierung [bewiesen 06.10.2026]:** Sie steht als `stock` in products.json mit genau vier Werten (`ja` · `nein` · `gebraucht` · `drittanbieter`) und wird von dort in Karte, CSS-Klasse und `offers.availability` gerendert. Ein fehlendes oder unbekanntes `stock` ergibt KEIN „Verfügbar", sondern einen Fehler. Vorher stand die Aussage 197 Mal als Literal im Markup und war für 6 von 42 Produkten nachweislich falsch, darunter das teuerste Gerät. Absichtlich grob: Amazons „Nur noch 2 auf Lager" verfällt täglich und gehört nicht in einen Datenkern mit Monats-Datenstand. **Dass ein nicht verfügbares Produkt im Sortiment bleibt, ist eine Entscheidung Yasins** — die Seite muss nur die Wahrheit sagen.
**Ein Beleg beweist Anwesenheit eines Textes, nicht Zustimmung [bewiesen 06.10.2026].**
Wer eine Produktaussage maschinell belegt, prüft vier Dinge, nicht eines: (1) die Quelle
gehört dem Produkt, über das die Aussage geht, nicht einem Nachbarprodukt auf derselben
Seite; (2) der Belegtext trägt die **Zahl**, die die Aussage nennt, nicht nur den Feldnamen
(`"Gew."` hielt auch bei einem falschen Gewicht); (3) die **Umgebung** des Treffers stimmt
mit der Richtung der Aussage überein — ein Häkchen, belegt mit einer Zeile aus einem
Schwächen-Block, belegt das Gegenteil; (4) eine Lücke im Datenkern ist **kein** Beleg für
Abwesenheit, sie heißt „keine Angabe". Belegt durch sieben Fälle an einem Tag, darunter
„RGB ✓ Chroma", belegt mit „✗ Chroma-RGB ist Geschmackssache und für das Spielgefühl ohne
Nutzen" von der eigenen Produktseite. **Und die Gegenrichtung zählt mit:** Eine belegte
Zahl zu streichen, weil man ihren Beleg nicht gefunden hat, ist derselbe Fehler wie eine zu
erfinden — „2 Rücktasten + 2 Bumper" auf „2 Rücktasten" verkürzt, während 14 Seiten und
zwei FAQ-Stellen der betreffenden Testseite von vier sprachen. *(Nachtrag 22.12.2026: Das Beispiel
trägt nur für den Kishi V3 Pro. Beim einfachen Kishi V3 waren zwei richtig, und die eigenen Seiten,
auf die sich die Vier berief, waren falsch. Eigene Seiten sind kein Beleg, auch vierzehn nicht.)*
**Eine Gegenprobe, die nicht ihre eigene Trefferquote misst, ist keine [bewiesen 06.10.2026].**
Ein Gate, das eine Zahl gegen „irgendwo im Repo gedeckt" prüft, muss ausweisen, **wie groß
der Deckungsraum ist**. Beispiel aus diesem Tag: Eine Messwert-Prüfung erlaubte alle
Differenzen und Prozentverhältnisse aller Zahlen aus Tabelle und JSON-Dump beider Produkte
(inklusive ASINs und Bild-URLs) und deckte damit **96 bis 100 Prozent aller Zahlen von 1 bis
2000** ab. „9000 mAh", „999 Euro", „230 g" und „40 Stunden" liefen durch. Die Regel sah
streng aus und war ein Freibrief.

Daraus drei Vorschriften:
1. **Den Deckungsraum zählen, nicht schätzen.** Wer eine Ableitung erlaubt, misst, welcher
   Anteil eines plausiblen Wertebereichs dadurch zulässig wird. 0,5 Prozent ist eine
   Prüfung, 96 Prozent ist keine.
2. **Die Rot-Probe zählt Befunde, nicht Exitcodes.** In `--check` ist der Exitcode schon 1,
   wenn sich der generierte Block ändert. Wer ihn als Rot-Signal liest, bestätigt jede
   Prüfung, auch eine abgeschaltete — und genau das ist passiert, zweimal im selben Paket.
3. **Teilstring ist nie Deckung.** `zahl in text` galt „40" durch `a40cb261` und „1" durch
   `eu-west-1-prod` als gedeckt; `\b` allein reicht nicht, weil „1" in „4,1" eine Wortgrenze
   hat. Gebraucht wird ein eigenständiges Token: weder Wortzeichen noch Dezimalnachbarn.
   Derselbe Präfix-Fehler ist an einem Tag in vier verschiedenen Prüfungen aufgetreten
   (`'razer-kishi-v3' in 'razer-kishi-v3-pro-review'`, `'38' in '138 g'`, `'Preis' in
   'Preis-Leistung'`, `'40' in 'a40cb261'`). **Wo eine Identität gemeint ist, gehört ein
   Gleichheitszeichen hin.**

### §A6 · Ehrlichkeit ist der Burggraben [bewiesen]
Jedes Review ≥2 echte Cons. Produkte unter ~3,8 Sternen bekommen explizite Warnung oder "keine Kaufempfehlung" (Stand 06.10.2026, nachgerechnet nach dem Vollabgleich: **5 Produkte liegen darunter** — turtle-beach-atom 3,5 als einziger Controller, dazu razer-phone-cooler 3,3, rxkfigx-sleeves 3,6, magnet-peltier-cooler 3,6, ozkak-trigger-gamepad 3,7. **Genau AUF der Schwelle liegt ozkak-6finger mit 3,8** und ist damit nicht mehr darunter: Seine Bewertung ist von 3,7 gestiegen, und der Text, der von ihm abriet, musste nachgezogen werden — das Gate hat es gemeldet. Diese Aufzählung ist beim zweiten Mal in Folge veraltet gewesen (02.10. nannte 6 Produkte und den MGPXPRO mit 3,3, der bei 4,3 liegt). Wer sie liest, prueft sie gegen products.json; maßgeblich ist `A6_SCHWELLE` in `scripts/produktdaten.py`, nicht diese Liste). Wir listen sie transparent und empfehlen die Alternative — das ist Positionierung, kein Bug.
**Eine erfundene Schwäche ist derselbe Verstoß wie eine verschwiegene [22.12.2026].** „Kein integrierter Handy-Halter" stand beim abxylute S8 als Schwäche auf der Seite, im FAQ und im Schema; das Gerät hält Handy und Tablet zwischen zwei Griffen. Jede Schwäche braucht dieselbe Quelle wie jede Stärke: den Beleg, den Datenkern oder die ausgewiesenen Kundenstimmen. Eine Eigenschaft der Bauart (Funk hat etwas mehr Verzögerung als ein Kabel) geht nur, wenn ein eigener Ratgeber sie begründet, und wird dann als allgemeine Aussage geschrieben.
**Fällt die Begründung einer Empfehlung, fällt die Empfehlung mit [22.12.2026].** Der Tablet-Ratgeber empfahl den G8 Plus für große iPads, weil er Bluetooth habe. Ohne Bluetooth reicht es nicht, das Wort zu streichen: Die Empfehlung selbst muss neu begründet oder ersetzt werden.
**Eine Schwäche braucht denselben Beleg wie eine Stärke [22.12.2026].** „Kein Pass-Through-Charging" stand auf sechs Testseiten, bei vier widerspricht das Listing. Ein erfundener Nachteil wandert weiter als ein erfundener Vorteil, denn er wird zum Kaufgrund für das andere Gerät. Fällt er weg, tritt ein belegter an seine Stelle, damit jeder Test zwei echte Schwächen behält.
**Regeln fremder Spiele brauchen die Regel selbst [22.12.2026].** Was PUBG Mobile, CoD Mobile oder ein Turnier erlaubt oder verbietet, steht nur mit Quelle auf der Site: im selben Satz oder mit Link auf den Artikel, der sie nennt. Finden wir keine Regel, schreiben wir genau das. „Kein Bann-Risiko" stand auf zwei Produktseiten, belegt war es nie. Gate: `scripts/spielregeln.py`; ob die Quelle das wirklich sagt, prüft nur ein Mensch.
**Eine Technik beugt vor, sie verspricht nichts [bewiesen 23.12.2026].** Auf 50 Seiten stand, Hall-Sticks seien „driftfrei". Belegt ist weniger: Der Kontakt, der sich abreibt, fehlt. Feder und Kunststoff bleiben, und zu einem Hall-Modell aus unserer Auswahl gibt es eine Klage über Drift. Auf der Site heißt es „beugt vor". Verspricht der Hersteller mehr, steht dabei, dass er es verspricht. Gate: `scripts/stickdrift.py`, es liest nur Sätze mit den Wörtern Drift, Verschleiß, Abnutzung und Abrieb. **Ein Gate aus einer Wortliste prüft jemand anderes mit eigenen Sätzen:** In der ersten Fassung kamen 52 von 63 falschen Sätzen durch, die der Prüfer sich ausgedacht hatte.
**„Am häufigsten" ist eine Zahl [bewiesen 23.12.2026].** Auf sechs Seiten stand „die häufigste Ursache", „der häufigste Fehlkauf" oder „in den allermeisten Fällen". Gezählt hatte es niemand. So ein Satz braucht „laut" und die Quelle, sonst fällt er weg. Gate in `verify.py`, „oft" und „meist" sieht es nicht.
**Was fremde Spiele und Dienste können, altert [bewiesen 23.12.2026].** Auf der Spieleliste stand, Genshin Impact gehe unter Android nur mit einer Zusatz-App. Das war einmal richtig, seit März 2025 ist es falsch, und niemand sah nach, weil keine Quelle dabeistand. Welches Spiel Controller versteht, was ein Streaming-Dienst kostet und auf welchem Gerät er läuft, steht nur mit Quelle auf der Site, und die Seite nennt den Tag, an dem wir nachgesehen haben. „Nichts gefunden" ist kein Nein und heißt dort „keine Angabe". Gates: `scripts/spiele.py` für die Liste, `scripts/remoteplay.py` für jeden Satz, der einen Controller mit PS Remote Play zusammen nennt, `_QUELLEN_JE_SEITE` in `verify.py` für die Quellen von zehn Artikeln und den Seiten zum Scuf Nomad und zum Kishi Ultra. Ob die Quelle heute noch dasselbe sagt, sieht nur, wer nachliest.
**Eine Empfehlung nennt ihre Bedingung mit [22.12.2026].** Der Black Shark hält nur per Magnet. Fünf Seiten empfahlen ihn, ohne das zu sagen. Passt ein Produkt nur an bestimmte Geräte, steht das im selben Absatz oder auf derselben Karte. „Ab N €" und „#1" gelten nur für Modelle, die wir empfehlen und die lieferbar sind. Ersatz im Warnkasten passt ans selbe Gerät. Gibt es keinen, steht dort keiner.
**Eine Messzahl trägt den Namen dessen, der gemessen hat [22.12.2026].** Wir messen nicht selbst. Steht auf der Site, was ein Kühler bringt (Grad, Prozent, Bilder pro Sekunde, Dezibel), nennt derselbe Absatz, wer gemessen hat, und die Zahl gehört zu diesem Test (`WERTE` in `scripts/messwerte.py`, Fundstelle in der Belegdatei). Was der Test offenlässt, sagt der Text mit: ein Handy, keine Raumtemperatur, Muster vom Hersteller. Ohne Messung kein Versprechen: Zum X3 Pro haben wir keine Messreihe gefunden, und genau das steht dort. **Seit dem 23.12.2026 gilt es auch für die Verzögerung in Millisekunden** (`scripts/verzoegerung.py`). „Rund 1 ms am Kabel" war der Takt der Abfrage, gemessen sind 3 bis 11.
**Fremde Tests zählen wir, wir geben sie nicht als eigene aus [bewiesen 23.12.2026].** Hatten wir ein Modell nicht in der Hand, darf die Seite zeigen, was andere schreiben: ab drei Tests, jeder mit Namen, Tag und Link, jeder gezählte Punkt mit Kürzel in der Belegdatei. Unter der Überschrift und über der Zählung steht, dass wir es nicht getestet haben. Wer einen Punkt nicht nennt, hat ihm nicht widersprochen, und auch das steht da. Ließ sich ein Test nur zum Teil lesen, sagt die Seite es. Aus fremden Noten wird keine eigene, und ins Schema kommt keine. Gate: `scripts/testlage.py`.
**Eine Karte ist ein Vorschlag [bewiesen 22.12.2026].** Was unter „Ähnliche Modelle" steht, ist regulär lieferbar, hat mindestens 3,8 Sterne und passt zu den Handys der Seite, beim iPhone auch zum Anschluss. Zubehör nennt auf der Karte, woran es nicht passt. Die Auswahl trifft eine Regel, und der Satz über den Karten nennt sie. Ein Kaufknopf fordert nur zum Kauf auf, wenn es das Gerät gibt.
**„Kaufen" ist eine Empfehlung [bewiesen 23.12.2026].** Der Knopf sagt es nur bei Modellen ab 3,8 Sternen, die regulär lieferbar sind. Sonst heißt er „Zu Amazon", auf der Karte wie auf der Produktseite. Unter 3,8 trägt jede Karte „Keine Empfehlung", auch in einer Übersicht. Gate in `verify.py` an jedem Link zu Amazon.
**Superlativ-Regel [ergänzt 30.09.2026]:** Jeder Superlativ und jede Vergleichsaussage ("bestbewertet", "günstigster", "die meisten", "teuerste") nennt ihren Geltungsbereich im Satz selbst und wird vor dem Commit gegen products.json nachgerechnet — über den Bereich, den die Formulierung behauptet. "In unserem Sortiment" heißt alle 42 Produkte, nicht die gerade betrachtete Teilmenge. Belegt durch vier abgefangene Fehler am 30.09. und einen am 29.09., alle vom selben Typ: richtige Zahl, falscher Bezugsrahmen.

### §A7 · Design-Konstanz [bewiesen]
Heller Shop-Look (weiß/navy/blau). Globale Styles in style.css, seitenlokale in <style>-Blöcken. Kein Dark-Theme, kein Scroll-Fade-in (bewusste Entscheidung 08.07.). Emotion über echte Testfotos.
**Symbolbilder [22.12.2026, nach Yasins Auftrag „mehr Leben, Design"]:** Bis es eigene Fotos gibt, dürfen erzeugte Bilder Stimmung machen, unter drei Bedingungen: Sie sind im Bild als „Symbolbild (KI-generiert)" beschriftet (bei einem Raster kleiner Karten genügt ein Hinweis direkt darunter), sie zeigen kein bestimmtes Produkt und keine Marke, und sie stehen nicht dort, wo ein Testfoto erwartet wird (Produkt- und Testseiten). Ein eigenes Foto geht immer vor. Das gilt für jedes Bild, das ab dem 22.12.2026 dazukommt. Beschriftung und Ort prüft `verify.py`. Als erzeugt gilt dort jede eigene Bilddatei, außer Zeichnungen (`.svg` und der Ordner `zeichnung/`), Logo, Produktbildern, Vorschaubild, Autorenbild und dem gemischten Ordner `ratgeber/`. Ein eigenes Foto braucht deshalb einen eigenen Ordner, der in diese Ausnahmen eingetragen wird. Was das Bild zeigt und ob die Beschriftung zu sehen ist, sieht nur ein Mensch.
**Der ältere Bestand [Soll, verletzt]:** 12 erzeugte Motive auf 12 Seiten (Köpfe von elf Artikeln, Black-Friday-Seite) tragen keine Beschriftung. Die zwei mit fremden Marken sind seit dem 23.12.2026 durch Zeichnungen ersetzt. Dazu kommt `ratgeber/trigger-pubg.jpg`: sieht erzeugt aus, die Herkunft steht nirgends. Ausgenommen sind genau diese Motive auf genau diesen Seiten: Ein neues Motiv auf einer alten Seite braucht die Beschriftung, ein altes Motiv auf einer neuen Seite auch. Das Gate erkennt ein Motiv am Dateinamen ohne Breite und Endung. Ein neues Bild unter einem alten Namen bemerkt es deshalb nicht. Ob nachgezogen wird, ist Yasins Entscheidung (STATUS, Punkt 8; Liste in LOOP-STATE).
**Das Scroll-Verbot steht unter Gate [bewiesen 22.12.2026]:** Es wurde trotz dieses Gesetzes gebaut, weil niemand nachgelesen hatte. Ein Gesetz ohne Gate wird übersehen, auch von dem, der es aufgeschrieben hat. Das Gate kennt die üblichen Wege (`IntersectionObserver`, Scroll- und View-Timelines, Animations-Auslöser). Ein Einblenden von Hand am Scroll-Ereignis erkennt es nicht.
**Lesbarkeit [bewiesen 22.12.2026]:** Jeder Text hat mindestens 4,5:1 gegen seinen Grund, auch mit der Maus darauf. **Bausteine gewinnen:** Eine Regel, die ein Element nur über Tag, Attribut oder Ort kennt, darf keine Klasse überstimmen; der Ort gehört in `:where()`. **Links erkennt man:** Ein Link, der in einem Satz steht, ist unterstrichen, Farbe allein reicht nicht. Alle drei rechnet `scripts/stil_pruefung.py` nach, `verify.py` ruft es auf. Farben unter `@media`, `:focus`, Schrift auf einem `<img>`, einen Baustein wie `.emo-navy h2`, der seine Überschrift über den Ort gestaltet, und alles, was JavaScript baut, sieht es nicht. Links prüft es nur in `<main>`, ohne Knöpfe und `<nav>`.

### §A8 · Tracking-Gesetz [bewiesen]
Custom Events nur als `dataLayer.push({event: ...})` mit exakt den GTM-DLV-Namen. Event-Listener als document-Delegation (dynamische Karten!). NIE `gtag('event', ...)` — das erreicht GTM-Trigger nicht (Historie: affiliate_click kam monatelang nie an — behoben 11.07.). Consent Mode v2: GTM lädt erst nach Zustimmung.

---

## TEIL B · SEO/GEO-Gesetze

### §B1 · Ein Keyword-Ziel pro Seite [bewiesen]
Jede kommerzielle Seite hat ihr Keyword aus dem Keyword-Master (Title ≤62 Zeichen, Description 70–165). Keine zwei Seiten auf dasselbe Keyword.

### §B2 · Kanonische Ordnung [Soll, verletzt]
non-www ist kanonisch, jede Seite trägt genau einen Canonical auf sich selbst, gelöschte Pfade verschwinden physisch aus dem Deploy. **Verletzt entdeckt 18.07.:** /ratgeber/ lag als Duplikat-Zombie neben /blog/ live (8 Artikel doppelt, beide selbst-kanonisch), marken/ipega + marken/mocute ebenso (beschlossene Löschung 08.07. war live nie vollzogen), .nojekyll fehlte im Repo. Behoben im Brain-Commit; Option-A-Workflow verhindert die Fehlerklasse (Deploy = exakter Repo-Stand).

### §B3 · Sitemap & llms.txt wachsen mit [bewiesen]
Jede neue indexierbare Seite → sitemap.xml (+ lastmod) und ggf. llms.txt. /suche/ bleibt noindex + disallowed. Nach Deploy mit neuen Seiten: Sitemap in GSC neu einreichen (Yasin).

### §B4 · Blog-first-Vererbung [bewiesen]
Die ersten Rankings/Klicks kommen über Info-Content (GSC-Beleg 18.07.). Jeder Blog-Artikel verlinkt kontextuell auf passende Geld-Seiten (Review/Hub, nicht generisch). Interne Links sind Pflichtteil jedes Content-Piece.

### §B5 · Interne Links brechen nie [bewiesen]
Jeder href="/..." zeigt auf eine existierende Seite. verify.py prüft projektweit (Historie: 14 tote Details-Buttons — behoben 11.07.).
**Ein Link mit `#` trifft genau eine Stelle [bewiesen 23.12.2026].** Fehlt die id auf der Zielseite, tut der Klick nichts, und niemand merkt es. verify.py prüft jeden solchen Link auf eigene Seiten. Ob der Abschnitt dahinter passt, sieht es nicht.
**Verweise, die auf jeder Seite stehen, tragen eine zweite Pflicht (21./22.12.2026):** Ein Ziel in Kopf- oder Fusszeile darf keine Weiterleitung und keine `noindex`-Seite sein. Der Fehler stünde sonst 112-mal im Baum. Dafür gelten zwei Regeln. **1. Vier Schreibweisen sind erlaubt:** eine eigene Seite als `/pfad/` (oder Datei), `#anker`, `mailto:`/`tel:`, und `https://` mit einer fremden Domain in Kleinbuchstaben. Alles andere ist ein Fehler, auch die eigene Domain ausgeschrieben. **2. Mit JavaScript steht dort dasselbe wie ohne.** verify.py führt `main.js` dafür aus und vergleicht Verweise und Text. Drei Fassungen dieses Gates lasen stattdessen den Quelltext und wurden dreimal widerlegt. Was die Gates nicht prüfen, steht dort als Liste.

---

## TEIL C · Rechts-Gesetze

### §C1 · Consent vor Tracking [bewiesen]
Kein GTM/GA4-Load vor expliziter Zustimmung. Consent Mode v2 default denied. Ablehnen lädt nichts.

### §C2 · Affiliate-Transparenz [bewiesen]
Kennzeichnung sitewide (Footer + Affiliate-Hinweis-Seite + cta-note an Kaufboxen). Keine irreführenden Shop-Signale (Zahlungsarten-Icons wurden entfernt — wir sind kein Shop).

**Der Hinweis steht am Knopf [30.12.2026]:** Wer kaufen tippt, hat „Affiliate-Link" am Knopf oder in seinem Block gelesen. Der Footer allein reicht uns nicht. Gate: `scripts/kaufknopf.py` zählt nur einen sichtbaren Hinweis, der zu diesem Knopf gehört und höchstens 30 Wörter entfernt steht, und prüft auch Knöpfe, die JavaScript baut.

**Amazons Pflichtsatz [30.12.2026]:** „Als Amazon-Partner verdiene ich an qualifizierten Verkäufen." steht im Footer jeder Seite, gut lesbar. Gate: `scripts/pflichtsatz.py`, dort steht auch, wie er aussehen darf. Bleibt das PartnerNet-Konto zu, muss er weg.

### §C3 · Bildrechte [bewiesen]
Nur offizielle Amazon-CDN-URLs (SiteStripe/Rechtsklick), eigene Fotos oder, seit 22.12.2026, erzeugte Symbolbilder nach §A7. Keine Pressebilder, keine fremden Reviews-Fotos. PA-API nicht verfügbar (Konto ohne qualifizierte Verkäufe).

### §C4 · Anwaltliche Endabnahme [Soll, offen]
Impressum/Datenschutz sind fachlich solide aufgebaut, die juristische Prüfung steht aus. Vor größeren Marketing-Pushes erledigen. (Kein Blocker für Content-Arbeit.)

---

## TEIL D · Betriebsregeln für Claude Code

- **Verify-Gate:** `python3 scripts/verify.py` muss grün sein, bevor irgendetwas als fertig gilt. Nie "sieht gut aus".
- **STATUS-Pflicht:** Nach jedem abgeschlossenen Schritt `brain/STATUS.md` aktualisieren. Bei Widerspruch gewinnt das Repo.
- **Diagnose vor Fix:** Ursache faktisch beweisen (Grep, Test, Datenlage), nie auf Verdacht bauen. Historisches Vorbild: GTM-Debugging 10.07. (Container geladen aber leer → Ursache "nicht veröffentlicht" bewiesen, nicht geraten).
- **Autonomes Deploy (seit 18.07.2026):** Claude Code committet und pusht selbstständig; Push auf main löst den Live-Deploy aus (GitHub Actions). Hartes Maschinen-Gate: verify.py MUSS grün sein vor jedem Commit — ein roter Stand wird niemals gepusht. Eine aussagekräftige Commit-Message pro abgeschlossenem Arbeitspaket. Yasin hat jederzeit Rollback-Recht via `git revert`.
- **Verbleibende Menschen-Gates:** Geld-/ASIN-Änderungen ohne Screenshot-Beleg · Änderungen an `.github/workflows/` · Änderungen an `.claude/settings.json`. Stoppen, auf "braucht Yasin"-Liste (LOOP-STATE), fragen. (Deploy, Seiten-Löschung und >10-Dateien-Gate sind seit 18.07.2026 durch das verify-Gate ersetzt.)
- **Macher ≠ Prüfer:** Reviews größerer Umbauten in frischem Kontext.
- **Keine Permission-Prompts (seit 18.07.2026):** settings.json genehmigt alle Werkzeuge autonom (bypassPermissions); harte technische Ausnahmen bleiben `rm -rf` und `sudo` (deny). Die inhaltlichen Menschen-Gates aus dieser Constitution gelten unabhängig davon auf Verhaltensebene weiter.
- **Kontext-Schnitt (seit 18.07.2026):** Claude Code überwacht sein Kontextfenster selbst. Bei absehbarer Erschöpfung wird KEINE neue Baustelle mehr geöffnet: das laufende Teilstück wird fertiggestellt (verify grün, Commit + Push, STATUS/Protokoll/LOOP-STATE aktuell), der Folgeschritt präzise in STATUS hinterlegt, dann sauberer Session-Schnitt. Kein halbfertiges Feature, kein uncommitteter Stand über Session-Grenzen.
- **str_replace mit vollem Kontext**, mehrzeilige HTML-Blöcke nie per sed. Sitemap-Änderungen immer mit XML-Validierung.
- **Komplett-Läufe der Generatoren** nach products.json-Änderungen (`scripts/nachziehen.py`, Ablauf in P-17, dann `verify.py`), nie Teilstände committen.
- **Rückfluss:** Neues Muster oder neue Lehre → Patterns/Constitution ergänzen, im Änderungslog datieren.

---

## Offene Befunde
| Befund | Gesetz | Status |
|---|---|---|
| /ratgeber/-Duplikat live + .nojekyll fehlte im Repo | §B2 | im Brain-Commit behoben — **Deploy ausstehend** |
| 5 Reviews mit geschätzten reviewCounts (Gruppe A) | §A4 | geschlossen am 21.07., seit dem 30.12. steht keine Bewertung mehr im Schema |
| Rechtstexte ohne anwaltliche Abnahme | §C4 | offen (Yasin) |
| Alt-Texte generisch, nur 1 Bild pro Produkt | §A6/Block H | geplant (Spec folgt) |

## Änderungslog
| Datum | Änderung |
|---|---|
| 2026-12-30 | v1.35: §C2: **Amazons Pflichtsatz steht auf jeder Seite**, unter Gate. Anlass: Er stand nur sinngemäß im Impressum. |
| 2026-12-30 | v1.34: §A4: **Sterne von Amazon stehen in keinem Schema**, unter Gate. Anlass: Google will dort keine Bewertungen anderer Websites, sie standen auf allen 42 Produktseiten. |
| 2026-12-30 | v1.33: §C2: **Der Affiliate-Hinweis steht am Kaufknopf.** Anlass: Auf 20 von 96 Seiten mit Kaufknopf stand er nur im Footer. |
| 2026-12-30 | v1.32: §A5: **Eine Grenze gehört dem, der sie nennt.** Anlass: „nur für Android“ über den 8BitDo Ultimate Mobile, das sagt nur das Angebot. |
| 2026-12-30 | v1.31: §A5: **Ein Angebot besteht auch aus Bildern.** Anlass: Wir empfahlen den abxylute S8 fürs Galaxy Z Fold7, das zweite Bild im Angebot führt es unter „Unvereinbar“. |
| 2026-12-23 | v1.30: §A4: Unter `review` steht unser Test, ohne Note, unter Gate. Anlass: Neun Testseiten gaben im Schema die Sterne von Amazon als unsere aus. |
| 2026-12-23 | v1.29: §D: Nach einer Änderung an products.json läuft `scripts/nachziehen.py`. Anlass: Hier standen zwei von 26 Skripten. |
| 2026-12-23 | v1.28: §A6: Ließ sich ein fremder Test nur zum Teil lesen, sagt die Seite es, unter Gate. Anlass: Der Test von TechRadar zum Kishi Ultra brach bei uns ab. |
| 2026-12-23 | v1.27: §A6: Welcher Controller mit PS Remote Play geht, steht nur mit Quelle da, unter Gate. Anlass: Sony nennt einen unserer 28 Controller, zehn bewerben Händler damit, und unter Android fallen zwei aus und zwei brauchen einen Umweg. |
| 2026-12-23 | v1.26: §A6: **Fremde Tests zählen wir, wir geben sie nicht als eigene aus**, unter Gate. Anlass: „scuf nomad test" wird 700-mal im Monat gesucht, den Nomad hatten wir nie. |
| 2026-12-23 | v1.25: §A2: **JavaScript baut keine Produktkarte mehr.** §A6: **„Kaufen" ist eine Empfehlung.** Anlass: 210 Karten ohne Foto im HTML, 63 ohne Bewertung, und „Kaufen" auf allen 11 Karten unter 3,8 Sternen. |
| 2026-12-23 | v1.24: §A6: **„Am häufigsten" ist eine Zahl.** §B5: Links mit `#` unter Gate. Anlass: sechs Seiten mit einer Häufigkeit, die niemand gezählt hatte, und eine Anleitung, die über Kacheln zu ihren Abschnitten springt. |
| 2026-12-23 | v1.23: §A5: **Ein Foto in einer Rezension kann erzeugt sein.** Anlass: Ein Controller am aufgeklappten Z Fold7, im Bild der Vermerk „AI-generated content". |
| 2026-12-23 | v1.22: §A6: **Eine Technik beugt vor, sie verspricht nichts**, unter Gate. Messzahlen mit Namen gelten auch für die Verzögerung. Anlass: 149 Sätze über Sticks ohne Drift, und zwei Seiten mit verschiedenen Millisekunden ohne Quelle. |
| 2026-12-23 | v1.21: §A6: **Was fremde Spiele und Dienste können, altert**, Quelle und Tag gehören dazu. §A7: Ordner `zeichnung/` für selbst gezeichnete Bilder. Anlass: Spieleliste und Cloud-Artikel ohne Quelle, fünf Angaben waren falsch. |
| 2026-12-22 | v1.20: §A6: **Eine Karte ist ein Vorschlag**, unter Gate. Anlass: Auf den 29 Seiten unter `/produkte/` zeigten 7 von 87 Vorschlagskarten ein Modell unter 3,8 Sternen, 12 eines, das nicht regulär lieferbar war. |
| 2026-12-22 | v1.19: §A6: **Eine Messzahl trägt den Namen dessen, der gemessen hat**, bei Handy-Kühlern unter Gate. Anlass: „5 bis 10 °C" und „20 bis 30 Minuten" im Kühler-Ratgeber, beides ohne Quelle. |
| 2026-12-22 | v1.18: §A5: **Ein Produktfoto ist eine Produktaussage**, beim Zubehör unter Gate. §A6: **Eine Empfehlung nennt ihre Bedingung mit.** Anlass: zwei vertauschte Fotos und ein Kühler, den wir ohne Hinweis auf den Magneten empfahlen. |
| 2026-12-22 | v1.17: §A6: **Aussagen über Regeln fremder Spiele nur mit Quelle**, unter Gate. Anlass: 15 Seiten mit unbelegten Aussagen zu PUBG Mobile und CoD Mobile. |
| 2026-12-22 | v1.16: §A7: **Links im Satz sind unterstrichen**, unter Gate. Anlass: 217 Links auf 58 Seiten sahen aus wie der Text daneben. |
| 2026-12-22 | v1.15: §A5: **Belegtabelle `_LISTING`** für Plattform, Handylänge und Gewicht, dazu die Regel **wessen Rezension das ist**. Anlass: Der Finder empfahl iPhone-Nutzern einen Controller, der nur mit Android läuft. |
| 2026-12-22 | v1.14: §A7: **Lesbarkeit** (4,5:1 für jeden Text) und **Bausteine gewinnen** (Ort in `:where()`), beides unter Gate. Anlass: In 18 Artikeln stand der blaue Hauptknopf mit blauer Schrift. Dazu das Wort „UVP" neben Amazon-Preisen, jetzt gesperrt. |
| 2026-12-22 | v1.13: §A5: **Quellen außerhalb von Amazon entscheiden nur Widersprüche innerhalb eines Listings.** §A6: **eine Schwäche braucht denselben Beleg wie eine Stärke.** Anlass: Sechs Testseiten führten „Kein Pass-Through-Charging" als Nachteil, vier dieser Geräte laden laut Listing beim Spielen. |
| 2026-12-22 | v1.12: §A5: **ein Gate gegen den Datenkern ersetzt keinen Beleg**, Gates für Bauform und Anschluss hängen an der ASIN. §A6: **fällt die Begründung einer Empfehlung, fällt die Empfehlung mit.** Anlass: Der G8 Plus wurde auf 17 Seiten als Bluetooth-Gerät geführt, unsere ASIN hat nur USB-C. |
| 2026-12-22 | v1.11: §A5 um **Yasins Juli-Abzüge als Quelle im Projekt** ergänzt (erst dort nachsehen, Zahlen am Bild lesen, ältere Preise nie über neuere schreiben, für Bauform und Maße zählt der Abzug und nicht die eigene Seite). §A6: **eine erfundene Schwäche ist derselbe Verstoß wie eine verschwiegene.** Anlass: Die S8-Seite nannte ein Gerät mit ausziehbaren Griffen ein „Gamepad ohne Klemme"; dazu der Fund, dass unsere G8-Plus-ASIN die MFi-Variante ist. |
| 2026-12-22 | v1.10 — §A7: Bei einem Raster kleiner Karten genügt **ein** Hinweis auf die KI-Bilder direkt darunter. Anlass: acht Kategorie-Karten von rund 160 px Breite auf dem Handy. |
| 2026-12-22 | v1.9 — §A7: **Symbolbilder** unter drei Bedingungen erlaubt (beschriftet, kein bestimmtes Produkt, nicht auf Produkt- und Testseiten), der ältere Bestand als verletzt markiert, **Einblenden beim Scrollen unter Gate**. §C3 verweist darauf. Anlass: Design-Paket, in dem das ausgeschlossene Einblenden fertig gebaut stand. |
| 2026-12-21 | v1.8 — §A2: **Statik gilt auch für Verweise** (Fusszeile komplett statisch, JS-Links zählen im Waisen-Zähler nicht mehr). §B5: Ziele in Kopf- und Fusszeile dürfen keine Weiterleitung und kein `noindex` sein, vier erlaubte Schreibweisen, und mit JavaScript steht dort dasselbe wie ohne (gemessen durch Ausführen). Anlass: GSC Lauf 9, 50 von 111 indexierbaren Seiten nicht im Index. |
| 2026-12-21 | v1.7 — §A5: **Amazon ist für Claude in Chrome gesperrt** (Werkzeug-Sperre, nicht umgehen), damit gilt vorerst wieder nur Yasins Screenshot als Quelle. Dazu das **Gewichts-Gate**: Gramm-Angaben nur mit Beleg im Datenkern, zweistufig geprüft. Anlass: fünf unbelegte Gewichte auf vier Testseiten, eine davon mit Selbstwiderspruch. |
| 2026-10-06 | v1.6 — §A5 um **drei Vorschriften für Gegenproben** ergänzt (Deckungsraum zählen statt schätzen · Rot-Proben zählen Befunde, nicht Exitcodes · Teilstring ist nie Deckung). Anlass: eine Messwert-Prüfung, die 96 bis 100 Prozent aller Zahlen von 1 bis 2000 erlaubte und deren eigene Rot/Grün-Probe sie trotzdem als wirksam auswies, weil sie den Exitcode las. |
| 2026-10-06 | v1.5 — §A5 um die **vier Prüfungen an einem Beleg** ergänzt (Produktzugehörigkeit, Zahl statt Feldname, Umgebung des Treffers, Lücke ≠ Abwesenheit) plus die Gegenrichtung (eine belegte Zahl zu streichen ist derselbe Fehler wie eine zu erfinden). Anlass: sieben Fälle an einem Tag beim Bau der Vergleichsseiten, darunter ein Häkchen, das mit einer Zeile aus dem Schwächen-Block derselben Produktseite belegt war. |
| 2026-10-06 | v1.4 — §A5 um die **Hall-Effect-Belege** ergänzt: sechs Controller tragen den Spec jetzt mit Zitat vom Listing (8BitDo Ultimate Mobile, abxylute S8, EasySMX M15, GameSir X2s, HELLCOOL, Mars Gaming MGPXPRO); der ASUS ROG Tessen bleibt ohne, sein Claim sagt selbst „Ohne Hall-Sticks". Damit sind es **elf von 28** Controllern, vorher behaupteten zehn Claims Hall bei fünf Specs. |
| 2026-10-06 | v1.3 — §A6-Schwellenliste nachgezogen (5 statt 6 Produkte unter 3,8; ozkak-6finger liegt jetzt genau auf der Schwelle). §A5 um zwei Punkte ergänzt (Vollabgleich 06.10.): **eigene Browser-Lesung als zweite zulässige Quelle** (Yasins Anweisung, mit Beleg-Pflicht wie bei Screenshots, plus `#ASIN`/`canonical` gegen ASIN-Wechsel) und **Verfügbarkeit als Datenfeld `stock`** statt als Formulierung (vier Werte, von Karte, CSS-Klasse und `offers.availability` gelesen; fehlender Wert = Fehler, nicht „Verfügbar"). |
| 2026-07-18 | v1.0 — Constitution aus Projekthistorie extrahiert; alle A/B/C-Gesetze durch Sessions bewiesen oder als Befund markiert. |
| 2026-07-18 | v1.2 — Zwei Betriebsregeln ergänzt (Yasins Anweisung): Keine Permission-Prompts mehr (settings.json bypassPermissions, deny nur rm -rf/sudo) + Kontext-Schnitt-Regel (Session endet nur an sauberen Schnitten: Teilstück fertig, grün, gepusht, Folgeschritt in STATUS). |
| 2026-07-18 | v1.1 — Teil D auf Vollautonomie umgestellt (Yasins Entscheidung): verify.py als hartes Maschinen-Gate ersetzt das Deploy-Menschen-Gate; Claude Code committet/pusht selbst; Rollback-Recht Yasin via git revert. Namenskorrektur: Projektinhaber heißt Yasin; der bisher im Brain verwendete Rufname war ein Transkriptionsfehler und wurde projektweit ersetzt. |

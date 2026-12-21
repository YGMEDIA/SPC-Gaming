# 2026-12-21 · Kanal · Audit der 18 Altpins, und ein Gate, das selbst gegen §A5 verstiess

## Was

Yasin: „ja mach die restlichen 18 auch."

Beim Bau von Satz D hatte der Pruefer festgestellt, dass **vier von sechs** neuen
Pin-Texten etwas versprachen, das auf ihrer Zielseite nicht steht. Zwei alte Pins fielen
dabei zufaellig mit auf. Die uebrigen 18 waren nie geprueft und standen seit Wochen live.

Jetzt alle 18 geprueft, nach der Vorschrift aus Satz D: Regel 1 sichtbarer Seitentext,
Regel 2 „jedes" wird ausgezaehlt, Regel 3 gilt auch fuer Schlagzeile und Heldenzahl.

**Ergebnis: Zwoelf von achtzehn mussten korrigiert werden. Zwei Drittel.**
(Elf in diesem Durchgang, `de-android` schon im Satz-D-Paket.)

| Pin | Was behauptet war | Was die Seite sagt |
|---|---|---|
| de-tablet | „nur bei **einem einzigen** steht die Groessengrenze" | „**Alle drei** Modelle nennen eine Grenze" |
| de2-lohnt | „28 Modelle **im Test**" | Die 28 steht auf dieser Seite **nirgends** |
| de2-preis | „die Spanne **im Test**" | „Die 28 Controller **in unserem Sortiment**" |
| de3-sortiment | Schlagzeile „42 Modelle **im Test**" | 13 Tests + 29 Kurzchecks |
| de-budget | „der bestbewertete Controller **im Test**" | dito, Seite sagt Sortiment |
| de-sleeves | „das meistbewertete Produkt **im Test**" | „unseres **gesamten Sortiments**" |
| de3-zubehoer | „Trigger, Finger Sleeves und Kuehler" | Ziel war die **reine Trigger-Seite** |
| de3-finder | „und **nennt die Schwaechen** dazu" | **Null** Schwaechen-Woerter im Quelltext |
| de3-huelle | „die **haeufigste** Enttaeuschung am ersten Abend" | Kein Haeufigkeitsvergleich auf der Seite |
| de3-duell | „**5** GameSir gegen 3 Backbone", Heldenzahl „5:3" | Die 5 und das Verhaeltnis fehlen |
| de2-geschenk | (siehe unten, hier lag **ich** falsch) | Die Seite raet sehr wohl ab |

Sechs hielten: `de-iphone`, `de-kuehler`, `de2-spiele`, `de2-hall`, `de2-verbindet`,
`de3-setup`.

Dazu **ein neues Maschinen-Gate**, `pruefe_zielseiten()`, das beim ersten Pruefdurchgang
selbst durchfiel und zweimal nachgeschaerft wurde.

## Wie

**Erst ausgezaehlt, dann repariert.** Fuer jeden Pin den sichtbaren Text der Zielseite
geholt (Skripte, Stile, Kommentare und `<head>` raus, denn dort steht die
Meta-Beschreibung, die laut Regel 1 nicht zaehlt) und jede Behauptung gesucht. Ein
fehlender Wortlaut ist noch kein Fehler: Die Tablet-Seite schreibt „drei der 28
Controller", der Pin „3 von 28". Dieselbe Aussage.

**Die Superlative gegen den Datenkern gerechnet**, nicht gegen die Seite. Die 8BitDo
Ultimate 2C Wired ist mit 4,6 wirklich der bestbewertete Controller, die Finger Sleeves
sind mit 3.167 Bewertungen wirklich das meistbewertete Produkt. **Beide Superlative
hielten, nur ihr Bezugswort nicht:** „im Test" umfasst 13 Modelle, der Superlativ gilt
ueber alle 42. Deshalb jetzt „im Sortiment", das Wort aus dem Kopf jeder Seite.

**Einen Pin umgehaengt.** `de3-zubehoer` versprach alle drei Zubehoer-Gattungen und zeigte
auf `/zubehoer/trigger/`; die anderen beiden Woerter standen dort nur in der Navigation.
Der Hub `/zubehoer/` sagt im Lead woertlich „Finger Sleeves, Trigger, Kuehler" und nennt
„vierzehn Zubehoer-Artikel in drei Kategorien: vier Sets Finger Sleeves, drei Handy-Kuehler
und sieben Trigger-Sets". Ausgezaehlt 4+3+7 = 14.

## Wo ich falsch lag

**`de2-geschenk`: Ich habe eine belegte Aussage gestrichen.** Der Pin sagte „Mit dem,
wovon wir abraten." Ich habe die Seite mit `abraten|Finger weg|nicht kaufen|sparen`
durchsucht, nichts gefunden und daraus geschlossen, die Seite rate von nichts ab. Sie hat
einen eigenen Abschnitt **„Die zwei klassischen Fehlkaeufe"** und schreibt sichtbar:
„Produkte mit schwachen Bewertungen … stehen zwar bei uns im Sortiment, aber mit
ausdruecklicher Warnung statt Kaufempfehlung." Meine Suchbegriffe deckten „Fehlkauf"
nicht ab. **Das ist §A5 in der Gegenrichtung: eine belegte Aussage zu streichen ist
derselbe Fehler wie eine zu erfinden.** Der Satz ist jetzt wieder drin, praeziser:
„Nach Preisklassen sortiert, mit den zwei klassischen Fehlkaeufen."

**`de3-duell`: Ich habe mich verzaehlt.** Mein Befund lautete, die Seite nenne „4 GameSir
und 2 Backbone". Die GameSir stimmen. Backbone sind **drei**: „Backbone startet bei 63 €
fuer den One, die PlayStation Edition liegt bei 75 €, und der kabellose Backbone Pro
kostet stolze 190 €." Mein Abgleich suchte die Produktnamen aus products.json, und
„Backbone One – PlayStation Edition" steht dort anders als auf der Seite. Die alte „3
Backbone" war also gedeckt; ungedeckt waren nur die 5 und das Verhaeltnis „5:3". Die
Korrektur bleibt richtig, die Begruendung war es nicht. In einem Audit, dessen Regel 2
„ausgezaehlt, nicht gelesen" heisst, ist das die unangenehmste Sorte Fehler.

## Das Gate, und warum es zweimal durchfiel

`--check` vergleicht die Pin-Zahlen mit products.json. Es kann deshalb nicht merken, wenn
eine Zahl zwar **stimmt**, auf der Zielseite aber **nirgends auftaucht**. Genau so stand
„5 GameSir gegen 3 Backbone" wochenlang live: im Datenkern korrekt, Gate gruen.
`pruefe_zielseiten()` schliesst diese Luecke fuer Ziffern. Nur schloss es sie zunaechst
schlecht:

1. **Es prueefte die Heldenzahl nicht.** `if not str(f).isdigit()` sollte die
   Schriftgroesse aussortieren und warf jede Heldenzahl ohne Einheit gleich mit raus.
   Betroffen: `de3-sortiment` („42") und `de3-zubehoer` („14") — ausgerechnet das Feld,
   fuer das Regel 3 geschrieben wurde. Jetzt `isinstance(f, int)`. Rot-Probe: Heldenzahl
   „9999" → 1 Befund, vorher 0.
2. **Es suchte Teilstrings, wovor §A5 Vorschrift 3 ausdruecklich warnt.** Das Zahlwort
   „elf" traf in **„helfen"**. Ebenso „ein" in „deinem", „vier" in „vierzehn". Drei der
   damals 24 gruenen Treffer waren solche Zufaelle. Jetzt mit Wortgrenzen und Ziffern-
   Nachbarschaft. Die schaerfere Fassung meldete sofort `de2-hall`, weil die Seite „**Elf**
   der 28 Controller" gross schreibt: der Pin stimmt, mein Vergleich war zu eng. Zahlwoerter
   vergleichen jetzt schreibungsunabhaengig.

Der Docstring nennt jetzt den **gemessenen** Deckungsraum, wie §A5 Vorschrift 1 es
verlangt: Im Mittel steht rund ein Fuenftel aller zweistelligen Zahlen irgendwo auf einer
beliebigen Zielseite, auf `/produkte/` weit ueber die Haelfte; dreistellig etwa ein
Prozent. Ein Gruen bei einer zweistelligen Zahl kann also Zufall sein.

## Verify

* `python3 scripts/gen_pins.py --check` → 17 Werte 0 Befunde · **26 mehrstellige Zahlen
  auf 23 Pins, 0 Befunde** (vor der Haertung 24, weil zwei Heldenzahlen fehlten)
* **Rot-Proben:** Heldenzahl „9999" → 1 Befund, Exit 1 ✓ · `steht_drin("… nichts helfen",
  "elf")` → kein Beleg ✓ · `steht_drin("Elf der 28 …", "elf")` → Beleg ✓ ·
  `steht_drin("… Generation 142", "14")` → kein Beleg ✓
* `python3 scripts/verify.py` → GRUEN, 0 Fehler, 0 Warnungen
* `python3 scripts/idempotenzprobe.py` → 21 Skripte, 0 Befunde
* Neues Ziel `/zubehoer/` live geprueft: HTTP 200
* Null Treffer fuer „im Test" im ganzen Generator

## Gelernt

1. **Ein gruenes Gate ist eine Aussage ueber das, was es prueft, nicht ueber die Sache.**
   `--check` war die ganze Zeit gruen und liess „5 GameSir gegen 3 Backbone" wochenlang
   durch. Die gefaehrliche Luecke war nicht ein fehlendes Gate, sondern ein vorhandenes,
   dem ich mehr zutraute, als es konnte.
2. **Mein neues Gate beging genau den Fehler, vor dem die Constitution warnt.** §A5
   Vorschrift 3 sagt: Teilstring ist nie Deckung. Mein Beleg-Pruefer suchte Teilstrings
   und fand „elf" in „helfen". Eine Regel zu kennen und sie beim Bauen des Pruefwerkzeugs
   selbst zu brechen, ist leichter als es klingt: Beim Pruefen denkt man an den Inhalt,
   nicht an das Werkzeug.
3. **Eine Zahl, die aus dem Datenkern stimmt, ist noch kein gedecktes Versprechen.**
   Richtigkeit und Deckung sind zwei Dinge.
4. **Falsch suchen ist schlimmer als nicht suchen.** Bei `de2-geschenk` hat mich eine zu
   enge Wortliste glauben lassen, die Seite rate von nichts ab, und ich habe eine belegte
   Ehrlichkeits-Aussage gestrichen. Wer eine Fehlstelle behauptet, traegt dieselbe
   Belegpflicht wie wer eine Zahl behauptet.
5. **Zwei Drittel.** Zwoelf von achtzehn Altpins mussten korrigiert werden, nach aehnlicher
   Quote wie bei Satz D (vier von sechs). Das ist kein Pech, das ist die alte Methode, die
   sich ueberall gleich ausgewirkt hat.
6. **Eine schiefe Wendung vermehrt sich.** „Im Test" stand in **sieben** der achtzehn
   Pins, weil es einmal unbeanstandet drin war und dann abgeschrieben wurde. Fuenf
   Befunde gehen allein darauf zurueck; bei `de3-duell` und `de3-zubehoer` fiel sie mit
   einem anderen Befund zusammen. Lohnender Blick beim naechsten Satz: Welche
   Formulierung wird gerade zum Haus-Sprachgebrauch, bevor sie es ist?
7. **Ein Superlativ kann stimmen und sein Bezugswort trotzdem falsch sein.** „Das
   meistbewertete Produkt" ist richtig, „im Test" ist es nicht, weil 29 der 42 Kurzchecks
   sind. Der Streit geht fast nie um die Zahl, sondern um das Woertchen daneben.
8. **Ein Pin kann zum richtigen Thema und zur falschen Seite passen.** Die Frage ist nicht
   „passt der Text?", sondern „loest **diese Seite** das Versprechen ein?".
9. **Beim Pruefen zaehlt auch, was haelt.** Sechs Pins hielten, darunter `de2-verbindet`,
   dessen Beschreibung woertlich der Seitentitel ist. Haette ich nur nach Fehlern gesucht,
   waere der Rest unbelegt geblieben.

## Offen

* **Die Pinterest-Texte sind eine eigene Fehlerflaeche**, siehe das Pinterest-Protokoll
  desselben Tages: Titel und Beschreibungen tragen dieselben Behauptungen wie die Bilder,
  auch bei Pins, deren Bild haelt.
* **`de-iphone`** verspricht „was er nicht kann"; die Seite nennt nur zwei Einschraenkungen
  auf fuenf Karten. Traegt, aber duenn. Nicht geaendert, weil nicht falsch.
* **Der sechste Satz-D-Pin** fuer `/controller/beste/`, sobald das Bildkontingent zurueck ist.
* **`/controller-finder/`** rendert seine Ergebnisse per JavaScript; die drei Fragen stehen
  statisch im Markup, die Treffer nicht. Fuer §A2 einen eigenen Blick wert.
* **Besseres Gate spaeter:** Der Treffer wird als eigenstaendiges Token geprueft, aber noch
  nicht auf seine Umgebung. Die 14 von `de3-zubehoer` trifft auch „7 € bis 14 €" statt der
  Stueckzahl. §A5 vierte Belegpruefung bleibt bis dahin Handarbeit.

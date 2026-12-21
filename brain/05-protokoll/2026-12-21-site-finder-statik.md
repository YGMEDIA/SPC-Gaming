# 2026-12-21 · Site · Der Controller-Finder liefert jetzt auch ohne JavaScript

## Was

`/controller-finder/` sagte im Seitentext eine Empfehlung zu und lieferte sie
ausschliesslich per JavaScript: `<div id="finderMatches">` ging **leer** raus. Ohne JS sah
der Leser drei Fragen, die er nicht beantworten kann, und einen leeren Ergebnisbereich.
Ein KI-Crawler sah dasselbe. Damit war der Finder die einzige Produktseite des Hauses
ohne eine einzige statische Karte, waehrend vier Hubs genau dafuer ein Gate haben (§A2).

Neu:

* `scripts/gen_finder.py` rendert einen Block mit **allen 36 Antwortkombinationen** als
  Tabelle und den **16 Modellen**, die der Finder ueberhaupt empfehlen kann, als echte
  Produktkarten mit Preis, Bewertung und Verfuegbarkeit.
* `scripts/verify.py` nimmt die Seite ins No-JS-Gate auf und prueft zusaetzlich, dass die
  Statik zu dem passt, was `finder.js` **heute** ausgibt.

## Wie, und warum genau so

**Die Statik wird nicht nachgerechnet, sie wird ausgefuehrt.** Der naheliegende Weg waere
eine Portierung von `score()` nach Python gewesen. Ich habe sie geschrieben und wieder
weggeworfen: Sie waere die dritte Fassung derselben Regel gewesen (`finder.js`,
`verify.py`, der Generator) und haette ab dem ersten Tag auseinanderlaufen koennen, ohne
dass ein Gate es merkt. Eine Aenderung an `score()` haette die Statik still falsch
gemacht. §A1 sagt fuer Produktdaten „eine Wahrheit"; fuer Logik gilt dasselbe.

Stattdessen fuehrt der Generator `assets/js/finder.js` aus, ueber das bereits vorhandene
Harness `scripts/finder_probe.js`, gegen den aus `scripts/dom_baum.py` geparsten Baum der
**echten** Seite. Die Statik ist damit per Konstruktion das, was der Finder ausgibt.

Die weggeworfene Portierung war trotzdem nicht umsonst: Sie fand unabhaengig dieselben
16 empfehlbaren Modelle und dasselbe eine Modell unter der A6-Schwelle wie der Harness.
Das war die Gegenprobe, dass ich den Harness richtig lese.

Alles Uebrige kommt ebenfalls aus der Seite statt aus einer Liste im Skript: die
Spaltenkoepfe sind die drei Fragen, die Antwort-Beschriftungen sind die Knopftexte, die
Reihenfolge der Fragen kommt aus `keys_je_schritt` des Berichts. Die Karten baut
`card_html()` aus `gen_hubs.py`, also dieselbe Funktion wie auf den Hubs.

## Der Fund neben der Aufgabe: das Gate war zahnlos

Das No-JS-Gate zaehlte `.count('class="pcard')`. Dieser Teilstring steht **neunmal pro
Karte** (pcard, pcard-img, pcard-body, pcard-brand, pcard-name, pcard-claim, pcard-specs,
pcard-foot, pcard-actions). Die Mindestzahl 20 war damit faktisch 3.

Gemessen: 10 der 24 Karten von `/controller/ios/` geloescht ergibt 14 echte Karten und
**126** Teilstring-Treffer. Der Lauf waere gruen geblieben. Man haette 21 der 24 Karten
loeschen koennen, ohne das Gate auszuloesen.

Der Zaehler ist jetzt `re.findall(r'<article class="pcard')`. Die bestehenden
Mindestzahlen passen weiter (ios 24/20, android 26/20, universal 26/20, produkte 42/38).
Es ist dieselbe Falle, vor der der Kommentar in `gen_hubs.py` seit Monaten warnt; sie
stand nur an einer Stelle, an der niemand sie gesucht hat.

## Wo ich falsch lag

Der Pruefer hat **blockiert**, mit fuenf Befunden. Jeder davon war berechtigt, jeden habe
ich vor der Korrektur selbst nachgemessen.

1. **Die „28" stand als Literal im erzeugten Satz.** Der Pruefer hat belegt, dass kein
   Gate das faengt: Ein 29. Controller in `products.json` liess 150 andere Fehler feuern
   und genau diesen Satz still falsch stehen, weil `_POOL_SATZ` in `verify.py` die
   Wendung „Controller im Sortiment" verlangt und mein Satz „Controller empfehlen" sagt.
   Wird jetzt gerechnet, ueber `bewertung()` und `A6_SCHWELLE` aus `produktdaten.py`.
2. **Meine Kartenschwelle 16 hatte null Luft.** Faellt ein Modell unter 3,8 (gewoehnliche
   Datenpflege), bleiben 15 Karten, die Seite ist korrekt, `--check` sagt „aktuell", und
   mein Gate meldete trotzdem einen §A2-Defekt. Auf 10 gesenkt: Die Schwelle fragt
   Anwesenheit ab, die exakte Deckung beweist `--check`.
3. **Ohne node behauptete mein Gate eine Abweichung, die es nie gemessen hatte.** Dazu
   haette `err()` das Verhalten des Deploys geaendert: `.github/workflows/deploy.yml`
   haelt fest, dass verify ohne node eine Warnung und Exit 0 liefert. Verzweigt jetzt auf
   `shutil.which('node')` und meldet „ungeprueft", wie das Nachbargate.
4. **ASCII-Umschrift in sichtbarer Copy** („Verfuegbarkeit", „dafuer", „uebrigen") auf der
   einzigen Seite der Site. Umschrift ist Kommentarkonvention, nicht Copy-Konvention.
5. **Grammatikfehler plus §A6-Unschaerfe im selben Satz.** „die uebrigen schafft es"
   schrieb ausserdem eine §A6-Ausschlussentscheidung still der Rangfolge zu: `finder.js`
   filtert unter der Schwelle **bevor** `score()` laeuft, das Modell verliert kein
   Ranking, es tritt gar nicht erst an.

Dazu drei Notizen, alle uebernommen: `h3` ueber 16 `h2` war invertiert; der Generator
meldete bei leerer `products.json` Erfolg auf einer kaputten Seite; die Einleitung
behauptete jedem Leser gegenueber, der Finder brauche JavaScript.

**Zwei eigene Messfehler, beide von mir gefunden und benannt:**

* Mein Test fuer den node-Fall schraenkte `PATH` so ein, dass ein **aelteres Python**
  gewaehlt wurde. Dessen f-string-Syntaxfehler machten zwei fremde Gates rot, und ich
  haette das fast als Befund gelesen. Sauber gemessen heisst: beide node-Installationen
  verstecken, Python per absolutem Pfad.
* Mein Test „Seite unveraendert?" benutzte `git diff --quiet` und verglich damit gegen
  HEAD, wo mein ganzer neuer Block fehlt. Die richtige Messung ist ein Hash vor und nach
  dem Lauf.

**Und eine Fehlkonstruktion, die erst der Browser zeigte:** Die erste Fassung der Tabelle
war auf 375 px unbrauchbar. Gemessen: 805 px Tabelle in einem 335 px breiten Fenster,
sichtbar blieben zwei schmale Spalten und sehr hohe leere Zeilen, waehrend die Empfehlung
rechts ausserhalb lag. Jetzt traegt jede Zelle ein `data-label`, und unter 700 px klappt
die Tabelle zu gerahmten Bloecken auf.

## Verify

* `verify.py` gruen: 129 Seiten, **266** JSON-LD-Bloecke (vorher 265, das neue ItemList),
  0 Fehler, 0 Warnungen.
* `gen_finder.py` vier Laeufe → identischer sha1 `4cae69b23bea9079`; `--check` „aktuell".
* Rot-Tests, alle gefeuert: Block entfernt → beide Gates · 10 Karten aus `/controller/ios/`
  geloescht → `14 < 20` · Preis geaendert → `--check` Exit 1 · leere `products.json` →
  Guard, Seite bitgleich · ohne node → **Exit 0, 0 Fehler, 2 Warnungen**.
* Satzvarianten mit dem echten Codeabschnitt durchgespielt, sieben Faelle: Singular,
  Plural, und das Wegfallen jeder Teilaussage bei 0 stimmen.
* 375 px nachgemessen: Tabelle 335 px im 335-px-Fenster, kein Seitwaertsscrollen, kein
  Seitenueberlauf, 16 Karten.
* Geldleitung: 16 Kaufknoepfe, alle `href="#"` + `data-asin`, 0 harte Amazon-URLs.

## Gelernt

1. **Dieselbe Regel zweimal schreiben ist teurer, als sie einmal auszufuehren.** Die
   Portierung haette funktioniert und waere ab Tag eins eine Divergenzquelle gewesen. Das
   Harness existierte bereits und machte die Frage gegenstandslos. Erst nachsehen, was da
   ist, dann bauen.
2. **Eine Zahl im Text ist eine Behauptung und gehoert gerechnet.** Die „28" sah harmlos
   aus, weil sie stimmte. Sie stimmte nur heute.
3. **Eine Schwelle, die den heutigen Stand festschreibt, ist eine Falle.** 16 bei 16
   Karten heisst: die naechste gewoehnliche Datenpflege macht rot, was richtig ist.
   Schwellen brauchen Luft, oder sie messen das Falsche.
4. **Ein Gate darf nur behaupten, was es gemessen hat.** „weicht ab" statt „ungeprueft"
   ist eine erfundene Ursache, und sie kostet die naechste Person eine Stunde Suche.
5. **Ein Messaufbau ist selbst pruefbedurftig.** Zwei meiner Tests waren falsch gebaut und
   haetten fremde Fehler als meine ausgegeben oder meine als behoben.
6. **Das Markup im Blick reicht nicht.** Die Tabelle war in jeder Zahl korrekt und auf dem
   Handy trotzdem unbrauchbar. Dafuer muss man sie ansehen.

## Offen

* `nie` ist eine Subtraktion auf der Annahme, dass `bewertung()` in Python und `ratingOf()`
  in `finder.js` jeden Controller gleich einsortieren. Heute messbar deckungsgleich, und
  gegen negative Werte steht jetzt ein Guard. Direkt gegatet ist das Zahlenergebnis aber
  nicht; `verify.py` prueft nur die Deklarationsform von `ratingOf`.
* `scripts/idempotenzprobe.py` ueberspringt `gen_finder.py` (subprocess, Hauskonvention
  wie bei `gen_favicon.py` und `gen_pins.py`). Seine Idempotenz ruht auf Handmessung.
* Es vergleicht nichts die Statik mit einer echten Browser-Ausfuehrung von `finder.js`.
  Das ist die ehrliche Grenze der Bauform, kein Defekt.

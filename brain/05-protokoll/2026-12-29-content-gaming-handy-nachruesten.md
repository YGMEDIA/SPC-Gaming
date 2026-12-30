# 2026-12-29 · Content · Gaming-Handy kaufen oder nachrüsten

## Was

`/gaming-phones/` war eine Sackgasse. Sie steht im Fuß jeder Seite und zeigte 105 Wörter, ein Emoji statt eines Fotos, einen Preis ohne Quelle (ca. 1.199 € für das ROG Phone 9 Pro) und
einen Knopf „Details", der wieder auf dieselbe Seite führte. Kaufen konnte man dort nichts.

Jetzt beantwortet sie eine Frage, zu der wir etwas zu verkaufen haben: Lohnt sich ein Gaming-Handy, oder rüstest du deins nach?

* **Oben die Antwort und drei Zeilen mit Kaufknopf:** Ozkak AK77 (Lüfter, vier Auslöser, Akku), GameSir G8 Galileo und Black Shark FunCooler 6.
* **Eine Tafel** stellt das RedMagic 11S Pro neben das eigene Handy mit Zubehör. Wo das Zubehör nichts bringt, steht ein rotes Kreuz: Tempo und Display lassen sich nicht nachrüsten.
* **Was nicht geht, steht dabei:** Der AK77 und ein Controller bringen beide eigene Griffe mit, beides zugleich geht nicht. PUBG Mobile und Brawl Stars nehmen offiziell keinen Controller an.
* **Vier Dinge zum Ausprobieren,** bevor jemand Geld ausgibt. Danach, wann sich ein Gaming-Handy doch lohnt, mit drei fremden Tests, und was aus dem ROG Phone wird.
* **Eine neue Zeichnung.** Sie steht auch als breites Band auf `/zubehoer/`, unter den vier Empfehlungen. Zwei Artikel führen zusätzlich auf die Seite, und im Fuß heißt sie jetzt
  „Gaming-Handy nachrüsten".

| `/gaming-phones/` | vorher | jetzt |
|---|---|---|
| Kaufknöpfe | 0 | 6 |
| Preise ohne Quelle | 1 | 0 |
| Fremde Quellen | 0 | 5 |

## Wie

* Kaufzeilen und Kaufkarten kommen aus `artikelkarten.py` (P-24, P-28).
* Der Stil der dunklen Bildkachel ist von der Startseite nach `style.css` umgezogen. Das Band auf `/zubehoer/` schreibt `gen_zubehoer_sections.py`.
* Die Ausnahme für die Karte ohne Produkt in `produktkarte.OHNE_PRODUKT` ist weg.
* Belege: `03-research/raw/messwerte/2026-12-29-gaming-handys.md`.

## Verify

* **Gate §A1:** In `scripts/gaminghandy.py` hängt jede Zahl an ihrem Satz, auch als Zahlwort, in Titel, Suchtext und Schema. Eine Zahl ohne Regel wird rot. Dazu das Datum jedes Tests,
  ob das RedMagic der Länge nach in den G8 Galileo passt und der Hinweis, dass nicht alles zugleich geht, an drei Stellen. Welche Spiele keinen Controller annehmen, hält
  `spiele.ANDERSWO` gegen unsere Liste.
* **Gemessen:** Setzt man in jede Zahl der Seite falsche Werte ein, blieben in der ersten Fassung 67 Prozent grün. Jetzt bleibt im Text keine, übrig sind Preise und Sterne in den
  Karten. Die prüft `artikelkarten.py`.
* **Gegenprobe:** 91 eingebaute Fehler werden rot, acht erlaubte Änderungen bleiben grün.
* **Der Prüfer hat zuerst blockiert,** mit drei Punkten. In der Tafel fehlte das Tempo, obwohl alle drei Tests es als größte Stärke nennen. Der Rat zum Controller sagte nicht, dass manche
  Spiele keinen annehmen. Und das Gate prüfte ein Datum nur in einer Schreibweise. Jetzt hängt auch jedes Datum an seiner Stelle, und Wörter wie „fünfzehn" oder „doppelt" fallen auf.
* **Gate §A6:** Die fünf Quellen stehen in `_QUELLEN_JE_SEITE`.
* **Gate §A5, neu für alle Seiten:** Im Schema darf eine Seite nicht nach ihrer letzten Änderung erschienen sein, `sitemap.xml` nennt zu jeder Seite einen Tag, keinen älteren als die
  Seite selbst und keinen, der noch nicht da war.

## Gelernt

* **Eine Vergleichstafel verspricht mehr als ihre Zeilen.** Jede Zeile stimmte, zusammen las sie sich wie ein Paket, das man so kaufen kann. AK77 und Controller schließen sich aber aus.
  Wer Zubehör nebeneinanderstellt, prüft, ob es zusammen ans Handy passt.
* **Wer kaufen und nachrüsten vergleicht, fragt zuerst, wofür die Leute das Teure kaufen.** Ein Gaming-Handy kauft man wegen des Tempos. Genau diese Zeile fehlte, weil wir dafür nichts zu
  verkaufen haben.
* **Einen Kritikpunkt bei den anderen Tests nachschlagen.** „Schwache Akkulaufzeit" stand nur bei GameStar. Smartzone lobt sie, mit einem Vorabmodell aus China. Jetzt steht beides da.
* **Das eigene Haus zuerst fragen.** Dass ein Turnier in Katar das RedMagic nicht zuließ, stand seit Monaten in unserem Artikel zu Triggern. In den Rat zum Kauf kam es erst beim
  zweiten Lesen.
* **„Mit Druckpunkt" stand in meinem Entwurf, weil es zu Auslösern gehört.** Im Abzug von Amazon steht davon nichts. Eigenschaften, die selbstverständlich klingen, sind die, die niemand
  nachschlägt.

# 2026-12-22 · Content · Kaufberatung Call of Duty: Mobile, mit Kaufkarten

## Was

Neuer Artikel `/blog/controller-fuer-call-of-duty-mobile/`. Das Keyword stand seit dem Sommer offen im Kalender
(1.100 Suchen im Monat laut Keyword-Liste, nicht nachgemessen).

| Baustein | Inhalt |
|---|---|
| Direkte Antwort | Zuerst der Controller, den man schon hat. Zum Anstecken der Backbone One, der einzige auf der offiziellen Liste |
| Offizielle Liste | Fünf Kacheln mit gezeichneten Controllern, dazu das Erkennungsmerkmal des zweiten DualShock 4 |
| Vier Kaufkarten | Foto, Bewertung, Preis, Knopf, dazu für wen das Gerät passt und was ihm fehlt |
| Fünf Käuferstimmen | Was in unseren Abzügen zu CoD steht, gut wie schlecht, ohne Kaufknopf |
| Einrichten | Vier Schritte mit dem Menüweg im Spiel |
| Gegner | Grafik: allein und in der Gruppe. Einer mit Controller reicht, dann treffen alle auf Controller-Spieler |
| Fehlersuche, Turnier, FAQ, Quellen | Sieben Quellen von Activision und Sony, dazu App Store und Amazon |

Zwölf Links von zehn Seiten führen hin, dazu die erste Karte in der Blog-Übersicht und auf der Startseite.

**Nebenbei berichtigt:** Sechs Stellen auf vier Seiten sagten „KRAFTON verbietet in seinen Nutzungsbedingungen". Gelesen haben wir die
koreanische Ausgabe, das steht jetzt dabei. Auf der Startseite ist ein Werbebild von GameSir weniger.

## Vorher gemessen

* In keinem der 19 Artikel stand ein Kaufknopf. Nur einer zeigte ein Foto aus einem Angebot.
* Die Abzüge von 25 der 28 Controller nach „Call of Duty", „CoD" und „CODM" durchsucht, zu drei gibt es keinen: neun
  Geräte mit Fundstelle im Text. Jede Stelle ist am Seitenbild gelesen.

## Wie

* `scripts/artikelkarten.py`: Welche Produkte in welchem Artikel stehen, mit welchem Schild und Satz. Foto, Preis,
  Bewertung und Lieferstatus kommen aus `products.json`.
* `scripts/sync_artikelkarten.py` setzt die Blöcke zwischen zwei Kommentare im Artikel.
* **Gate:** in `verify.py`. Preis, Bewertung und ASIN auf der fertigen Seite gegen den Datenkern, Kaufkarten nur ab 3,8
  Sternen und lieferbar, kein Knopf von Hand. Dazu die Quellen des Artikels.

## Warum so

**Warum zuerst der Controller, den man schon hat:** Xbox und PlayStation stehen auf der Liste, wir verkaufen sie
nicht. Wer das hier nicht liest, liest es beim Nächsten und kommt nicht wieder.

**Warum kein Testsieger:** Wir haben kein Modell mit Call of Duty: Mobile gespielt, das steht im Text. Die Reihenfolge
folgt der offiziellen Liste.

**Warum die schlechten Stimmen dabei stehen:** Zwei Geräte liefen bei Käufern nicht. Das ist die Information, wegen
der jemand vor dem Kauf sucht.

**Warum die Lobby zweimal vorkommt:** Der häufigste Schreck nach dem Einschalten ist ein Controller, der nichts tut.
In der Lobby ist das laut Activision so gewollt.

## Verify

* `verify.py` grün: 130 Seiten, 0 Fehler, 0 Warnungen. Alle sieben CI-Gates grün, auch mit den Versionen der CI.
* 429 Gegenproben, 0 abweichend, 48 davon zu diesem Paket.
* 26 Generatoren ein zweites Mal gelaufen, kein Unterschied.
* 114 Seiten bei 320 und 360 Pixeln, keine zu breit. 38.648 Texte gemessen, keiner unter der Kontrastgrenze.

**Was das Gate nicht sieht:** ob Activision die Liste ändert, ob ein Satz in einer Karte stimmt, und ob ein besseres
Gerät in den Artikel gehört.

## Prüfer

Ein Prüfer in frischem Kontext hat den Artikel gegen die Seiten von Activision und gegen die Abzüge gelesen und im ersten
Durchgang blockiert: vier Funde zwingend, neun weitere mit Vorschlag. Die wichtigsten:

* **Gegner falsch beschrieben:** Die Grafik schrieb Activision einen Fall zu, den die Seite nicht nennt, und der Text
  sagte, man treffe nie auf Touch-Spieler. In einer Gruppe mit nur einem Controller kommen sie aber mit.
* **Alte Xbox-One-Controller:** Den ganz alten fehlt Bluetooth. Die erste Empfehlung des Artikels sagte das nicht.
* **Falsch gezählt:** Abzüge gibt es zu 25 der 28 Controller, nicht zu allen, und zwei Fundstellen fehlten.
* **Preis in der Direkt-Antwort:** Er wäre unbemerkt veraltet. Der Satz ist jetzt so gebaut, dass das Gate ihn liest.

Seine Ersatztexte sind wörtlich übernommen, die Grafik ist neu gezeichnet. Zweiter Durchgang: **Freigabe**.

## Offen

* Die übrigen 19 Artikel haben noch keine Kaufkarten.
* Welche Generation des Backbone One Activision meint, steht nirgends.
* Die Suchzahl stammt aus der alten Keyword-Liste.

## Gelernt

* **Ein Ratgeber ohne Weg zum Produkt hilft halb.** Wer nach der Antwort kaufen will, soll nicht erst suchen.
* **Rezensionen sind eine Quelle für Spiele.** Ob CoD Mobile läuft, nennen nur zwei Händler. In acht Rezensionen aus
  unseren Abzügen steht es.

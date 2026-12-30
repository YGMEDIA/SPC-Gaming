# 2026-12-30 · Content · „PS5 am Handy?" auf 15 Produktseiten

## Was

Im Kasten „Passt an" steht auf 15 Produktseiten eine Zeile mehr: ob der Controller mit PS Remote Play läuft, an welchem Handy, wer das sagt, und ein Link in den Artikel `/blog/ps5-auf-dem-handy-spielen/`.

| Belegt ist | Seiten | Link führt zu |
|---|---|---|
| geht am iPhone, laut Sony, TechRadar oder GamingBible | 3 | „So richtest du es ein" |
| unter Android nur, wenn man die Tasten erst zuweist | 2 | „Warum Android Ärger macht" |
| der Händler wirbt damit | 10 | „Bei welchen es belegt ist" |

Auf den anderen 13 Controller-Seiten steht nichts, weil wir nichts gefunden haben. Dort nennt der Artikel sie weiter unter „nichts gefunden".

Nebenbei: `gen_vergleich.py` liest auf den sieben Duellseiten jetzt auch Preisabstände in Worten („vier Euro mehr", „die fünf Euro") und im Text, den nur die Seite selbst kennt. Heute stimmen alle. Nach der
nächsten Preisrunde wären sie still falsch geworden.

## Wie

`remoteplay.zeile()` nimmt den Stand aus `WISSEN` und den Satz aus `AUF_DER_SEITE`. `kompat.kompat_html()` setzt die Zeile in den Kasten, damit bekommen sie die Produktseiten und die Testseiten auf
demselben Weg.

## Warum so

* **Ohne Beleg keine Zeile.** „Wissen wir nicht" auf 13 Seiten hilft niemandem beim Kaufen.
* **Beim Backbone Pro und beim MGPXPRO steht ein anderer Satz.** Ihre Händler werben mit Remote Play „von der Konsole", die PlayStation nennen sie dabei nicht. Im Entwurf stand auch dort „wirbt mit
  PS Remote Play", das war mehr, als im Abzug steht.

## Verify

* **Gate §A6:** `remoteplay.zeilen_fehler()` liest die Zeile aus der fertigen Seite und vergleicht sie mit `WISSEN`, ohne den Satz aus dem Skript zu kennen: iPhone, Android, Quelle, Ziel des Links.
* **Gegentest:** 24 Fälle am Text (falsches Handy, fehlende Quelle, verschwiegener Umweg), dazu drei Fälle in `links_batterie.py`, die das Skript ändern und die Seiten neu schreiben lassen.
* **Preisabstände:** acht Fälle, auch „der G8 Plus wird teurer, der Text bleibt".

## Gelernt

* **Ein Sammelsatz passt selten auf alle.** Für zehn Händler sollte derselbe Satz gelten. Zwei davon sagen weniger.

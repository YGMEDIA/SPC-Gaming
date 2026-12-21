# 2026-12-21 · Kanal · Zwoelf Pins auf Pinterest ersetzt, plus die Textflaeche daneben

## Was

Yasin: „ersetz die alten pins auf pinterest."

Nach dem Audit der 18 Altpins standen zwoelf mit einem Text live, den ihre Zielseite nicht
haelt. Die sind jetzt weg und durch korrigierte ersetzt. Dazu die fuenf neuen aus Satz D.

**Stand danach: 23 Pins im Profil.** 17 neu hochgeladen, 6 unveraendert stehen geblieben
(`de-iphone`, `de-kuehler`, `de2-spiele`, `de2-hall`, `de2-verbindet`, `de3-setup`), 12
geloescht.

**Dabei zwei weitere Befunde derselben Wendung gefunden, auf Flaechen, die ich vorher nie
geprueft hatte:**

1. **Der Titel und die Beschreibung des Kuehler-Pins** sagten „Handy-Kuehler **im Test**".
   Auf `/zubehoer/handy-kuehler/` kommt das Wort „Test" **kein einziges Mal** vor, die drei
   Kuehler tragen alle „Zum Kurzcheck". Das **Bild** dieses Pins war sauber und ist es
   geblieben; falsch waren nur die beiden Pinterest-Felder. Beide live korrigiert, ohne
   Neu-Upload.
2. **Die Profilbeschreibung des Kontos** begann mit „Handy-Controller **im Test**: …".
   Dieselbe Rechnung: 13 der 42 Modelle haben einen eigenen Test, 29 sind Kurzchecks. Neu
   geschrieben, Wort fuer Wort aus der Selbstbeschreibung der Seite: „Das unabhaengige
   Fachportal fuer Smartphone-Gaming-Controller, Finger Sleeves und mobiles
   Gaming-Zubehoer. 42 Modelle im Sortiment, jedes mit aktuellem Preis. Wir nennen die
   Schwaechen so deutlich wie die Staerken."

Damit stand die Wendung „im Test" an **vierzehn** Stellen des Kanals, nicht an sieben.

## Wie

**Erst die Texte, dann die Technik.** Fuer alle 17 Pins Titel und Beschreibung vorab
geschrieben, jede Aussage aus einem woertlichen Zitat der Zielseite, und **dieselbe
Zahlenpruefung darueber laufen lassen wie ueber die Bilder**: `steht_drin()` aus
`gen_pins.py` gegen den sichtbaren Seitentext. Ergebnis: 17 Texte, **28 mehrstellige
Zahlen, 0 Befunde**. Erst danach ging der erste Upload raus.

**Erst hochladen, dann loeschen.** Pinterest kann das Bild eines Pins nicht tauschen, nur
Titel, Beschreibung, Link und Pinnwand. Ersetzen heisst also loeschen und neu anlegen. Um
keine Luecke zu hinterlassen, zuerst alle 17 neuen veroeffentlicht, dann die zwoelf alten
geloescht.

**Jeden zu loeschenden Pin vorher im Bearbeiten-Dialog identifiziert**, nicht nach ID
blind geloescht. Jedes Mal den Titel gelesen und gegen den alten Wortlaut geprueft. Das
hat sich gelohnt: Pinterest zeigt **zwei verschiedene Bearbeiten-Layouts** (Seitenpanel
und zentriertes Modal), in denen „Loeschen" an voellig verschiedenen Stellen sitzt. Wer
die Koordinaten aus dem vorigen Pin uebernimmt, klickt ins Leere oder schlimmer.

**KI-Kennzeichnung bei jedem Pin gesetzt**, „Als KI-modifiziert markieren" bei allen 17.
Die Unterkennzeichnung „enthaelt eine KI-generierte Person oder Stimme" bei den sechs
Pins, auf denen ein Mensch oder ein Koerperteil zu sehen ist: die fuenf Satz-D-Fotos und
`de3-zubehoer` (Finger in Nahaufnahme). Im Zweifel gesetzt, nicht weggelassen.

## Warum so

**Loeschen kostete hier nichts.** Die Analytics zeigen fuer beide Kacheln „Keine Daten in
den vergangenen 30 Tagen", die Einzelpins standen bei 5 bis 10 Impressions und **null**
Klicks. Ein Pin, der nichts einbringt, aber etwas Falsches verspricht, ist reines Risiko.

**Die Pinterest-Felder sind eine eigene Fehlerflaeche, keine Kopie des Bildes.** Das hat
der Kuehler-Pin gezeigt: Bild sauber, Titel und Beschreibung falsch. Wer nur die Bilder
prueft, prueft die Haelfte.

## Verify

* Profil maschinell ausgelesen, alle Pins durchgescrollt: **23 eigene Pins**
  (die 24. Kachel ist eine Fremdanzeige), namentlich die erwarteten 17 + 6.
* **Null Treffer** im gesamten Profiltext fuer: „im Test", „Schwaechen pro Modell",
  „abraten", „Fuenf gegen drei", „haeufigste Enttaeuschung", „Zubehoerteile im Test",
  „Modelle im Test".
* Pinterest-Texte gegen den sichtbaren Seitentext: 17 Texte, 28 Zahlen, **0 Befunde**.
* Jeder der zwoelf geloeschten Pins vor dem Loeschen am Titel identifiziert.
* Jeder der 17 neuen vor dem Veroeffentlichen am Bildschirm geprueft: Bild, Pinnwand,
  Link, KI-Schalter.

## Gelernt

1. **Eine Korrektur ist erst fertig, wenn sie auf allen Flaechen steht.** Der Generator war
   nach dem Audit sauber, das Repo gruen, der Commit drin. Auf Pinterest stand die falsche
   Aussage trotzdem noch an vierzehn Stellen, zwei davon auf Flaechen, die im Repo gar
   nicht vorkommen (Pin-Titel, Profilbeschreibung).
2. **Zaehl die Flaechen, nicht die Artefakte.** „Achtzehn Pins geprueft" klang vollstaendig
   und war es nicht: Jeder Pin hat drei Textflaechen (Bild, Titel, Beschreibung), dazu das
   Profil. Achtzehn Pins sind 55 Flaechen.
3. **Dasselbe Gate auf die neue Flaeche anwenden, nicht neu nachdenken.** Die
   Zahlenpruefung aus `gen_pins.py` liess sich unveraendert auf die Pinterest-Texte
   anwenden. Das kostete zehn Minuten und ersetzte jede Diskussion darueber, ob die Texte
   „passen".
4. **Bei fremden Oberflaechen nie Koordinaten wiederverwenden.** Pinterest zeigt dasselbe
   Formular in zwei Layouts. Vor jedem irreversiblen Klick ein Blick auf den Schirm.
5. **Reichweite null ist eine Chance.** Haetten die Pins funktioniert, waere der Tausch
   teuer gewesen. Fehler fruehzeitig zu finden ist billiger als spaet, und das ist kein
   Trost, sondern ein Argument fuers fruehe Pruefen.

## Offen

* **Enhanced Match** im Pinterest-Konto, sobald der Tag als installiert erkannt wird.
* **Der sechste Satz-D-Pin** fuer `/controller/beste/`, sobald das Bildkontingent zurueck ist.
* **`de-iphone`** verspricht im Bild „was er nicht kann"; die Seite nennt nur zwei
  Einschraenkungen auf fuenf Karten. Traegt, aber duenn. Nicht geaendert.
* **Die Pinnwand-Beschreibungen** sind noch nicht gegen dieselbe Vorschrift geprueft.
  Naechste Flaeche in derselben Reihe.

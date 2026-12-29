# 2026-12-29 · GSC · Lauf 10: ChatGPT schickt mehr Leute als Google

## Was

Yasin fragte, wie die Zahlen aussehen, sechs Tage nach dem großen Umbau. Gelesen sind Search Console, GA4 und Pinterest. Alle Werte: `03-research/raw/gsc/2026-12-29.md`.

| | vorher | jetzt |
|---|---|---|
| Klicks über Google, 28 Tage | 0 | 0 |
| Impressionen, 28 Tage | 54 | 62 |
| Impressionen, 7 Tage | 5 | 19 |
| Seiten im Index | 61 | 61 |
| Besuche über ChatGPT seit Juli | nicht gemessen | 34 |
| Besuche über Google seit Juli | nicht gemessen | 4 |

**Neu ist ChatGPT.** Seit Mitte September kommen von dort jeden Monat Besucher: 6, 7, 13 und im Dezember bisher 8. Drei der neun Klicks auf „Kaufen" stammen von ihnen.
16 der 34 landen auf der Produktliste, 10 auf einem Trigger.

## Wie

* Alles in Yasins Chrome gelesen, nur angesehen. Nichts beantragt, nichts heruntergeladen, nichts bestätigt.
* Die Zielseiten von ChatGPT mit der Liste der Seiten verglichen, die Google nicht aufgenommen hat (`2026-12-21.md`): 11 von 13 stehen darauf.
* Am Handy gemessen (375 × 740): In der Produktliste kommt der erste Trigger nach 11.900 von 18.900 Pixeln. Der Filter oben hat einen Knopf „Trigger", ein Link nach
  `/zubehoer/trigger/` fehlt.

## Warum so

* **Kein Urteil über den Umbau:** Google ruft rund drei Seiten am Tag ab. Bei 115 Adressen dauert es Wochen, bis der neue Stand gelesen ist.
* **Die Position von 44 ist nicht als Erfolg verbucht:** Sie kommt vom Hall-Artikel in den KI-Antworten. Normale Suchanfragen liegen weiter um Platz 60.
* **Pinterest ohne Schluss auf die Pins:** 377 der 403 Ansichten fallen auf den Tag des Hochladens, und Pinterest zählt eine einzige Person.

## Verify

* Summen nachgerechnet: 28 Tageswerte ergeben 62, die letzten sieben 19, die sieben davor 5. Quellen 44 + 34 + 4 = 82. ChatGPT je Monat 6 + 7 + 13 + 8 = 34, die
  Zielseiten ebenso.
* Mein Abgleich mit der Index-Liste zählte `/produkte/` zuerst als nicht aufgenommen, weil die Adresse Anfang anderer Adressen ist. Von Hand geprüft: Sie steht im Index.
* `verify.py` grün, geändert sind nur Dateien unter `brain/`.

## Gelernt

* **Die Search Console allein zeigt das falsche Bild.** ChatGPT war seit September da und stand in keinem Lauf, weil GA4 nie nach Quelle gelesen wurde. Das ist jetzt Pflicht in
  `04-loops/gsc-loop.md`.
* **Nicht im Google-Index heißt nicht unsichtbar.** Zehn Seiten, die Google nie abgerufen hat, bekommen trotzdem Besuch.
* **GA4 zählt nur, wer Cookies annimmt**, und unter „direkt" stecken unsere eigenen Besuche. Zahlen in dieser Größe taugen für Richtungen, nicht für Prozente.

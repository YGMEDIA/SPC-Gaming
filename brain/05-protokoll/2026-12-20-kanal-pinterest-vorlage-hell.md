# Pinterest-Recherche: warum unsere Pins im Feed untergehen, und Vorlage C

**Was.** Yasin: "die bilder die du hast sind zu statisch und weniger emotional
recherche selber mal auf pinterest was so funktioniert wie bilder aufgebaut sind
mit viel reichweite". Also nachgesehen statt behauptet. Daraus eine dritte
Vorlage und sechs neue Pins auf Themen, die noch keinen hatten.

**Wie recherchiert.** Vier Suchen im eingeloggten Konto, jeweils die vorderen
Ergebnisse angesehen: `handy controller gaming`, `gaming geschenke ideen`,
`geschenke für gamer`, `mobile gaming setup`.

**Was dort gewinnt, wiederholt über alle vier Suchen.**

1. **Heller Grund.** Creme, Weiß, warmes Holz. Dunkle Pins sind die Ausnahme.
   Unsere Navy-Pins sind sauber gebaut und treten im hellen Feed trotzdem zurück.
2. **Eine große Zahl in der Schlagzeile.** "34 Christmas Gifts for Gamers",
   "31 Gamer-Approved Gifts", "44 Affordable Gifts", "12 Geschenke für Gamer",
   "32". Die Zahl ist oft das größte Element im Bild.
3. **Text über die halbe Fläche, auf dem Bild statt daneben.** Unsere Vorlagen A
   und B geben dem Text einen eigenen Block unter dem Foto und halten ihn klein.
4. **Gemischte Typografie**, zwei bis drei Gewichte oder Farben in einer Zeile.
5. **Sichtbarer Handlungsknopf** im Bild ("Read more" mit Pfeil).
6. **Menschen und echte Räume.** Hände am Controller, Schreibtisch mit Pflanze,
   Neonlicht. Nicht das freigestellte Produkt im Nichts.

**Vorlage C, was daraus folgt.** Heller Grund `#eef4fb` aus der eigenen Palette,
Zahl als Held in `#0a6ed1` mit 186px, Schlagzeile in Navy darunter, Foto als
abgerundete Karte in der unteren Hälfte, Handlungsknopf im Fuß. Die Zahl ist
optional: ohne sie fällt der Block über `.zahl:empty` weg und die Schlagzeile
trägt allein. Punkt 6 bleibt offen, dafür bräuchten wir Bilder mit Menschen.

**Eine Idee verworfen, und das ist der wichtigste Teil.** Das zweithäufigste
Format in der Geschenke-Kategorie ist das **nummerierte Produktraster**: ein Pin,
15 Produktbilder mit Nummern und Mini-Bildunterschriften. Das passt perfekt zu
einem Katalog mit 42 Produkten. Es geht trotzdem nicht: `products.json` führt
unter `img` ausschließlich Amazon-CDN-Adressen, lokal besitzen wir ganze sechs
eigene Produktbilder. Amazon-Produktbilder herunterzuladen und auf Pinterest
hochzuladen verstößt gegen die PartnerNet-Bedingungen, die Bildnutzung auf die
freigegebenen Wege beschränken. Das Format ist also nicht schlecht, uns fehlen
die Rechte. Wenn wir es wollen, brauchen wir eigene Produktfotos.

**Die sechs neuen Pins.** Alle auf Ziele ohne bisherigen Pin:

| Pin | Zahl | Ziel |
|---|---|---|
| de3-sortiment | 42 | /produkte/ |
| de3-duell | 5:3 | /blog/gamesir-oder-backbone/ |
| de3-zubehoer | 14 | /zubehoer/trigger/ |
| de3-setup | ohne | /blog/mobile-gaming-setup/ |
| de3-huelle | ohne | /blog/huellen-kompatibilitaet/ |
| de3-finder | ohne | /controller-finder/ |

**Verify.** `gen_pins.py --check` prüft jetzt 18 Werte gegen products.json, 0
Befunde. Vier neue Belege dazu: `n_alles` 42, `n_zubehoer` 14, `n_gamesir` 5,
`n_backbone` 3. Alle 18 Pins gerendert, je 1000x1500. `verify.py` grün.

**Gelernt.**

1. **Eigene Gestaltung gegen den Kanal prüfen, nicht gegen den eigenen Geschmack.**
   Vorlage A und B sind handwerklich in Ordnung und im Feed trotzdem schwach. Das
   sieht man erst, wenn man sie neben die Ergebnisse legt, die dort laufen.
2. **Jede große Zahl auf einem Pin braucht einen Beleg.** Das BELEGE-Gate hält
   das schon; mit der Zahl als zentralem Gestaltungselement wird es wichtiger,
   weil eine falsche Zahl jetzt der größte Text im Bild wäre.
3. **Bildrechte vor Format.** Ein Format, das die Daten hergeben, heißt nicht,
   dass wir die Bilder benutzen dürfen.

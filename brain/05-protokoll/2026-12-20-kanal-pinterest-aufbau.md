# 2026-12-20 — Kanal: Pinterest aufgebaut, nachdem Google messbar nicht liefert

## Was

Zwei Dinge in einem Paket, und das zweite folgt aus dem ersten.

**1. Search Console selbst ausgelesen** (Yasins Chrome, Domain-Property, Konto `/u/1/`,
Fenster 19.09. bis 18.12.2026, also drei Monate):

| Kennzahl | Wert |
|---|---|
| Klicks | **1** |
| Impressionen | 222 |
| CTR | 0,5 % |
| Ø Position | **49,2** |
| Queries | 80 |

Dabei die Spalte „Durchschnittliche Position" endlich selbst aktiviert (die hatte in
Lauf 8 gefehlt und stand seitdem als Bitte an Yasin im gsc-loop) und nach Position
sortiert. **Von 80 Queries steht keine einzige in den Top 20.** Die beste ist
`gamesir x5 lite test` auf Position 23,0 — mit einer einzigen Impression. Danach
`bluetooth gamepad android` 35,5 · `controller for iphone` 37,0 · `handykühler` 38,0 ·
`mini gamepad android` 38,9 · `backbone vs gamesir` 39,5. Das Schlusslicht ist
`hall effect sticks` mit 85,5.

Nach Impressionen führt weiter das Kühler-Cluster: `handy kühler` 14 Impr. (Pos. 47,7),
`controller finden` 10 (68,2), `hall effect joystick` 9 (59,3), `mini gamepad android`
7 (38,9).

**2. Pinterest-Konto aufgebaut und bestückt.** Konto, Marke, Logo, Website-Verifizierung,
zwei Pinnwände, sechs veröffentlichte Pins, ein Generator im Repo.

## Wie

### Google: Befund statt Maßnahme

Nach sechs Monaten Arbeit steht ein Klick pro Quartal. Es gibt keine Query in Reichweite
der ersten Seite, also auch nichts, was sich über Titel, Snippets oder Klickrate heben
ließe. **Maßnahme 5 (Titles auf Klickrate) ist damit endgültig erledigt** — sie setzt
Impressionen in gutem Rang voraus, die es nicht gibt. Yasins Kanalwechsel ist nicht
Ergänzung, sondern der Hauptweg.

### Logo: existierte nicht

Die Marke hatte **kein Logo**. Was auf der Seite wie eins aussieht, ist CSS-Text. Für ein
Social-Profil ist das zu wenig, also neu gebaut: `assets/img/brand/logo-mark.svg`, eine
Bildmarke aus den Seitenfarben (navy `#0b2540`, blau `#0a7ef0`) — ein eingespanntes Handy
zwischen zwei Griffen, also genau die Teleskop-Bauform, um die es auf der Seite geht.
Dazu 512er und 1024er PNG.

Gerendert mit headless Chrome, weil auf dem Rechner kein SVG-Werkzeug liegt: kein rsvg,
kein ImageMagick, kein cairosvg, und `qlmanage` scheitert an SVG.

### Website-Verifizierung

Pinterest gibt ein Meta-Tag aus, das im `<head>` der Startseite stehen muss. Es sitzt
jetzt in `index.html` neben dem vorhandenen Platz für die Google-Verifizierung. Ohne das
Tag bekommt die Domain weder Attribution auf fremden Pins noch Pinterest-Analytics.
Pinterest meldet „Verbunden".

### Pins: Zahlen aus dem Datenkern, nicht aus einem Design-Werkzeug

Sechs Pins, 1000×1500, gebaut von `scripts/gen_pins.py`. Hintergrund sind die vorhandenen
photorealen Blog-Keyvisuals, darüber ein navy-Verlauf, Bildmarke oben, große Schlagzeile,
Domain und CTA unten.

Jeder Pin trägt eine Behauptung aus `products.json`:

| Pin | Aussage | Ziel |
|---|---|---|
| Android-Bestenliste | — | `/vergleich/beste-android-controller/` |
| iPhone-Bestenliste | — | `/vergleich/beste-iphone-controller/` |
| Unter 50 Euro | bester Controller 28 €, 4,6 Sterne | `/vergleich/beste-budget-controller/` |
| Finger Sleeves | meistbewertet, 3.167 Bewertungen, 14 € | `/zubehoer/finger-sleeves/` |
| Handy-Kühler | teuerster 70 € / 3,3 Sterne, bester 30 € | `/zubehoer/handy-kuehler/` |
| Tablet | 3 von 28 Controllern | `/controller/tablet/` |

Zwei Pinnwände: „Handy Controller Test und Vergleich" und „Mobile Gaming Zubehör".

## Warum so

**Warum der Generator im Repo liegt und nicht in Canva:** Die Pins behaupten Zahlen. In
einem Design-Werkzeug getippt wären sie nach dem nächsten Preis-Update still falsch, und
niemand würde es merken, weil kein Gate je ein Bild liest. `gen_pins.py` hat darum eine
`BELEGE`-Tabelle mit neun Werten und bricht ab, statt einen Pin mit veralteter Zahl zu
rendern. `--check` läuft ohne Chrome und gehört in den Gate-Lauf, sobald die Pins
regelmäßig erneuert werden.

**Warum Deutsch, obwohl Yasin Englisch angefragt hat:** Er schrieb „halt **auch** auf
englischer Sprache". Die Geldleitung zeigt auf amazon.de, und die Zielseiten sind deutsch.
Englische Pins erreichen mehr Leute, aber dieser Traffic landet auf einer deutschen Seite
und einem deutschen Amazon und konvertiert kaum. Deutsch zuerst, Englisch als eigener
Strang, sobald die ersten Zahlen da sind.

**Warum Content-Creator als Kontotyp:** Ein Ein-Personen-Testblog ist weder Händler noch
Verlag.

**Was ich bewusst nicht getan habe:** Das Pinterest-Tag (Conversion-Pixel) nicht
installiert. Das wäre ein Tracking-Skript auf der Seite und damit eine Datenschutz-Frage,
die an den Consent-Banner muss (§C). Die gehört Yasin.

**Benannter Vorbehalt, beim Onboarding konkret bestätigt:** Pinterests eigene
Markenkategorien sind Beauty, Mode, Wohnen, Reisen, Essen und Trinken, DIY, Gesundheit und
Fitness, Bildung, Design und Kunst, Events, Sonstiges. **Es gibt keine für Technik oder
Gaming.** Gewählt wurde „Sonstiges". Die Plattform ist für dieses Sortiment eine Nische.

## Verify

- `python3 scripts/verify.py` → **grün**, 129 Seiten, 265 JSON-LD-Blöcke, 42 Produkte, 0/0.
- `python3 scripts/gen_pins.py --check` → 9 Werte gegen `products.json`, 0 Befunde.
- Alle sechs Ziel-URLs vorab einzeln geprüft: **HTTP 200**.
- Meta-Tag live: `curl https://smartphone-controller.com/` liefert
  `p:domain_verify" content="9dcb072b7f4ccb73ff1da770f12a6bb6`.
- Pinterest-Dialog meldet „Verbunden".
- Ein veröffentlichter Pin im DOM gegengelesen: `href` ist
  `https://smartphone-controller.com/vergleich/beste-android-controller/?utm_source=Pinterest&utm_medium=organic`
  — Pinterest hängt die UTM-Parameter selbst an, der Traffic ist in GA4 also sauber
  zuordenbar, ohne dass wir etwas bauen müssen.
- Alle sechs PNGs nachgemessen: 1000×1500.

## Gelernt

1. **Headless Chrome lädt aus einer `file://`-Seite keine `file://`-Unterressourcen**, auch
   nicht mit `--allow-file-access-from-files`. Erster Rendergang ergab eine reine
   Textfläche ohne Foto und ohne Logo. Lösung: Bilder als `data:`-URI einbetten. Steht als
   Kommentar fest im Generator, damit es nicht noch einmal passiert.

2. **Die Fensterbreite muss zur Breite im SVG passen.** Ich habe ein SVG mit
   `width="512"` in einem 1024er Fenster gerendert; das Motiv saß klein in der oberen
   linken Ecke, mit Weiß drumherum. Pinterest zeigte darum einen kaputten Avatar — das war
   mein Renderfehler, nicht Pinterests.

3. **Ein `.replace(',', '.')` für den Tausenderpunkt zerstört das Dezimalkomma gleich mit.**
   Aus „3.167 Bewertungen bei 4,4 Sternen" wurde „4.4 Sternen". Zahlen gehören durch die
   Formatierer aus `produktdaten.py` (`anzahl_text`, `sterne_text`), nicht durch
   Nachbearbeitung.

4. **Pinterests Formularfelder vergeben nach jedem Bild-Upload neue Referenzen**, das
   Layout bleibt aber stabil. Über Koordinaten zu arbeiten spart pro Pin einen kompletten
   Umlauf.

5. **`gh run rerun --failed` ist für Pages-Deploys die falsche Reparatur.** Der erste
   Deploy scheiterte an GitHubs Seite („Deployment failed, try again later"), das Gate war
   grün. Der Neustart erzeugte ein **zweites** Artefakt namens `github-pages` im selben
   Lauf, und der Deploy-Schritt konnte dann gar nicht mehr wählen. Richtig ist ein frischer
   Lauf über `gh workflow run deploy.yml --ref main`.

6. **Die Attributions-Reihenfolge war entscheidend:** Erst Meta-Tag live, dann
   verifizieren, dann pinnen. Andersherum tragen die bereits veröffentlichten Pins keine
   Markenattribution.

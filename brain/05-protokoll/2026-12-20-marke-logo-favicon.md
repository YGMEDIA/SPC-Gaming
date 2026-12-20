# Die Bildmarke kommt auf die eigene Seite: Favicon-Satz und Logo in Kopf und Fuß

**Was.** Yasin: „und bau das logo in die website". Die Bildmarke entstand heute fürs
Pinterest-Konto und lag seitdem in `assets/img/brand/` — auf der eigenen Seite kam sie
nirgends vor. Drei Lücken geschlossen:

1. **Die Domain hatte überhaupt kein Favicon.** Keine `favicon.ico` im
   Wurzelverzeichnis, kein `<link rel="icon">` auf einer der 129 Seiten. Im Browser-Tab,
   in den Lesezeichen und direkt neben jedem Google-Treffer stand das leere
   Standardsymbol. Das ist die sichtbarste der drei Lücken, denn das Favicon steht bei
   Google unmittelbar neben dem Treffer.
2. **Kopf- und Fußzeile trugen ein generisches Gamepad-Icon.** Ein 24x24-Umriss, der mit
   der Marke nichts zu tun hatte und auf jeder zweiten Gaming-Seite so liegt.
3. **Es gab keine Stelle, an der beides an die Marke gebunden war.** Jetzt gibt es drei
   Gates dafür.

**Wie.**

| Datei | Inhalt | Quelle |
|---|---|---|
| `favicon.ico` | 16 + 32 + 48, klassisches ICO | `logo-mark-1024.png` |
| `favicon.svg` | ohne feste Pixelmaße | `logo-mark.svg`, abgeleitet |
| `apple-touch-icon.png` | 180x180 | `logo-mark-1024.png` |
| `assets/img/brand/icon-192.png` · `icon-512.png` | Android/PWA | `logo-mark-1024.png` |
| `site.webmanifest` | Name, Farben, beide PNG-Stufen | fest in `gen_favicon.py` |

Dazu zwei neue Skripte und ein Eingriff in `main.js`:

- **`scripts/gen_favicon.py`** baut die Dateien und prüft sie mit `--check`.
- **`scripts/sync_favicon.py`** trägt den fünfzeiligen `<link>`-Block in den `<head>`
  jeder der 129 Seiten **und** in die vier Generator-Vorlagen (`gen_pages.py`,
  `gen_longtail.py`, `gen_preisfrage.py`, `gen_vergleich.py`). Genau die Bauart, die
  `sync_header.py` für die Navigation hat.
- **`assets/js/main.js`** führt die Marke jetzt als Konstante `LOGO_MARK`, die Kopf- und
  Fußzeile beide einsetzen. `assets/css/style.css` lässt sie die 34px-Kachel füllen.

**Warum so.**

**Kein Werkzeug für ICO auf diesem Mac.** Weder ImageMagick noch Pillow noch ein
SVG-Rasterizer ist installiert, gemessen. `sips` kann kein `.ico`, `iconutil` nur
`.icns`, und das liest kein Browser. Also: `sips -s format bmp` liefert die Pixeldaten,
und das ICO-Verzeichnis schreibt `gen_favicon.py` selbst. Das sind sechzig Zeilen, weil
ein ICO nur ein Verzeichnis plus `BITMAPINFOHEADER` ist. Zwei Fallen dabei, beide
getroffen und geschlossen: sips schreibt **top-down** (negative `biHeight`), ein ICO
braucht **bottom-up** — ohne die Umkehr stünde die Marke im Tab auf dem Kopf. Und die
Höhe im Kopf muss **doppelt** stehen, Bild plus AND-Maske.

**BMP statt PNG im ICO.** Ein ICO darf PNG-Daten tragen, jeder aktuelle Browser liest
das. Der Favicon-Abholer von Google ist aber genau die Stelle, wegen der das ICO
überhaupt noch gebaut wird, und für den ist die klassische BMP-Fassung der belegte Weg.
Kosten: 11 kB statt rund 2 kB, einmalig.

**Inline statt `<img src=…>` für Kopf und Fuß.** Das Zeichen steht im Kopf **jeder**
Seite, `main.js` baut den Header synchron, und ein eigener Request für 1 kB Dekoration
hätte die Marke erst eine Runde später gezeigt — sichtbar als Nachladen genau an der
Stelle, die das Vertrauen tragen soll. Der Preis dafür ist eine zweite Kopie der
Geometrie, und genau daran sind in diesem Repo schon Header, Footer und `CLAUDE.md`
auseinandergelaufen. Deshalb ist der Inhalt zwischen `<svg>` und `</svg>`
**zeichengleich** mit `logo-mark.svg`, und `verify.py` vergleicht ihn.

**Der Verlauf unter der Marke musste weg.** `.logo-mark` hatte einen blauen Verlauf als
Hintergrund, darauf lag der weiße Umriss. Die Bildmarke bringt ihren eigenen Grund mit
(`#0b2540`), ein zweiter Hintergrund darunter wäre nur verdeckt. Die runden Ecken
schneidet jetzt `overflow: hidden`.

**Eine Kante im Footer.** `.site-footer` liegt auf `var(--navy)`, und das ist
**exakt** `#0b2540`, der Grund der Marke. Ohne Gegenmaßnahme verschwände das Quadrat im
Untergrund und die Griffe schwebten frei. Darum dort ein `inset`-Rand mit 16 % Weiß; der
weiche Schatten aus `.logo-mark` trägt auf Dunkel nichts.

**Auch die 16 Redirect-Stubs bekommen den Block.** Sie sind ausgelieferte Seiten, sie
stehen einen Moment im Tab, und eine Ausnahmeliste wäre eine Stelle mehr, an der die
Regel still auseinanderlaufen kann.

**`display: browser` im Manifest, nicht `standalone`.** Diese Seite ist ein Fachportal
mit Affiliate-Links nach außen, keine App. `standalone` nähme dem Nutzer die Adresszeile
und damit den sichtbaren Beleg, auf welcher Domain er steht.

**Ein Gate mit Loch UND Fehlalarm aus derselben Zeile.** Der erste Lauf nach dem
Einsetzen des Blocks war mit **516 Fehlern** rot: „Interner Link kaputt: /favicon.ico",
für vier Dateien, die alle existieren. Ursache war keine Panne beim Einbau, sondern die
Regel des §B5-Gates. Es kannte genau drei Dateien im Wurzelverzeichnis als gültig
(`/sitemap.xml`, `/robots.txt`, `/llms.txt`, feste Namen), alles andere galt als kaputt.
Dieselbe Zeile hatte ein Loch: diese drei Namen wurden **nie** gegen die Platte geprüft,
ein Link auf ein gelöschtes `robots.txt` wäre weiter grün geblieben. Nach P-13
Mechanismus 16 hat ein Gate mit Loch und Fehlalarm die falsche Regel, nicht die zu enge.
Die neue Regel: ein Link auf eine **Datei** wird gegen die Platte geprüft, ein Link auf
ein **Verzeichnis** gegen die Seitenliste — so, wie es für `/assets/` schon immer lief.
Voraussetzung gemessen: kein Seitenverzeichnis dieser Domain trägt einen Punkt im Namen,
„Endung heißt Datei" ist hier eindeutig.

**Verify.**

- `python3 scripts/verify.py` → **grün, 0 Fehler, 0 Warnungen**, 129 Seiten.
- **Drei neue Gates in `verify.py`**, alle mit eingeschleustem Defekt gegengeprüft:
  - *Favicon-Dateien* (`gen_favicon.py --check`): `favicon.ico` weggenommen → 129 Fehler.
  - *Favicon-Einbindung* (`sync_favicon.py --check`): eine `<link>`-Zeile auf **einer**
    Seite gelöscht → 1 Fehler.
  - *Bildmarke in Kopf und Fuß*: Farbe eines Griffs in `main.js` geändert → Fehler;
    eine der beiden Einbaustellen auf handgeschriebenes SVG zurückgesetzt → Fehler
    („setzt `${LOGO_MARK}` 1x ein, erwartet 2").
  Beide `--check`-Modi kommen ohne `sips` aus und laufen deshalb auch im CI-Job auf
  Linux mit, ohne dass `.github/workflows/` angefasst werden musste.
- **Geändertes §B5-Gate gegengeprüft, beide Richtungen:** Link auf
  `/gibtsnicht.txt` → „Datei fehlt" (Loch geschlossen); `/robots.txt` wird jetzt
  tatsächlich gegen die Platte geprüft und bleibt grün (kein Fehlalarm).
- **`idempotenzprobe.py`: 21 Skripte, 0 Befunde**, alle `idempotent=True
  baumstabil=True`. Das ist der eigentliche Beleg, dass Dateien und Generatoren **nicht**
  auseinanderlaufen: der committete Stand **ist** die Ausgabe der Generatoren, dreimal
  nachgerechnet. Darunter `gen_pages.py`, `gen_longtail.py`, `gen_hubs.py`,
  `gen_preisfrage.py` und `gen_vergleich.py`.
- Alle `--check`-Schalter einzeln: 16x exit 0. `gen_hubs.py` und `gen_longtail.py`
  kennen bewusst kein `--check` und verweisen selbst auf die Idempotenzprobe.
- CI-Satz lokal: `audit_prosa.py`, `sync_product_values.py --audit`,
  `sync_footer.py --check`, `sync_lesezeit.py --check`, `sync_kompat.py --check`,
  `css_kaskade.py` → alle exit 0.
- `gen_favicon.py` zweimal gelaufen → **bytegleiche** Dateien.
- Das 48er-ICO aus der **fertigen Datei** zurückgelesen und angesehen: richtig herum,
  Griffe links und rechts, Handy in der Mitte. Das 16er ebenso, dort noch als Controller
  lesbar.
- Lokal ausgeliefert (`python3 -m http.server`): alle sechs Dateien **200**, mit
  `image/x-icon`, `image/svg+xml`, `image/png`, `application/manifest+json`.
- Kopf- und Fußzeile im Browser angesehen: Navy-Kachel auf Weiß im Kopf, Marke mit
  heller Kante auf Navy im Fuß. Keine Konsolenfehler.
- `mess_bilder.py`: **0 neu gemessen**. Richtig so und nicht vergessen — das Skript
  indiziert ausschließlich `<img>`-Tags mit `width` **und** `height`; der Favicon-Satz
  hängt an `<link>`. `bildmasse.json` bleibt bei 24 Bildern.

**Gelernt.**

1. **Ein Gate, das Namen aufzählt statt zu messen, hat immer beide Fehler.** Die drei
   festen Dateinamen im §B5-Gate waren gleichzeitig zu eng (516 Fehlalarme) und zu weit
   (nie gegen die Platte geprüft). Das ist jetzt zum wiederholten Mal dieselbe Form:
   P-13 Mechanismus 16 gilt auch für Allowlists, nicht nur für Prüfregeln.
2. **Eine neue Datei im Wurzelverzeichnis ist ein Eingriff in die Linkprüfung.** Wer das
   nächste Mal `ads.txt`, `humans.txt` oder eine Verifizierungsdatei dort ablegt, läuft
   nicht mehr in 516 Meldungen — die Regel misst jetzt.
3. **`subprocess` schließt ein Skript aus der Idempotenzprobe aus.** `gen_favicon.py`
   ruft `sips` und wird deshalb übersprungen, genau wie `gen_pins.py`. Das ist richtig,
   heißt aber: Skripte mit externem Werkzeug brauchen ihr **eigenes** `--check`, sonst
   sind sie ungegatet. Hier geschehen.
4. **Nicht geändert, bewusst:** Der statische No-JS-Header aus `sync_header.py` trägt
   weiterhin nur `logo-text` ohne Bildmarke. Die Marke dort einzusetzen hieße rund 1 kB
   Inline-SVG auf 129 Seiten, also etwa 129 kB ausgeliefertes Gewicht für ein Zeichen,
   das `main.js` sofort danach ohnehin setzt. Falls das jemand später will: die Stelle
   ist `header_html()` in `sync_header.py`, und das Gate dort prüft bereits
   zeichengleich.
5. **Offen geblieben:** Ob GitHub Pages `site.webmanifest` mit
   `application/manifest+json` ausliefert. Lokal tut es der Python-Server; nach dem
   Deploy per `curl` nachsehen. Falls nicht, wäre `manifest.json` der Ausweg — Chrome
   ist bei der Angabe in der Praxis nachsichtig.

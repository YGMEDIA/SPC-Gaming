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
  `/gibtsnicht.txt` → „Datei fehlt" (Loch geschlossen); `/robots.txt` bleibt grün (kein
  Fehlalarm). **Nachtrag, und das ist eine Korrektur an dieser Zeile:** „bleibt grün"
  beweist nicht, dass geprüft wurde, das ist §A5 Vorschrift 2. Der tragfähige Beweis ist
  die Löschprobe, siehe Nachtrag unten.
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
- Das 48er-ICO aus der **fertigen Datei** zurückgelesen und angesehen: Griffe links und
  rechts, Handy in der Mitte, Stick links, vier Tasten rechts. Das 16er ebenso, dort noch
  als Controller lesbar. **Korrektur an einer früheren Fassung dieser Zeile:** Hier stand
  „richtig herum". Das ist an dieser Marke gar nicht beweisbar, weil Griffe, Handy, Stick
  und Tasten alle auf `y=256` zentriert sind: ein senkrechter Spiegel wäre unsichtbar.
  Belegt ist die Zeilenrichtung durch die Struktur des Schreibers, nicht durch den
  Augenschein.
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
5. **Erledigt, war offen:** GitHub Pages liefert `site.webmanifest` als
   `application/manifest+json; charset=utf-8` aus. Nach dem Deploy live geprüft, alle
   sechs Dateien **200**, `favicon.ico` als `image/vnd.microsoft.icon`. Vor dem Push
   waren `/favicon.ico`, `/favicon.svg` und `/site.webmanifest` live **404**, der
   Vorher-Nachher-Vergleich ist also gemessen und nicht angenommen.

---

# Nachtrag am selben Tag: der eigene Prüferlauf hat drei Gates als zu schwach entlarvt

Der Prüferlauf in frischem Kontext kam **nach** dem Push zurück und gab **nicht** frei.
Sein Urteil zum ausgelieferten Stand: sachlich korrekt. Blockiert hat er etwas anderes,
und das ist der eigentliche Wert dieses Nachtrags: **drei Aussagen, die ich selbst in
Kommentare und Protokoll geschrieben hatte, waren maschinell widerlegbar falsch.** Die
Gates taten weniger, als ihre eigenen Kommentare behaupteten. Alle drei selbst
nachgestellt, bestätigt und nachgebessert.

**1. Das Markengate ließ die `viewBox` ungeprüft — der ernsteste der drei.**
Verglichen wurde nur der Inhalt *zwischen* `<svg>` und `</svg>`, und ein Kommentar
erklärte die äußeren Attribute ausdrücklich für Dekor. `viewBox` ist aber kein Dekor,
sondern das Koordinatensystem. Nachgestellt im vollen Ablauf (`main.js` ändern →
`bump_asset_version.py` → `verify.py`):

| Mutation in `main.js` | Befunde vorher | Befunde nachher |
|---|---|---|
| `viewBox="0 0 512 512"` → `"0 0 64 64"` | **0, verify grün** | 1 |
| `viewBox` ganz entfernt | **0, verify grün** | 1 |
| Griff-Farbe geändert (Kontrolle) | 1 | 1 |

Eine falsche `viewBox` zeigt von der Marke nur noch die linke obere Ecke, in Kopf **und**
Fuß, auf 129 Seiten. Jetzt wird das öffnende Tag gegen ein Literal geprüft, und
zusätzlich muss die `viewBox` der SVG-Datei zu diesem Literal passen.

**2. Die Zählung `count('${LOGO_MARK}') != 2` misst eine Anzahl, keine Orte.**
Der Kommentar daneben behauptete, sie verhindere, dass „eine der beiden Stellen auf ein
handgeschriebenes SVG zurückfällt". Tut sie nicht: Footer auf ein fremdes SVG
zurückgesetzt **und** im Header `${LOGO_MARK}` verdoppelt → Zählung bleibt 2 → **0
Befunde, verify grün**. Meine eigene Gegenprobe im ersten Durchgang hatte nur den
leichten Fall abgedeckt. Jetzt wird je ein Vorkommen **innerhalb** von `buildHeader()`
und `buildFooter()` verlangt; dieselbe Mutation ergibt 2 Befunde.

**3. `sync_favicon.py` erkannte eine zweite Einbindung nur, wenn sie direkt anschloss.**
`_lauf()` brach bei der ersten Lücke ab. Eine widersprechende `<link rel="icon">`-Zeile
mit einer Zeile Abstand blieb stehen, `--check` sagte exit 0 — genau der Fall, gegen den
der Docstring geschrieben war. Jetzt wird **jede** Favicon-Zeile entfernt, egal wo sie
steht, und genau ein Block an den Anker gesetzt. Beide Proben (Abstand nach unten,
Zeile oberhalb des Ankers) werden erkannt und beim Schreiblauf aufgeräumt.

**Drei Nebenwirkungen, die ich mit der neuen §B5-Regel selbst eingeschleppt hatte.**
Die Regel war richtiger als die alte, aber nicht fertig:

- **Verzeichnislinks unter `/assets/`** (`/assets/img/brand`) landeten im
  Seitenlisten-Zweig und waren neuerdings **rot**. Der Kommentar „genau so, wie es für
  `/assets/` schon immer lief" stimmte nur für Dateien. Jetzt wird unter `/assets/`
  wieder alles gegen die Platte geprüft, Verzeichnisse eingeschlossen.
- **Groß- und Kleinschreibung.** Dieses Dateisystem ist case-insensitiv, GitHub Pages
  nicht: `/FAVICON.ICO` fand hier eine Datei und wäre live ein 404. Ein Gate, das genau
  auf dem Rechner blind ist, auf dem es läuft, prüft die falsche Wirklichkeit. Die
  Prüfung geht jetzt Bestandteil für Bestandteil gegen das echte Verzeichnislisting.
- **Links auf `/pfad/index.html`** passierten neuerdings, weil die Datei ja dort liegt.
  Das sind zwei URLs für dieselbe Seite. Jetzt ausdrücklich als §B2 benannt, statt als
  Nebenwirkung der alten Regel mitzulaufen.

**19 konstruierte Linkfälle gegen die neue Regel**, 18 wie erwartet. Der eine Ausreißer
war meine Erwartung, nicht die Regel: `/404.html` hielt ich für rot, grün ist richtig —
die Datei wird wirklich ausgeliefert und hat keine Verzeichnisform, also ist der Link
weder tot noch ein Duplikat. **Die Löschprobe, die oben gefehlt hat:** `robots.txt` und
`llms.txt` entfernt → neue Regel 2 treffende Befunde, alte Regel 0.

**Die Marke hatte zwei Quellen, und nur eine war gegated.** Form aus `logo-mark.svg`
(Kopf, Fuß, `favicon.svg`), Rastersatz aus `logo-mark-1024.png` (ICO, Apple-Touch,
192, 512). Nichts verband die beiden. Nachgestellt: Griff-Farbe nur in der SVG und in
`main.js` auf Grün → **verify grün**, während Kopfzeile und Browser-Tab ab dann **zwei
verschiedene Marken** zeigen. Neu dagegen `assets/img/brand/marke-stand.json`: die
Inhalts-Hashes beider Dateien, geschrieben von
`python3 scripts/gen_favicon.py --marke-bestaetigen`. Ändert sich eine allein, weigert
sich `gen_favicon.py` zu bauen und `verify.py` wird rot. **Was dieser Beleg nicht ist:**
eine Aussage darüber, ob die PNG die SVG zeigt — das kann hier niemand nachrechnen. Er
sagt nur, dass ein Mensch die beiden einmal zusammen abgenommen hat und seitdem keine
sich hinter dem Rücken der anderen geändert hat. Dieselbe Bauart wie `bildmasse.json`.

**Ein blinder Fleck geschlossen:** `sync_favicon.dateien()` sah nur `**/index.html` plus
`404.html`. Eine künftige ausgelieferte HTML-Datei mit anderem Namen hätte keinen Block
bekommen, und es wäre niemandem aufgefallen. Jetzt `**/*.html` — heute dieselben 129
Dateien, morgen auch die neue.

**Bewusst nicht gemacht.** Der Prüfer schlug vor, `sizes="48x48"` ehrlicher als
`sizes="16x16 32x32 48x48"` zu schreiben. Stimmt, ist aber folgenlos und hätte alle 129
Seiten erneut umgeschrieben, während die Parallelsitzung an denselben Dateien arbeitete.
Zurückgestellt.

**Verify des Nachtrags.** Alles zuerst auf einem Klon aus `5e99c90` gebaut und bewiesen,
nicht in der geteilten Arbeitskopie. `verify.py` grün (0/0), 14 `--check` exit 0,
`idempotenzprobe.py` 21 Skripte idempotent und baumstabil, 0 Befunde. Danach in den
echten Baum übernommen und dort erneut grün, mitsamt der laufenden Arbeit der
Parallelsitzung an `main.js`.

**Gelernt, und das ist das Wichtigste an diesem Nachtrag.**

6. **Ein Gate ist nur so gut wie seine schärfste Gegenprobe, nicht wie sein Kommentar.**
   Alle drei Löcher lagen genau dort, wo ich eine Behauptung aufgeschrieben und mit dem
   leichten Fall belegt hatte. Die Gegenprobe muss den Fall treffen, vor dem der
   Kommentar warnt, nicht irgendeinen.
7. **Dateiweise Sicherung und Rückspielung ist in einer geteilten Arbeitskopie
   unsicher.** Beim Nachstellen der Löcher habe ich `main.js` gesichert und
   zurückgespielt, während die Parallelsitzung dort ihr Pinterest-Tag schrieb. Ab da
   lief jede Probe auf einem Klon.
8. **Ein Push ist kein Schlussstrich.** Die Freigabe eines Prüfers kam vor dem Urteil
   des zweiten. Richtig war, nicht zurückzurollen: der ausgelieferte Stand war korrekt,
   zu schwach waren die Gates. Das ist ein Nachbessern, kein Rückbau.

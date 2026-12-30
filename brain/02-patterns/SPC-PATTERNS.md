# SPC PATTERN-KATALOG

> Wiederkehrende Bau-Muster, aus dem echten Projekt erkannt. Jede Änderung folgt einem Pattern — oder definiert hier ein neues. Ein Pattern ist erst "echt", wenn es mindestens einmal im Repo funktioniert.

## P-1 · Produktkarten-Pattern [neu gefasst 23.12.2026]
**Wann:** Jede große Darstellung eines Produkts: Startseite, Übersichten, `/produkte/`, Finder, Marken, Zubehör, Bestenlisten, Geschenke.
**Form:** `produktkarte.karte(p)`, und nur die. Foto, Marke, Name, Sterne mit Anzahl, Satz, beim Controller „Läuft mit", dazu bis zu drei Merkmale, Preis, Lieferstatus, zwei
Knöpfe. Eine zweite Vorlage gibt es nicht, auch nicht in JavaScript.
**Die Seite bestimmt nur:** Rang der Überschrift, Rahmen, Schild, Plus und Minus. Alles andere kommt aus `products.json`.
**Knopf:** „Kaufen →" nur ab 3,8 Sternen und regulär lieferbar, sonst „Zu Amazon". Unter 3,8 steht immer „Keine Empfehlung".
**Von Hand einfügen:** `<article class="pcard" data-product="slug"><h2 class="pcard-name"></h2></article>`, dann `sync_product_values.py`.
**Prüfung:** `karten_befunde()` rechnet an der fertigen Seite nach, `sync_product_values.py --audit` vergleicht mit der Vorlage.
**Gesetze:** §A1, §A2, §A3, §A6.

## P-2 · Detailseiten-Generator-Pattern
**Wann:** Produktseiten ohne redaktionelles Voll-Review.
**Form:** gen_content.py (CONTENT-Dict: verdict, 2 Absätze, pros/cons, 2 FAQs — individuell geschrieben, nie Template-Floskeln) + gen_pages.py (Kurzcheck-Layout: Breadcrumb, verdict-box, Specs mit sichtbarem Amazon-Rating, Stärken/Schwächen, FAQ, Related ×3, Kaufbox und Leiste nach P-26; Product+BreadcrumbList+FAQPage-Schema). Ehrlichkeits-Abstufung nach §A6.
**Vorlage:** /produkte/risoka-finger-sleeves/ (stark) · /produkte/marsgaming-mgpxpro/ (ehrliche Abwertung).
**Gesetze:** §A1, §A4, §A6.

## P-3 · Hub-Pre-Render-Pattern
**Wann:** Jede Seite, deren Produktliste aus products.json kommt.
**Form:** gen_hubs.py rendert Karten statisch in den Grid-Container, setzt Zähler statisch, injiziert SEO-Editorial (3 Absätze mit internen Links) + FAQ-Sektion + ItemList/BreadcrumbList/FAQPage-Schema. JS filtert und sortiert danach nur, was schon dasteht.
**Viele Modelle auf einer Seite [23.12.2026]:** nach der ersten Frage beim Kauf gruppieren, beim Controller ist das der Anschluss. Oben eine Empfehlung mit Kaufknopf,
darunter Kacheln mit Zahl und Einstiegspreis, die zur Gruppe springen. Was es nicht gibt oder unter 3,8 liegt, steht eingeklappt am Ende der Gruppe. Vorlage:
`scripts/anschluss.py`.
**Das ganze Sortiment [29.12.2026]:** Auf `/produkte/` ist die erste Frage, was man überhaupt sucht. Vier Bildkacheln springen zu Controllern, Triggern, Finger Sleeves und
Kühlern, dort steht unsere Empfehlung vorn. Die Überschriften sind Zeilen im selben Raster: Sortiert jemand nach Preis, verschwinden sie, denn dann läuft die Folge über alle
Gruppen. Vorlage: `scripts/sortiment.py`, geprüft von `sortiment.befunde()`.
**Welcher passt zu wem [29.12.2026]:** Gibt es wenige Modelle und trennt sie das Maß, steht oben auf der Kategorieseite je Wunsch eine Zeile mit Kaufknopf („Für Handys mit
Hülle"), im Baustein der Empfehlung vorab (P-28). Das Schild ist von Hand geschrieben, das Gerät dazu findet eine Regel im Datenkern. Fällt es aus, rückt in der Auswahl das
nächste nach. Sätze von Hand weiter unten rücken nicht mit, dort hält der Generator an und nennt sie.
Vorlage: `scripts/triggerwahl.py`, nachgerechnet von `zubehoer_pruefung.wahl_fehler()`.
**Vorlage:** controller/ios/index.html.
**Gesetze:** §A2, §B1, §B4.

## P-4 · Review-Update-Loop-Pattern
**Wann:** Preis-/Daten-Aktualisierung bestehender Produkte.
**Form:** Strikt seriell: Claude nennt EINEN Amazon-Link → Yasin liefert Screenshot → Daten extrahieren → products.json + betroffene HTML-Stellen updaten (Schema = sichtbarer Text!) → nächster. Nie mehrere gleichzeitig, nie ohne Screenshot.
**Schema der Testseiten [23.12.2026]:** `scripts/sync_testschema.py` baut es aus dem Datenkern, der Direkt-Antwort und den Listen „Vorteile" und „Nachteile". Wer daran etwas ändert, lässt es danach laufen.
**Gesetze:** §A1, §A4, §A5.

## P-5 · Blog-Artikel-Pattern
**Wann:** Jeder neue oder ausgebaute Blog-Artikel.
**Form:** verdict-box (Direktantwort aufs Frage-Keyword) → H2/H3-Prosa (~800 W) → aufklappbare FAQ → Related-Box → Finder-CTA. Article+BreadcrumbList+FAQPage-Schema, OG komplett. Kontextuelle Links auf Reviews/Hubs (§B4). Byline/Layout einheitlich.
**Vorlage:** blog/cloud-gaming-smartphone/.
**Gesetze:** §B1, §B4, §B5.

## P-6 · Longtail-Datenblatt-Pattern [bewiesen 18.07.2026]
**Wann:** Alt-/Budget-Modelle aus dem Longtail-Sheet, oft nicht (mehr) bei Amazon.de kaufbar.
**Form:** gen_longtail.py + assets/data/longtail.json (getrennt von products.json, §A1): P-2-Template, aber Kaufbox → Hinweis, dass es das Modell nicht mehr regulär gibt, darunter Foto, Preis und Bewertung der besten Alternative mit Knopf auf deren Seite (P-26, kein Kauflink), Preiszeile → Status-Zeile, 2-3 kaufbare Alternativen als related-cards. Product-Schema NUR belegte Felder (kein Preis/Rating/Bild). Generator-Asserts: FAQ-Schema == sichtbarer Text, ≥2 kaufbare Links, Title ≤62.
**Vorlage:** /produkte/8bitdo-lite-2/ (Top-Volumen) · /produkte/mocute-050/ (ehrliche Abratung).
**Gesetze:** §A5, §A6, §B1, §B3.

## P-7 · Verify-Suite-Pattern
**Wann:** Vor jedem "fertig", nach jedem Umbau.
**Form:** scripts/verify.py — stdlib-only, Exit 0/1, prüft: JSON-LD-Validität, interne Links, Sitemap (XML + Datei-Abgleich beidseitig), No-JS-Statik (Karten-Mindestzahlen), Invarianten (CNAME, .nojekyll, kein /ratgeber/, keine \x02), products.json-Integrität (Pflichtfelder, Unikate), data-asin-Format.
**Gesetze:** Teil D.

**Vier Pflicht-Eigenschaften jedes neuen Gates** (alle vier aus Prüfläufen erzwungen, jede schon einmal verletzt):
1. **Kein Gate darf abbrechen.** `verify.py` ist EIN Prozess mit über 300 Prüfstellen in Reihe. Ein ungefangenes `.index()`, `int()` oder `[0]` auf kaputten Daten nimmt alles mit, was dahinter steht — zuletzt 250 von 301 Prüfstellen, weil ein HTML-Marker seinen Partner verloren hatte. Deshalb: `find()` statt `index()`, Form prüfen und MELDEN statt annehmen. Beweis: Defektform einschmuggeln, Lauf muss ROT werden, nicht ABBRUCH (die Batterien unterscheiden das).
2. **Ein Teilstring-Test ist keine Wertprüfung.** `wert not in text` lässt „88 €" in „188 €" und „4,4" in „14,4" durch, und ein leerer Erwartungswert macht die Zusicherung wirkungslos (`'' in x` ist immer wahr). Zahlen mit Ziffergrenzen prüfen, Namen in der Rolle, die der Satz behauptet (Linktext auf die genannte Seite), leeren Erwartungswert als Befund melden.
3. **Eine Schleife über die Datenquelle prüft nicht die Site.** Wer über products.json läuft, sieht nur Produktseiten. Die Hälfte jeder Zusicherung lautet „wo es nicht hingehört, steht es nicht" — und die gilt für alle Seiten. Dafür braucht es einen zweiten Durchgang über `pages`.
4. **Jede Defektform braucht eine EIGENE Meldung des gemeinten Gates.** Ein Defekt, der nur rot wird, weil der Zeichenvergleich eines Sync-Skripts daneben steht, beweist nichts über das Gate: Fällt der Nachbar weg oder verschiebt sich sein Anker, ist die Zusicherung still weg. Nachmessen heißt: FEHLER-Zeilen nach dem eigenen Paragraphen filtern, nicht nur Exit-Code lesen.

**Ein Gate muss seinen eigenen Ausfall auf dem Kanal melden, den der Aufrufer liest
[06.10.2026].** verify ruft `audit_prosa.py` als Unterprozess und iterierte nur ueber
`stdout`. Ein Traceback landet auf `stderr`, stdout bleibt LEER, und die Schleife lief
null Mal: Das groesste Einzelgate fiel aus, waehrend der Lauf 20 andere Fehler meldete
und kein Wort darueber verlor. Regel: Bei `returncode != 0` UND leerem stdout ist der
Ausfall selbst ein Fehler, mit der letzten stderr-Zeile in der Meldung.

**Ein Import in verify.py erbt die Zerbrechlichkeit des Importierten [06.10.2026].** `audit_prosa.py` lief als Unterprozess; ein Traceback darin war ein GEMELDETER Fehler. Sobald verify.py es importiert, wird derselbe Traceback zum Abbruch des ganzen Laufs, und alles dahinter ist ungeprueft. Gemessen: 10 Abbrueche in der Robustheitsprobe, alle aus Lesestellen, die seit Monaten so dastanden. Regel: Jede neue In-Prozess-Abhaengigkeit wird (a) an ihren Lesestellen gehaertet und (b) im aufrufenden Gate-Block in ein try/except gefasst, das den Ausfall MELDET. Und danach laeuft die Robustheitsprobe, nicht nur verify.

## P-8 · Screenshot-als-Ground-Truth-Pattern
**Wann:** Jede externe Datenlage (Amazon, GSC, GA4).
**Form:** Yasin liefert Screenshot/Export → landet konzeptionell in 03-research/raw/ (Ablage der Kernzahlen als datierte Notiz) → Claude leitet Maßnahmen ab und schreibt die INTERPRETATION getrennt von den Rohzahlen. Rohdaten werden nie überschrieben.
**Gesetze:** Leitprinzip 1, §A5, Leseregel "Rohquellen unantastbar".

## P-9 · Bilder-Galerie-Pattern [bewiesen 19.07.2026]
**Wann:** Mehrbild pro Sortiments-Produkt (Block H Teil 2) auf generierten Detailseiten.
**Beschaffung:** Amazon blockt nur programmatische Zugriffe — Yasins ECHTER Chrome via Claude-in-Chrome-Extension kommt durch. Pro ASIN: /dp/ASIN öffnen, hiRes-URLs per Regex `["']hiRes["']\s*:\s*["'](https:[^"']+)["']` aus den Seiten-Scripts ziehen (dedupe, Original-Reihenfolge; browser_batch bündelt navigate+JS für ~5 Produkte pro Call). Validierung: urls[0] muss idealerweise der products.json-img entsprechen (Methoden-Beweis); jede Galerie-URL per HEAD == 200; Dedupe gegen img über die Bild-ID (Pfadteil vor `._`).
**Daten:** `gallery`-Feld in products.json = 2–3 Zusatz-URLs (ohne Hauptbild-Duplikat). products.json bleibt einzige Wahrheit (§A1).
**Bau:** gen_pages.py rendert bei vorhandenem gallery eine "Produktbilder"-Sektion (figure-Grid, lazy, onerror-remove) zwischen Specs und Stärken/Schwächen; Product-Schema `image` wird Array [img, ...gallery]. Regeneration NUR über `gen_pages.py --regen [slugs]` (Normalmodus baut nur detail-lose Produkte; --regen fasst NIE Review-Seiten an). Vor Galerie-Läufen: Drift-Test mit einem galerielosen Produkt (git diff muss leer bis kosmetisch sein).
**Alt-Texte:** Ohne Bild-Sichtung KEINE erfundenen Merkmale (§A5-Geist): "{Name}, Produktansicht N". Merkmals-Alts nach A4-Formel erst, wenn Bilder gesichtet werden (Review-Galerie-Paket).
**Vorlage:** /produkte/risoka-trigger/ · Gesetze: §A1, §A2, §A5, §C3.

---

## P-10 · Produkt-Video-Pattern [bewiesen 19.07.2026]
**Wann:** Amazon-Produktvideo auf Detail-/Review-Seiten (Block H3). Ehrlicher Rahmen: NUR wo Amazon ein Video hat (Stand 19.07.: 19/40).
**Beschaffung (produktgebunden, NIE global):** /dp/ASIN in Yasins Chrome → HTML per same-origin `fetch(location.href)` (DOM-Script-Scan unzuverlässig, Tag verschwindet nach Hydration) → ab `ImageBlockATF` den `'videos'`-Array balanced parsen, leer → Fallback ab `ImageBlockBTF`; ohne Slice-Limit. videos[0] (variant MAIN) = das Video des Produkts. Der globale DOM-Scan nach .mp4 ist VERBOTEN als Quelle (multi-brand-Widget mischt Fremdvideos ein — Beweis im Protokoll 2026-07-19-dev-galerie-groesser-video-recherche.md).
**mp4-Ableitung:** ImageBlock liefert HLS (`default.jobtemplate.hls.m3u8`, nativ unspielbar) → Sibling `default.jobtemplate.mp4.480.mp4` im selben VSE-Artefakt-Ordner (einzige mp4-Rendition). Poster = slateUrl.
**Validierung pro Treffer (Pflicht):** mp4-HEAD 200 video/mp4 · Poster-HEAD · Dauer-Match deklariert vs. mvhd-Box (±2 s) · projektweite URL-Eindeutigkeit · Poster-Kontaktbogen sichten.
**Daten:** `video`-Feld in products.json = {url, poster, duration "M:SS"}; nur belegte Treffer (§A5-Geist).
**Bau:** Sektion "Produktvideo" zwischen Galerie und Stärken/Schwächen: `<video controls preload="none" poster src title>` + Zeile "Video von der Amazon-Produktseite · Länge X:XX Min.". preload=none hält die Seite statisch (§A2), kein Consent-Thema. KEIN VideoObject-Schema (uploadDate nicht belegbar). CSS synchron style.css + gen_pages-<style>. GEN-Seiten via `gen_pages.py --regen`, Reviews per Script-Pass mit Assertions.
**Vorlage:** /produkte/risoka-trigger/ · Gesetze: §A1, §A2, §A5, §C3.

---

## P-11 · Daten-Fließtext-Pattern [bewiesen 30.09.2026]
**Wann:** Immer wenn Fließtext Zahlen aus products.json trägt (Preise, Sterne, Bewertungszahlen, Durchschnitte, Preisdifferenzen). Von Hand geschriebener Text mit Datenzahlen ist ein §A1-Verstoß auf Zeit: Der nächste preis-loop ändert die Quelle, die Prosa bleibt alt.
**Regel:** Solcher Text wird generiert, nie von Hand gepflegt. Jede Zahl geht durch einen Lookup auf products.json.
**Drei Pflicht-Mechanismen (alle rot/grün beweisen, nicht nur behaupten):**
1. **Idempotenz per Marker.** Generierter Block zwischen `<!-- X:START -->` / `<!-- X:END -->`; beim Lauf erst entfernen (inklusive nachgestelltem `\n`, sonst wächst die Datei pro Lauf um eine Leerzeile), dann neu einsetzen. Beweis: drei Läufe → identische Datei-Hashes.
2. **Drift-Gate im Generator.** Erlaubte Zahlenmenge aus der Datenquelle bilden (alle Preise, Sterne, Counts, Aggregate, Preisdifferenzen), Text dagegen prüfen, Abbruch bei ungedeckter Zahl. Vorher herausfiltern: Produktnamen mit Ziffern (Kishi V3, FunCooler 6) und Fremdgeräte-/Versionsbezeichnungen (iPhone 12, iOS 13). Beweis: erfundene Zahl einschmuggeln → Abbruch.
3. **verify-Invariante.** `verify.py` ruft den Generator mit `--check` und wird rot, sobald HTML und Datenquelle auseinanderlaufen. Beweis: Preis in products.json ändern → verify rot; zurück → grün. **Nachgezählt am 22.12.2026:** Drei Generatoren hatten den Prüfmodus, und kein Gate rief ihn auf (`gen_tablet_hub.py`, `gen_zubehoer_sections.py`, `gen_pins.py`); bei den ersten beiden endete `--check` zudem auch bei Abweichung mit 0. Dieselbe Lücke war am 04.10. bei `gen_preisfrage.py` geschlossen worden, als Einzelfall. Regel: Die Liste der Generatoren mit `--check` wird gegen die Aufrufe in `verify.py` gezählt, und der Prüfmodus endet bei Abweichung mit 1. Aufgefallen ist die Lücke an Gegenproben, die grün blieben (eine grüne Gegenprobe ist ein Befund); den dritten Generator fand erst der Prüfer.
**Quellenregel für Sachaussagen [Kernlehre 30.09.]:** products.json ist die Wahrheit für PRODUKTDATEN (Preise, Specs, ASINs, §A1) — NICHT für Sachaussagen über Kompatibilität, Bauform, Verbindung oder Nutzererfahrung. Die stehen in unseren eigenen Review- und Blog-Seiten. Vor jeder solchen Aussage die betroffene Produktseite lesen und zitieren; `worksOn` und `specs` allein reichen NICHT. Beleg: sechs falsche Aussagen am 30.09., alle aus products.json abgeleitet, alle von den eigenen Review-Seiten widerlegt (Kishi V3 kann iPad mini, G8 Plus ist Dual-Mode, X3 Pro hat kein iOS, 8BitDo-Verbindungsart strittig) [Nachtrag 22.12.2026: Zwei dieser vier Beispiele halten selbst nicht: Beim Kishi V3 widerspricht sich das Listing (Überschrift „Smartphones und iPad mini", in der Tabelle hängt das iPad am USB-C-Kabel), und unsere ASIN des G8 Plus hat nur USB-C. Auch die eigene Seite ist keine Quelle, siehe nächster Absatz.]. Widersprechen sich Datenkern und Seite: NICHTS behaupten, Aussage weglassen, Befund in STATUS, Screenshots anfordern (§A5).
**Die eigene Seite ist dabei Zwischenlager, nicht Quelle [21.12.2026].** Für Bauform, Maße und Verbindung zählt der Beleg unter `03-research/raw/amazon/`. Die S8-Produktseite beschrieb ein „Gamepad ohne Klemme", der Abzug zeigt ausziehbare Griffe; wer die Seite zitiert hätte, hätte den Fehler weitergetragen (der Universal-Hub hat genau das getan).
**Gate für eine Produkttatsache: Pflicht, Falsch, Nie [bewiesen 22.12.2026].** Vorlage ist `_MARS_FORM` in `verify.py`. Je Gerät: die ASIN, Muster, die auf der Seite stehen MÜSSEN (sonst bliebe eine Seite grün, die alles Belegte weglässt), Wörter der falschen Variante, die nur verneint vorkommen dürfen, und Wendungen, die selbst eine Verneinung sind („ohne Klemme") und an der Satzregel vorbeiliefen. Dazu mindestens eine Kontrolle mit einem richtigen Satz: Beim ersten Lauf meldete das Gate zwei Sätze, die nichts mit dem Gerät zu tun hatten, weil es nach „MGP-BT2." keine Satzgrenze sah.
**Ein Textabgleich liest keine Bilder [22.12.2026].** Titel und Aufzählungspunkte eines Listings sind nicht das ganze Listing: Vergleichstabellen, Kompatibilität und Grenzen stehen oft in A+-Grafiken. „Kommt im Text nicht vor" belegt nur das. Beleg: Der X5 Lite galt seit dem 30.09. als nicht tablet-tauglich, weil Titel und Bullets kein Tablet nennen; die Grafik auf Seite 3 des Abzugs nennt das iPad mini.
**Gate für erfundene Schwächen [22.12.2026].** Vorlage ist `_K1_FAKTEN` in `verify.py`. Zwei Hälften gehören zusammen: Das belegte Merkmal muss auf der eigenen Seite stehen, und seine Verneinung ist überall rot, wo der Satz das Modell nennt. Nur die erste Hälfte ließe das Duell daneben weiter das Gegenteil sagen, nur die zweite eine Seite grün, die zum Thema schweigt. Vor dem Einbau läuft das neue Gate einmal über den alten Stand: Findet es dort die bekannten Fehler nicht, prüft es nichts.
**Schema-Kopplung (§A4):** Wenn der Block FAQs erzeugt, das FAQPage-Schema aus dem FINALEN HTML neu rendern, nicht parallel pflegen. Assertion: Anzahl sichtbarer `<details>` == Anzahl Question-Objekte. Achtung: Jede falsche Aussage in einer FAQ steht damit doppelt, sichtbar und in den strukturierten Daten.
**Bestandstext der Zielseite gegenlesen [Kernlehre 30.09., zweiter Teil]:** Ein Generator, der in eine Seite mit vorhandenem Text einfügt, muss den Bestandstext zum selben Thema kennen und angleichen. Sonst entstehen Widersprüche INNERHALB einer Seite, und die sind schlimmer als ein einheitlicher Fehler: Das FAQPage-Schema wird aus dem sichtbaren HTML gerendert, zieht die alte Antwort also aktiv in die strukturierten Daten. Beleg: Nach der ersten Korrekturrunde sagte marken/razer im neuen Block "alle drei führen das iPad mini", in der Bestands-FAQ zwölf Zeilen tiefer "Nur der Kishi Ultra". Praktisch: Nach jedem Generatorlauf die Zielseite nach den Schlüsselbegriffen des neuen Textes durchsuchen (Tablet, Bluetooth, Plattformnamen) und jede Trefferstelle lesen.
**Korrigierte Formulierungen maschinell sperren.** Eine Korrektur an Bestandstext, den ein Generator anfasst, ist verlierbar: Am 30.09. hat ein `git checkout` auf dieselbe Datei eine Handkorrektur aus der Vorrunde überschrieben, und das fiel erst zwei Prüfrunden später auf. Widerlegte Formulierungen gehören deshalb als verbotene Strings mit Begründung in `verify.py` (dort Abschnitt 7), analog zu den CNAME- und Zombie-Invarianten.
**Unabhängiger Prüflauf ist Pflicht, nicht Kür — und er endet nicht nach einer Runde.** Das Drift-Gate prüft Zahlen, keine Sachaussagen. Am 30.09. hielt ich den Stand nach vier selbst gefundenen Fehlern für sauber; Runde 1 fand zwölf weitere, sechs nachweislich falsch. Runde 2 fand drei NEUE Fehler aus meinen eigenen Korrekturen, Runde 3 eine Regression. Erst prüfen lassen, bis der Prüfer freigibt, dann committen — nicht, bis man selbst zufrieden ist.
**Eigenkontrollen gegen den Wortlaut führen, nicht gegen die Erinnerung.** Ein grep auf "weder Bluetooth noch iOS" meldete null Treffer, im Text stand "weder Bluetooth noch iPhone".
**Neue CSS-Klassen:** gegen style.css prüfen, bevor sie live gehen — verify.py fängt ungestyltes Markup NICHT. Fehlt eine Klasse, kommt sie nach dem Muster der Vergleichsseiten in einen Seiten-`<style>`-Block (dort liegt auch `.vs-table`).
**Superlative:** nur mit explizitem Geltungsbereich im Satz ("der vier Marken mit eigenem Hub" statt "in unserem Sortiment"). Drei von vier abgefangenen Fehlern am 30.09. und der Fehler vom 29.09. waren Superlative mit unausgesprochenem Bezugsrahmen.
**Aussagen-Gate zusätzlich zum Drift-Gate [ergänzt 30.09.]:** Das Drift-Gate prüft, ob eine ZAHL belegt ist. Es fängt nicht, wenn eine VERGLEICHSAUSSAGE kippt, obwohl alle Zahlen darin korrekt sind. Genau das passierte am 30.09.: Nach dem Amazon-Abgleich stimmte "GameSir hat mehr Bewertungen als die drei anderen zusammen" nicht mehr (3.504 gegen 3.941), und zwei Produkte, die im Text über den Preis verglichen wurden, kosteten plötzlich dasselbe. Deshalb prüft der Generator jede Vergleichsrelation, die im Text behauptet wird, vor dem Rendern gegen die Daten und bricht ab, wenn eine nicht mehr trägt.
**Quellen-Wahrheit hat zwei Ebenen [30.09.]:** §A1 macht products.json zur Pflege-Wahrheit, nicht zur Wahrheitsfindung. Beim Abgleich mit Amazon lag zweimal products.json falsch, zweimal die Review-Seite, einmal beide. Bei Widerspruch entscheidet nur die Herstellerangabe, und zwar aus TITEL und FEATURE-BULLETS der Produktseite: Fremdempfehlungen und Varianten-Listings stehen im selben DOM und führen sonst zu falschen Bestätigungen. [Nachtrag 22.12.2026: Titel und Aufzählungspunkte werden zwischen Geschwistermodellen kopiert. Der Kishi V3 trägt „Sensa HD Haptics" im Titel und „4 frei belegbare Tasten" im Aufzählungspunkt, beides gehört zum Pro. Sagt die technische Tabelle desselben Listings etwas anderes, entscheidet eine zweite Herstellerquelle.]
**Gates haben eine Reichweite, und die ist kleiner als man denkt [30.09.]:** Drift- und Aussagen-Gate prüfen NUR den Bereich zwischen den Generator-Markern. Produktkarten, Bestands-FAQs, Schema-Werte und Hub-Zugehörigkeit liegen außerhalb; dort lagen elf von siebzehn Befunden. Deshalb gehört zusätzlich ein generisches §A1-Audit ins verify-Gate, das HTML repoweit gegen products.json hält (`sync_product_values.py --audit`: Karten mit allen Spec-Chips, Schema-Werte, Hub-Zugehörigkeit gegen worksOn). Eine generische Invariante schlägt jede Liste verbotener Strings, weil sie auch die Fehler fängt, die noch niemand gemacht hat.
**Karten-Scan beginnt am `<article>`, nicht am `data-product` [30.09., zweite Lehre]:** In 29 von 202 Karten sitzt `data-product` erst im Kauf-Button, also HINTER Claim und Preiszeile. Ein Scan ab dort überspringt genau die Felder, die gesynct werden sollen. Folge am 30.09.: 32 veraltete Claims und 23 falsche Preise blieben stehen, das Audit meldete trotzdem grün. Zweiter Blindfleck derselben Klasse: Karten mit einem Slug, den products.json nicht kennt (`backbone-one` statt `backbone-one-2`), wurden stumm übersprungen. Das Audit meldet verwaiste Slugs jetzt als Fehler.
**Sync-Werkzeuge ordnen über IDs zu, nie über Namen [30.09., teuer gelernt]:** `sync_kacheln` matchte über den Produktnamen und zerstörte vier redaktionelle Teaser, weil ein Label wie "G8 Galileo vs. Kishi V3" auf einen Produktnamen ENDET. Zuordnung gehört über den Slug (hier im href des umschließenden `<a>`), und die Ersetzung darf immer nur den Teil treffen, für den sie zuständig ist, nie `[^<]*` über die ganze Zelle. Zellen ohne den erwarteten Wert gar nicht anfassen. Nebenlehre: Mein Code-Kommentar behauptete, gegen Präfix-Kollisionen zu schützen (Kishi V3 in Kishi V3 Pro) — die echte Gefahr waren Suffixe. Ein Kommentar, der die falsche Gefahr benennt, ist schlimmer als keiner.
**Dieselbe Information kann unter mehreren Labels stehen [30.09.]:** Die Technik-Tabelle führt Bewertungen als `Bewertung` (13x) UND `Amazon-Bewertung` (31x). Der Sync kannte nur eine Variante, 28 Zellen blieben veraltet und erzeugten 25 §A4-Verstöße. Wer eine Renderstelle erfasst, prüft per grep, ob sie nur eine Schreibweise hat.
**Ein gekipptes Urteil ist keine Zahlenkorrektur [30.09.]:** Auf `vergleich/kishi-ultra-vs-g8-plus` hing die gesamte Argumentation am Preisvorsprung des G8 Plus, den es nach dem Vollabgleich nicht mehr gibt. Nur die Zahlen zu tauschen hätte eine Seite ergeben, die sich selbst widerspricht. Das Audit prüft jetzt, ob die winner-Markierung beim Preis noch zum günstigeren Produkt passt.
**Produktdaten haben SECHS Renderstellen, nicht eine [30.09., vollständige Liste]:** (1) die Produktkarte `<article class="pcard">`, (2) der Hero-Lead `<p class="lead">` der Detailseite, (3) das Product-Schema, (4) die "Technische Daten"-Tabelle, die Kaufbox und seit 23.12.2026 die Kaufleiste derselben Seite, (5) die Empfehlungskacheln `rc-price` / `cat-count` auf fremden Seiten, (6) die Vergleichstabellen `vs-table` unter /vergleich/. Dazu als siebte Klasse die generierten Meta-Descriptions und die FAQPage-`text`-Felder. Jede Stelle wurde einzeln entdeckt, nachdem das Gate für die vorherige grün meldete. Wer ein Sync- oder Audit-Werkzeug baut, geht diese Liste durch, bevor er es für fertig hält.
**Produkte über das Feld `name` identifizieren, nie über den Slug [30.09.]:** Die Slugs sind historisch gewachsen und irreführend. `ozkak-mini-portable` heißt "L1R1 Trigger-Aufsatz" (2 Auslöser), `ozkak-trigger-l1r1` heißt "Mobile Controller 4-Trigger" (4 Auslöser). Wer beim Texten dem Slug folgt, vertauscht die Produkte, und genau das ist passiert.
**Audit-Regexes gegen echtes Markup testen:** Zwei Lücken machten das Audit zunächst stumm — ein verschachteltes `<span>` im Preisfeld und ein `data-product`, das auf einer Seite erst im Kaufbutton steht. Ein Audit, das nichts findet, ist erst dann eine gute Nachricht, wenn es an einem künstlichen Fehler bewiesen wurde.
**Vor "welche Renderstellen gibt es?" kommt "wer schreibt sie?" [30.09., die teuerste Lehre des Tages]:** Sechs Renderstellen unter ein Gate zu bringen und die gemeinsame QUELLE zu übersehen, verlegt den Fehler nur eine Ebene tiefer. Der Prosa-Text der 29 Detailseiten gehört `scripts/gen_content.py`, und dort speist ein einziges Feld (`verdict`) fünf Ziele: meta/og/twitter description, Schema-`description`, sichtbare Einordnungs-Box. Die Nachbarfelder `desc`/`pros`/`cons`/`faqs` liefern Fließtext, Stärken/Schwächen und FAQPage. Eine Korrektur am HTML war deshalb kein Fix: Der nächste `--regen` hätte sie restlos zurückgedreht, und nichts hätte es gemeldet. **Wo ein Generator die Quelle ist, gehört das Gate an den Generator, nicht an die Seite.**
**Der Generator-Abgleich schlägt jede Regex auf generierten Text [30.09.]:** `verify.py` 6c vergleicht jede generierte Seite ZEICHENGLEICH mit `build()`. Eine einzige Invariante deckt damit alle fünf Ziele ab und fängt beide Fehlerrichtungen: veralteten Text in der Quelle (er erscheint nach dem Regen überall und fällt auf) und Handkorrekturen an der Datei (sie wären verlierbar). Voraussetzung: Der Generator-Lauf muss unter `if __name__ == '__main__'` stehen, damit verify `build()` importieren kann, ohne Dateien zu schreiben.
**Was sich rechnen lässt, wird gerechnet, nicht getextet [30.09.]:** Handgeschriebene §A6-Warnungen altern in BEIDE Richtungen. Vier Produkte unter 3,8 Sternen hatten gar keine Warnung, während der MGPXPRO noch "keine Kaufempfehlung" trug, obwohl er längst bei 4,3 stand. Der Warnkasten wird jetzt in `gen_pages.py` aus der Bewertung erzeugt, inklusive der besser bewerteten Alternative aus derselben Unterkategorie. Formuliere generierte Sätze ohne Artikel ("Besser bewertet: X mit 4,2 Sternen"), sonst kollidieren sie mit Plural-Produktnamen und Namen, die selbst Klammern tragen.
**Eine Befundliste ist ein Hinweis, kein Auftrag [30.09.]:** Zwei von 21 Prüfer-Befunden waren falsch. Einer kam mit fertigen Sollwerten für 16 Tabellenzellen — der Prüfer hatte den einfachen Mittelwert gerechnet, die Tabelle führt laut eigener Fußnote den gewichteten. Ungeprüft übernommen hätte ich 16 korrekte Werte durch falsche ersetzt. Umgekehrt zeigte der zweite falsche Befund auf eine echte Lücke. **Jeden Befund nachrechnen, auch den gut belegten, und einen widerlegten Befund trotzdem als Wegweiser lesen.** Was nachgerechnet wurde, gehört danach als Invariante ins Gate, damit es niemand ein zweites Mal von Hand prüfen muss.
**Ein Audit darf keinen Ordner pauschal überspringen [30.09.]:** `audit_prosa.py` nahm `produkte/` komplett aus, weil der Generator-Abgleich diese Seiten prüft. Zehn verwaiste Longtail-Seiten dort haben aber keinen products.json-Eintrag, werden also von keinem der beiden Gates erfasst — und trugen prompt zwei falsche Preise. Ausgenommen wird, was NACHWEISLICH woanders geprüft wird, Datei für Datei, nie per Ordner-Präfix.
**Fließtext-Werte prüfen über grammatische Anbindung, nicht über ein Zeichenfenster [30.09.]:** Ein 130-Zeichen-Fenster um den Produktnamen meldet "Kishi Ultra (63 €) gegen G8 Plus (76 €)" als Fehler, obwohl beide stimmen, und unterzählt gleichzeitig die echten Treffer. `audit_prosa.py` matcht deshalb nur anhängende Konstruktionen ("X (90 €)", "X für 90 Euro", "X kostet 90 €", "90 Euro (X)"), erlaubt eine kurze Lücke ohne Ziffern und ohne zweiten Produktnamen, und schließt Differenzen aus ("kostet 64 Euro mehr" nennt keinen Preis). Ergebnis: 10 von 10 echten Altwerten erkannt, 0 Fehlalarme.
**Tag-Bilanz gehört ins Gate [30.09.]:** Zwei Hub-Seiten schlossen ihren container-`<div>` nie. Der Browser holt das am `</section>` selbst nach, deshalb sah die Seite jahrelang richtig aus und keine Prüfung sprach an. Ein Zähler über `<div>` gegen `</div>` je Seite kostet nichts und hätte es vom ersten Tag an gefunden.
**Ein Gate, das eine Ebene beweist, beweist nicht die darunter [30.09., zweite Prüfrunde]:** `verify.py` 6c vergleicht Datei gegen Generator. Das klingt nach Vollständigkeit und ist es nicht: Es zeigt `Datei == Generator`, niemals `Generator == products.json`. Ein veralteter Wert in `gen_content.py` erzeugt nach dem Regen eine Seite, die zu ihrem Generator passt und trotzdem falsch ist — der Prüfer hat das mit drei Zeilen belegt, während alle Gates grün blieben. Geschlossen, indem das Fließtext-Audit auch die generierten Seiten liest: Erst damit hängt die Kette products.json → Generator → Datei. **Zu jedem Gate gehört der Satz, was es NICHT zeigt.**
**Ein Generator ist eine Datenquelle und veraltet wie jede andere [30.09.]:** Nach `gen_content.py` fand sich am selben Tag `assets/data/longtail.json` als zweite Quelle, die zehn Seiten speist und noch den Vor-Abgleich-Stand trug. Die HTML war von Hand nachgezogen, die Quelle nicht — ein Generatorlauf hätte alles zurückgeschrieben. Wer eine Generator-Quelle korrigiert, sucht sofort nach der zweiten. Für das Repo heißt das: `products.json`, `gen_content.py`, `longtail.json`, `llms.txt`.
**Zwei Wege, einen Wert zu prüfen, und beide werden gebraucht [30.09.]:** Namensverankert ("X kostet 90 €") ist präzise, aber blind, sobald der Name fehlt — auf der eigenen Produktseite steht er fast nie dabei ("Starker Allrounder für 46 €"). Seitenbezogen schließt die Lücke. Dabei gilt: Die enge Fassung ("der Wert muss zu einem Produkt DIESER Seite gehören") erzeugte 17 Fehlalarme durch Marken-Summen und Quervergleiche. Die weite Fassung fängt dieselbe Fehlerklasse ohne einen einzigen, weil **ein veralteter Wert typischerweise zu gar keinem Produkt gehört**: 125 Bewertungen, 2.835 Bewertungen, 4,5 Sterne, 39 € gibt es im Sortiment schlicht nicht.
**Eine Prüfung, die still überspringt, ist schlimmer als keine [30.09.]:** Die Vergleichsseiten-Prüfung löste ihre Produkte über `data-product` auf. Das steht auf Duell-Seiten nur beim Sieger, also übersprang sie genau die acht Seiten, für die sie gebaut war, und meldete grün. Jetzt löst sie über drei Quellen auf (data-product, verlinkte detail-URLs, Tabellenkopf), und "keine zwei Produkte auflösbar" ist selbst ein Fehler. Dieselbe Klasse wie der Kartenscan ab `data-product` und wie der pauschal übersprungene Ordner: **Jede `continue`-Zeile in einem Audit ist eine Behauptung und gehört begründet.**
**Regex-Lücken sind stumme Abschaltungen, keine Detailfehler [30.09.]:** Ein `\b` hinter `€` trifft nie, wenn ein Satzzeichen folgt — dieser eine Backslash hat die komplette Preisprüfung der Detailseiten deaktiviert, bei grünem Gesamtlauf. Weitere aus derselben Runde: `[A-ZÄÖÜ]` matcht "8BitDo" nicht (Ziffer am Anfang); ein verbotener Punkt in der Lücke macht "ca. 63 €" unerreichbar, ein erlaubter lässt die Prüfung über Satzgrenzen greifen (richtig ist: Punkt ja, aber nicht vor Leerraum und Großbuchstabe); Zahlen ab drei Stellen verfehlen "51 Bewertungen"; eine Sternform nur mit dem Wort "Sterne" verfehlt "4,5 von 5" und "4,2/5"; eine URL in der Lücke macht jede Markdown-Zeile unprüfbar. **Konsequenz: Jede Prüfung wird an einem ECHTEN Altwert rot bewiesen, pro Fehlerklasse einzeln, nie an einem ausgedachten.**
**Ein Filter gegen Fehlalarme ist ein Loch mit guter Absicht [30.09., dritte Prüfrunde]:** Mein Schwellen-Filter sollte "unter 50 €" ausnehmen. Weil `und` ohne Wortgrenze in der Alternation stand, traf er das Ende von "r-**und**" und nahm damit **jeden** Preis der Form "rund 40 €" aus: 101 Stellen im Repo, stumm, bei grünem Gesamtlauf. Wer eine Ausnahme einbaut, testet sie gegen die Fälle, die sie NICHT treffen soll, und zählt, wie viele Stellen sie im Repo schweigen lässt.
**Fehlalarmfreiheit ist die Überlebensbedingung eines Gates [30.09.]:** Sieben korrekte Formulierungen ließen das Audit rot werden — Skalenaussagen ("5,0 Sterne"), Anzahl-Schwellen ("weniger als 100 Bewertungen"), Näherungen, Marken-Summen, Fremdprodukte ("ein DualSense Edge kostet 200 €"), Versandkosten. Ein Gate, das bei richtigem Text anschlägt, wird beim ersten Mal umgangen und beim zweiten abgeschaltet. Deshalb gehört zu jeder Schärfung eine Gegenprobe mit korrekten Sätzen, und die Proben bleiben im Protokoll stehen.
**Eine widerlegte Aussage ist überall widerlegt [30.09.]:** Die VERBOTEN-Liste band jeden String an die Datei, in der er zuerst auffiel. Das hat vier Befunde überleben lassen: Der Ultimate 2C stand auf sechs weiteren Seiten als Bluetooth-Gamepad fürs iPhone, zwei davon in FAQPage-Schemas. Dieselbe Bindung hatte die Hall-Invariante, und sie prüfte zusätzlich die **Anwesenheit des richtigen** Werts an einer Stelle statt die **Abwesenheit des falschen** überall. Nach der Umstellung fand sie sofort zwei Stellen in `llms.txt`, die drei Prüfrunden übersehen hatten.
**Maschinenlesbare Werte driften unsichtbar [30.09.]:** `data-price` steuert die Sortierung "Preis aufsteigend" auf dem Controller-Hub. Vier von acht Werten waren veraltet, während die sichtbaren Preise daneben ausnahmslos stimmten — ein funktionaler Fehler, den keine Textprüfung sehen kann. Wo Daten doppelt stehen, einmal für Menschen und einmal für Code, gehört die Maschinenfassung genauso ins Gate.
**JSON-LD rekursiv lesen, nicht nur die oberste Ebene [30.09.]:** `if obj.get('@type') != 'Product': continue` steigt bei einem `@graph`-Block aus, weil der oben kein `@type` trägt. Folge: 38 von 42 Product-Schemas geprüft, genau die vier in `@graph` nicht — und das waren die vier meistbesuchten Reviews, mit frei manipulierbarem `ratingValue`, `reviewCount` und `offers/price`.
**Die Quellen dieses Repos, vollständig [Stand 30.09.]:** `assets/data/products.json` (Wahrheit), `scripts/gen_content.py` (Prosa der Detailseiten), `assets/data/longtail.json` (verwaiste Datenblätter), `scripts/gen_hubs.py` (Hub-FAQs, NICHT idempotent), `llms.txt` (GEO-Datei für KI-Crawler), dazu `data-price`-Attribute als Maschinenfassung. Jede wurde einzeln entdeckt, nachdem ein Gate für die vorherige grün meldete. Wer eine Quelle korrigiert, geht diese Liste durch.
**Eine Freigabeliste ist so gut wie ihre Enge [30.09., vierte Prüfrunde]:** "Der Wert muss zu irgendeinem Produkt gehören" klingt nach einer Prüfung und ist bei zwölf belegten Sternwerten (3,3 bis 4,6) fast keine — nur 3,4 und 4,5 wären aufgefallen. Der Bezugsrahmen gehört so eng gefasst, wie die Seite ihn hergibt: eigene Produktseite → das eigene Produkt, Vergleichsseite → die zwei verglichenen, Blogseite → das nächstgenannte, Sammelquelle (gen_content.py) → gar nicht, dort prüft die namensverankerte Runde. Marken-Aggregate und Skalenwerte bleiben überall erlaubt.
**Ein Tag darf den Bezug nicht brechen [30.09.]:** Die Lückenregel verbot `<` und `>`, um Satzgrenzen zu schützen. Damit hebelte **jeder fettgesetzte Preis** die Prüfung aus, und das ist die naheliegendste Redaktionsform. Tags werden positionserhaltend durch Leerzeichen ersetzt (Zeilenumbrüche bleiben, damit Zeilennummern stimmen). Dieselbe Änderung fängt vier weitere Klassen mit: Wert in einer Liste unter der Überschrift, Wert in der Nachbarzelle, Auszeichnung zwischen Name und Wert, durchgekoppelter Name.
**Eine widerlegte Aussage wandert in die Attribute [30.09.]:** Der Ultimate 2C als iPhone-Gerät war aus jedem Satz getilgt und stand weiter in `data-platform`, wo er den Live-Filter des Hubs steuerte. Wer eine Aussage aus dem Text entfernt, sucht sie in der Maschinenfassung: `data-platform`, `data-price`, `data-asin`, Suchindex-Keywords.
**Jede Schärfung braucht eine Gegenprobe in beide Richtungen [30.09.]:** Die Lücke von 85 auf 130 Zeichen zu weiten fing einen echten Fehler und erzeugte im selben Lauf einen Fehlalarm auf einer Markensumme. Ein Gate wird erst dann besser, wenn beide Zahlen stimmen: erkannte Fehlerklassen UND grün bleibende korrekte Sätze. Beide gehören ins Protokoll.
**Jede Ausnahme in einem Gate ist ein Verfallsdatum [30.09., fünfte Prüfrunde]:** `w in ALLE_PREISE` sollte Fehlalarme bei Fremdpreisen verhindern und hat einen echten Fehler **vier Prüfrunden lang** gedeckt: "Günstiger Preis (ca. 46 €)" auf der X2s-Seite war zulässig, weil 46 € der Preis der abxylute S8 ist. Wer eine Ausnahme einbaut, schreibt dazu, welchen Fehler sie durchlässt, und prüft, ob dieser Fehler im Bestand vorkommt. Fehlalarme lassen sich fast immer enger lösen — hier durch Aufnahme der Markengeschwister in den Seitenkontext.
**Synchronisieren ist nicht prüfen [30.09.]:** `data-platform` aus `worksOn` zu setzen brachte zwei Felder in Übereinstimmung, von denen eines falsch war — der Fehler wurde sauber ins Attribut propagiert. `worksOn` selbst war gegen nichts geprüft, obwohl `claim` und `specs` desselben Eintrags ihm widersprachen ("Kein iOS, kein Bluetooth" bei `worksOn: [… ios …]`). Ein Abgleich zwischen zwei Kopien ersetzt keine Prüfung gegen eine Quelle, und die Quelle eines handgepflegten Feldes sind die belegten Felder daneben.
**Ein Gate soll aussprechen, was es nicht kann [30.09.]:** `verify.py` 6c vergleicht 29 von 42 Detailseiten zeichengleich mit ihrem Generator. Die anderen 13 sind handgepflegt — und genau dort saß der Fehler, der vier Runden überlebt hat. Die Zahl steht jetzt im Gate und meldet sich, sobald sie sich ändert. Sonst liest sich Grün als Vollständigkeit.
**Eine Messung, die das Prüfobjekt verändert, misst das falsche [30.09.]:** Sieben Fehlalarm-Proben schlugen an, weil ich die Testsätze in eine GENERIERTE Seite geschrieben hatte. Das war kein Fehlalarm, sondern das Drift-Gate bei der Arbeit. Proben gehören auf Seiten, die der geprüfte Mechanismus auch im Alltag sieht.
**Code ist Content [30.09., sechste Prüfrunde]:** Sechs Runden lang habe ich HTML, JSON und Generatoren geprüft und das JavaScript übersehen, das den Footer in 109 Seiten schreibt. Dort stand "Wir empfehlen nur Controller mit 4★+" gegen die eigene Schwelle 3,8 bei elf Produkten darunter, plus eine 4,5-Sterne-Grafik ohne Datengrundlage — und der Affiliate-Tag `ygmedia-21`, der sich unbemerkt gegen einen fremden tauschen ließ. Die Frage "wer schreibt diese Stelle?" endet nicht bei den Dateien, die nach Inhalt aussehen. **Die sieben Quellen dieses Repos:** products.json · gen_content.py · longtail.json · gen_hubs.py · llms.txt · die `data-*`-Attribute · `assets/js/*.js`.
**"Erledigt" ist eine Behauptung wie jede andere [30.09.]:** Drei Reparaturen aus der Vorrunde saßen nur zur Hälfte, und ich hatte sie als geschlossen protokolliert: Ein gestrichener Freibrief lebte in der zweiten Funktion weiter, eine Kontexterweiterung gab 368 statt der nötigen 66 Werte frei, und zehn Seiten fielen aus der Prüfung, weil die Schleife über products.json lief. Nach dem Einbau wird gemessen, nicht angenommen: Wie viele Werte gibt eine Ausnahme frei? An wie vielen Stellen greift der Fix? Die Zahl gehört ins Protokoll.
**Ein Zähler ist eine Aussage [30.09.]:** `numberOfItems` sieht aus wie Metadaten und ist eine Behauptung über die Seite. Nach dem Entfernen einer Karte stimmten Liste, sichtbarer Zähler und Attribute — der Schema-Zähler nicht. Alles, was eine Zahl nennt, gehört nachgerechnet, auch was kein Mensch liest.
**Eine gezogene Lehre wirkt nicht rückwirkend [30.09., siebte Prüfrunde]:** "Repoweit prüfen, auf Abwesenheit des falschen statt Anwesenheit des richtigen" stand seit Runde 3 in diesem Katalog und war bei der Hall-Invariante umgesetzt. Beim Affiliate-Tag habe ich zwei Runden später wieder auf Anwesenheit in EINER Datei geprüft — der Tag steht an drei Stellen, zwei ließen sich unbemerkt umbiegen. Jede Lehre gehört bei jedem neuen Gate durchgegangen, nicht nur dort, wo sie entstanden ist.
**Was ein Werkzeug wegwirft, prüft es nie [30.09.]:** `maskiere_tags()` ersetzt Tags positionserhaltend durch Leerzeichen — samt Attributinhalt. Damit war der Text in `meta description`, `og:description`, `alt` und `title` für jede Prüfung unsichtbar, obwohl der eigene Docstring Meta-Descriptions als Prüfziel nennt. Bei jeder Normalisierung gehört die Frage dazu: Was fällt heraus, und prüft es jemand anders?
**Ein Synonym schaltet eine Invariante ab [30.09.]:** Die Hall-Invariante kannte "Hall-Effect", "Hall-Sticks" und "Drift-Schutz", nicht "driftfrei" — und genau so stand "ab 20 € mit driftfreien Sticks" live. Wer eine Invariante an Begriffen festmacht, sammelt die Schreibweisen per grep aus dem Bestand, statt sie zu erfinden.
**Eine Zahl im Protokoll ist eine Behauptung [30.09.]:** Ich hatte "66 zusätzliche Werte" dokumentiert, ohne zu messen (nachgerechnet 62), und die Regel dazu falsch beschrieben ("Varianten desselben Modells", tatsächlich Marke+Typ, wodurch fünf GameSir-Produktlinien wechselseitig als Varianten galten). Der Prüfer hat Lehre 19 auf meine eigene Zahl angewendet. Wer eine Messung nennt, hat sie gemacht.
**Ein Gate mit Einrückungsfehler meldet laut und schützt nicht [30.09., achte Prüfrunde]:** Die §A6-Schwellenprüfung stand versehentlich in der Tag-Schleife und gab denselben Fehler 141 Mal aus, einmal pro Datei. Fehlte die bewachte Datei, starb verify mit `NameError` statt zu melden, dass sie fehlt. Nach dem Einbau gehören zwei Blicke dazu: Wie oft erscheint eine Meldung bei EINEM Fehler, und was passiert, wenn die geprüfte Datei nicht existiert?
**Eine Invariante an Begriffen ist so gut wie ihre Wortliste, und die gehört gegrept [30.09.]:** Die Hall-Invariante kannte "Hall-Effect", "Hall-Sticks" und "Drift-Schutz". Im Bestand stehen dreizehn Schreibweisen, darunter "Hall-Effekt" mit k (19×), großgeschriebenes "Driftfreie" (48×, die Regex war case-sensitiv) und "Hall-Sensorik" (17×). Dazu prüfte sie nur Beträge in Fünferschritten. Wer eine Begriffsliste aus dem Kopf schreibt, deckt ab, woran er denkt, nicht was im Repo steht.
**Eine korrigierte Zahl macht den Satz daneben nicht wahr [30.09.]:** "100+ Controller getestet" war der Anlass; "wir messen die Latenz für jeden Controller" stand zwei Zeilen weiter und blieb. Im ganzen Repo stehen vier Millisekunden-Werte, keiner auf einer Produktseite. Wer eine unbelegte Behauptung findet, liest den Absatz zu Ende — unbelegte Mess-Claims sind auf einer deutschen Affiliate-Seite die rechtlich heikelste Textsorte.
**Der `__main__`-Guard ist eine Prüfbarkeits-Voraussetzung [30.09.]:** `gen_longtail.py` führte seinen Lauf auf Modulebene aus, ein Import schrieb also Dateien. Damit war ein `Datei == Generator`-Vergleich für seine zehn Seiten unmöglich. `gen_pages.py` begründet seinen Guard ausdrücklich — die Lehre war nicht auf das Schwestermodul übertragen. Jeder Generator bekommt Guard plus `generierte_seiten()`, sonst ist er nicht prüfbar.
**Die Aussagen über die Daten sind selbst Daten [30.09., neunte Prüfrunde]:** Acht Runden Wertprüfung, und daneben stand "Preise wöchentlich geprüft" bei zehn Wochen Abstand, "Über 100 Geräte getestet" bei 13 Tests und fünf verschiedene Datenstände gleichzeitig live. Was eine Seite über ihren eigenen Prozess behauptet — Prüffrequenz, Testverfahren, Datenstand, Stichprobengröße — gehört genauso ins Gate wie der Preis. Der Datenstand hat jetzt eine Konstante in verify.py und eine Invariante über alle Stellen; Frequenz-Zusagen werden rot, solange der Verlauf sie nicht hergibt.
**"Per grep gesammelt" ist erst wahr, wenn das Muster offen war [30.09.]:** In Runde 8 hatte ich notiert, die Hall-Schreibweisen seien aus dem Bestand gegrept. Gegrept hatte ich nach den Begriffen, die ich schon kannte — `Hall-Sticks` mit 98 Vorkommen war nicht dabei. Ein Suchmuster, das die Antwort vorwegnimmt, bestätigt nur die eigene Liste. Richtig ist das offene Muster (`Hall[- ]?\w+`), dann die Trefferliste lesen.
**Was der Generator trennt, trennen die vorgerenderten Seiten nicht automatisch [30.09.]:** products.json hielt zwei Trigger-Grips seit Runde 4 auseinander; acht Stellen in drei vorgerenderten Dateien trugen weiter denselben Namen, eine davon im ItemList-Schema. Auf hydratisierten Seiten entsteht daraus ein §A2-Widerspruch: ohne JS der alte Name, mit JS der neue. Nach jeder Umbenennung in products.json gehört ein repoweiter grep auf den ALTEN Namen.
**Manche Aussagen kann nur der Betreiber verantworten [30.09.]:** `/redaktion/` beschreibt ein Testverfahren (Wochen im Alltag, gemessene Latenz, benannte Geräte). Ob es stattfindet, steht in keinem Repo. Hier ist weder Löschen noch Stehenlassen die Aufgabe des Machers: Der Punkt gehört in STATUS unter "Braucht Yasin", mit der Konsequenz in beide Richtungen.
**Ein Bild ist eine Behauptung, und kein Skript kann sie lesen [30.09., zehnte Prüfrunde]:** Neun Runden Textprüfung haben nicht bemerkt, dass das Hero-Bild des Testsieger-Reviews ein ASUS-ROG-Werbebild zeigt — ROG-Logo auf dem Display, "FOR THOSE WHO DARE", ROG-Mauspad — und das unter der Überschrift "Echte Fotos statt Pressebilder". `alt`-Text und Bildunterschrift sind Aussagen über den Bildinhalt; sie werden geprüft, indem man das Bild ansieht. Das gehört in jede Runde, in der Bilder dazukommen.
**Die gefährlichsten Aussagen stehen, wo sie niemand für Inhalt hält [30.09.]:** Footer, Badge, Bildunterschrift, `numberOfItems`, `lastmod`, `dateModified`. "Offizieller Amazon-Partner" stand in einer JavaScript-Zeile und damit auf 109 Seiten — eine Bezeichnung, die die PartnerNet-Bedingungen untersagen.
**Pflichtangaben gehören ins HTML, nicht in ein Skript [30.09.]:** Impressum, Datenschutz und Affiliate-Hinweis wurden per JS injiziert; statisch trug sie fast keine Seite. Ohne JS existieren sie dann nicht, und das ist keine Stilfrage, sondern eine fehlende Pflichtangabe (§A2 + §C2). Der No-JS-Check prüft jetzt alle drei pro Seite.
**Eine Korrektur wirkt erst, wenn sie ankommt [30.09.]:** `main.js` wurde ohne Versionsparameter eingebunden. Wiederkehrende Besucher hätten die korrigierten Rechtstexte erst nach Cache-Ablauf gesehen. Der Parameter ist jetzt der Inhalts-Hash, `scripts/bump_asset_version.py` zieht ihn nach, verify prüft ihn. Aufgefallen ist das nur in der Browser-Gegenprobe — ein Grund, sie auch dann zu machen, wenn die Dateien nachweislich stimmen.
**Ein Bild ist eine Behauptung, und kein Skript kann sie lesen [30.09.]:** Elf Prüfrunden Textarbeit haben nicht bemerkt, dass unser Testsieger-Foto ein Konkurrenzprodukt zeigt und zwei Hero-Bilder Herstellerwerbung mit eingebrannter Werbezeile sind. **Amazon-Galeriebilder sind gemischt:** A+-Marketingbanner liegen in derselben Galerie wie echte Produktfotos und sind über die URL nicht unterscheidbar. Nur das Hauptbild ist verlässlich werbefrei, weil Amazon weißen Hintergrund ohne Text vorschreibt. Wer ein Galeriebild redaktionell einsetzt, lädt es herunter und sieht es an. Was ein `alt` behauptet ("im Detail", "in den Händen", "vs."), muss im Bild zu sehen sein.
**Maße sind Behauptungen über eine Datei [30.09.]:** `width`/`height` sagen, wie ein Bild geformt ist. Wechselt die Quelle, bleibt die Angabe stehen und wird falsch, genau wie ein Preis im Fließtext. Am 30.09. trugen alle vier Amazon-Bilder mit Maßangabe die Maße früherer lokaler Pressebilder. Maße werden gemessen (`scripts/mess_bilder.py`) und in `assets/data/bildmasse.json` belegt; das Gate prüft das VERHÄLTNIS, nicht die Pixelzahl, weil ein 112x112-Retina-Asset bewusst mit 56x56 im Markup stehen darf.
**Wenn ein neues Gate sofort viele Treffer meldet, ist erst die Regel verdächtig [30.09.]:** Der Reflex ist eine Ausnahme. Richtig ist nachzusehen, was die Treffer gemeinsam haben, und die Regel auf das zu schärfen, was sie eigentlich meint. Vierzehn Meldungen an einem korrekt ausgezeichneten Avatar hießen nicht "Ausnahme nötig", sondern "die Regel meint das Seitenverhältnis".
**Eine Aussage, die auf jeder Seite steht, prüft nichts mehr [30.09.]:** Sobald der Datenstand statisch im Header steht, kann ein seitenbezogenes Gate nur noch für alle oder für keine Seite feuern. Chrome (Header, Footer) gehört vor einer seitenbezogenen Prüfung entfernt. Ein Gate, das immer oder nie anschlägt, ist keins.
**Ein Widerspruch zur eigenen Quelle ist schwerer zu sehen als ein falscher Wert [30.09.]:** "Bessere Sticks" verletzt keinen Wert in products.json, sondern die eigene Vergleichstabelle zwei Absätze tiefer und den eigenen Ratgeberartikel ("Auf dem Datenblatt gewinnt TMR"). Kein Datenabgleich findet so etwas. Vor jeder wertenden Aussage über zwei Produkte: die eigene Tabelle auf derselben Seite lesen UND den eigenen Artikel zum Thema.

**Idempotenz hat zwei Seiten, und die zweite fehlt fast immer [30.09.]:** Ein zweiter Generatorlauf darf nichts anhaengen UND muss eine Quellaenderung ankommen lassen. `gen_hubs.py` verletzte beides gleichzeitig: SEO-Text und Schemas wuchsen mit jedem Lauf, waehrend das Karten-Muster ein LEERES Grid verlangte und die Karten deshalb nie aktualisierte. Von aussen sah der zweite Fehler wie Idempotenz aus. Beweis gehoert deshalb doppelt gefuehrt: drei Laeufe hash-identisch, UND eine Testaenderung an products.json kommt in der Datei an.
**Ein Gate, das zaehlt, prueft nicht [30.09.]:** `verify.py` gab in jeder Ausgabe die Zahl der JSON-LD-Bloecke aus und blieb bei sechs statt drei gruen. Eine Zahl im Report ist keine Invariante. Umgekehrt gilt: Aendert sich eine ausgegebene Kennzahl ohne erklaerbaren Grund, ist das ein Befund und keine Randnotiz.
**Eine Bindung kann auch ein Link sein [30.09.]:** Preis-Audits ordneten ueber Namen und Aliase zu und uebersahen die verlaesslichste Zuordnung im Markup: `href="/produkte/<slug>/"` sagt maschinenlesbar, um welches Produkt es geht. Drei falsche Preise standen direkt hinter solchen Links, alle Gates gruen. Beim Abschneiden des Pruefbereichs an MARKEN abschneiden, nicht an Produktnamen: im Fliesstext steht "EasySMX M15", in products.json heisst das Produkt "M15 Controller (Mecha)".
**Umetikettieren ist keine Reparatur [30.09.]:** Ein falscher Alt-Text war das Symptom, das Werbebanner dahinter die Ursache. Text korrigiert, Bild stehen gelassen — die Behauptung war verschoben, nicht entfernt, und lief weiter im Product-Schema, das Google als Produktbild liest. In die VERBOTEN-Liste gehoert die Ursache (die Bild-ID), nicht nur der Wortlaut.
**Wer eine Aussage ins Chrome verschiebt, verschiebt auch ihren Geltungsbereich [30.09.]:** "42 Modelle im Sortiment" stand vor dem statischen Header an einer Laufzeitstelle, danach an 112. Das Gate prueft weiter genau eine, wenn man es nicht mitzieht — und `re.search` prueft ohnehin nur das erste Vorkommen je Datei.
**Ein Gate soll schreiben, was es nicht kann [30.09.]:** Das "ab N €"-Gate kennt die gemeinte Menge nicht (Sortiment? Kategorie? Marke?) und prueft deshalb nur, dass die Zahl ueberhaupt ein Preis ist, den wir fuehren. Steht das nicht im Kommentar, liest der naechste Durchgang Gruen als "Untergrenzen sind geprueft" und hoert dort auf zu suchen.

**Wer den Pruefer aendert, muss den Schreiber mitaendern [30.09.]:** Audit und Sync sind zwei Seiten derselben Regel. Die Vergleichsseite auf `esc()` umzustellen und die Schreibseite zu vergessen ergab nicht nur Rot, sondern einen Wert, der sich bei jedem Lauf vervielfachte (`&lt;10mm&lt;10mm...`). Wer eine Normalisierung einfuehrt, sucht per grep JEDE Stelle, die denselben Wert liest oder schreibt.
**Ein Gate, das seinen Kontext mitkonsumiert, ueberspringt Treffer [30.09.]:** `finditer` setzt hinter dem Match auf. Steht der gepruefte Kontext IM Match (`</a>(.{0,200})`), verschluckt jeder Treffer den naechsten. Kontext gehoert in einen Lookahead. Der Unterschied waren 22 gegen 232 geprueften Stellen — und beide Male meldete das Gate gruen. Gegenprobe beim Bau: Zaehl die Treffer und vergleich sie mit einem unabhaengigen grep.
**Ein Fenster in Zeichen ist kein Kontext [30.09.]:** 200 Zeichen hinter einem Link reichten in den naechsten Abschnitt und meldeten die dortige, korrekte Preistabelle als Abweichung. Kontext endet an Blockgrenzen (`</p>`, `</div>`, `<h2>`, `<table>`), nicht nach einer Zeichenzahl.
**Eine Sperrliste schliesst keine Klasse [30.09.]:** Drei verbotene Bild-IDs, waehrend 116 Galeriebilder derselben Sorte weiterliefen. Wo die Einzelfaelle nicht pruefbar sind, braucht es eine strukturelle Grenze. Hier: nur das Amazon-Hauptbild in `Product.image`, weil dessen Werbefreiheit von Amazon erzwungen wird (weisser Hintergrund ohne Text). Galeriebilder sind ueber die URL nicht von Werbebannern zu unterscheiden.
**Ein Datenfeld, das nirgends geprueft wird, ist eine Datenquelle [30.09.]:** `platformLabel` kam in keinem der drei Pruefskripte vor und steuerte trotzdem ueber `ALT_PLATFORM` den Alt-Text jedes Produktbildes. "Welche Felder liest der Generator?" und "welche Felder pruefen wir?" sind zwei verschiedene Listen, und die zweite war kuerzer.
**`git checkout` ist bei ungecommittetem Stand ein Loeschbefehl [30.09., zweimal verloren]:** Eine Rot-Probe zurueckzusetzen hat die komplette Ueberarbeitung einer Vergleichsseite vernichtet. Rot-Proben werden ueber eine Scratchpad-Kopie zurueckgesetzt (`cp datei $SCRATCH/x.bak` … `cp $SCRATCH/x.bak datei`), nie ueber git.

**Eine Freigabeliste ist kein Gate [30.09., dreimal an einem Tag gebaut]:** "Ist der Wert in der Menge aller erlaubten Werte?" beantwortet nie "gehoert dieser Wert HIERHIN?". `ALLE_PREISE` deckte vier Runden lang einen falschen Preis, die repoweite Sternwert-Freigabe machte einen falschen Sternwert unsichtbar, die Hauptbild-Liste liess das ASUS-Bild als GameSir-Testsieger durch. Erkennbar an der Formulierung: `x in ALLE_…` statt `x == das_erwartete`. Die Bindung liegt fast immer bereit (Slug im href, `data-asin` auf der Seite, `name` im Schema). Laesst sich das Objekt nicht aufloesen, ist DAS der Fehler und kein Grund, auf die Liste zurueckzufallen.
**Meldungstext und Bedingung gegeneinander lesen [30.09.]:** "Dort gehoert nur das Amazon-Hauptbild hin" beschrieb die richtige Regel, waehrend daneben die schwaechere stand. Wer eine Fehlermeldung schreibt, die mehr verspricht als der Code prueft, hat den naechsten Befund bereits formuliert.
**Zwei Regexe, die dasselbe beschreiben, laufen auseinander [30.09., zweimal an einem Tag]:** Erst beim Escaping, dann bei der Reichweite — beide Male war das Ergebnis "Audit gruen, Schreiber loescht still". Nicht zwei Muster pflegen, sondern eines in einer Konstante, die beide Seiten benutzen (`CHIP_REST`).

**Nie an das binden, was der Prueffgegenstand ueber sich behauptet [01.10.]:** Der Schema-`name` ist Teil dessen, was geprueft werden soll. Ihn als Schluessel zu benutzen heisst, die Behauptung gegen sich selbst zu halten — wer `name` und `image` gemeinsam auf ein fremdes Produkt stellt, kommt durch. Identitaet kommt von aussen: aus dem Pfad, aus `data-asin`, aus dem Dateinamen. Gleiche Familie wie die Freigabeliste, nur subtiler.
**Ein Reparaturwerkzeug, das Markup per Regex ueberspringt, macht die Fehler des Parsers nach [01.10.]:** `<10mm</span>` als ein Tag gelesen und das schliessende Tag geloescht — genau das, was auch der Browser tut. Wer einen Bereich erfassen will, macht ihn an seiner EIGENEN Grenze fest (`</span>` des Chips), nicht an dem, was darin stehen koennte.
**Einen Befund teilweise zu schliessen heisst, ihn offen zu lassen [01.10.]:** Die Befundbeschreibung nannte og:image und twitter:image beim Namen; gebaut wurde ein Gate fuer den Schema-Zweig. Jede in einem Befund genannte Stelle wird einzeln abgehakt.
**Die Reparaturanweisung ist Teil des Gates [01.10.]:** Sie nannte fuer 10 von 39 Seiten einen Befehl, der "0 regeneriert" ausgibt. Eine Anweisung, die ins Leere zeigt, ist schlimmer als keine: Man fuehrt sie aus und haelt die Sache fuer erledigt. Beim Bauen eines Gates die genannte Reparatur einmal selbst ausfuehren.
**Teststaende in Dateikopien mit Manifest [01.10.]:** Als die externe Platte mitten im Pruefflauf verschwand, war ein vor der ersten Aenderung angelegtes Backup (Kopien + SHA-256-Manifest) der einzige Grund, warum nichts verloren ging. Nie `git checkout`, nie "ich merk mir, was ich geaendert habe".

**Wer JSON greppt statt zu parsen, baut eine Abschaltung ein [01.10.]:** `if '"@type": "Product"' not in html` liess sich mit einem Leerzeichen aushebeln und machte damit das ganze Gate still. Die Versuchung ist der "schnelle Vorfilter" — und genau der entscheidet dann alles. Im selben File lag ein Gate, das korrekt parste.
**Reihenfolge von Bedingungen ist Geltungsbereich [01.10.]:** Eine Identitaetspruefung hinter `if not _bilder: continue` gilt nur fuer Seiten mit Bild. Das waren 41 von 42, und genau deshalb fiel die Luecke nicht auf. Eine Pruefung, die 97 Prozent abdeckt, fuehlt sich an wie eine, die wirkt.
**Ein Fix kann eine Pruefung verengen, ohne dass es auffaellt [01.10.]:** Das neue `CHIP_REST` fand zwei Faelle nicht mehr, die das alte meldete. Beim Ersetzen eines Musters gehoert der Direktvergleich dazu: Was fand das alte, was findet das neue? Ein Muster, das nur die bekannten Faelle besser loest, kann unbekannte verlieren.
**Wenn Kommentar und Code sich widersprechen, miss nach [01.10.]:** Das Rohes-`<`-Gate war gegenueber seiner eigenen Begruendung invertiert — es fing die harmlose Klasse und liess die schaedliche durch. Zwei Zeilen `html.parser` haetten das beim Schreiben gezeigt. Wo eine Behauptung ueber Browserverhalten im Kommentar steht, gehoert sie einmal gemessen.
**Ein mehrzeiliges Textfragment ist kein eindeutiger Anker [01.10.]:** Ein skriptgesteuertes Ersetzen hat in einer 1246-Zeilen-Datei einen fremden Block getroffen und ueberschrieben (das ItemList-Gate). Vor jedem Ersetzen zaehlen, wie oft das Fragment vorkommt, oder die Stelle lesen und gezielt editieren.

**Eine Regel, die eine Liste braucht, ist meist die falsche Regel [01.10.]:** Die Elementnamen-Liste im `<`-Gate war in beide Richtungen falsch (liess `<b 200 Gramm` durch, meldete `<abbr>` als Fehler) und haette nie vollstaendig werden koennen. Die strukturelle Formulierung — zwischen tag-eroeffnendem `<` und dem naechsten `<` muss ein `>` stehen — ist kuerzer, braucht keine Pflege und kennt auch Elemente, die wir nie benutzt haben. Wenn ein Gate eine Aufzaehlung erfordert, erst fragen, welche EIGENSCHAFT eigentlich gemeint ist.
**Ein aufgeschriebenes Pattern schuetzt nicht vor dem Fehler, den es beschreibt [01.10.]:** Die Freigabeliste entstand am selben Tag wie die Warnung davor. Der Katalog hilft beim PRUEFEN, nicht beim Schreiben — das Gegenlesen des eigenen Neubaus gegen diesen Katalog ist ein eigener Arbeitsschritt, kein Nebeneffekt.
**Eine Vorbedingung, die der Prueffling selbst stellt, ist keine [01.10.]:** `if not hat_schema(): continue` heisst woertlich: Wer das Schema entfernt, schaltet die Pruefung ab. Vorbedingungen gehoeren an externe Identitaeten (Pfad, Datenkern), und das FEHLEN des Geprueften ist selbst ein Befund.
**Ein neues Gate wird gegen den Bestand gemessen, bevor es als fertig gilt [01.10.]:** Das Verwaisten-Gate meldete beim ersten Lauf zehn Seiten falsch, weil meine Bekannt-Menge nur einen der zwei Generatoren kannte. Zehn Fehlalarme sind die Antwort auf eine Frage, die man vorher haette stellen muessen.

**Ein Gate muss in seinem eigenen Anlassfall funktionieren [01.10.]:** Das Verwaisten-Gate stuerzte genau dann ab, wenn ein Produkt entfernt wird — dem einzigen Fall, fuer den es existiert. Beim Bauen gehoert der Anlassfall durchgespielt, nicht nur ein kuenstlicher Ersatz.
**Ein breites `except` um viele Pruefungen ist eine Abschaltung mit Alibi [01.10.]:** Es meldet etwas und verschweigt, was dadurch nicht gelaufen ist. Ein KeyError hat so 40 Pruefungen unsichtbar gemacht. Entweder der Geltungsbereich wird klein genug, dass der Ausfall offensichtlich ist, oder die Meldung zaehlt auf, was sie mitgerissen hat.
**Ein Generator, der an einem Datenfehler abbricht, nimmt jede Pruefung mit, die hinter ihm steht [01.10.]:** Datenfehler gehoeren gemeldet, nicht geworfen. Das Melden ist Aufgabe des Gates, das Weiterlaufen Aufgabe des Generators.
**Eindeutigkeit prueft man fuer jedes Feld, das als Schluessel benutzt wird [01.10.]:** `detail` wurde zur Identitaet befoerdert, ohne die Pruefung mitzunehmen, die `slug` und `asin` laengst hatten. Wer ein Feld zum Schluessel macht, erbt dessen Pflichten.
**Ein Stellvertreter ist leichter zu greifen als die Sache — und darum die haeufigste Gate-Luecke [01.10., vierte Auflage]:** Freigabeliste statt Bindung (R14), Schema-Name statt Seitenidentitaet (R15), String-Grep statt Parsen (R16), `detail`-Feld statt Generator-Ausgabe (R18). Immer war der Proxy bequemer und immer liess er sich verschieben. Die Frage beim Bauen: Pruefe ich die Sache oder etwas, das ueblicherweise mit ihr zusammenfaellt?

**Vorlage:** `scripts/gen_brand_sections.py` → marken/{razer,gamesir,8bitdo,backbone}/ · Sync über `scripts/sync_product_values.py` · Fließtext über `scripts/audit_prosa.py` · Generator-Abgleich in `verify.py` 6c · Gesetze: §A1, §A4, §A5, §A6.

---

## P-12 · Statisches-Chrome-Pattern [bewiesen 30.09.2026]
**Wann:** Immer wenn Kopf-, Fuß- oder Navigationsbereiche per JavaScript in ein leeres Element gerendert werden.
**Befund, der das Pattern erzwungen hat:** `<header id="site-header">` und `<footer id="site-footer">` waren auf allen 109 Seiten leer. Ohne JavaScript existierten damit weder Impressum und Datenschutz (§C2, Pflichtangaben) noch die zehn wichtigsten internen Links der Domain (§A2, §B). Beides fiel erst in getrennten Prüfrunden auf, obwohl es dieselbe Bauart ist.
**Regel:** Chrome wird statisch ins HTML geschrieben; JavaScript ersetzt es beim Laden durch die interaktive Fassung (Suchfeld, aktiver Zustand, Icons). Das statische Markup ist der Unterbau, nicht ein zweiter Pflegeort.
**Drei Pflicht-Mechanismen:**
1. **Eine Quelle.** Das Script liest die Linkliste aus dem `nav`-Array in `main.js` und leitet das Markup daraus ab (`scripts/sync_header.py`). Zwei gepflegte Listen wären genau der Fehler, gegen den §A1 gebaut ist.
2. **Generatoren mitziehen.** `gen_pages.py`, `gen_longtail.py` und `gen_hubs.py` tragen das Element als Literal; wird es dort nicht nachgezogen, leert der nächste Generatorlauf alle generierten Seiten wieder. Beweis: Generatoren laufen lassen, danach verify.
3. **Gate gegen beide Fehlerrichtungen.** Leeres Element → rot. Link in `main.js`, der statisch fehlt → rot. Beweis am 30.09.: Header geleert → 1 Fehler; Link in main.js ergänzt ohne Sync → 109 Fehler. **Grenze, gefunden am 21.12.2026:** Das galt nur für Einträge, die `sync_header.py` lesen konnte. Ein nav-Eintrag in doppelten Anführungszeichen wurde still übergangen (mit JavaScript in der Kopfzeile, statisch nicht, alle Gates grün), ein auskommentierter wurde mitgenommen (statisch in jeder Seite, mit JavaScript nicht). **Ein Leser, der überspringt, was er nicht versteht, macht aus jedem Tippfehler eine stille Lücke.** Den Leser strenger zu machen, half nicht: Auch mit 150 Zeilen Regeln fand der Prüflauf vier Wege, auf denen beides auseinanderlief (Kopie der Funktion im Blockkommentar, `\/` im Ziel, Markup im Text, ein Vergleich mit `<` in der Vorlage). Seit 22.12.2026 liest das Script wieder einfach, und ob es richtig gelesen hat, entscheidet der Vergleich mit dem **ausgeführten** `main.js` (`scripts/kopf_fuss_probe.js`, node). **Das Ergebnis messen, nicht aus der Quelle beweisen:** Ein Gate, das einen Vertrag zwischen zwei Fassungen prüft, führt beide aus und vergleicht, was herauskommt. Dieselbe Lehre steht seit dem 04.10. im Kopf von `finder_probe.js`. **Und die Probe muss kein Browser werden:** Zwei Prüfläufe lang fand sich immer noch ein Weg, den sie nicht nachstellte. Billiger ist eine Regel an der Quelle: `main.js` fasst Kopf und Fuss nur an den Zeilen an, die in `_ANFASSER` (`verify.py`) stehen, jede weitere ist rot.
4. **„Nicht leer" ist nicht „vollständig" (ergänzt 21.12.2026).** Das Gate vom 30.09. fragte, ob `<footer>` leer ist. Es war nicht leer: Affiliate-Hinweis und Rechtszeile standen drin, die vier Link-Spalten nicht. Seit dem 07.07.2026 gab es die Fuss-Links nur mit JavaScript, fünfeinhalb Monate, die letzten knapp drei unter einem grünen Gate. Regel: Die statische Fassung wird aus der GANZEN Vorlage abgeleitet, und was bewusst nur mit JavaScript existiert, wird einzeln benannt und gezählt (im Fuss heute genau eine Zeile: „Cookie-Einstellungen"; in der Kopfzeile der Blog-Knopf, das Suchfeld, die Bildmarke, die Symbole der Vertrauenszeile und die Markierung der aktiven Seite, weil `sync_header.py` dort eine eigene Vorlage neben `buildHeader()` trägt). Dazu gehört die Gegenseite: Ein Zähler für Verlinkung darf keine JS-Dateien lesen. Beweis: Link nur in `main.js` ergibt 1 Waisen-Fehler; vorher grün.
5. **Ziele prüfen, nicht nur Existenz (ergänzt 21.12.2026).** Ein Chrome-Link steht auf jeder Seite. Zeigt er auf eine Weiterleitung oder eine `noindex`-Seite, ist das kein toter Link und fällt in §B5 nicht auf. Eigenes Gate für die Ziele in Kopf- und Fusszeile; die erste Probe (Stub `/marken/ipega/` im Fuss) lief grün durch und hat das Gate erst erzwungen. **Gelesen wird mit einem HTML-Parser, nicht mit einem Regex,** dazu die Gegenzählung: gelesene Links gegen `<a>`-Tags im Markup. **Die Regel ist positiv:** Vier Schreibweisen sind erlaubt, verglichen wird der Wert, wie er im Attribut steht. Drei Fassungen lang war es anders herum. Die erste kannte eine Schreibweise des Tags, die zweite wollte jede kennen, die dritte rechnete die Adresse erst um und prüfte dann (Port, `http`, `www` und unsichtbare Zeichen im Host liefen durch). Jeder Prüflauf fand eine Form, die das Gate nicht kannte. Ein Gate, das falsche Formen aufzählt, verliert gegen die nächste unbekannte; eines, das die richtige verlangt, muss die falschen nicht kennen. **Und: Eine Aussage über ein Gate nennt ihre Proben und ihre Grenzen.** „Egal" ist keine Messung.
6. **Beide Fassungen sind gleich hoch (ergänzt 22.12.2026).** JavaScript ersetzt das Chrome beim Laden. Ist die neue Fassung höher, springt jede Seite. Die Höhe kommt deshalb aus einer festen Angabe im CSS (`--strip-h`, `--head-h`), nicht aus dem Inhalt: Der Inhalt ist in beiden Fassungen verschieden (Bildmarke, Suchfeld). Gemessen: statisch 141 px, nach dem Laden 171 px, auf dem Handy 189 und 246 px.
**Nebenwirkung einplanen:** Was ins Chrome wandert, steht danach auf JEDER Seite und kann seitenbezogene Gates unbrauchbar machen (hier: der Datenstand im Trust-Strip gegen das Sitemap-`lastmod`-Gate). Solche Gates entfernen Header und Footer vor der Prüfung.
**Cache-Kopplung:** Chrome trägt rechtlich relevante Texte. Jedes nachgeladene Asset bekommt den Inhalts-Hash als Versionsparameter (`scripts/bump_asset_version.py`), nicht nur `main.js` — style.css entscheidet über die Lesbarkeit, die Hub-Skripte rendern Preise.
**Vorlage:** `scripts/sync_header.py`, `scripts/sync_footer.py`, `scripts/kopf_fuss_probe.js` · Gates in `verify.py` (§A2-Navigation, §A2 mit und ohne JavaScript dasselbe, §A2/§C2-Pflichtangaben, §B5-Ziele, §D-Cache) · Gesetze: §A2, §B, §C2, §D.

## P-13 · Seitenbeschreibende-Zahl-Pattern [bewiesen 01.10.2026]
**Wann:** Immer wenn eine Zahl nicht IN der Seite steht, sondern ÜBER sie etwas behauptet: Lesezeit, Anzahl Abschnitte, Anzahl Fragen, Anzahl geprüfter Produkte, Bestandszahlen in Hub-Texten.
**Befund, der das Pattern erzwungen hat:** Die Lesezeit stand auf 19 Blog-Seiten getippt, zusätzlich in 19 Karten auf `/blog/` und in 3 Karten auf der Startseite. Nachgerechnet war sie auf **17 von 19 Seiten falsch**, einmal 8 Minuten für einen 5-Minuten-Text; ein Artikel trug drei verschiedene Werte gleichzeitig. Vorher dieselbe Klasse: "In vier Fragen zur Empfehlung" bei einem Finder mit drei Fragen (01.10.), "100+ Controller getestet" bei 13 (22.09.), "28 Controller für iPhone" bei 24 in `llms.txt`.
**Warum das anders ist als ein Produktwert:** Ein falscher Preis fällt beim Lesen auf, weil er neben dem richtigen steht. Eine seitenbeschreibende Zahl wird falsch, **ohne dass sich an ihr etwas ändert** -- der Text wächst, die Zahl bleibt. Niemand sieht einen Fehler, weil nichts passiert ist.
**Regel:** Jede Zahl, die den Umfang, die Anzahl oder den Stand einer Seite beschreibt, wird aus der Seite gerechnet, nie getippt.
**Fünfundzwanzig Pflicht-Mechanismen** (1 bis 9 aus den Prüfrunden 1 bis 15 zu B5, danach je einer aus den Runden 16 bis 30, Nummern 10 bis 24 — fünfzehn Runden, fünfzehn Nummern; Nummer 25 kam am 05.10. aus B12; die Spanne stand bis zum dreißigsten Bericht als "17 bis 29" und war damit arithmetisch unmöglich: die Zahl in dieser Überschrift stand drei Runden lang falsch auf "Drei" — derselbe Fehler, den dieses Pattern beschreibt, in seiner eigenen Überschrift. Sie wird deshalb beim Anfügen eines Mechanismus mitgezählt, nicht geschätzt)**:**
1. **Eine Rechenregel, von allen benutzt.** Die Regel steht in einem Modul (`scripts/lesezeit.py`), und Generator, Sync und Gate importieren sie. Drei eigene Formulierungen derselben Regel sind an diesem Projekt dreimal auseinandergelaufen (Escaping, Reichweite, Vergleichsregel bei den Spec-Chips). Rechnen Generator und Sync verschieden, springt die Datei bei abwechselnden Läufen hin und her.
2. **Gegen die Sache prüfen, nicht gegen die Kopie.** Byline und Karte sagten auf 12 Seiten einträchtig dasselbe Falsche. Ein Gate, das Kopien vergleicht, findet Drift, aber keinen gemeinsamen Irrtum. Geprüft wird jede Zahl gegen den Text, und erst danach die Karte gegen die Seite, auf die sie zeigt.
3. **Die Alterungsprobe ist Pflicht.** Eine verfälschte Zahl findet auch ein Mensch. Die eigentliche Probe ist: Text verlängern, ohne eine Zahl anzufassen -- das Gate muss rot werden. Beweis am 01.10.: 600 Wörter eingeschoben, rot an beiden Orten gleichzeitig.
4. **Abdeckungs-Anker, nicht nur Wertprüfung.** Ein Gate, das nur Werte prüft, merkt nicht, wenn eine Angabe verschwindet oder umformuliert wird. Jede Stelle, die den Anspruch erhebt, muss von einem Muster erfasst sein, und das Fehlen der Aussage wird rot. Bei der Lesezeit heißt das: 41 von 41 Stellen (19 Bylines, 19 Karten auf `/blog/`, 3 auf der Startseite), jede Byline und jede Karte einzeln, Karten per Parser statt per Regex. Bei den Mengenaussagen: ein Anker je Satz.
5. **Den Anker auf den Anspruch binden, nicht auf das Wort.** Die erste Fassung forderte Abdeckung für jedes Vorkommen von "Lesezeit" und wurde dadurch bei einem harmlosen Fließtextsatz rot. Ein Anspruch liegt erst vor, wenn eine Zahl in Reichweite steht. **Dabei den Text EINMAL ohne Tags bilden, nicht das Fenster nachträglich entTagen:** Die zweite Fassung schnitt aus dem rohen HTML und entTagte danach, womit eine Lesezeit in `title=`/`alt=`/`aria-label` unsichtbar wurde und 20 Zeichen Markup zwischen Zahl und Wort genügten. Attribute brauchen eine eigene Prüfung, weil sie im Text ohne Tags nicht mehr vorkommen.
6. **Jede Umkehrung im Gate braucht die Probe mit dem RICHTIGEN Satz.** Eine Erweiterung auf "ohne Akku" war invertiert: Sie ließ "17 der 28 sind ohne eigenen Akku" grün durch (falsch) und machte "11 der 28 sind ohne eigenen Akku" rot (richtig). Ein Gate, das die falsche Zahl erzwingt, verteidigt den Fehler gegen Korrektur. Rot auf falsch beweist nichts, solange grün auf richtig fehlt.
7. **Mengenaussagen in Prosa: den bestehenden Satz prüfen, nicht jede mögliche Formulierung.** Acht Prüfrunden haben versucht, jede Formulierung eines Mengenanspruchs zu erkennen (Anspruchswörter, faule Lücke, Satzgrenzen-Heuristik, Abkürzungsliste). Jede Fassung brachte entweder ein Loch oder, schlimmer, einen Fehlalarm auf wahrem Text; zuletzt waren 13 von 78 wahren Sätzen rot, weil die faule Lücke die Zahl an das erste Schlüsselwort band statt an den Anspruch des Satzes. **Die Aufgabe ist mit Schlüsselwörtern nicht lösbar.** Geprüft werden deshalb die konkreten Sätze, die auf der Seite stehen, auf tagfreiem Text, verankert am Satzanfang und über den vollen Satz. Das ist sound und zugleich dichter als das breite Muster, weil es auf Text statt auf Markup sucht. Der Tausch steht im Code: ein frei neu geschriebener Mengensatz wird nicht geprüft.
8. **Positiv ableiten, nicht negativ.** "Kabelgebunden" war als "alles ohne BT/Bluetooth" definiert und fiel damit bei jeder unbekannten Schreibweise offen aus: `Verb.` auf "BLE 5.3" gesetzt, alle Gates grün, Zahl still falsch. Jetzt "nennt eine Steckverbindung UND keine Funkverbindung"; Unbekanntes gehört zu keiner Gruppe, die Summe sinkt, der Satz wird rot. Eine Ableitung, die bei unbekannten Daten offen ausfällt, ist kein Gate.
9. **Keine Anleitung, die eine redaktionelle Tabellenzelle parsen lässt.** Der erklärende Satz verwies erst auf das Kürzel Bluetooth (scheitert an `BT/USB-C`), dann auf die Steckverbindung (scheitert an "USB-C (kein Bluetooth)" und "Bluetooth + USB-C (kabelgebunden MFi-zertifiziert)"). Die Zelle ist Freitext, nicht abgeleitet. Eine Anleitung hängt an einer Beobachtung, die der Leser selbst machen kann, nicht an unserer Schreibweise.
10. **Eine Leseregel für die Datenquelle, und sie meldet statt abzubrechen.** `specs` ist eine Liste von Paaren, und beide gängigen Lesarten (`dict(specs)`, `for k, v in specs`) brechen bei einem Eintrag ab, der nicht genau zwei Elemente hat. Das stand an neun Stellen in `verify.py`, acht weiteren in den Generatoren, und ein einzelner kaputter Eintrag kostete den gesamten restlichen Lauf, ohne dass eine Meldung das sagte. Die Regel steht jetzt in `scripts/produktdaten.py`, überspringt Kaputtes UND meldet es (nur überspringen wäre der Blindfleck). Robustheitsproben laufen über den ganzen Bestand, nicht über ein Produkt: drei von fünf Abbruchstellen lagen hinter Filtern, die mein Probe-Produkt nicht passierte, und meine Messung erklärte sie für nicht existent.
11. **Anwesenheit ist nicht Wirkung, und Wirkung ist nicht am Ergebnis ablesbar.** Das §A6-Gate im Finder prüfte, dass `.filter(p => ratingOf(p) >= A6_SCHWELLE)` im Quelltext steht. Ein `if (p) return 5;` in `ratingOf` lässt jedes solche Muster grün und spielt trotzdem jedes Produkt aus. Also wird der Finder ausgeführt (`scripts/finder_probe.js`, DOM-Ersatz, echte `products.json`, alle Antwortkombinationen aus der SEITE gelesen). **Die Ausführung mit echten Daten genügt dafür aber nicht:** Die Ausgabe blieb über alle 36 Kombinationen identisch, weil die Rangfolge das schwache Modell ohnehin aus den Top 3 hält -- dasselbe Muster wie die Schwelle, die vorher "nur" ein Ranking-Gewicht war. Entscheidend ist die **Gegenprobe**: ein Eingabesatz, bei dem der Filter alles aussortieren MUSS. Dazu: wenn eine Probe eine Datei verändert, zuerst das Hash-Gate messen (zwei Fehlalarme aus genau diesem Grund), und jeden Rückfallzweig mit einer Probe erzwingen, die seine Bedingung herstellt (der `NameError` dort stand in grünem Code).
12. **Ein Skript und seine Seite haben einen Vertrag, und er hat zwei Hälften.** Die eine ist, welche Daten die Seite zusagt; die andere, welche Elemente das Skript braucht. Vier Gates für die erste Hälfte und keines für die zweite hieß: ein umbenanntes `id`, ein auskommentiertes `<script>`, ein in `<noscript>` gewickeltes, ein umbenanntes `dataset`-Attribut oder eine Klasse mit Suffix töteten den Finder bei grünem Lauf. Die Liste der geforderten Elemente wird AUS dem Skript gelesen (alle Zugriffsarten, auch `dataset.X` ohne Selektor), und die Seite wird dafür ohne Kommentare, `<style>` und `<noscript>` gelesen. Klassennamen als Token in `class`, Attribute an echten Tags: `\bfinder-step\b` trifft sonst `finder-step-alt`, weil der Bindestrich eine Wortgrenze ist.
13. **"Unsichtbar" ist nicht "nicht ausgeliefert", und eine Prüfung wird an die Anweisung gebunden, nicht an das erste Vorkommen ihrer Form.** Zwei Fehler aus einer Runde: Skript-Inhalt aus dem Klartext zu entfernen schloss ein Loch (jeder Anker ließ sich von einem JS-String erfüllen) und legte ein Gate still (die Abschnittszahlen stehen im JSON-LD, also in einem `<script>`) -- JSON-LD ist Inhalt, ein JS-String ist Programmtext, und nur die JSON-LD-Werte kommen zurück. Und das Top-N-Gate las den ersten `.slice(0, N)` der Datei; nach Entfernen der echten Begrenzung war das die Spec-Chip-Zeile, das Gate las weiter 3, der Finder gab 27 aus. Dazu: eine Nachbesserung ist eine Änderung und braucht ihre eigene Gegenprobe über ALLE Aufrufer der geänderten Funktion.
14. **Nach dem zweiten Nachbarbefund wird die Prüfmethode gewechselt, nicht das Muster erweitert.** Der Vertrag zwischen `controller-finder/index.html` und `finder.js` wurde drei Runden lang durch Suchen nach Schreibweisen geprüft; sechzehn Formen wurden gefangen und jede Runde lag eine daneben, die den Finder tötete (`data-step` am falschen Element, gedoppelt, Klassen-Zählung weiter mit `\b`, Script-Tag im `<head>` ohne `defer`, Startzustand `is-active` entfernt, dekoratives `slice` vor der echten Begrenzung). **Ein Vertrag zwischen zwei Dateien wird ausgeführt, nicht gesucht:** Seite parsen (`scripts/dom_baum.py`), Skript dagegen laufen lassen (`scripts/finder_probe.js`), und die ZUSTÄNDE prüfen -- welcher Schritt ist aktiv, welche Nummern tragen die Abschnitte, wie viele Karten erscheinen, wirkt Zurück. Was keinen Zustand erzeugt, bleibt Quelltext-Prüfung und wird im Code als solche benannt (Ladeordnung, CSS-Bindung, fetch-Pfad). Dazu zwei Nebenregeln: eine Nachbesserung gehört an jede Stelle derselben Datei, die dieselbe Regel benutzt (die Token-Prüfung landete in der einen und nicht in der Zählung 130 Zeilen darüber), und wenn eine Liste zu einer anderen passen muss, prüft das ein Gate.
15. **Eine ausgeführte Prüfung muss die Bedingungen nachbilden, unter denen die Handlung NICHT stattfindet, und wo sie aufhört, gehört es in den Code.** Der Methodenwechsel auf Ausführung (14) hat die alte Klasse geschlossen und eine neue geöffnet: Die Probe rief Klick-Handler direkt auf und bewies damit die Verdrahtung, während ein `disabled` am Knopf, ein `hidden` am Container oder eine spätere CSS-Regel dieselbe Oberfläche für jeden Leser unbenutzbar machte -- grüner Lauf, im Browser gegengemessen. Also: alles auswerten, was im geparsten Baum steht (`disabled` samt `fieldset`, `hidden`, inline `display`/`visibility`, `aria-hidden`, die Zuordnung Beschriftung zu Eingabefeld, der Inhalt des Erzeugten); einen Pfad nicht auf Existenz, sondern auf sein ZIEL prüfen (oder ihn wirklich laden); bei CSS die LETZTE passende Regel nehmen und das seiteneigene `<style>` mitlesen. Und was damit nicht erreichbar ist -- Spezifität, `@media`, `opacity`, `pointer-events`, Überlagerung, alles was erst beim Rendern entsteht -- steht als GRENZE im Gate, denn ein halber Browser-Nachbau ist der Regress, und sonst liest der nächste Durchgang Grün als "geprüft".
16. **Ein Gate, das in beide Richtungen scheitert, ist falsch — und zu jeder Defektprobe gehört die legitime Variante.** Die CSS-Prüfung aus Mechanismus 15 ließ `.finder-options{display:none}` durch UND machte ein Refactoring rot, das BEIDE Finder-Regeln auf `#finder`-Nachfahren umstellt und im Browser identisch wirkt. (Diese Formulierung nannte lange nur `#finder .finder-step{display:none}` "korrekt" — einzeln ANGEHÄNGT tötet genau das den Finder, weil es die stärkere Spezifität hat; korrekt ist nur das vollständige Refactoring, und so führt die Batterie es.), beides an derselben Zeile. Wenn ein Gate ein Loch und einen Fehlalarm hat, ist die Regel falsch gewählt, nicht zu eng oder zu weit. Die Probenbatterie führt deshalb beides: Defekte, die rot werden MÜSSEN, und Refactorings, die grün bleiben MÜSSEN (ein Selektor-Umbau, eine konsistente Umbenennung) -- zwei der drei Grün-Fälle hat erst der Prüfer gefunden. Dazu drei Messfehler derselben Art: **"Maximum" ist nicht "immer"** (`max_karten` ohne `min`, "erster Weg" statt aller Wege, entdoppelte Slugs statt gezählter Karten) -- wer über viele Durchläufe messt, berichtet die MENGE der beobachteten Werte, nicht ihren besten. Und **ein Kommentar, der eine Eigenschaft behauptet, ist keine Prüfung**: "schlechtester Zustand gewinnt" stand über Code, der an der entscheidenden Stelle nie zugriff.
17. **Die Probe gehört ins Repo, bekommt je Fall eine frische Kopie, und ihre Annahmen über die Daten werden gemessen.** Drei Fehler aus einer Runde, alle in der MESSUNG statt im Gate: (a) Ich habe `universal` in `worksOn` als "passt an alles" gelesen und damit die Plattform-Prüfung stumm abgeschaltet -- gemessen tragen vier Controller `worksOn` GENAU `("android", "universal")` UND `platformLabel: "Android"` (mit der schwaecheren Lesart "irgendein universal plus Android-Label" sind es elf, und genau diese Unschaerfe hat der Pruefer im Pattern gefunden). Was ein Feld bedeutet, wird an den Daten gemessen, nicht aus dem Wort geraten. (b) Ich habe ein Probe-Verzeichnis wiederverwendet, in dem eine frühere Mutation als "unveränderter Stand" stand, und daraus einen Defekt abgeleitet, den es nicht gibt. (c) Eine Messung muss dieselbe Körnung haben wie die Zusage: "einer von 16 empfohlenen Slugs führt kein ios" ist kein Defekt, weil die Zusage je Antwortkombination gilt. Konsequenz: Die Batterie liegt als Skript im Repo (`scripts/finder_batterie.py`, `scripts/robustheitsprobe.py`), kopiert je Fall frisch, und prüft, dass die Mutation überhaupt gegriffen hat. Dazu: **eine Zahl in einem Code-Kommentar ist eine Zahl** (zwei nicht reproduzierbare Zahlen wanderten aus der Doku in verify.py-Kommentare), und **ein breites Muster über alle Textdateien trifft Code** (das §A3-Gate meldete ein Python-Schlüsselwortargument `_tag=None` als fremden Affiliate-Tag). **Jede Batterie beginnt mit einer unveränderten Kopie [23.12.2026]:** Ist sie nicht grün, bricht der Lauf ab, denn dann sagt kein anderer Fall etwas aus. Und jeder andere Fall muss etwas ändern, auch der grüne.
18. **Wer eine Sprache prüft, prüft ihre Regeln -- und ein Gate liest weder Kommentare noch sich selbst.** Vier Befunde aus einer Runde, alle in derselben Form: (a) Die CSS-Prüfung ordnete nach Quellreihenfolge statt nach **Spezifität** und scheiterte damit in beide Richtungen -- `.finder-step[data-step]{display:none}` am Ende war ein Loch (gleiche Spezifität, später in der Quelle), eine bloße Umsortierung der zwei vorhandenen Regeln ein Fehlalarm mit 14 Meldungen. Die Zählung (IDs, dann Klassen plus Attribute plus Pseudoklassen, dann Tags, `!important` davor) sind acht Zeilen. (b) Ein übersprungener Teil der Selektor-Sprache ist ein Loch, dessen Umweg ein Token kostet -- und Attribut-Selektoren sind in derselben Datei Hausbrauch. (c) Ein Gate über die ausgelieferte Fläche liest KEINE Kommentare: Das neue §A8-Gate meldete den Kommentar in `main.js`, der vor genau dieser Form warnt, und seinen eigenen Quelltext in verify.py. (d) Zwei vermeintliche Löcher waren Regeln, die nichts treffen -- eine Probe-Erwartung gehört so geprüft wie das Gate, und beide stehen jetzt als Grün-Fälle in der Batterie. Dazu: **"idempotent" ohne "baumstabil" ist wertlos** (ein Generator, der gleich kaputt macht, ist idempotent), und **eine automatisch ermittelte Menge ausführbarer Skripte braucht eine Sperre gegen alles, was nach außen wirkt** -- meine erste Mengenregel hat ein Skript eingesammelt, das Sitemap-URLs an Bing meldet.
19. **Wenn eine Prüfung viermal in beide Richtungen scheitert, bekommt sie ein eigenes Modul mit Falltabelle.** Die CSS-Auswertung des Finders hat in den Runden 21, 22, 24 und 25 je ein Loch UND einen Fehlalarm aus derselben Zeile erzeugt -- zuletzt, weil die Spezifität nur aus der letzten Verbundgruppe gerechnet wurde (`.finder .finder-step` ist real (0,2,0), gerechnet (0,1,0)), weil `~` als Kombinator zerlegt wurde und `[class~="x"]` zerschnitt, und weil `:not()` als immer treffend galt, was die völlig korrekte Fassung `.finder-step:not(.is-active){display:none}` rot machte. Sie liegt jetzt in `scripts/css_kaskade.py`: Spezifität über ALLE Verbundgruppen, klammerbewusste Zerlegung, `:not()` ausgewertet, `!important` davor -- und eine Falltabelle, deren Umfang und Ergebnis `python3 scripts/css_kaskade.py` ausgibt (hier stand die Zahl dreimal: als 41, als 53 und als 66, jedes Mal schon beim Schreiben veraltet — sie steht jetzt nicht mehr da, weil der Befehl daneben sie ausgibt) aus allen Runden, in beide Richtungen. Der Grund für das Modul ist nicht die Größe, sondern dass die Falltabelle NEBEN der Logik stehen muss: Vier Runden lang hat jede Nachbesserung die Nachbarform geöffnet, und nur eine Tabelle, die alle alten Formen mitführt, verhindert das. Dazu zwei Nebenregeln aus derselben Runde: **eine Sperre gegen nach außen wirkende Skripte muss Importe in Kommalisten lesen** (`import json, re, sys, os, urllib.request` ging an ihr vorbei — an genau dem Skript, für das sie gebaut war), und **ein Kommentar-Entferner entfernt auch anhängende Kommentare**, sonst meldet das Gate die Dokumentation seiner eigenen Regel.
20. **Eine Grenze, die man schließen kann, wird geschlossen — und vorher wird der Bestand gemessen.** Die Falltabelle aus Mechanismus 19 hat in ihrer ersten Runde sieben weitere Formen offengelassen, und der Unterschied zu vorher ist, dass jede davon jetzt ein Tabelleneintrag ist und keine Nachbesserung, die die nächste öffnet. Geschlossen wurden: `@media`/`@supports` (der Block-Regex konnte nicht verschachteln, der Rumpf fiel durch — der Docstring behauptete dabei die STRENGE Richtung, in Wahrheit fiel das Gate offen aus), `!IMPORTANT` und `Display:` in Großschreibung, `opacity` als Zahl statt als Literal-Liste, das `i`-Flag im Attribut-Selektor, und die Komma-Liste in `:not()`, deren Auswertungszweig über den echten Aufrufweg nie erreichbar war. **Vor dem Scharfstellen von `@media` gemessen:** 12 At-Regel-Blöcke, 4 Finder-Regeln darin, keine mit Sichtbarkeits-Eigenschaft — das ist der Unterschied zwischen "schließen" und "hoffen". Dazu zwei Regeln für Muster über Fremdformate: **die häufigste Form zuerst aufschreiben** (das §A3-Muster fing `amzn.to` und `/exec/obidos/`, deren eigener Kommentar sagte "kommen heute nicht vor", und ließ `amazon.de/Produktname/dp/ASIN` durch), und **ein breites Muster trifft die legitime Nachbarform** (`gp/` fing den Link auf Amazons Datenschutzerklärung). Und: **zwei GRENZEN-Blöcke in einer Funktion sind einer zu viel** — der veraltete stand oben, der richtige siebzig Zeilen darunter.
21. **Was ich als geschlossen melde, prüft der nächste Lauf — und zweimal war es nicht geschlossen.** Runde 27 hat zwei Blocker gebracht, die beide meine eigenen Erledigt-Meldungen widerlegen: Die veraltete GRENZEN-Liste stand noch da, 45 Zeilen unter dem Satz, der sie verbietet, und ich hatte BEIDE Blöcke in derselben Arbeit geschrieben (per `git diff` belegt). Und die Konstante, die "beide Stellen deckt, damit sie nicht wieder auseinanderlaufen", war auf der zweiten Stelle nur der Türöffner — die Prüfung dahinter trug das alte handgeschriebene Muster, und vier Formen liefen durch, darunter die mit unsichtbarem Tag. Daraus drei Regeln: **nach dem Zusammenlegen zweier Prüfungen auf eine Konstante greppen, wo das alte Muster noch steht**; **nach einem Fix im ganzen Repo nach derselben Form greppen, nicht nur in der gemeldeten Datei** (die Guard-Erkennung lief per Substring über Kommentare, 110 Zeilen über einer AST-Prüfung, einen Tag nachdem dieselbe Klasse für zwei andere Gates geschlossen wurde); und **ein Grund, der nur für einen Teil der Fälle stimmt, deckt die anderen nicht** (`:hover` rechtfertigte, alle Pseudoklassen als "trifft nicht" zu lesen — für `:is()`, `:where()` und `:has()` gilt das nicht). Dazu zwei Handwerksregeln: **Daten sind kein Code** (das Inline-Gate meldete die erlaubte Amazon-URL im JSON-LD von 30 Produktseiten), und **bei zwei Deklarationen im selben Block gewinnt die letzte, aber `finditer` findet sie nicht** — Treffer überlappen nicht, also wird am Semikolon zerlegt.
22. **Ein dritter Zustand braucht einen Abnehmer, und ein GRENZEN-Ort braucht Pflege.** Runde 28 hat beides als Blocker gezeigt. (a) `:has()` war intern als "unentscheidbar" markiert, mit dem Kommentar "wird gemeldet statt stillschweigend als 'trifft nicht' gelesen" — der Aufrufer zwei Funktionen weiter warf die Regel weg wie einen Nicht-Treffer. **Eine Markierung ohne Abnehmer ist eine Behauptung.** Und beim Schließen gilt: **ein bewiesener Nicht-Treffer schlägt Unklarheit** (mein erster Fix meldete jede `:has()`-Regel, auch die an fremden Elementen). (b) Nach dem Entfernen der zweiten GRENZEN-Liste führte die EINE drei veraltete Aussagen, zwei davon widerlegt von Code aus derselben Runde, in der sie stehen blieben — darunter die Begründung, die Mechanismus 21 als Fehlerform beschreibt. **Ein Ort ist notwendig und nicht hinreichend:** Die Grenzbeschreibung gehört bei jeder Änderung an der Logik mitgelesen. Dazu drei Handwerksregeln: **ein Fix an einer Zahl gilt repoweit oder nicht** (die Falltabellen-Zahl wurde im Pattern korrigiert und im Protokoll nicht, in der Runde, die genau diese Regel aufschrieb); **ein Substring über Attribute ist keine Typprüfung** (`'json' in attrtext` schloss `data-json="1"` und `id="jsonld-helper"` aus, also ausführbare Skripte); und **eine Produktaussage in einem Code-Kommentar ist eine Produktaussage** — §A5 gilt auch dort, weil der nächste Durchgang sie als belegt liest und eine Zahl darauf stützt. Meine stand in derselben Datei wie ihre eigene Widerlegung.
23. **Wo eine Sprache verschachtelt, wird gescannt und gezählt, nicht gematcht — und `grep` ohne `-i` ist kein repoweiter Fix.** Runde 29 hat die fünfte Auflage derselben Klasse in derselben Datei gebracht: `\((.*?)\)` schneidet das Argument einer Funktions-Pseudoklasse am ersten `)` ab, also kippten `:not(:is(.is-active))` (Fehlalarm, 14 Meldungen auf browseridentischem CSS) und `:is(:not(.gibtsnicht))` (Loch, Finder tot) zusammen, und die Spezifität war zu hoch, weil der abgeschnittene Rest mitzählte. Zweitens: Mein "repoweit gegriffen" aus der Vorrunde hat die Stelle übersehen, die groß anfängt — in STATUS, der Einstiegsdatei der nächsten Session, und sie war schon zu ihrem eigenen Stichtag unvollständig. Nach einer Zahlkorrektur gilt `grep -rni`, und das Ergebnis wird gelesen, nicht gezählt. Drittens: **eine Regel, die eine Ebene gilt, gilt noch nicht in der Ebene darüber** ("bewiesener Nicht-Treffer schlägt Unklarheit" war in `gruppe()` umgesetzt und in `sichtbar()` nicht). Dazu zwei Generator-Regeln: **wenn eine Variable zwei Typen tragen kann, bricht die erste Rechnung damit ab** (`median` als `int` ODER `str`, und `median + 5` zwei Absätze weiter — bei etwa der Hälfte aller plausiblen Preisstände), und **eine abgeleitete Aussage wird gerechnet, nicht angenommen** ("mehr als die Hälfte liegt unter Median+5" ist bei gerader Anzahl nicht garantiert; die Grenze wächst jetzt, bis die Aussage stimmt, und der Satz nennt die Menge, über die gerechnet wird).
24. **Eine Namensliste ohne Messvorschrift ist derselbe Fehler wie eine Zahl ohne Messvorschrift — und zwei Kopien derselben Datei brauchen ein Gate, nicht Disziplin.** Runde 30 hat sechs Befunde gebracht, alle in Aussagen ÜBER den Stand und keinen im ausgelieferten Inhalt. (a) Der Docstring von `idempotenzprobe.py` erklärt seit einer Runde, warum die geprüfte Menge ERMITTELT wird, und listete im Satz darunter von Hand fünf Skripte auf: `verify.py` war genannt, hat aber gar keinen `__main__`-Guard, fünf andere fehlten, gemessen sind es neun. Der beruhigende Nachsatz "alle sind Prüfer oder Proben und schreiben nur in Kopien" galt für sieben von neun — die zwei Ausnahmen waren genau die, die nach außen wirken, eine davon der Grund für die Sperre in dieser Datei. Eine Zahl merkt man an, eine Liste liest sich wie ein Beweis. (b) `CLAUDE.md` liegt zweimal im Repo und war bit-identisch; ich habe eine Zeile nur in der Wurzel gezogen und die Divergenz damit selbst erzeugt, vier Commits nach derselben Klasse beim Footer. Wer eine zweite Kopie duldet, baut im selben Schritt den Vergleich. (c) Zwei Runden-Spannen und eine Produktzahl waren veraltet, und die Mechanismen-Überschrift behauptete vierzehn Nummern aus dreizehn Runden — ein Befund, für den niemand das Repo gelesen haben muss. (d) "Die einzigen Punkte stehen in 'ca. 40 €'" war als Begründung gemeint und als Inventar formuliert; 7 Preise in 6 Schreibweisen widerlegen das Inventar, obwohl die Begründung trägt. Ist die Eigenschaft gemeint, gehört die Eigenschaft ins Gate — verify.py wird jetzt rot beim ersten Preis mit Tausenderpunkt, statt zwei Leser desselben Feldes still verschieden rechnen zu lassen.

**Folgeregel für jede Inhaltsänderung:** Wer eine Seite verlängert, erbt alle Zahlen, die über sie etwas behaupten. Nach dem Ausbau also die Frage stellen: Welche Angabe auf oder über dieser Seite beschreibt ihren Umfang, ihre Anzahl, ihren Stand? Am 01.10. hat das Gate genau das an mir selbst bewiesen: Jede der vier Satzkorrekturen aus den Prüfrunden verschob die Wortzahl, zweimal über eine Rundungsgrenze, und das Gate wurde jedes Mal rot, bevor es jemandem auffiel. Endstand 1232 Wörter, 6,16, also 6 Minuten.
**Der erste Verstoß stand im eigenen Docstring.** `lesezeit.py` nannte in seiner Begründung "15 von 19" statt 17, aus einer früheren Messung nach anderer Regel. Zahlen in Begründungstexten verfallen genauso. Wer eine Messung in Prosa festhält, schreibt dazu, nach welcher Regel gemessen wurde.
25. **Der Abdeckungs-Anker gilt der MENGE, nicht dem einzelnen Vorkommen.** Mechanismus 4 stand seit Runde 15 da, war aber nur für die Seiten gebaut, die die Zahl schon trugen: Das Gate prüfte jede genannte Lesezeit, und eine Seite, die ihre wieder verlor, blieb stumm grün (gemessen 05.10.: Angabe aus der Byline entfernt, Lauf grün). Seit B12 wird die Menge der Seiten, die eine tragen MÜSSEN, abgeleitet (alle Produktseiten aus products.json, alles unter `/produkte/`, jeder Blog-Artikel außer der Listenseite) und jede einzeln auf Anwesenheit geprüft. Eine Zusage kann damit nicht mehr dadurch verschwinden, dass die Seite sie löscht.

**Vorlage:** `scripts/lesezeit.py` (Regel) · `scripts/sync_lesezeit.py` (Nachzug) · `gen_pages.py` und `gen_longtail.py` (zweistufiger Bau) · Gates in `verify.py` · Gesetze: §A1, §A2.

---

## P-14 · Begründete-Rangfolge-Pattern [bewiesen 04.10.2026]
**Wann:** Immer wenn eine Seite Produkte in eine Reihenfolge bringt und diese Reihenfolge als Empfehlung verkauft: Bestenlisten, Top-N-Seiten, "Testsieger", Vergleichs-Rankings.
**Befund, der das Pattern erzwungen hat:** Die vier Bestenlisten (23 Positionen auf vier Seiten) nannten eine einzige Sortier-Regel, und die lautete "Preis, Sticks, Ergonomie und Kompatibilität". **"Ergonomie" kommt in products.json unter keinem Spec-Schlüssel vor, bei keinem der 42 Produkte.** Die drei `/vergleich/`-Seiten nannten überhaupt keine Regel. Auf keiner der vier Seiten stand eine einzige Bewertung: null sichtbare Sterne auf Seiten, deren Zweck eine Rangfolge ist. Der Leser konnte keine einzige Position nachprüfen, und das Gegenbeispiel stand auf der Seite selbst: Platz 5 war mit 4,6 Sternen aus 2.188 Bewertungen zu 30 € in jeder messbaren Hinsicht besser als Platz 1 (4,2 aus 706, 80 €).
**Warum das kein Produktwert-Problem ist:** Ein falscher Preis ist eine falsche Zahl. Eine unbegründete Reihenfolge enthält keine einzige falsche Zahl und ist trotzdem eine Behauptung, die niemand prüfen kann. Sie veraltet auch anders: Nicht wenn sich ein Wert ändert, sondern wenn sich ein Wert bei einem ANDEREN Produkt ändert.
**Regel:** Eine Rangfolge nennt die Kriterien, nach denen sie sortiert, und jedes Kriterium existiert im Datenkern. Jede Position zeigt die Zahlen, an denen man sie messen kann. Und wo die Daten gegen die eigene Reihenfolge sprechen, sagt die Seite das, statt es zu überspielen.

**Acht Pflicht-Mechanismen** (1 bis 6 beim Bau, 7 und 8 aus dem Prüflauf):
1. **Redaktionell bleibt nur die Reihenfolge, abgeleitet wird alles andere.** Die Ordnung steht als Liste im Generator (`scripts/gen_bestenliste.py`, `LISTEN`), zusammen mit dem Badge je Platz. Name, Claim, Preis, Bewertung, Specs, Bild und Detail-Link kommen aus products.json. Was redaktionell ist, ist damit auf zwei Angaben je Position geschrumpft und sichtbar.
2. **Kein Kriterium ohne Datengrundlage.** "Ergonomie" klingt wie ein Kriterium und ist keins, solange es im Datenkern nicht vorkommt. Eine Regel, deren Begriffe man nicht nachschlagen kann, ist Dekoration.
3. **Jede Position zeigt ihre Zahlen.** Bewertung MIT Anzahl, Plattformen, Stick-Technik, Verbindung. Ohne sie ist die Reihenfolge nicht widerlegbar, und was nicht widerlegbar ist, ist auch nicht glaubwürdig.
4. **Die Zahl, die gegen die eigene Reihenfolge spricht, steht auf der Seite.** Abgeleitet, nicht getextet: wer in der Grundmenge die beste Bewertung hat, wo er steht, was er kostet und was in seinen DATEN gegen Platz 1 spricht. Findet sich kein Nachteil, sagt der Abschnitt genau das ("ein redaktionelles Urteil, kein Rechenergebnis") statt einen zu erfinden.
5. **Nicht umranken, wenn die Daten die Rangfolge nicht tragen.** 27 der 28 Controller liegen zwischen 3,8 und 4,6 Sternen, allein sieben teilen sich 4,2. Eine Rangfolge aus Zehntelsternen wäre Scheingenauigkeit, also wird nach Sternen NICHT sortiert, und der Satz, der das sagt, rechnet seine eigene Begründung aus. Ob umgerankt wird, ist eine redaktionelle und kommerzielle Entscheidung und gehört Yasin, nicht dem Generator.
6. **Das Schema führt dieselbe Reihenfolge wie die Seite.** ItemList vollständig und in der sichtbaren Ordnung; die `position`-Werte sind 1..n. Vorher hatten drei der vier Seiten gar kein ItemList, obwohl ihre Titel "Top 5" versprechen. Geprüft wird am AUSGELIEFERTEN Stand, nicht am Generator-Quelltext.

7. **Kein Superlativ ohne Gleichstands-Prüfung.** Die beste Bewertung kann zweimal vergeben sein: Auf der iPhone-Liste teilen sich Razer Kishi V3 (4,4 aus 153) und Backbone Pro (4,4 aus 459) die Spitze, und **beide stehen auf derselben Seite**. Ein `max(..., key=(sterne, anzahl))` bricht den Gleichstand still und behauptet dann Alleinstellung, die die eigene Seite zwei Karten höher widerlegt. Und wenn über mehrere Produkte geschrieben wird, steht jede Zahl BEI ihrem Produkt: "A (459 Bewertungen) und B (153 Bewertungen)", nie "A und B (459, 153)" — die zweite Form hat das §A1-Fließtext-Gate sofort als falsche Zahl beim falschen Produkt gemeldet, zu Recht.
8. **Ein Generator, der gegen seine eigene Ausgabe prüft, prüft nichts.** `--check` vergleicht Datei und Neubau; jeder Fehler, der in beiden steckt, ist unsichtbar. Ein unlesbarer Preis wurde zu "None €" auf der Seite, und `--check` blieb grün. Jeder Generator braucht deshalb Befunde über die DATEN (fehlende Bewertung, unlesbarer Preis, Zusage gegen Kartenzahl), nicht nur den Selbstvergleich. Dazu: Bei Befunden für eine Datei wird sie NICHT geschrieben, sonst laufen Badge-Nummern und Schema-Positionen auseinander.

**Grenze, ausdrücklich:** Der Generator rendert nur Spec-Chips, die products.json führt. 14 Chips der Handfassung nannten Werte, die der Datenkern nicht kennt (jeder davon steht auch auf der Review-Seite des Produkts, mehrere zusätzlich im `claim` desselben Produkts). Sie werden NICHT nach products.json geschrieben: Eine unbelegte Produktaussage in den Datenkern zu waschen, verbietet §A5. Sie stehen als Punkt für Yasin in STATUS, er braucht Screenshots.
**Vorlage:** `scripts/gen_bestenliste.py` (Generator) · `scripts/besten_batterie.py` (36 Fälle, 24 müssen rot werden, 12 müssen grün bleiben; die Erwartungen `ROT_B6` und `ROT_NACH_GENERATOR` verlangen, dass der GEMEINTE Prüfer den Befund nennt, nicht irgendeiner) · Gates in `verify.py` · Gesetze: §A1, §A4, §A5, §A6

---

## P-15 · Rückweg-Pattern [bewiesen 04.10.2026]
**Wann:** Immer wenn eine Übersichtsseite Einzelseiten listet: Kategorie-Hubs, Marken-Hubs, Zubehör-Hubs, jede Form von Sammelseite.
**Befund, der das Pattern erzwungen hat:** Der Inhaltslink-Graph (Links innerhalb von `<main>`, ohne Navigation und Footer) zählte 777 Links über 109 Seiten. Die Verlinkung war also nicht dünn, sie war **einseitig**: Alle vier Marken-Hubs verlinkten lückenlos ihre Produkte, und **0 von 14** Produkten dieser Marken verlinkten zurück. Bei den fünf Plattform-Hubs dasselbe Bild: lückenlos hin, **13 der 28 Controller** ohne einen einzigen Link zurück.
**Warum das keine Linkmenge ist:** Ein Hub, der nach unten verlinkt, verteilt Signal nach unten. Ohne Rückweg bekommt er selbst keines, und der Leser, der auf einer Produktseite landet, findet die Kategorie nicht, in der er weitersuchen würde. Das ist der billigste verfügbare Hebel, weil er kein Linkbudget braucht.
**Regel:** Wer eine Seite listet, wird von ihr zurück verlinkt. Die Zuordnung wird aus dem bestehenden Linkgraph GELESEN, nicht gepflegt.

**Sieben Pflicht-Mechanismen** (1 bis 5 beim Bau, 6 und 7 aus dem Prüflauf):
1. **Die Zuordnung wird abgeleitet, nicht aufgeschrieben.** Welcher Hub welches Produkt führt, steht schon im HTML. Eine zweite Liste daneben ist die nächste, die veraltet. Auch die Beschriftung kommt aus der Zielseite (ihrer `<h1>`), nicht aus einer Tabelle.
2. **Taxonomie ist nicht jede Seite, die verlinkt.** Zurück verlinkt wird nur auf die Übersichten, in denen die Seite *lebt* (Kategorie, Marke, Typ). Bestenlisten, Geschenke-Seiten und die Startseite sind redaktionelle Auswahl; nimmt man sie mit, hat jede Produktseite acht Rückverweise und keiner sagt mehr etwas.
3. **Navigation und Footer gehören nicht in die Messung.** Sie stehen auf jeder Seite und tragen kein thematisches Signal. Wer sie mitzählt, bekommt einen Graph, in dem alles mit allem verbunden ist, und sieht die Einseitigkeit nicht.
4. **Ein Link von einer noindex-Seite oder Weiterleitung ist kein Link.** Drei Datenblätter galten als verlinkt, weil ihre einzige Quelle ein zu einem Redirect-Stub zurückgebauter Marken-Hub war. Wer eingehende Links zählt, sieht die QUELLE an.
5. **Geprüft wird die Eigenschaft am ausgelieferten Stand, nicht der Lauf eines Generators.** Den Block setzen hier zwei Wege (Generator für die generierten Seiten, Sync für die handgepflegten); ein Gate, das nur einen kennt, deckt die Hälfte nicht ab.

6. **"Verlinkt" heißt: in den Karten, nicht irgendwo im Text.** Die erste Fassung las jeden Link in `<main>` — und zog damit redaktionelle Vergleichssätze als Zuordnung heran. Vier falsche Sätze gingen so live, der schlimmste auf einer Kühler-Produktseite: *"Dieses Modell steht auch in dieser Übersicht: Razer Controller 2026"*, als einziger Hub-Link, weil der Razer-Hub den Black-Shark-Kühler in einem Satz als Alternative empfiehlt. Das ist das Gegenteil des Ziels: ein falsches thematisches Signal mit falschem Ankertext. Und die zu weite Regel hat einen echten Defekt VERDECKT — zwei von drei Karten auf dem Kühler-Hub verlinkten "Mehr erfahren" auf den Hub selbst, und die Messung meldete trotzdem "jedes Produkt hängt an mindestens einer Übersicht". **Eine zu großzügige Zuordnung findet keine Lücken, sie füllt sie mit Falschem.**
7. **Eine Zahl ohne genannte Population ist keine.** "29 von 42 Produktseiten ohne Plattform-Hub-Link" mischte alle Produkte (inklusive Zubehör, das per Konstruktion keinen haben kann) mit nur drei der fünf Hubs. Richtig und nachrechenbar: **13 der 28 Controller**. Dieselbe Prüfung gilt für jede Vorher-Nachher-Zahl: Wer sie nachrechnen will, muss die Menge aus dem Satz kennen.

**Grenze, ausdrücklich:** Die Regel schließt die TAXONOMISCHE Richtung. Die thematische — welcher Blog-Artikel welchen anderen sinnvoll verlinkt — ist redaktionell und nicht ableitbar. Blog-Artikel bleiben mit Median 3 eingehenden Inhaltslinks der schwächste Seitentyp (Reviews: 18), und das sind die Seiten, über die der Traffic kommt.
**Vorlage:** `scripts/hublinks.py` (Regel) · `scripts/sync_hublinks.py` (Nachzug) · `gen_pages.py` (Generator-Seite) · `scripts/links_batterie.py` (die Fallzahl gibt der Lauf aus, nicht diese Zeile; die Batterie trägt auch die B8-, B9- und B10-Fälle) · Gates in `verify.py` · Gesetze: §A1, §B

---

## P-16 · Positionierungs-Pattern [bewiesen 05.10.2026]
**Wann:** Immer wenn eine Seite sagt, warum es diese Site gibt: Startseite, Über-uns, Redaktions- und Methodenseiten, jede Form von Selbstaussage.
**Befund, der das Pattern erzwungen hat:** Gemessen über alle 127 Seiten stand „YouTube" auf **0** davon, und „Amazon" auf der Startseite dreimal im Seiteninhalt (ohne Navigation und Footer), jedes Mal als Datenquelle; mit Footer vier, die vierte ist der Provisionshinweis. Positioniert wurde gegen „klassische Affiliate-Seiten" und „Marketing-Blabla". Die Alternative, gegen die wir tatsächlich antreten, war an keiner Stelle benannt (Dunford: Positionierung fängt bei der Frage an, was der Kunde stattdessen täte).
**Regel:** Die Alternative wird benannt, und jede Eigenschaft, mit der man sich von ihr absetzt, ist eine abgeleitete Zahl aus dem Repo, keine Formulierung.

**Sechs Pflicht-Mechanismen** (1 bis 5 beim Bau, 6 aus dem Prüflauf):
1. **Die Alternative steht im Text, und das Gate hält sie fest.** Ein Positionierungs-Abschnitt, der sie nicht nennt, positioniert wieder gegen niemanden. Das ist die Maßnahme selbst und gehört deshalb in die Prüfung.
2. **Die Behauptungen stehen über UNS, nicht über den Wettbewerber.** Was in einer fremden Artikelbeschreibung steht oder fehlt, können wir nicht belegen. Wer seine Positionierung auf eine unbelegbare Aussage über den anderen stützt, gibt das Argument aus der Hand, mit dem er wirbt.
3. **Jede Zahl abgeleitet, in beide Richtungen geprüft** (P-11): Die gemessene Zahl MUSS im Block stehen, und es darf KEINE ungedeckte Zahl darin stehen. Die Anwesenheitsprüfung allein genügt nicht, sobald eine Zahl mehrfach vorkommt: Wird eine von zwei „42" zu „142", bleibt die Eigenschaft erfüllt.
4. **Keine All-Aussage über die eigene Arbeit, solange die Messung sie nicht trägt.** „Jeder Controller wird über mehrere Wochen getestet" stand auf zwei Methodenseiten, während 13 von 42 Produktseiten einen eigenen Test tragen. Gegatet wird ein SPRACHMUSTER (All-Quantor plus Test-Aussage, in zwei Satzstellungen, mit Füllwörtern, plus die Form „kein X ohne Test"), ausgenommen Verneinung, Frage und Sätze, die die gemessene Zahl selbst nennen; die Schwelle hängt an der genannten Klasse (Controller gegen Controller, Modell/Produkt/Gerät gegen alle Produkte). **Das ist eine Stichprobe auf die bekannten Formen, kein Beweis.** Die erste Fassung nannte sich im Kommentar „Eigenschaft statt Satz" und fing von zehn echten All-Aussagen eine, während neun wahre Sätze rot wurden, darunter die ehrliche Korrektur „Nicht jeder Controller ist von uns getestet" (die Meldung schnitt das „Nicht" ab). Die zweite Runde fand an derselben Zeile noch 7 von 14 legitimen Sätzen rot (Methoden-Vokabular ohne All-Anspruch) und eine Ausnahme, die jeder nackten Ziffer galt. **Wer so ein Muster baut, schreibt seine Grenzen daneben** — und zwar beide Richtungen, Loch und Fehlalarm, mit dem Satz, der sie auslöst. Sonst ist der Kommentar die nächste unbelegte Behauptung.
5. **Ein Prozess-Versprechen ohne veröffentlichten Beleg fliegt raus, statt umgeschrieben zu werden.** „Wir messen Input-Latenz" (/redaktion/) und „Wir messen Latenz" (/ueber-uns/) standen da, und **keine einzige der 42 Produktseiten** nennt eine Millisekunden-Zahl. §A5 verbietet erfundene Produktdaten; es gibt keinen Grund, die eigene Arbeit lockerer zu prüfen als die Angaben eines Herstellers.
6. **Eine Eigenschaftsaussage auf der Startseite braucht ihr eigenes Gate.** „Jede unserer 42 Produktseiten nennt mindestens zwei Schwächen" war wahr und von nichts gedeckt: §A6 steht seit dem ersten Tag in der Verfassung und wurde von keiner Prüfung berührt. Auf den generierten Seiten fing der Zeichenvergleich eine gelöschte Schwäche zufällig mit, auf den 13 handgepflegten Reviews nichts (gemessen: von 4 auf 1 Schwäche gekürzt, Lauf blieb grün). Jetzt zählt ein Parser die Punkte je Seite, das Minimum steht im Satz, und unter zwei wird der Lauf rot.

**Grenze, ausdrücklich:** Das Pattern sichert die PRÜFBAREN Teile einer Positionierung. Ob die gewählte Position die richtige ist, also ob wir gegen Amazon und Video antreten wollen und mit welchem Versprechen, ist eine unternehmerische Entscheidung und kein Gate.
**Vorlage:** `scripts/positionierung.py` (Regel) · `scripts/sync_positionierung.py` (Nachzug) · §B11 in `verify.py` · Fälle in `scripts/links_batterie.py` · Gesetze: §A1, §A5, §A6

---

## P-17 · Preiswellen-Pattern [bewiesen 06.10.2026]
**Wann:** Immer wenn Preise oder Bewertungen in `products.json` geändert werden. Eine Preiswelle ist nicht eine Datenänderung, sondern **sechs** gleichzeitige: Datenkern, Generatoren, Schemas, Maschinenwerte, redaktionelle Prosa und abgeleitete Zahlen. Beim Vollabgleich am 06.10.2026 lagen nach dem Schreiben des Datenkerns noch **1.248 Befunde** an, obwohl der Kern korrekt war.

**Regel: Eine Welle hat sechs Ebenen, und sie werden in dieser Reihenfolge abgearbeitet.** Wer eine überspringt, hinterlässt eine Seite, die sich selbst widerspricht.

1. **Datenkern.** `price`, `Bew.`-Spec, `stock`. Preise auf ganze Euro, vorhandener Präfix (`ca.`/`ab`) bleibt.
2. **Datenstand.** `MONAT` und `TAG` in `scripts/datenstand.py`, dazu von Hand der Monat im Trust-Strip von `assets/js/main.js`. In die Kopfzeile jeder Seite bringt ihn Schritt 3. Wo er sonst von Hand im Text steht, nennt `verify.py`.
3. **Generatoren.** `python3 scripts/nachziehen.py` lässt alle laufen, die nach einer Änderung an `products.json` oder am Datenstand dran sind. Die Reihenfolge steht nur dort (seit 23.12.2026).
4. **Schemas und Maschinenwerte.** Läuft in Schritt 3 mit: `sync_product_values.py` schreibt `offers.price`, `availability` und `data-price`. `aggregateRating` steht in keinem Schema mehr (§A4, 30.12.2026). Das Product-Schema der 13 Testseiten baut `sync_testschema.py` ganz neu, aus Datenkern und sichtbarem Text. Korrigiert wird deshalb dort, nie im Schema. Diese Ebene hat am 06.10. **21 falsche Werte** getragen, von denen keiner sichtbar war.
5. **Prosa.** `scripts/preiswelle.py`. Danach `nachziehen.py` **noch einmal**, weil `gen_content.py` zur Prosa gehört und die /produkte/-Seiten daraus gebaut werden.
6. **Abgeleitete Zahlen von Hand.** Differenzen, Prozente, Spannen, Schwellen. Siehe unten. Danach `nachziehen.py` und `verify.py` **noch einmal**: Ein Skript, das etwas meldet, schreibt manchmal gar nichts (`gen_vergleich.py`: „0 geschrieben").

**Pflicht-Mechanismus 1 · Prosa wird zugeordnet, nicht ersetzt.** Ein globales Suchen-und-Ersetzen auf einem Preis ist verboten. Gemessen am 06.10.: **10 der 30 geänderten Werte waren gleichzeitig der AKTUELLE Wert eines anderen Produkts** (der alte Preis des Ultimate 2C ist heute der des MGP-BT2), und `preiswelle.py` hat **159 Fundstellen korrekt abgelehnt**, die ein Replace zerstört hätte. Zugeordnet wird mit drei Regeln, in dieser Reihenfolge:
- der nächste Produktname **davor** (bis 140 Zeichen) — `audit_prosa.naechstes_produkt()`
- der nächste Produktname **dahinter** (bis 70 Zeichen) — für „ab 45 € (GameSir X5 Lite)"
- der **Ort**, wenn in der Nähe gar kein Name steht: die eigene Produktseite, oder in `gen_content.py` der zuletzt geöffnete Slug-Block

Ohne Zuordnung wird **berichtet, nicht geschrieben**. Die Regeln werden aus `audit_prosa.py` IMPORTIERT, nicht nachgebaut — getrennte Muster für Prüfer und Schreiber sind in diesem Repo dreimal auseinandergelaufen.

**Pflicht-Mechanismus 2 · Die Tabelle wird abgeleitet, nicht gepflegt.** `preiswelle.py` liest `git show HEAD:assets/data/products.json` gegen den Arbeitsbaum. Nach dem Commit ist die Tabelle leer und das Werkzeug ein No-Op; es kann nicht gegen eine veraltete Eingabe laufen.

**Pflicht-Mechanismus 3 · Abgeleitete Zahlen nachrechnen.** Differenzen, Prozente, Spannen und Schwellen stehen in KEINEM Produkt und werden daher von keiner Wertprüfung erfasst. Am 06.10. waren es 22 Differenzsätze und eine siebenzeilige Deal-Matrix. Drei Formen, drei Fallen:
- **Differenz:** „8 € günstiger" bei 10 € Differenz. Repoweit greppen: `\d+ *(€|Euro|Prozent) *(mehr|weniger|günstiger|teurer|billiger|Aufpreis|Ersparnis|Unterschied)`.
- **Spanne:** „von 45 € (X5 Lite) über 76 € (G8 Plus) bis 80 € (G8 Galileo)" — nach der Welle war der mittlere Wert der höchste, die **Reihenfolge** war gekippt, nicht nur die Zahl. Eine Spanne muss nach jeder Welle neu sortiert werden.
- **Schwelle:** Die Black-Friday-Matrix nannte ihre Regel selbst („rund 20 Prozent unter dem Regulärpreis") und verfehlte sie um das Fünffache. Wo eine Seite ihre eigene Rechenregel nennt, gehört sie gegatet: die Regel aus der Seite lesen, nicht im Gate zweitführen.

**Pflicht-Mechanismus 4 · Ein steigender Preis kippt Aussagen, nicht nur Zahlen.** Beim Scuf Nomad (40 → 75 €) waren drei Sätze betroffen, die bei 40 € stimmten, darunter ein PRO-Punkt, der nach der Welle das Gegenteil der Wahrheit war („günstiger als die meisten iPhone-Controller" — tatsächlich sind 18 von 23 anderen günstiger). **Für jeden gestiegenen Preis die gesamte Produktseite lesen, nicht nur die Zahlen.** Bei fallenden Preisen ist eine veraltete Zahl peinlich; bei steigenden ist sie eine falsche Kaufempfehlung.

**Verfügbarkeit gehört in den Datenkern, und zwar grob.** `stock` hat vier Werte (`ja` · `nein` · `gebraucht` · `drittanbieter`), nicht Amazons Text. „Nur noch 2 auf Lager" ist morgen falsch; eine Zahl, die täglich verfällt, gehört nicht in einen Datenkern mit Monats-Datenstand. `ja` heißt „neu kaufbar, Knappheitshinweis eingeschlossen". Ein **fehlendes** `stock` ergibt kein „Verfügbar", sondern einen Befund — vorher stand die Aussage 197 Mal als Literal im Markup und war für 6 von 42 Produkten falsch.

**Ein Nachzug erreicht die Prosa, nicht die ATTRIBUTE.** `maskiere_tags()` blankt
`content="…"`, und der Schreiber hängt den Attributtext nicht an. Meta-Description,
og:description, twitter:description und `title` bleiben deshalb stehen -- auf der
Kishi-V3-Seite dreimal „für 88 €", vier Wochen nachdem der Preis 78 € war. Das
Fliesstext-Audit sieht sie zwar, laesst dort aber jede Summe und Differenz der
Seitenprodukte zu (124 − 36 = 88). **Nach jeder Welle gehoeren die Attributwerte der
geaenderten Produkte einzeln gelesen**, und das eigene Gate dafuer verlangt in einem
Attributwert einen PRODUKTPREIS, keine Rechnung.

**Ein Gate fuer eine Aussage muss ALLE Stellen kennen, die sie treffen.** Das
Verfuegbarkeits-Gate las Produktkarten und uebersah die Kaufleiste: 33 Seiten, drei davon
falsch, direkt neben einem Schema, das `OutOfStock` sagte. Beim Bauen zaehlt nicht „faengt
es den Fall, den ich gerade behebe", sondern „wie viele Stellen behaupten dasselbe".
Praktisch: Vor dem Gate einmal repoweit nach dem SATZ greppen, nicht nach der Klasse.

**Wer ein Audit baut, baut den Schreiber mit.** Drei Wertklassen wurden am 30.09. gegatet und nie geschrieben (Schema-Preis, Schema-Bewertung, `data-price`); eine Woche später waren 21 Werte falsch. Ein Audit ohne Schreiber verlagert die Arbeit nur, und bei dreistelligen Stückzahlen bleibt sie liegen — **genau das hat den preis-loop zweieinhalb Monate angehalten.**

**Die Korrektur ist der zweite Bau, nicht das Aufräumen [06.10.2026, teuer gelernt].**
Nach dem ersten Prüflauf waren fünf der acht Blocker der zweiten Runde ERST DURCH die
Korrekturen entstanden. Die fünf Formen, jede einmal passiert:
1. **Ersetzung verloren**: Ein Skript mit mehreren Ersetzungen und `assert` dazwischen
   brach ab, nachdem es die erste im Speicher angewandt hatte, und schrieb die Datei nie.
   → Jede Ersetzung einzeln schreiben, Treffer zählen, 0 melden statt abzubrechen.
2. **Am Output statt an der Quelle korrigiert**: Der Satz kam aus einem Generator, mein
   Edit am HTML war beim nächsten Lauf weg. → Vor jedem Edit fragen, ob die Seite
   generiert ist.
3. **Geltungsbereich gestrichen**: Aus „schwächster Wert unter den iPhone-Controllern"
   wurde beim Umformulieren „schwächster Wert im Sortiment" — und damit falsch. → Beim
   Umschreiben eines Superlativs seinen Bezugsrahmen MITNEHMEN (§A6-Superlativ-Regel).
4. **Markup beim Verschieben zerstört**: Eine Karte landete zwischen `</section>` und
   der nächsten Überschrift, 984 px breit statt 316. → Nach jedem Struktur-Edit im
   Browser nachsehen, nicht nur verify.
5. **Sammelkorrektur mit Lücke**: „80 → 68" an vier Stellen, die fünfte übersehen.
   → Nach der Korrektur denselben grep noch einmal, nicht den nächsten.

**Vorlage:** `scripts/preiswelle.py` (Prosa-Nachzug) · `scripts/datenstand.py` (eine Zeile) · `sync_schemas()` + `sync_maschinenwerte()` in `scripts/sync_product_values.py` · `STOCK_LABEL`/`STOCK_KLASSE`/`STOCK_SCHEMA` in `scripts/produktdaten.py` · BF-Schwellen-Gate in `verify.py` · Beleg: `03-research/raw/amazon/2026-10-06-vollabgleich-42.md` · Gesetze: §A1, §A4, §A5, §A6

---

## P-18 · Direktvergleich-Pattern [bewiesen 06.10.2026]
**Wann:** Jede Seite, die genau zwei Produkte gegeneinanderstellt (`/vergleich/<a>-vs-<b>/`).
**Regel:** Redaktionell sind **Paarung, Sieger und Urteil**. Alles andere kommt aus
products.json und wird bei jedem Lauf neu gerechnet.

**Was abgeleitet wird:** Preis mit Abstand in Euro · Amazon-Bewertung mit Anzahl ·
Verfügbarkeit · Sticks · Verbindung · Plattformen, so wie auf der Produktkarte · die Häkchen · die Kauf-Knöpfe mit
Preis und ASIN. Redaktionelle Zeilen (Design, Abo-Modell, Bauform) stehen in der
Definition und tragen ihre Häkchen im Text, weil ein „Premium-Look" keine Messung ist.
**Aus Tests anderer, seit dem 30.12.2026:** die Zeile „PS5 am Handy" und ihr Teil der
Gegenrede. Beides schreibt `scripts/remoteplay.py`, je Handy mit dem, der es sagt.

**Pflicht-Mechanismus 1 · Die Gegenrede.** Was in den DATEN gegen den gewählten Sieger
spricht, steht auf der Seite: höherer Preis, schwächere Bewertung, dünnere Datenbasis,
fehlende Plattform, ein iPhone, mit dem nur der Verlierer geht, keine driftfreien Sticks, nicht kaufbar. Spricht nichts dagegen,
steht das ausdrücklich da. Beleg für den Wert: In **vier von sieben** Duellen ist der
gewählte Sieger der schwächer bewertete — das stand vorher auf keiner dieser Seiten.

**Pflicht-Mechanismus 2 · Verfügbarkeit nur, wenn sie etwas sagt.** Zwei kaufbare Geräte
brauchen keine Zeile „Verfügbar / Verfügbar". Sobald eines nicht kaufbar ist, ist es die
wichtigste Zeile der Tabelle.

**Pflicht-Mechanismus 3 · Jede Zahl steht hinter IHREM Produktnamen.** Die erste Fassung
der Gegenrede schrieb „schwächer bewertet als der Backbone Pro mit 4,4 und seine
Bewertung ruht auf 152 Stimmen" — das Fließtext-Audit hat die 152 dem Backbone Pro
zugeordnet und den Satz zu Recht rot gemacht. Ein Vergleichssatz braucht beide Namen,
nicht ein Pronomen und einen Namen.

**Ein neues Duell ist eine DEFINITION, keine kopierte Datei.** Der Generator legt die
ganze Seite an und holt Header und Footer aus `sync_header`/`sync_footer`. Die fünf
ersten Duelle sind durch Kopieren entstanden; Ergebnis waren **18 verschiedene
Zeilen-Labels** über fünf Tabellen und **auf drei von fünf Seiten keine Bewertung**.
Ein neuer Seitentyp gehört beim ERSTEN Exemplar generiert, nicht beim fünften.

**Die Paarung ist nicht ableitbar, und das gehört gesagt.** 145 Paare erfüllen die
Datenkriterien (Plattform-Überschneidung, unter 40 % Preisabstand, beide kaufbar). Welche
davon eine Seite verdient, ist eine redaktionelle Entscheidung. Was die Daten liefern,
ist die Begründung: Die beiden am 06.10. gebauten Duelle sind markenintern und tragen
beide eine Bewertungs-Umkehr.

**Nach dem Anlegen prüft verify, was man vergisst.** Die zwei neuen Seiten waren beim
ersten Lauf vierfach rot: Sitemap-Eintrag, eingehender interner Link, zwei
Asset-Versionen. Dieselben Punkte wie bei B4. Dazu die fünfte Stelle, die kein Gate
kannte: **Ein neues Duell muss von den Testseiten der beiden Produkte aus erreichbar
sein.** Die zwei neuen waren von den Marken-Hubs und /vergleich/ verlinkt, aber nicht
von den vier Seiten, auf denen der Leser steht, wenn die Frage aufkommt.

**Pflicht-Mechanismus 4 · JEDE redaktionelle Zeile braucht einen Beleg, und zwar
maschinell.** Die `merkmale`-Zeilen waren von der Prüfung ausgenommen, begründet mit „ein
Premium-Look ist keine Messung". Das trifft auf „Premium-Look" zu und auf „✗ Nein"
nicht: Das behauptet, ein Gerät könne etwas nicht. **Von 17 solchen Zellen hielten sieben
der Prüfung stand.** Nur war die erste Fassung der Regel die halbe: Beleg-Pflicht ab „✗".
Der nächste Prüflauf fand sofort zwei falsche **positive** Behauptungen, die ungehindert
durchliefen („Chroma-RGB ✓ Ja" für den Kishi V3 Pro, obwohl Chroma im Repo nur für den
Kishi **Ultra** belegt ist; „App: GameSir Nexus" mit genau einem Treffer im Repo, nämlich
dieser Zelle). Regel seit dem 06.10., für JEDE `merkmale`-Zeile:

```python
'belege': {
    # Seitengebunden: 'a' und 'b' tragen je ihren eigenen Beleg, weil jede
    # Seite der Zeile etwas anderes behauptet.
    'Stick-Technik': {'a': ('controller/ios/backbone-one-2-review/index.html',
                            'Keine Hall-Effect-Sticks'),
                      'b': ('controller/universal/gamesir-g8-galileo-review/index.html',
                            'Hall-Effect')},
    'Design': 'EINSCHAETZUNG',   # kein ✓, kein ✗, keine Zahl, kein Ja/Nein/Kein
}
```

Das Gate liest jede genannte Datei und verlangt den Suchtext darin; fehlt der Eintrag,
fehlt die Datei oder hat sich die Quelle geändert, wird es rot. Ohne Beleg heißt die
Zelle **„keine Angabe"**. **Ein Haken ist genauso eine Tatsachenaussage wie ein Kreuz** —
deshalb ist „Design: ✓ Premium-Look" zu „Design: Premium-Look" geworden: Eine
Einschätzung darf kein Häkchen tragen, weil ein Haken einen gemessenen Vorteil behauptet.

Zeilen, die sich ableiten lassen, gehören gar nicht in `merkmale`: Vier
„Kabellos"-Zeilen sind entfallen, weil die abgeleitete Zeile „Verbindung" dasselbe aus
products.json sagt, ohne eine Abwesenheit von Hand zu behaupten. Umgekehrt gilt: Wenn die
abgeleitete Zeile **weniger** weiß als die Site („Sticks: keine Angabe" für den Backbone
Pro, dessen Testseite „✗ Keine Hall-Effect-Sticks" sagt), gehört eine belegte Zeile dazu.

**Ein Beleg beweist Anwesenheit eines Textes, nicht Zustimmung.** Die erste Fassung war
eine reine Teilstring-Prüfung, und damit ist mir der schlimmste Fall des Pakets
durchgegangen: `RGB: ✓ Chroma` belegt mit `'Chroma-RGB'` — eine Zeichenfolge, die auf der
Produktseite **genau einmal** vorkommt, nämlich unter `<h3>Schwächen</h3>` („✗ Chroma-RGB
ist Geschmackssache und für das Spielgefühl ohne Nutzen"). Also prüft das Gate zusätzlich die **Umgebung** des Treffers auf `✗`, `con-item` und `<h3>Schwächen`, und zwar **in beide Richtungen und pro Zelle**: Ein Häkchen darf keine Nachteils-Umgebung haben, ein Kreuz braucht eine — oder eine Einschränkung im Belegtext selbst („Nur die Trigger arbeiten mit Hall" steht in einem Prosa-Absatz, nicht in einer Nachteilsliste). Die erste Fassung prüfte nur das Häkchen; damit ließ sich ein `✗` mit einer Zeile aus der **Vorteile**-Liste belegen. Weitere Umgehungen, alle einzeln rot bewiesen: leere Beleg-Liste, leerer
Suchtext (`'' in text` ist immer wahr), verwaister Beleg ohne Zeile, falscher Typ. Und ein
**Feldname** ist kein Beleg: `"Gew."` hielt auch bei „999 g", die Zahl muss im Suchtext
stehen.

**Pflicht-Mechanismus 5 · Der Seitenrahmen gehört ebenfalls geprüft.** `titel`, `lead`,
`kurzurteil` und die Abschnitte schreibt der Generator **einmal beim Anlegen** und fasst
sie danach nie wieder an; bei bestehenden Dateien pflegt er nur den Markerblock. Als der
Em-Dash im generierten Titel im Code behoben war, stand er weiter in sechs Meta-Tags der
zwei neuen Seiten, und `verify.py`, `gen_vergleich.py --check` und `idempotenzprobe.py`
waren gleichzeitig grün. **„baumstabil=True" beweist, dass der Markerblock passt, nicht
dass die Seite zur Definition passt.** Das Gate vergleicht jetzt `<title>`, `og:title` und
`twitter:title` gegen `titel` und die Felder `lead`/`kurzurteil`/`abschnitte` gegen die
Seite.

**Was auch Mechanismus 4 und 5 NICHT abdecken, und das gehört gesagt:** Die Urteilsfelder
haben eine Drift-Prüfung gegen die Definition, aber **keine Sachprüfung gegen die
Tabelle**. Drei Urteile haben deshalb der eigenen Seite widersprochen („Klinke … überlegene
Wahl" neben einer Tabelle, die „keine Angabe" sagt; „vier Euro weniger … entscheiden"
neben einem Lead, der sagt „Die Entscheidung fällt woanders"; „deckt mehr Einsatzfälle ab"
neben einer identischen Plattformen-Zeile). **Wer eine Prämisse kippt, muss jedes Urteil
nachziehen, das darauf stand**, und beim Umschreiben eines Urteils Lead, Tabelle und
Absätze danebenlegen — sonst behebt man einen Widerspruch und erzeugt den nächsten. Genau
das ist zwischen zwei Prüfrunden passiert. Dafür gibt es keine Maschine, nur die Regel.

**Wo eine Identität gemeint ist, gehört ein Gleichheitszeichen hin, kein `in`.** Drei Prüfungen dieses Pakets arbeiteten auf Teilstrings und waren genau in dem Fall blind, den sie fangen sollten: `'razer-kishi-v3' in 'razer-kishi-v3-pro-review'` (die Seite des Pro durfte eine Aussage über den V3 belegen), `'38' in '138 g'` (eine halbierte Zahl hielt) und `'Preis' in 'Preis-Leistung'` (ein redaktionelles Label hätte die gerechnete Preiszeile still gelöscht). Jetzt: Ordnernamen exakt (`<slug>` oder `<slug>-review`), Zahlen als eigenständige Tokens (`(?<![\\w,.-])…(?![\\w,.-])`, **nicht** `\\b` — das hat „1" in „4,1" und „3,5" in „3,5-mm" gedeckt), und die Ersetzung einer abgeleiteten Zeile wird in der Definition **deklariert** (`'ersetzt': {'Hall bei den Sticks': ['Sticks']}`), nicht erraten. Die Umstellung auf die Deklaration hat sofort eine Dopplung freigelegt, die die Heuristik zufällig verdeckt hatte: **Eine Heuristik, die das Richtige tut, ohne dass man weiß warum, verbirgt so viel wie sie löst.**

**Und `'EINSCHAETZUNG'` darf kein Freifahrtschein sein.** Der Zweig sprang vor der Zahlenprüfung ab, womit ein Wort in `belege` jede Zahl der Zeile von der Belegpflicht befreite. Eine Einschätzung trägt jetzt weder Häkchen noch Kreuz noch Zahl.

**Ein Beleg beweist einen Text, keinen Bezug — deshalb ist er seitengebunden.** Die Regel prüfte zuerst, aus welcher **Datei** ein Beleg kommt, nie über **welches Produkt darin** er etwas sagt. Mit `products.json` als unbedingt freigegebener Datei war damit jede Zeichenfolge aus 42 Produkten als Beleg zulässig: „Chroma 12 LEDs" (Phone Cooler) belegte ein Merkmal des Kishi V3 Pro, „138 g" (Backbone One) eine Gewichtsangabe desselben Geräts. Genau dort sind die beiden Namensfehler dieses Pakets entstanden. Form seit dem 06.10.:

```python
'belege': {
    'Stick-Technik': {'a': ('controller/ios/backbone-one-2-review/index.html',
                            'Keine Hall-Effect-Sticks'),
                      'b': ('controller/universal/gamesir-g8-galileo-review/index.html',
                            'Hall-Effect')},
}
```

Jede Seite, die etwas behauptet, braucht ihren **eigenen** Beleg. Der Ordnername der Quelle muss `<slug>` oder `<slug>-review` **ihres** Produkts sein; in products.json wird nur das Objekt dieses Produkts durchsucht. Eine Seite, die „keine Angabe" sagt, darf keinen Beleg tragen (überflüssiger Beleg = Befund). Dazu zwei Prüfungen, die die wiederkehrenden Fehler direkt adressieren: **jeder Messwert** (Zahl plus Einheit) in `lead`, `kurzurteil` und `urteil` muss in der Tabelle oder im Datenkern der beiden Produkte stehen, und **Markennamen gehören ihrem Gerät** (`Sensa` → V3 Pro, `Chroma` → Kishi Ultra und Phone Cooler, `TPSiV` → Kishi Ultra, `Backbone+` → die zwei Backbones); steht einer auf einem Duell ohne sein Gerät, wird es rot. Zwei weitere Löcher, beide
nachgemessen rot: Ein Beleg durfte von einem **fremden** Produkt kommen (die Seite des
Kishi Ultra belegte ein Merkmal des Kishi V3 Pro), und die **Zahl in der Zelle** hing an
nichts (Zelle „999 g", Beleg weiter „138 g", exit 0). Jetzt muss die Beleg-Datei zu `a`
oder `b` des Duells gehören oder products.json sein, und jede Zahl aus der Zelle in
mindestens einem Belegtext derselben Zeile vorkommen. Die erste Regel fand beim Einbau
sofort zwei echte Fälle.

**Während ein Prüfer liest, wird nicht geschrieben.** Zweimal in diesem Paket habe ich im
Arbeitsbaum editiert, während ein Prüflauf darin gelesen hat. Einmal waren zwei Befunde
beim Nachmessen schon weg, einmal entstand ein Bericht gegen einen Stand, der fünf Minuten
später nicht mehr existierte — inklusive eines sekundenlang roten `verify.py` und vier
falsch-roter Batteriefälle. Macher ≠ Prüfer ist nicht nur eine Aussage über den Kontext,
sondern auch über die Zeit. Besonders gefährlich bei den Batterien, die Dateien mutieren
und zurückstellen: Sie können einen parallelen Edit überschreiben.

**Und die Gegenrichtung ist genauso ein Fehler** (das Beispiel gilt nur für den V3 Pro, siehe
Nachtrag in Constitution §A5)**:** Eine belegte Zahl zu streichen, weil man
ihren Beleg nicht gefunden hat, ist so falsch wie eine zu erfinden — „✓ 2 Rücktasten +
2 Bumper" auf „2 Rücktasten" verkürzt, während 14 Seiten im Repo und zwei FAQ-Stellen der
betreffenden Testseite von vier sprachen. Vorsicht fühlt sich beim Machen wie Sorgfalt an
und ist es nicht, wenn sie ungemessen bleibt.

**Pflicht-Mechanismus 6 · Ein Duell deckt Widersprüche auf, also prüft man sie zu Ende.**
Solange zwei Produkte auf getrennten Seiten stehen, kann die eine ein Merkmal behaupten
und die andere schweigen, ohne dass es auffällt. In einer Tabelle muss man sich
entscheiden. Beim ersten Bau führte das zu drei Falschaussagen (Pass-Through beim G8
Plus auf „✗ Nein", obwohl das Listing „unterstützt das Durchladen" sagt; eine Testseite,
die „3,5-mm-Audio" und „Kein 3,5-mm-Anschluss" gleichzeitig behauptete; 230 g für ein
Gerät ohne Gewichtsangabe). Daher gilt für jede Tabellenzeile:
1. **Beide Seiten gegen den Datenkern.** Ein `✗ Nein` behauptet Abwesenheit und braucht
   dafür einen Beleg. Eine Lücke im Datenkern ist keiner: Aus „kein Extra-Feld" wurde
   „Zusatztasten: 0" und damit eine Behauptung aus einem Loch. Richtig ist `keine Angabe`.
2. **Ist nichts belegt, fällt die Aussage in BEIDE Richtungen weg.** Nicht die Mehrheit
   der eigenen Seiten entscheidet. „Keine Angabe" ist eine zulässige Antwort auf einer
   Kaufseite, ein geratenes Häkchen nicht.
3. **Widerspruch heißt Repo-weite Gegenprobe, nicht Zeilenfix.** Die 230 g standen nach
   dem Fix der Testseite weiter zweimal im Blog. Wer nur die Stelle korrigiert, die der
   Prüfer genannt hat, hat den Prüfer bedient und nicht den Fehler.
4. **Exklusivaussagen werden gezählt.** „der einzige Controller im Sortiment, der …"
   gegen products.json nachrechnen; bei Bluetooth waren es 17 von 42, und die erste Messung ergab 11, weil sie nach `BT` suchte und `Bluetooth` übersah. Zählbare Aussagen
   ohne Zählung sind der Normalfall des Irrtums.

**Was der Generator selbst falsch machen kann (alles am 06.10. real passiert).** Fünf
Fehler, bei denen jedes Gate grün blieb: Kopfzeile als `<td>` statt `<th scope="col">`
(drei Seiten verloren ihre Header-Zellen, die Regel `.vs-table th` lief ins Leere, für
Screenreader keine Tabelle mehr) · `h.find(START)` sieht nur das erste Markerpaar, ein
zweiter Block zeigte dauerhaft alte Preise · `if befunde:` gegen die globale Befundliste
übersprang nach dem ersten Fund alle weiteren Duelle · `len(la) > len(lb)` verglich
Zeichen statt Plattformen, womit „keine Angabe" (12) gegen „Android" (7) gewann · und
die redaktionelle Prosa stand außerhalb des Markerblocks, konnte also von der Definition
abdriften (beim Korrigieren einer falschen Passage genau so eingetreten). **Drei dieser fünf Stellen haben einen Befund im Gate** (zweites Markerpaar, Prosa-Drift, fehlende Header-Zellen); die beiden anderen sind **Logikkorrekturen ohne eigenen Befund** (`len()` auf Plattformzahl statt Zeichenlänge, Befundprüfung duellweise statt global) und werden nur als Blockdrift rot. Die erste Fassung dieses Absatzes behauptete Gate-Schutz für alle fünf — eine Dokumentation, die mehr verspricht als die Maschine hält, ist schlimmer als keine. Dazu: Eine CSS-Klasse, die im Markup
aller Seiten steht, gehört in `style.css`, nicht in das `<style>` von zweien —
`.cta-pair` fehlte auf fünf von sieben Seiten, direkt am Kauf-Knopf.

**Vorlage:** `scripts/gen_vergleich.py` · Gate 15 (`--check`) in `verify.py` ·
Protokoll: `05-protokoll/2026-10-06-content-m9-vergleichsseiten.md` ·
Gesetze: §A1, §A4, §A5, §A6

---

## P-19 · Zahlgebundene Prosa [bewiesen 01.11.2026]
**Wann:** Jeder Generator, dessen Fließtext eine Menge aus den Daten nennt
(„vier der sieben Sets", „zwei der drei Geräte liegen unter 3,8 Sternen").
**Regel:** Zahlwort, Substantiv, Artikel und Verb kommen aus derselben Zahl.
Von Hand gebeugt wird nichts.

**Der Befund, der das Pattern erzwungen hat.** `gen_zubehoer_sections.py` schrieb
„Ein der sieben Sets liegt unter 3,8 Sternen" und „bei ein Sets steht keine
Maßangabe": Die Zahl kam aus products.json, Substantiv und Verb standen fest im
Text. Beide Sätze waren am Tag des Baus richtig und beim nächsten Preisabgleich
falsch. In sieben Prüfrunden war das die häufigste Einzelklasse.

**Pflicht-Mechanismus 1 · Helfer statt Gedächtnis.** `mz(n, sg, pl)` ·
`mz_dativ` · `die_mz` (mit Artikel) · `anteil(k, n, pl)` („vier der sieben Sets",
bei Vollständigkeit „alle sieben Sets") · `vb(n, sg, pl)`. Messbar: Wie viele
Zeilen schicken ihre Zahl durch einen Helfer, wie viele beugen von Hand? Im
Zielzustand sind die handgebeugten Stellen unerreichbar oder begründet.

**Pflicht-Mechanismus 2 · Kein Gate auf die Mengenstärke.** Ein Gate, das
`len(schwache) != 1` festnagelt, schützt die Grammatik und blockiert dabei die
nächste korrekte Datenpflege — also genau den Vorgang, den §A5 verlangt. Die
Grammatik gehört an die Zahl, nicht in ein Gate (P-13 Mechanismus 6). Im
Zubehör-Paket sind vier solche Gates wieder entfernt worden, nachdem die Helfer
standen.

**Pflicht-Mechanismus 3 · Die Null ist kein Zahlwort.** Alle Helfer brechen bei
0 ab. Ein Satz über eine leere Menge gehört weggelassen, nicht mit „null"
formuliert: „0 der drei Geräte liegen unter 3,8 Sternen" wäre nicht nur falsch
geschrieben, sondern inhaltlich leer — nichts ist dann „unbequem", und die
Fußnote verwiese auf eine graue Markierung, die es nicht gibt.

**Pflicht-Mechanismus 4 · Der Rahmen entfällt mit dem Inhalt.** Steht ein
Mengen-Satz unter Bedingung, gehört das `<p>` in dieselbe Bedingung. Sonst bleibt
ein `<p></p>` stehen, und die Seiten-CSS macht daraus eine sichtbare Lücke.

**Pflicht-Mechanismus 5 · Die Untergrenze ist eine Entscheidung, keine Beugung.**
Sieben Stellen hätten bei einer Einproduktkategorie „ein Sets" geschrieben. Die
Antwort darauf ist kein Singular-Zweig an sieben Stellen: Mit einem Produkt ist
auf einer vergleichenden Seite kein Satz mehr wahr. `rows_of()` bricht unter zwei
Produkten ab und nennt den Grund.

**Pflicht-Mechanismus 6 · Eine Ellipse ist auch eine Beugung von Hand.**
Gelernt am Tablet-Hub (01.11.): Ein Erklärsatz wurde aus einer Tabelle
zusammengesetzt, deren zweiter Eintrag sein Verb einsparte („Millimeter die
Gerätebreite") — die Ellipse trug nur, solange der erste Eintrag zuerst stand.
Die Reihenfolge kam aber aus der Preissortierung. Ein Preisdreher hätte
„Millimeter die Gerätebreite, Zoll misst die Bildschirmdiagonale" ergeben, eine
einzelne Gruppe ein verbloses Fragment. **Jeder Baustein, der einzeln stehen
kann, muss einzeln stehen können.**

**Pflicht-Mechanismus 7 · Ein Generator hängt zur Laufzeit nicht am Vault.**
Ein Beleg des Tablet-Hubs zeigte auf eine Datei unter `brain/`. Die
Idempotenzprobe arbeitet in einer Kopie OHNE `brain/`, der Generator brach dort
ab, und die Batterie ging von 0 auf 1 Befund. `brain/` ist lebendes Gedächtnis,
kein Deploy-Artefakt: Dateien werden konsolidiert und umbenannt. Belege zeigen
in den ausgelieferten Baum, die Forschungsdatei steht als Quelle im Kommentar.

**Pflicht-Mechanismus 8 · Geteilte Prüfungen werden importiert, nicht nachgebaut.**
Das Beleg-Gate des Tablet-Hubs prüfte zuerst nur, ob der Suchtext in der Datei
vorkommt — und `"Pass-Through-Charging"` steckt in `"Kein Pass-Through-Charging"`.
Die Richtungsprüfung existierte seit dem 06.10. in `gen_vergleich.py`. Sie steht
jetzt als `beleg_umgebung()` in `seitenbau.py`, und beide Generatoren rufen sie.
Wer eine vorhandene Prüfung nachbaut, baut sie schwächer.

**GRENZE, gemessen und benannt.** Drift- und Mass-Gate prüfen Zahlen,
`check_claims` prüft Verhältnisse zwischen Produkten im Datenkern. **Ein Satz ohne
Zahl und ohne Produktverhältnis passiert beides ungeprüft.** Belegt: „Der Razer
Phone Cooler ist spritzwassergeschützt" und „der leiseste Kühler am Markt" liefen
im Prüflauf unberührt durch. Solche Sätze sind wenige, sie stehen als Literale im
Generator, und sie gehören beim Bau aufgelistet, damit ein Prüfer sie wiederfindet.
Im Zubehör-Paket sind es rund ein Dutzend, überwiegend Regeln fremder Spiele
(PUBG-Controller-Sperre) und Technik-Allgemeinplätze (Peltier braucht Strom). Vier
der sieben Blocker aus Prüfrunde 1 lagen in dieser Klasse und wurden durch Lesen
gefunden, nicht durch eine Maschine.
**Nachtrag 22.12.2026:** Die PUBG-Sperre in dieser Liste hatte keine Quelle. Sie war hier als ungeprüft
benannt, und genau dabei blieb es. Wer eine Lücke aufschreibt, prüft die Sätze darin gleich mit. Für Regeln
fremder Spiele gibt es jetzt ein Gate (`scripts/spielregeln.py`).

## P-20 · Ortsregel-Pattern [bewiesen 22.12.2026]
**Wann:** Eine Regel soll für alle Überschriften, Absätze oder Links an einem Ort gelten.
**Form:** Der Ort steht in `:where()`, das Element dahinter nackt:
`:where(main) :where(.container[style*="760px"]) p { … }`. So wiegt die Regel so viel wie `p`, und jede
Klasse gewinnt. Soll ein Baustein an einem Ort anders aussehen, nennt die Regel seine Klasse
(`main .vs-table tr td.winner`).
**Nicht so:** `main .container p { … }`, danach Ausnahmen für `.btn`, `.pcard-name` und den nächsten Fall.
**Gate:** `scripts/stil_pruefung.py`, Frage 2. Ein Befund heißt fast immer: Ort in `:where()`.
**Gesetze:** §A7.

## P-21 · Abzug-Bindung-Pattern [bewiesen 22.12.2026]
**Wann:** Eine Aussage über ein Produkt stammt aus einem Abzug: Bauform, Maß, Lieferumfang, Gerät, Foto.
**Form:** Eine Tabelle im Prüfskript, je Produkt mit ASIN und den abgeschriebenen Werten. Der Datenkern wird
dagegen geprüft, die Seiten gegen den Datenkern. Wechselt die ASIN, wird es laut.
**Grafiken und Ranglisten** rechnet das Prüfskript selbst noch einmal, ohne den Generator zu importieren. Sonst
bestätigt der Generator seinen eigenen Fehler.
**Nicht so:** den Datenkern aus dem Prüfskript füllen oder umgekehrt. Beide werden von Hand aus dem Abzug
geschrieben, das ist der Sinn.
**Vorlagen:** `_LISTING` in `verify.py` (Controller), `LISTING` in `scripts/zubehoer_pruefung.py` (Zubehör).
**Gesetze:** §A5.

## P-22 · Messwert-Grafik-Pattern [bewiesen 22.12.2026]
**Wann:** Fremde Messwerte sollen als Bild auf die Seite: Verlauf, Vergleich mit und ohne, Rangfolge.
**Form:** Die Werte stehen einmal in einem Skript. Es baut daraus HTML und CSS, keine Bilddatei, kein JavaScript.
Jede Zahl steht auch als Text da, bei einem Verlauf als kleine Tabelle unter der Kurve. Der Titel nennt, was
gemessen wurde, die Zeile darunter Gerät, Test und Datum.
**Farben:** ohne Kühler `#c2410c`, mit Kühler `#0a6ed1`, auch bei Farbschwäche unterscheidbar. Die Farbe trägt nie
allein, daneben steht das Wort.
Bei Kabel gegen Bluetooth sind es dieselben zwei Töne, Kabel blau.
**Passt ein Gerät nicht ins Bild,** steht es trotzdem in der Grafik, und der Text sagt es.
**Prüfung:** Das Skript liest die fertige Seite und rechnet aus den Prozentangaben zurück auf Grad und Minuten, bei der
Verzögerung aus der Balkenlänge auf Millisekunden.
**Von bis:** Hat ein Gerät eine Spanne (Klemmweite), beginnt der Balken nicht bei null. Was hineinpassen soll, liegt als
heller Streifen dahinter, und die Spanne steht als Zahl daneben.
**Vorlagen:** `scripts/messwerte.py`, Seiten `blog/handy-kuehler-sinnvoll` und `/zubehoer/handy-kuehler/`.
`scripts/verzoegerung.py`, Seite `blog/usb-c-vs-bluetooth`. `scripts/galaxy.py`, Seite `blog/controller-samsung-galaxy`.
`scripts/iphone.py`, Seiten `blog/controller-iphone-15-16-usb-c` und `blog/controller-iphone-duo`, dort auch mit maßstäblichen Zeichnungen.
**Neues Gerät:** Zuerst die Seiten durchgehen, die schon etwas darüber behaupten. „iPhone ab 15" war richtig, bis es ein faltbares gab. Eine Ausnahme
leitet `scripts/kompat.py` aus den Maßen ab, damit sie auf jeder Produktseite gleich steht.
**Gesetze:** §A2, §A5, §A6.

## P-23 · Foto-Karten-Pattern [bewiesen 22.12.2026]
**Wann:** Eine Seite verweist auf ein Produkt oder stellt zwei gegenüber.
**Form:** `fotokarte.py` liefert Foto, Name, Preis, Bewertung mit Anzahl und Lieferstatus. Das Foto steht im HTML in
480 Pixeln. Dahinter liegt ein Zeichen, das nur erscheint, wenn das Foto fehlt.
**Zwei Geräte nebeneinander:** Name, Bewertung und Preis stehen auf je einer Linie (`subgrid`), „vs." zwischen den
Fotos.
**Auswahl:** eine Regel mit benannten Bedingungen, nie eine Liste von Hand. Ausnahme: Altmodelle in `longtail.json`,
dort gehört die Begründung zur Seite.
**Prüfung:** am fertigen HTML, nicht nur gegen den Generator.
**Vorlagen:** `scripts/aehnliche.py`, `scripts/duelle.py`, `gen_vergleich.kopf()`.
**Gesetze:** §A1, §A2, §A6, §B7.

## P-24 · Kaufkarten-im-Artikel-Pattern [bewiesen 22.12.2026]
**Wann:** Ein Artikel empfiehlt Geräte oder erzählt, was Käufer mit ihnen erleben.
**Zwei Arten:** Kaufkarten mit Knopf, nur ab 3,8 Sternen und lieferbar. `stimmen` ohne Knopf, dort stehen auch Geräte,
von denen wir abraten.
**Zwei Sätze auf der Kaufkarte:** warum das Gerät in diesem Artikel steht, dann an welche Handys es passt und was es
nicht kann. Der zweite steht einmal je Produkt in `artikelkarten.PASST`, mit Fundstelle in der Belegdatei. Preis und
Sterne stehen nie im Satz.
**Ein Ausschluss steht an jedem Kaufknopf [30.12.2026]:** Schließt der Händler Geräte aus, trägt der Datenkern das Merkmal
„Nicht für". Es steht auf der Kaufkarte, in der schmalen Zeile oben im Artikel (P-28), ganz auf der großen Produktkarte,
also auch im Finder, und im Kopf der Produktseite. Nur im Text reicht nicht: Der Finder nannte den abxylute S8 „Bester Match" für Android und verschwieg
das Galaxy S25 Ultra.
**Ist die Karte selbst ein Link [30.12.2026],** steht der Knopf darunter im selben Rahmen, nicht darin: Ein Link im Link ist ungültig, der Browser zerlegt die Karte. So auf `/vergleich/`, dort
gehört der Knopf dem Sieger des Duells, mit Preis und Handys.
**Steht eine Deal-Schwelle daneben,** heißt der Knopf „Preis prüfen": Der Leser will erst wissen, was es gerade kostet. Die Schwelle rechnet `sync_deals.py`, die Regel dazu steht im Text der Seite.
**Unter dem Preis** steht klein „Affiliate-Link" [30.12.2026]. Das gilt für jede Form von Kaufknopf, vom Streifen im Hub bis zum Duell (§C2).
**Das Schild** sagt, für wen die Karte ist („Für unterwegs", „Schritt 2: Finger Sleeves"). Haken und Kreuz nur, wenn es
wertet.
**Menge:** eine bis vier Karten. Mehr ist eine Bestenliste, und die gibt es schon. Ausnahme: Jede Karte beantwortet eine
eigene Frage. Bei der Spieleliste sind es sechs, jede zeigt, was Käufer mit diesem Modell spielen.
**Reihenfolge:** nach einem Merkmal, das im Artikel steht. Kein „Testsieger" ohne Test.
**Jeder Artikel** hat Kaufkarten, oder in `artikelkarten.OHNE_KARTEN` steht, warum nicht.
**Technik:** Auswahl, Schild und erster Satz in `artikelkarten.KARTEN`, alles andere aus `products.json`. Der Artikel
enthält nur zwei Kommentare als Platzhalter.
**Vorlage:** `/blog/controller-fuer-call-of-duty-mobile/` (beide Arten), `/blog/guenstige-handy-controller/` (drei Karten).
**Gesetze:** §A1, §A2, §A6, §C2.

## P-25 · Such-dir-deins-Pattern [bewiesen 23.12.2026]
**Wann:** Eine Anleitung gilt für viele Geräte, und jeder Mensch hat nur eins davon.
**Form:** Oben Kacheln mit Bild und Name. Auf der Kachel steht schon die Antwort: geht, geht nicht, ab welcher Version. Der
Tipp springt zum Abschnitt (`#id`), ohne JavaScript.
**Der Abschnitt:** Voraussetzungen als kurze Zeile, ein Bild mit markierter Taste, höchstens vier Schritte, dann der Weg
zurück. Quelle im Text.
**Auch was nicht geht, bekommt eine Kachel.** Danach wird gesucht, und die ehrliche Antwort ist kurz.
**Bilder:** eigene Zeichnung ohne Logo, einmal als `<symbol>` in der Seite, für Kachel und Anleitung dieselbe.
**Prüfung:** Zahlen auf Kachel und Abschnitt gegen die Belegdatei, jedes Sprungziel, jede Vorlage.
**Vorlage:** `/blog/controller-mit-handy-verbinden/`, `scripts/konsolen.py`.
**Gesetze:** §A2, §A6, §A7, §B5.

## P-26 · Kaufbox-Pattern [bewiesen 23.12.2026]
**Wann:** Jede Seite, die ein einzelnes Produkt zeigt, auch ein Altmodell.
**Form:** `<main class="produkt">` mit genau vier Kindern: `.page-hero`, `.sticky-cta` (die Kaufbox), `.section` (der Inhalt), `.kauf-leiste`. Die Stile stehen nur in
`style.css`, eine Seite ändert daran nichts.
**Breit** steht die Box rechts neben Kopf und Text und läuft mit. **Schmal** steht sie mit Foto und Preis unter der Überschrift, und die Leiste mit dem Knopf bleibt
vom ersten Bild an am unteren Rand. Zu sehen ist immer nur ein Hauptknopf. **Quer** (bis 430 px hoch) bleibt keine Leiste stehen, dort hat die Box ihren Knopf.
**Ziel des Hauptknopfs:** zu Amazon nur ab 3,8 Sternen und regulär lieferbar. Sonst zu den ähnlichen Modellen, und die Leiste nennt den Grund. Beim Altmodell zur besten
Alternative.
**Messen am kleinen Bild:** Das erste Bild am Handy ist 660 Pixel hoch, nicht 812. Der Rest gehört der Adresszeile.
**Prüfung:** `kaufbox.befunde()` für jede Seite, `stil_befunde()` für die Kaskade in `style.css`. Ob die Box wirklich im ersten Bild steht, misst nur ein Browser.
**Vorlage:** `scripts/kaufbox.py`, `scripts/sync_kaufbox.py`.
**Gesetze:** §A1, §A2, §A6, §A7, §C2.

## P-27 · Testlage-Pattern [bewiesen 23.12.2026]
**Wann:** Ein Modell, das wir nicht getestet haben, zu dem es aber mindestens drei fremde Tests gibt und nach dessen Test gesucht wird.
**Form:** Zählung in zwei Spalten (dafür, dagegen): Punkt, „8 von 10", eine Reihe aus vollen und leeren Punkten, darunter die Namen. Dann jeder Test mit Link, Tag und Fazit in
eigenen Worten. Wo die Tests sich widersprechen, je Fall eine Zeile mit ✓, ± oder ✗. Am Ende drei Kaufkarten für alle, zu denen das Modell nicht passt (P-24).
**Vorgehen:** Tests lesen, Belegdatei unter `03-research/raw/messwerte/` mit der Tabelle „Auf der Seite gezählt", Eintrag in `testlage.TESTLAGEN`, Kaufkarten in
`artikelkarten.KARTEN`, `gen_pages.py --regen`. **Jede Zeile zweimal am Wortlaut lesen:** Gezählt wird, was dasteht, nicht, was man über das Gerät weiß.
Beim zweiten Mal jeden Test gegen alle Punkte lesen, sonst fällt nicht auf, wer fehlt.
**Regeln:** Der leere Punkt ist erklärt. Kein Bild aus den Tests, keine Zitate über einen Halbsatz. Zeichnungen sind selbst gemacht. Ein Test, der sich nur zum Teil
lesen ließ, zählt nur, wo er den Punkt nennt, und steht unter `teilweise`. Ein Urteil über den Preis nennt den Preis von damals.
**Woher das Gerät kam, steht dabei:** vom Hersteller gestellt (`gestellt`), vom Händler oder selbst gekauft (`herkunft`). Ein Test ohne Datum heißt „ohne Datum“, und der Satz zum
Zeitraum sagt es. Beides prüft `testlage.py` gegen die Belegdatei.
**Was die Zählung verschweigt, steht darunter (`dazu`):** Ein Test sieht den Punkt ausdrücklich anders, zwei Texte gleichen sich Absatz für Absatz, der Preis hinter „Viel fürs Geld“.
**Mehrere Modelle in einer Übersicht** bekommen eine gemeinsame Zeile, nicht je eine (`testlage.hinweis(*modelle)`).
**Prüfung:** `testlage.befunde()` in `verify.py`, rechnet an der fertigen Seite gegen die Belegdatei. Zahlen auf anderen Seiten prüft es mit.
**Vorlage:** `scripts/testlage.py`, `/produkte/scuf-nomad/`, `/produkte/razer-kishi-ultra/`, `/produkte/8bitdo-ultimate-mobile/`, `/produkte/abxylute-s8/`.
**Gesetze:** §A2, §A4, §A6, §C3.

## P-28 · Empfehlung-vorab-Pattern [bewiesen 23.12.2026]
**Wann:** Ein Artikel, in dem vor dem ersten Kaufknopf mehr als 320 Wörter stehen.
**Form:** Direkt unter der Direkt-Antwort je Gerät eine schmale Zeile: Schild, Foto, Name, an welche Handys es passt, Bewertung, Preis, Knopf. Ein bis drei Geräte. Darüber
steht, wofür sie da sind, daneben „Mehr dazu ↓" zu den Kaufkarten, die sagen, warum.
**Auswahl:** nur Geräte, die im selben Artikel eine Kaufkarte haben (P-24). Schild, Preis und Handys kommen von dort und aus `products.json`. Ist der Artikel enger als der
Datenkern (PS5 nur am iPhone), sagt die Zeile das Engere.
**Das Schild steht hier ohne seine Überschrift.** Klingt es allein falsch, bekommt es in `VORAB` ein eigenes.
**Wo nicht:** wo erst eine Warnung oder Hilfe kommen muss. Dort führt ein Link zu den Karten, der Grund steht in `OHNE_VORAB`.
**Startseite, `/zubehoer/`, `/zubehoer/trigger/`, `/produkte/`, `/vergleich/` und `/black-friday/`:** höchstens 200 Wörter vor dem ersten Kaufknopf. Auf der Startseite kommen die Bestseller direkt nach dem Hero,
auf `/zubehoer/` unter den Kacheln die erste Karte jeder Kategorie, auf `/zubehoer/trigger/` je Wunsch eine Zeile (P-3), auf `/produkte/` unter den Kacheln unsere erste Wahl.
**Prüfung:** `artikelkarten.befunde()`, `sortiment.befunde()` und `zubehoer_pruefung.wahl_fehler()` lesen die fertige Seite und rechnen gegen `products.json`. Wie viele Pixel es am
Handy sind, misst nur ein Browser.
**Vorlage:** `scripts/artikelkarten.py` (`VORAB`), `/blog/usb-c-vs-bluetooth/`.
**Gesetze:** §A1, §A2, §A6, §C2.

## Offen / noch zu definieren
- Outreach-Vorlagen-Pattern (Block F — Blogger-Anschreiben)
- Scheduled-Loop-Pattern (Automatisierung via Claude-Desktop-Schedule — erst nach 2–3 manuellen Läufen je Loop)

*SPC Pattern-Katalog v7.9 · 2026-12-30*

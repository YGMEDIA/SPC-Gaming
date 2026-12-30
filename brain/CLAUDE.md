# CLAUDE.md — SPC Gaming

Du arbeitest am SPC-Gaming-Repo: **smartphone-controller.com** — deutsche Amazon-Affiliate-Plattform
für Smartphone-Gaming-Controller & Zubehör (YG MEDIA). **LIVE** auf GitHub Pages.
Stack: Statisches HTML/CSS/JS · products.json als Datenkern · Python-Generatoren · GTM/GA4 · Amazon PartnerNet (`ygmedia-21`).

## Wissensquellen (in dieser Reihenfolge, nie alles auf einmal lesen)
1. `brain/SPC-FRAMEWORK.md` — kanonische Referenz: Geschäftsmodell, Keyword-Strategie, Architektur, Roadmap. Gewinnt bei Konflikten.
2. `brain/01-constitution/SPC-CONSTITUTION.md` — Gesetze §A (Site) · §B (SEO/GEO) · §C (Recht) · §D (Betrieb). Was sie verletzt, wird nicht gemergt.
3. `brain/02-patterns/SPC-PATTERNS.md` — Bau-Muster P-1…P-15. Jede Änderung folgt einem Pattern oder definiert ein neues.
4. `brain/STATUS.md` — lebendiges Session-Gedächtnis. Direkt nach dem INDEX lesen.
5. `brain/06-specs/` — größere Vorhaben nur nach freigegebenem Spec.
Lies gezielt (INDEX → relevante Seite → Links), nie den ganzen Vault (Framework 7.6).

## Harte Regeln
- **products.json ist die einzige Produkt-Wahrheit** (§A1). Preise/Specs/ASINs werden dort gepflegt; HTML wird generiert oder per Script gesynct — nie divergent von Hand.
- **Statik zuerst (GEO, §A2):** Jede Seite zeigt ihren vollen Inhalt ohne JavaScript. JS hydratisiert nur. Nach Umbauten: No-JS-Check via `scripts/verify.py`.
- **Produktdaten NUR aus Yasins Amazon-Screenshots** (§A5). Amazon blockt jeden programmatischen Zugriff (403) — web_fetch auf Amazon ist zwecklos. Nie Preise/Bewertungen erfinden oder "aktualisieren" ohne Beleg.
- **Schema-Gesetz (§A4):** Keine Sterne im Schema: `aggregateRating` ist verboten, die Zahlen gehören Amazon und stehen nur sichtbar auf der Seite. Jedes Product trägt `offers` oder `review`, und jeder Schema-Wert steht sichtbar im Seitentext. Verstoß = Rich-Results-Risiko + manuelle Maßnahme.
- **Tracking (§A8):** Custom Events NUR als `dataLayer.push({event: '...'})` mit den GTM-DLV-Namen (product_name, destination, platform, budget, prio). NIE `gtag('event', ...)`.
- **Affiliate-Links** entstehen ausschließlich in main.js aus `data-asin` → `amazon.de/dp/[ASIN]?tag=ygmedia-21`. Buttons tragen `href="#"` + data-asin, nie harte Amazon-URLs.
- **Ehrliche Reviews (§A6):** Jedes Review nennt ≥2 echte Schwächen. Schwache Produkte (Rating < 3,8) bekommen explizite Warnung statt Kaufempfehlung.
- **Autonomes Arbeiten & Deploy:** Du committest und pushst selbstständig — eine aussagekräftige Commit-Message pro abgeschlossenem Arbeitspaket. Hartes Maschinen-Gate: `python3 scripts/verify.py` MUSS grün sein vor jedem Commit; NIEMALS einen roten Stand pushen. Push auf main löst automatisch den Live-Deploy aus (GitHub Actions) — das ist gewollt. Yasin kann jederzeit per `git revert` zurückrollen.
- **Verbleibende Stopp-Punkte (fragen statt handeln):** Geld-/ASIN-Änderungen ohne Screenshot-Beleg · Änderungen an `.github/workflows/` · Änderungen an `.claude/settings.json` selbst. Alles andere läuft autonom über das verify-Gate.
- **Keine Em-Dashes** in Copy. Deutsch für Content, Englisch für Code. Helles Shop-Design (weiß/navy/blau), CSS nur in style.css bzw. Seiten-<style>.

## Arbeitsweise
Senior-Haltung: Ursache faktisch beweisen (Diagnose vor Fix), klare Anweisung statt Optionsliste, Einwände ernst nehmen. „ok/weiter/passt" = sofort nächster Schritt. Yasin kommuniziert knapp, oft per Sprachnachricht-Transkript.
Verify-Gate pro Aufgabe: maschinell prüfbar, nie „sieht gut aus". Macher ≠ Prüfer: Review-Läufe in frischem Kontext.
**Prüfer-Freigabe = Commit-Freigabe (Yasin, 30.09.2026):** Sobald ein Review-Lauf freigibt UND `verify.py` grün ist, wird sofort committet und gepusht. Nicht auf Yasins Bestätigung warten, nicht zwischenberichten, nicht mit „committet wird, wenn…" aufhören. Blockiert der Prüfer, wird nachgebessert und erneut geprüft, bis er freigibt. Die Stopp-Punkte (Geld-/ASIN-Änderungen ohne Beleg, .github/workflows, .claude/settings.json) bleiben davon unberührt.
**Arbeitsordner (Yasin, 29.12.2026):** Gearbeitet wird in `~/Desktop/SPC`, einem Git-Klon auf dem Rechner. Fertiges geht zu GitHub und danach mit `python3 scripts/platte.py --los` in den Ordner auf der Festplatte (`/Volumes/Seagate Portable Drive/YG MEDIA/YG-Projekte/SPC-Gaming`). **Auf der Platte nie Git, Generatoren oder `verify.py` laufen lassen:** Der NTFS-Treiber hat den Rechner dabei abstürzen lassen. Startet eine Session auf der Platte, zuerst nach `~/Desktop/SPC` wechseln. Fehlt der Klon: `git clone https://github.com/YGMEDIA/SPC-Gaming.git ~/Desktop/SPC`.
Nach JEDEM abgeschlossenen Schritt: `brain/STATUS.md` aktualisieren (kompakt; bei Widerspruch gewinnt das Repo) UND einen Protokoll-Eintrag in `brain/05-protokoll/` schreiben (JJJJ-MM-TT-kategorie-thema.md: Was · Wie · Warum so · Verify · Gelernt). Gelerntes → Constitution/Patterns (Rückfluss).
Kontext-Schnitt-Regel: Beobachte dein Kontextfenster selbst. Wird es knapp, KEINE neue Baustelle mehr aufmachen — das angefangene Teilstück fertig bauen (verify.py grün, Commit + Push, STATUS/Protokoll/LOOP-STATE aktuell), den Folgeschritt präzise in STATUS unter "Nächster geplanter Schritt" hinterlegen und die Session sauber beenden. Die neue Session liest INDEX → STATUS und macht nahtlos weiter. Nie mitten in einem Feature abbrechen, nie uncommitteten Stand über eine Session-Grenze tragen.
Loops in `brain/04-loops/` laufen über `LOOP-STATE.md` (erledigt/blockiert/braucht Yasin) — zuerst lesen, erledigte Arbeit nie wiederholen, max. 3 Versuche pro Item.

## Werkzeuge
- `python3 scripts/verify.py` — Pflicht-Gate vor jedem „fertig" (Schemas, Links, Sitemap, No-JS-Statik, Invarianten CNAME/.nojekyll, products.json-Integrität).
- `scripts/gen_pages.py` (+ gen_content.py) — Produkt-Detailseiten aus products.json. `scripts/gen_hubs.py` — statisches Pre-Rendering der Hubs + /produkte/.
- `python3 scripts/platte.py` — bringt den Ordner auf der Festplatte auf den Stand von GitHub, ohne dort Git zu starten. Erst ohne `--los` ansehen.
- Lokal testen: `python3 -m http.server` (file:// lädt kein CSS/JS — absolute Pfade). Playwright verfügbar für tiefere Checks.

## Aktueller Stand & nächster Schritt
Steht IMMER in `brain/STATUS.md` — dort weiterlesen. Kurzfassung bei Brain-Erstellung (2026-07-18): 88 Seiten live, GSC zeigt ersten Traffic über Blog-Artikel (7 Klicks, Position 18,3 steigend), Sichtbarkeits-Plan liegt als Spec zur Freigabe, Loops frisch aufgesetzt.

## 30.12.2026 (Content): Der Tag zur PS5-Zeile, „iPhone ab 15" in den Duellen und beim Backbone Pro

Protokoll: `05-protokoll/2026-12-30-content-tag-und-iphone-ab-15.md`.

Die Zeile „PS5 am Handy?" sagt auf 18 Produktseiten, wann wir zuletzt nach Belegen gesucht haben. In den Duellen steht bei „Plattformen" dasselbe wie auf der Produktkarte.
**Korrigiert:** Der Backbone Pro passt erst ans iPhone 15. Seine Seite versprach jedes iPhone, weil er Bluetooth kann.

**Gates:** §A6 (Tag gegen die Belegdatei), §A5 (Feld `iPhone` an die ASIN gebunden), §C2 (`scripts/pflichtsatz.py` liest jede CSS-Regel, die Amazons Pflichtsatz treffen kann).

**Braucht Yasin:** Zuerst das PartnerNet-Konto. Es ist geschlossen, er muss sich neu bewerben (LOOP-STATE, Braucht Yasin). Bis dahin bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** Die Reste aus der Prüfung zum iPhone Duo (LOOP-STATE). Nächste Messung ab Mitte Januar, Checkliste in `04-loops/gsc-loop.md`.

## 30.12.2026 (Content): „PS5 am Handy" in allen sieben Duellen

Protokoll: `05-protokoll/2026-12-30-content-ps5-zeile-duelle.md`.

Die Vergleichstabellen sagen jetzt, an welchem Handy die PS5 mitmacht und wer das sagt. Steht der Verlierer an einem Handy besser da als der Sieger, steht es in „Was gegen den Sieger spricht".

**Gate §A6:** `remoteplay.duell_fehler()` hält Zeile und Gegenrede auf der fertigen Seite gegen `WISSEN`, mit Handy, Tester, PS-Modus und jedem Vorbehalt.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Recht): Amazons Pflichtsatz auf jeder Seite

Protokoll: `05-protokoll/2026-12-30-recht-pflichtsatz-amazon.md`. „Als Amazon-Partner verdiene ich an qualifizierten Verkäufen." steht im Footer und auf `/affiliate-hinweis/`. **Gate §C2:** auf jeder Seite, sichtbar, mindestens 13 px.
Bleibt das PartnerNet-Konto zu, muss der Satz wieder raus.

## 30.12.2026 (Content): PS5 am Android-Handy, erstmals mit Controllern zum Einspannen

Protokoll: `05-protokoll/2026-12-30-content-ps5-android-ps-modus.md`.

Laut Tests machen der GameSir G8 Galileo und der abxylute S8 bei PS Remote Play mit, unter Android erst im PS-Modus. Der PS5-Artikel zeigt mit Zeichnungen, wie man ihn einschaltet, und hat fünf
Kaufkarten statt vier. Nachgezogen sind GTA 6, Cloud Gaming, „GameSir oder Backbone" und fünf Produktseiten. Gewarnt wird vor dem Razer Kishi V3 Pro und dem GameSir X5 Lite.

**Gate §A6:** `remoteplay.py` verlangt den PS-Modus an jeder PS5-Karte, auf den ersten Kaufknöpfen und auf der Produktseite, und nur für das Handy, für das er belegt ist. Beim G8 Galileo ist das
Android: GGRecon hat am iPhone gespielt, nennt aber keinen Modus.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (SEO): Keine Sterne von Amazon mehr in den Daten für Google

Protokoll: `05-protokoll/2026-12-30-seo-sterne-aus-dem-schema.md`.

Google will in diesen Daten keine Bewertungen von anderen Websites. Yasin hat zugestimmt, sie sind auf allen 42 Produktseiten weg. Auf den Seiten selbst stehen die Sterne weiter, auf jeder
mindestens einmal mit „Amazon" daneben. Googles Testwerkzeug findet am G8 Galileo ohne sie vier gültige Elemente und keinen Fehler.

**Gate §A4:** `testschema.py` meldet einen Durchschnitt aus Bewertungen auf jeder Seite. `verify.py` verlangt an jedem Product `offers` oder `review`.

**Bei Google beantragt:** neun von zehn Seiten, mit Yasins Ja. Die letzte wartet, bis er das Google-Konto mit der Search Console in Chrome angemeldet hat (LOOP-STATE).

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Recht): „Affiliate-Link" an jedem Kaufknopf

Protokoll: `05-protokoll/2026-12-30-recht-affiliate-hinweis-am-knopf.md`.

Der Hinweis steht jetzt direkt am Knopf: auf Produktkarten, Kaufkarten, im Streifen „Unsere erste Wahl", unter den Duellen und in der Deal-Liste. Vorher stand er auf 20 von 96 Seiten nur im Footer.

**Gate §C2:** `scripts/kaufknopf.py`. Der Hinweis muss sichtbar sein, zu diesem Knopf gehören und höchstens 30 Wörter entfernt stehen.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Content): „PS5 am Handy?" auf 15 Produktseiten

Protokoll: `05-protokoll/2026-12-30-content-ps5-zeile-produktseiten.md`.

Im Kasten „Passt an" steht jetzt, ob der Controller mit PS Remote Play läuft, für welches Handy und wer das sagt, mit Link in den Artikel. Wo wir nichts gefunden haben, steht nichts.

**Gate §A6:** `remoteplay.zeilen_fehler()` hält jede Zeile auf der fertigen Seite gegen `WISSEN`. **Gate §A1:** `gen_vergleich.py` rechnet auf den Duellseiten auch Preisabstände in Worten nach.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Design): Kaufknöpfe auf `/vergleich/` und `/black-friday/`

Protokoll: `05-protokoll/2026-12-30-design-kaufknoepfe-vergleich-deals.md`.

Beide Seiten hatten keinen einzigen Kaufknopf. Unter jedem Duell steht jetzt der Knopf des Siegers, mit Preis und passenden Handys. Aus der Texttabelle auf `/black-friday/` ist eine Liste mit
13 Geräten geworden: Foto, Regulärpreis, Deal-Schwelle auf einem Preisschild und „Preis prüfen".

Dazu steht am abxylute M4 überall „Nicht für: faltbare Handys" (Protokoll `2026-12-30-content-ausschluss-m4-m15.md`).

**Gate §A5:** `sync_deals.py` schreibt die Schwellen, `verify.py` rechnet sie an der fertigen Seite nach. **Gate P-24:** Der Knopf unter einem Duell gehört dem Sieger.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Content): Was fünf Tests zum 8BitDo Ultimate Mobile und vier zum abxylute S8 sagen

Protokoll: `05-protokoll/2026-12-30-content-testlage-8bitdo-abxylute.md`.

Zwei Modelle, die wir nicht getestet haben, zeigen jetzt gezählt und verlinkt, was Magazine schreiben, mit eigenen Zeichnungen und je drei Kaufkarten für alle, zu denen sie nicht passen.
Berichtigt: Der 8BitDo ist nicht „nur für Android gebaut“, das sagt nur das Angebot bei Amazon. 8BitDo selbst nennt inzwischen auch das iPhone, die Tests sind uneins. In `worksOn` bleibt er bei
Android, bis ein neuer Abzug das iPhone nennt, und Amazons Hinweis „Häufig zurückgegebener Artikel“ steht jetzt dabei. Der abxylute M4 soll laut einem Bild im Angebot nicht ohne Hülle benutzt
werden, das steht jetzt auf seiner Seite, im Mini-Gamepad-Hub und in den Artikeln am Kaufknopf. Auf den kurzen Karten in Finder und Übersichten fehlt es. Der abxylute S8 ist im
Cloud-Gaming-Artikel nicht mehr der Vorschlag für den Xbox Game Pass an iPhone und iPad, das geht laut XiaomiToday nicht. Dort steht jetzt der Trust GXT 735G.

**Gate §A6:** `testlage.py` prüft jetzt auch, woher ein Testgerät kam, Tests ohne Datum und den Zeitraum. **Gate §A5:** `verify.py` meldet Sätze, die den 8BitDo ohne Absender auf Android
festlegen, und falsche Maße auf seiner Seite. `galaxy.py` bindet jede Zahl im Samsung-Artikel an ihren Satz.

**Sitemap:** 44 Seiten standen mit einem zu alten Tag darin, zum Teil mit fast ganz neuem Text. `scripts/sync_lastmod.py` trägt den Tag ab jetzt selbst ein, `nachziehen.py` ruft es zuletzt auf,
**Gate §B** in `verify.py` meldet es, wenn es fehlt. Protokoll: `05-protokoll/2026-12-30-dev-sitemap-tage.md`.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Content): `/gaming-phones/` sagt jetzt, ob sich ein Gaming-Handy lohnt

Protokoll: `05-protokoll/2026-12-29-content-gaming-handy-nachruesten.md`.

Die Seite steht im Fuß jeder Seite und hatte keinen Kaufknopf. Jetzt stellt sie ein Gaming-Handy für 799 € neben Zubehör ab 27 €, sagt, was sich nicht nachrüsten lässt, und
hat sechs Kaufknöpfe. Auf `/zubehoer/` führt ein breites Bildband dorthin.

**Gate §A1:** `scripts/gaminghandy.py` hält Preise und Werte der Seite gegen Datenkern und Belege.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 30.12.2026 (Content): Der abxylute S8 passt laut Angebot nicht an jedes Galaxy

Protokoll: `05-protokoll/2026-12-30-content-abxylute-s8-ausschluss.md`.

Ein Bild im Angebot schließt das Galaxy S25 Ultra, das Galaxy Z Fold7 und einige andere aus. Der Samsung-Artikel empfahl ihn seit dem 23.12. fürs Fold. Jetzt steht der Ausschluss im Datenkern
(„Nicht für“), auf der Produktseite, in den Artikeln und an jedem Kaufknopf, auch im Finder. Eine solche Liste hat unter 40 Produkten mit Galerie nur der S8.

**Gate §A5:** `galaxy.ausschluss_fehler()`. Wer einen Controller zusammen mit einem Galaxy nennt, das sein Angebot ausschließt, muss es dazusagen. `produktkarte.karten_befunde()` und `artikelkarten.befunde()` prüfen dasselbe auf den Karten.

## 29.12.2026 (Content): Controller für die neuen iPhones, dazu das faltbare iPhone Duo

Protokoll: `05-protokoll/2026-12-29-content-iphone-18-und-duo.md`.

Der iPhone-Artikel nennt jetzt alle 16 Modelle vom 15 bis zum 18 Pro Max mit Maßen von Apple. Neu ist `/blog/controller-iphone-duo/`: Aufgeklappt und quer trifft kein Stecker den
Anschluss, und der rechte Griff einer Klemme kann auf die Seitentaste drücken. Belegt mit Maßen von Apple und sechs Praxistests von YouTube. Ein Satz dazu steht auf 15 Produktseiten
und auf der iPhone-Übersicht, vorher hieß es ohne Ausnahme „iPhone ab 15".

**Gate §A5:** `scripts/iphone.py` hält jedes Maß gegen die Belegdatei und rechnet Balken, Zeichnungen, Abstände und Anzahlen auf den fertigen Seiten nach.
**Gate §A1:** Die Preisregeln lesen jetzt auch `68&nbsp;€`. Bis dahin blieben 287 Preise auf 76 Seiten ungeprüft, falsch war keiner.

**Braucht Yasin:** Zuerst das PartnerNet-Konto (LOOP-STATE, Braucht Yasin). Ohne Konto bringt kein Kaufknopf Geld. Dazu Abzüge vom 8BitDo Ultimate
Mobile in der Fassung für Xbox, der im Test am Duo gut saß, vom GameSir G8 Plus mit Bluetooth und vom Razer Prio.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 29.12.2026 (Design): Trigger-Seite sagt oben, welcher zu wem passt

Protokoll: `05-protokoll/2026-12-29-design-trigger-auswahl.md`.

Auf `/zubehoer/trigger/` stehen oben drei Zeilen mit Kaufknopf: lädt dein Handy, für Handys mit Hülle, nur Schießen und Zielen. Das Gerät dazu findet eine Regel im Datenkern. Auf den Seiten der
Trigger und Kühler führt der Kasten „Passt an" zu der Grafik mit allen Maßen.

**Gate §A5/§A6:** `zubehoer_pruefung.wahl_fehler()` rechnet die Auswahl an der fertigen Seite noch einmal selbst.
**Gate §B5:** `verify.py` prüft jedes verlinkte Sprungziel auf Abstand zur klebenden Kopfzeile. Drei Ziele lagen darunter, eins davon war seit Tagen live.

**Nächster geplanter Schritt:** erledigt, siehe oben.

## 29.12.2026 (Design): Produktliste mit vier Kacheln, zum Trigger mit einem Tipp

Protokoll: `05-protokoll/2026-12-29-design-produktliste-in-gruppen.md`.

Auf `/produkte/` landet fast jeder zweite Besucher von ChatGPT. Dort springen jetzt vier Bildkacheln zu Controllern, Triggern, Finger Sleeves und Kühlern, und jede Gruppe beginnt mit unserer
Empfehlung. Der erste Trigger stand am Handy vorher 16 Bildschirme tief.

**Gate §A1:** `sortiment.befunde()` rechnet Anzahl, Einstiegspreis, Zuordnung und Folge an der fertigen Seite nach, `skript_befunde()` hält `produkte.js` gegen die Seite.

## 29.12.2026 (System): Gearbeitet wird in `~/Desktop/SPC`, die Festplatte bekommt Kopien

Protokoll: `05-protokoll/2026-12-29-system-arbeitsordner.md`.

Der Rechner ist mitten in einem Git-Befehl auf der Festplatte abgestürzt, ausgelöst vom NTFS-Treiber. Deshalb läuft dort kein Git, kein Generator und kein `verify.py` mehr. Nach jedem
Push bringt `python3 scripts/platte.py --los` den Ordner auf der Platte auf denselben Stand.

**Braucht Yasin:** Das Repo auf GitHub ist öffentlich, samt `brain/` und den Abzügen von Amazon. Wie man es dicht macht, ohne dass die Seite offline geht, steht in LOOP-STATE.

## 29.12.2026 (GSC): Lauf 10, ChatGPT schickt mehr Leute als Google

Protokoll: `05-protokoll/2026-12-29-gsc-lauf10-chatgpt-besucher.md`. Rohdaten: `03-research/raw/gsc/2026-12-29.md`.

Der Umbau vom 23.12. ist bei Google noch nicht zu sehen: 0 Klicks und 62 Impressionen in 28 Tagen, 61 Seiten im Index wie vorher. Die stärkste bekannte Quelle ist ChatGPT mit 34
Besuchen seit September, Google kommt seit Juli auf 4, und 11 der 13 Seiten, auf die ChatGPT schickt, stehen nicht im Google-Index. Die Pins auf Pinterest hat laut
der Auswertung dort erst eine Person gesehen, vermutlich wir.

**Braucht Yasin:** Klicks und Bestellungen aus dem Amazon PartnerNet, besonders um den 03.12. Die Aufnahme bei Google beantragen, steht in LOOP-STATE.

**Nächster geplanter Schritt:** Produktliste und Trigger-Seiten für die Besucher von ChatGPT (LOOP-STATE, erste Zeile). Danach die Testlage für den abxylute S8, den EasySMX M15 und
den 8BitDo Ultimate Mobile. Nächste Messung ab Mitte Januar, Checkliste in `04-loops/gsc-loop.md`.

## 23.12.2026 (Design): Cookie-Hinweis am Handy kleiner, GTA 6 mit Bluetooth-Controller

Protokoll: `05-protokoll/2026-12-23-design-cookie-hinweis-und-xbox.md`.

Beim ersten Besuch ist der Hinweis bei 375 × 660 Pixeln noch 32 statt 47 Prozent der Bildhöhe hoch, mit demselben Text. Im GTA-6-Artikel steht für die Xbox jetzt der Trust GXT 735G
vorn, weil Xbox für Remote Play einen Bluetooth-Controller nennt.

**Braucht Yasin:** Der Deploy ging erst im dritten Anlauf durch, weil GitHub das eben hochgeladene Paket nicht fand. Eine kurze Pause in `deploy.yml` könnte das beheben, steht in LOOP-STATE.

**Nächster geplanter Schritt:** die Testlage für den abxylute S8, den EasySMX M15 und den 8BitDo Ultimate Mobile, wo es drei fremde Tests gibt. Auf den meisten Produktseiten
fehlt noch eine Zeile zu PS Remote Play mit Link auf den Artikel.

## 23.12.2026 (SEO): Testseiten mit Vor- und Nachteilen im Schema

Protokoll: `05-protokoll/2026-12-23-seo-schema-testseiten.md`.

Alle 13 Testseiten nennen Suchmaschinen jetzt Preis, Verfügbarkeit, Vor- und Nachteile und wer getestet hat. Vorher gaben neun die Sterne von Amazon als unsere Note aus, und bei sechs
fehlte der Preis. `scripts/sync_testschema.py` baut es, **Gate §A4** in `scripts/testschema.py`.
Googles Testwerkzeug nimmt es an, drei Seiten nach dem Deploy geprüft.

**Braucht Yasin:** Die Sterne von Amazon im Schema aller 42 Produktseiten. Google will dort keine Bewertungen anderer Websites. Steht in LOOP-STATE.

## 23.12.2026 (Dev): Alle Seiten nachziehen, ein Befehl statt 26

Protokoll: `05-protokoll/2026-12-23-dev-nachziehen.md`.

`python3 scripts/nachziehen.py` lässt alle Skripte laufen, die nach einer Änderung an `products.json` oder am Datenstand dran sind. Danach `preiswelle.py`, noch einmal `nachziehen.py`, dann `verify.py` (P-17).
**Gate §A1:** Ein neues Skript `gen_…`, `sync_…` oder `bump_…` gehört in `nachziehen.KETTE` oder mit Grund in `NICHT`.

## 23.12.2026 (Design): Empfehlung vorab, Startseite und Zubehör mit Produkten weiter oben

Protokoll: `05-protokoll/2026-12-23-design-empfehlung-vorab.md`.

In 17 Artikeln stehen unter der Direkt-Antwort jetzt ein bis drei Geräte mit Foto, Preis und Knopf. Der erste Kaufknopf liegt dort am Handy im Median 1.287 statt
5.468 Pixel tief. Auf der Startseite kommen die Bestseller direkt nach dem Hero (1.228 statt 5.134 Pixel), neu sind drei Duelle mit Fotos und die Budget-Liste.
`/zubehoer/` zeigt aus jeder Kategorie eine Karte, dort stand bisher kein Kaufknopf.

**Gate P-28:** Vor dem ersten Kaufknopf eines Artikels stehen höchstens 320 Wörter, auf der Startseite und auf `/zubehoer/` höchstens 200. Ein neuer Artikel braucht
einen Eintrag in `artikelkarten.VORAB` oder mit Grund in `OHNE_VORAB`.

## 23.12.2026 (Content): Razer Kishi Ultra, was sieben Tests sagen

Protokoll: `05-protokoll/2026-12-23-content-kishi-ultra-testlage.md`.

Zweite Seite nach P-27. `/produkte/razer-kishi-ultra/` zählt zwölf Punkte aus sieben Magazinen, zeigt den Controller mit iPad mini und mit Handy im gleichen Maßstab und
nennt drei Alternativen. In den Übersichten für iPhone, Android, Universal und Tablet führt eine Zeile dorthin.

**Gate §A6 erweitert:** Ließ sich ein Test nur zum Teil lesen, steht das in der Belegdatei und auf der Seite.

## 23.12.2026 (Content): PS5 auf dem Handy spielen

Protokoll: `05-protokoll/2026-12-23-content-ps5-auf-dem-handy.md`. Beleg: `03-research/raw/spiele/2026-12-23-ps5-auf-dem-handy.md`.

`/blog/ps5-auf-dem-handy-spielen/` zeigt die Einrichtung in vier Bildern, welcher Controller am iPhone und an Android mitmacht und ob sich ein PlayStation Portal
lohnt. Für jeden unserer 28 Controller steht da, was bekannt ist und wer es sagt, auch wenn es nichts ist.

**Gate §A6:** `scripts/remoteplay.py`. Auf jeder Seite gilt: Wer einen Controller mit PS Remote Play zusammen nennt, sagt, woher er das weiß.

## 23.12.2026 (Content): Scuf Nomad, was zehn Tests sagen

Protokoll: `05-protokoll/2026-12-23-content-scuf-nomad-testlage.md`.

„scuf nomad test" wird 700-mal im Monat gesucht, unsere Seite hatte keine Erfahrung zu bieten. Jetzt zählt `/produkte/scuf-nomad/`, was zehn Magazine schreiben: mit
Punktreihen, Namen, Links und einer eigenen Zeichnung. Dass wir ihn selbst nicht getestet haben, steht unter der Überschrift und über der Zählung.

**Wiederverwendbar:** `scripts/testlage.py` (P-27). Für ein weiteres Modell reichen eine Belegdatei und ein Eintrag. Kandidaten sind die 14 Controller, die nur einen
Kurzcheck haben.

## 23.12.2026 (Design): Preis und Kaufknopf im ersten Bild jeder Produktseite

Protokoll: `05-protokoll/2026-12-23-design-kaufbox-oben.md`.

Der Kaufknopf lag am Handy im Median 5.303 Pixel tief. Jetzt steht die Kaufbox direkt unter der Überschrift, am Rechner daneben, und
am Handy bleibt eine Leiste mit Preis und Knopf am unteren Rand. Das gilt für alle 42 Modelle und die 10 Altmodelle. Wo wir vom
Kauf abraten oder es das Modell nicht regulär gibt (10 Modelle), führt der Hauptknopf zu den ähnlichen Modellen, und die Leiste nennt statt
des Preises den Grund.

**Gate:** P-26, `scripts/kaufbox.py`. Wer an einer der 13 Testseiten arbeitet, lässt die vier Teile von `<main class="produkt">` stehen und
ruft danach `sync_kaufbox.py` auf. Die Stile stehen nur in `style.css`.

## 23.12.2026 (Design): Eine Vorlage für jede große Produktkarte

Protokoll: `05-protokoll/2026-12-23-design-grosse-produktkarten.md`.

209 Karten auf 21 Seiten kommen jetzt aus `scripts/produktkarte.py`: Foto ohne JavaScript, Sterne mit Anzahl, bei Controllern „Läuft mit",
Warnung unter 3,8. „Kaufen" steht nur, wo wir das Modell empfehlen und es regulär lieferbar ist, sonst „Zu Amazon", auch auf
den Produktseiten. Die Übersichten iPhone, Android und Universal sind nach Anschluss sortiert, oben steht unsere erste Wahl
mit Kaufknopf (`scripts/anschluss.py`).

**Kein Skript im Browser baut mehr eine Karte.** `hub-render.js` und `sync_new_products.py` gibt es nicht mehr. Neue Karte von
Hand: eine leere mit Slug, dann `sync_product_values.py` (P-1).

Die drei Batterien (`besten_`, `finder_`, `links_batterie.py`) laufen nicht im Deploy: nach
Änderungen an Bestenliste, Finder oder Links selbst starten.

## 23.12.2026 (Content): Controller mit dem Handy verbinden

Protokoll: `05-protokoll/2026-12-23-content-controller-verbinden.md`. Beleg:
`03-research/raw/messwerte/2026-12-23-konsolen-controller-am-handy.md`.

`/blog/controller-mit-handy-verbinden/` ist neu: zehn Controller zum Antippen, die Tasten im Bild, der Weg zurück an die
Konsole. `/blog/controller-verbindet-nicht/` ist neu, jetzt mit Quellen. Auf zwei Übersichten klebte am Handy Text am
Bildschirmrand, das ist behoben.

**Gate:** `scripts/konsolen.py` (Version je Controller), in `verify.py` dazu Sprungziele (§B5) und „am häufigsten" nur mit
Quelle (§A6).

## 23.12.2026 (Content): Controller fürs Samsung Galaxy

Protokoll: `05-protokoll/2026-12-23-content-samsung-galaxy.md`. Beleg:
`03-research/raw/messwerte/2026-12-23-samsung-galaxy.md`.

Neuer Artikel `/blog/controller-samsung-galaxy/`: Maße von 39 Galaxy-Handys, elf Klemmweiten als Balken, sechs Kaufkarten und
die Automatische Sperre, nach der man schaut, wenn das Handy den Controller am Kabel nicht erkennt. Die Startseite führt mit
einem Streifen unter den Kategorien dorthin.

**Gate:** `scripts/galaxy.py`. Wer ein Modell ergänzt, trägt Maß und Samsung-Seite dort und in der Belegdatei ein und ruft
`sync_galaxy.py` auf.

## 23.12.2026 (Content): Verzögerung mit Messwerten, Stick-Drift ohne Versprechen

Protokoll: `05-protokoll/2026-12-23-content-verzoegerung-stick-drift.md`. Belege:
`03-research/raw/messwerte/2026-12-23-latenz-kabel-bluetooth.md` und `…/2026-12-23-stick-drift-hall-tmr.md`.

`/blog/usb-c-vs-bluetooth/`, `/blog/hall-effect-erklaert/` und `/blog/hall-effect-vs-tmr/` sind neu geschrieben, mit Quellen und
eigenen Zeichnungen. Auf 50 Seiten steht statt „driftfrei" jetzt, dass ein Magnet Stick-Drift vorbeugt. Die zwei
Werbebilder von GameSir sind ersetzt.

**Gate:** `scripts/verzoegerung.py` (Millisekunden nur aus einer belegten Messung), `scripts/stickdrift.py` (kein
Versprechen über Drift) und `scripts/sync_hall_liste.py` (Liste, Anzahl und Einstiegspreis).

## 23.12.2026 (Content): GTA 6 auf dem Handy, Cloud Gaming und Spieleliste neu

Protokoll: `05-protokoll/2026-12-23-content-gta-6-cloud-spieleliste.md`. Beleg:
`03-research/raw/spiele/2026-12-23-gta-6-cloud-und-spieleliste.md`.

Neuer Artikel `/blog/gta-6-auf-dem-handy/`: keine App, aber Remote Play von PS5 und Xbox Series X|S, mit Schritten und
Controllern. `/blog/cloud-gaming-smartphone/` und `/blog/welche-spiele-controller/` sind neu geschrieben, die alten Fassungen
nannten keine Quelle und lagen mehrfach falsch. Alle 21 Artikel haben jetzt Kaufkarten. Die Startseite zeigt GTA 6 im blauen
Band und fünf Beiträge mit Bild.

**Gate:** Die Spieleliste kommt aus `scripts/spiele.py`. Jedes Spiel braucht eine Angabe für iPhone, eine für Android und
eine fremde Quelle. Nennt ein grüner Haken auf einer Kaufkarte ein Spiel aus der Liste, muss es dort unter „Mit Controller"
stehen. Steht ein Tag unter einer Überschrift, muss er dem Schema entsprechen.

## 22.12.2026 (Content): Kaufkarten in 17 weiteren Artikeln

Protokoll: `05-protokoll/2026-12-22-content-kaufkarten-in-artikeln.md`. Beleg:
`03-research/raw/amazon/2026-12-22-kaufkarten-belege.md`.

18 der 20 Artikel zeigen jetzt die passenden Geräte mit Foto, Preis und Kaufknopf, dazu ein Satz, an welche Handys sie
passen und was sie nicht können. Der Satz steht einmal je Produkt in `artikelkarten.PASST`.

**Gate:** Jeder Artikel hat Kaufkarten, oder in `artikelkarten.OHNE_KARTEN` steht der Grund. Wer einen neuen Artikel
schreibt, braucht also einen Eintrag.

## 22.12.2026 (Content): Kaufberatung Call of Duty: Mobile, mit Kaufkarten

Protokoll: `05-protokoll/2026-12-22-content-cod-mobile.md`. Beleg:
`03-research/raw/spielregeln/2026-12-22-cod-mobile-controller.md`.

Neuer Artikel `/blog/controller-fuer-call-of-duty-mobile/`: die offizielle Controller-Liste von Activision, vier
Kaufkarten, fünf Käuferstimmen, Einrichten im Spiel, wer gegen wen spielt. In keinem der 19 anderen Artikel stand bis
dahin ein Kaufknopf.

**Gate:** in `verify.py`. Karten im Artikel kommen aus `scripts/artikelkarten.py`, gesetzt von
`sync_artikelkarten.py`. Wer eine Karte ergänzt, trägt zuerst die Fundstelle in eine Belegdatei ein.

## 22.12.2026 (Design): Duelle und ähnliche Modelle mit Foto

Protokoll: `05-protokoll/2026-12-22-design-duelle-mit-foto.md`.

`/vergleich/` zeigt jedes Duell mit zwei Fotos, Preis, Bewertung, Sieger und Urteil, darunter die Bestenlisten als
Podest. Die sieben Duell-Seiten zeigen beide Geräte im Kopf. „Ähnliche Modelle" folgt auf allen 42 Produktseiten einer
Regel: gleiche Handys, lieferbar, ab 3,8 Sternen, im Preis am nächsten. Vorher schlugen auf den 29 Seiten unter
`/produkte/` 7 von 87 Karten ein Modell unter unserer Schwelle vor und 12 eines, das nicht regulär lieferbar war.
„Gleiche Handys" heißt auch: dieselben iPhones. `ios` in `worksOn` sagt nicht, welche, `kompat.py` schon.

**Gate:** in `verify.py` (Karten mit Produktfoto, Kopftexte der Bestenlisten). Wer eine Liste in `gen_bestenliste.py`
ändert, prüft Titel, Suchtext und Einleitung der Seite mit.

## 22.12.2026 (Content): Handy-Kühler mit Messwerten statt Behauptungen

Protokoll: `05-protokoll/2026-12-22-content-kuehler-messwerte.md`. Beleg:
`03-research/raw/messwerte/2026-12-22-handy-kuehler.md`.

Der Ratgeber `blog/handy-kuehler-sinnvoll` ist neu: sechs fremde Tests mit Link, eine Temperaturkurve und Balken aus
HTML und CSS, ein Selbsttest. Die Kühler-Übersicht zeigt die drei wichtigsten Werte als Kacheln. Die Seiten zum GameSir
X3 Pro und X3 sagen jetzt, was belegt ist, samt Mängeln aus dem Abzug.

**Gate:** `scripts/messwerte.py`. Jede Zahl in Ziffern zur Kühlwirkung braucht im selben Absatz einen Namen und gehört zu
einem dort genannten Test. Was es nicht sieht, steht oben im Skript. Wer einen Wert ändert, trägt zuerst die Fundstelle in
die Belegdatei ein.

## 22.12.2026 (Content): Zubehör gegen sein Listing · zwei Produktfotos waren vertauscht

Protokoll: `05-protokoll/2026-12-22-content-zubehoer-gegen-listing.md`. Beleg:
`03-research/raw/amazon/2026-12-22-zubehoer-gegen-listing.md`.

Alle 14 Zubehörteile sind gegen Yasins Abzüge gelesen. Zwei Ozkak-Trigger zeigten das Foto des anderen,
der Black Shark hält nur per Magnet (wir schrieben „oder Clip"), der kleine Ozkak geht nicht mit Hülle, und die
Seite des Tablet-Griffs empfahl als Ersatz einen Griff fürs Handy.

**Neu:** Karten der drei Kategorieseiten aus dem Datenkern, mit Bewertung und „Keine Empfehlung" unter 3,8 Sternen.
Drei Grafiken: Handydicke bei Triggern, Halterung bei Kühlern, Preis pro Hülse bei Sleeves. Der Ratgeber zu Finger
Sleeves ist neu.

**Gate:** `scripts/zubehoer_pruefung.py`. `LISTING` bindet ASIN, Hauptfoto, Geräte und Merkmale. Wer einen Wert
ändert, trägt zuerst die Fundstelle in die Belegdatei ein.

## 22.12.2026 (Content): Was die Spielregeln wirklich sagen

Protokoll: `05-protokoll/2026-12-22-content-pubg-regeln.md`. Beleg:
`03-research/raw/spielregeln/2026-12-22-pubg-und-cod-mobile.md`.

Auf 15 Seiten standen Aussagen über Spielregeln ohne Quelle, meist: Trigger seien in PUBG Mobile erlaubt,
Controller würden gesperrt. In offiziellen Turnieren brauchen Trigger und Controller eine Genehmigung, für normale Matches fanden wir
keine Regel. CoD Mobile unterstützt Controller offiziell, wir schrieben auf drei Seiten das Gegenteil. Der
Artikel `blog/trigger-erlaubt-pubg` ist neu, mit Quellen.

**Gate:** `scripts/spielregeln.py`. Wer etwas über fremde Spielregeln schreibt, nennt die Quelle im selben Satz.

**Offen auf Pinterest:** Der Pin „Sind Trigger bei PUBG Mobile erlaubt?" verspricht noch, dass kein Bann droht.
Text in `gen_pins.py` ist berichtigt, der Austausch braucht Yasins Ja.

## 22.12.2026 (Design): Links im Text erkennt man

Protokoll: `05-protokoll/2026-12-22-design-links-im-text.md`.

217 Links auf 58 Seiten sahen aus wie der Text daneben, vor allem auf den Markenseiten und im
Tablet-Hub. Jetzt ist jeder Link im Satz unterstrichen und blau, im roten Warnkasten nur unterstrichen.
Ein Link ohne Strich in einem Satz macht `verify.py` rot (`scripts/stil_pruefung.py`, Frage 3).

## 22.12.2026 (Content): Controller gegen ihr Listing · Finder empfahl iPhone-Nutzern einen Android-Controller

Protokoll: `05-protokoll/2026-12-22-content-controller-gegen-listing.md`. Beleg:
`03-research/raw/amazon/2026-12-22-controller-gegen-listing.md`.

**Der Datenkern war falsch, deshalb war jedes Gate grün.** Fünf reine Android-Controller standen
unter „Universal", der 8BitDo Ultimate Mobile und der ROG Tessen auch unter „iPhone". Der Finder
empfahl den Ultimate Mobile in 6 von 12 iPhone-Kombinationen. Jetzt zeigen iPhone-Hub 22 und
Universal-Hub 21 Controller.

**Neu auf der Site:** Handylänge in Millimetern bei zwölf Controllern, eine Gewichtstabelle auf dem
Mini-Gamepad-Hub (`scripts/gen_mini_hub.py`), Finder mit echtem Gewicht. Als Mini-Gamepad führen
wir nur noch den M4 Snap-On.

**Gate `_LISTING`** in `verify.py`: 19 Controller mit ASIN, Plattform, Handylänge und Gewicht.
Hier stehen die Werte, gegen die der Datenkern geprüft wird. Wer einen Wert nachträgt, legt erst
den Beleg ab.

## 22.12.2026 (Design): Knöpfe lesbar, große Überschriften zurück, Karten enger

Protokoll: `05-protokoll/2026-12-22-design-bausteine-gewinnen.md`.

**Ursache:** Die Regeln für den Artikeltext (`main .container h2`, `… a`, `… p`) wogen mehr als jede
Klasse. In 18 Artikeln war der Hauptknopf blau auf blau, die großen Überschriften der Startseite
standen auf 23 statt 32 bis 46 px, über 205 Produktnamen lagen 32 px Luft. Die Regeln sind vom 09.07.2026.

**Jetzt:** Der Ort steht in `:where()`, jede Klasse gewinnt. Dazu kräftigeres Grau, Grün und Rot (alles
ab 4,5:1). „UVP" neben 39 Preisen ist gestrichen: 38 sind Amazon-Preise, der 39. (ROG Phone 9 Pro auf
`/gaming-phones/`, „ca. 1.199 €") hat keine Quelle.

**Gate:** `scripts/stil_pruefung.py`, von `verify.py` aufgerufen. Es rechnet den Kontrast der Texte im HTML
und meldet, wenn eine Klasse am Element gegen eine reine Ortsregel verliert. Grenzen im Kopf der Datei.

## 22.12.2026 (Content): Acht Controller, denen wir falsche Schwächen angehängt haben

Protokoll: `05-protokoll/2026-12-22-content-laden-huelle-ruecktasten.md`. Beleg:
`03-research/raw/amazon/2026-12-22-laden-huelle-ruecktasten.md`.

**Laden beim Spielen:** Kishi V3, Kishi V3 Pro, Backbone One (2. Gen) und ROG Tessen können es
laut Listing, wir schrieben „Kein Pass-Through-Charging". Beim Backbone Pro und der PlayStation
Edition war der Nachteil unbelegt. Kaufempfehlungen hingen daran: Der G8 Galileo gewinnt
gegen den Kishi V3 weiterhin, jetzt wegen Preis und Zahl der Bewertungen.

**Kishi V3 hat zwei Zusatztasten, nicht vier.** Vier hat der V3 Pro. Unsere eigenen Seiten nannten
für beide vier, und das galt uns als Beleg.

**Hüllen-Ratgeber neu:** dreizehn Controller statt fünf, jede Zeile gestützt auf Hersteller oder
Rezension. „Backbone braucht das nackte Handy" war beim Backbone Pro falsch, ihm liegen Adapter bei.

**Backbone+ ist fürs Cloud-Gaming nicht nötig.** Das stand auf mehreren Seiten anders.

**Gate** in `verify.py`, gebunden an die ASIN der acht Controller. Auf dem Stand davor meldet das neue
`verify.py` 121 Fehler. Die Sitemap trägt jetzt das Datum der Seiten, die sich am 22.12. geändert haben.

## 22.12.2026 (Content): G8 Plus ist ein Kabel-Controller · Mars Gaming berichtigt

Protokoll: `05-protokoll/2026-12-22-content-g8-plus-mars-gaming.md`.

**G8 Plus:** Unsere ASIN ist die MFi-Variante, nur USB-C. 17 Seiten schrieben ihm Bluetooth
zu, der Tablet-Ratgeber empfahl ihn deshalb für große Tablets. Datenkern, Testseite,
Tablet-Hub, Tablet-Ratgeber, Markenseite und drei Duelle sind korrigiert. Neu belegt: 304 g,
Klinke, Vibration, zwei Rückseitentasten.

**X5 Lite:** fünfter Controller in der Tablet-Übersicht und mit 36 € der günstigste. Eine Grafik im
Listing nennt das iPad mini 6/7; der Textabgleich vom 30.09. hatte sie nicht gelesen. Am
besten bewertet bleibt der abxylute S8.

**Mars Gaming:** MGPX und MGPXPRO nehmen das Handy zwischen ihre Hälften, wir beschrieben
einen Aufsteckhalter. Dem MGP-BT2 sprachen wir die Halterung ab, die beiliegt. Switch 2 geht
bei MGPX und MGP-BT2 erst nach einem Firmware-Update.

**Gates hängen jetzt am Listing (ASIN):** Der alte Fehler hatte jede Prüfung bestanden, weil
der Datenkern selbst falsch war.

**Nächster Schritt:** läuft, siehe Eintrag „Acht Controller" darüber.

## 22.12.2026 (Content): abxylute S8 hatte die falsche Bauform · viertes Tablet-Modell

Protokoll: `05-protokoll/2026-12-22-content-s8-bauform-tablet.md`.

**Gefunden in Yasins Juli-Abzügen** (`SPC-Gaming-Visuals/PDF/`, Beleg
`03-research/raw/amazon/2026-12-21-juli-abzuege.md`): Unsere S8-Seite nannte ihn ein
„Gamepad ohne Klemme" und führte den fehlenden Handy-Halter als Schwäche. Der Abzug zeigt
zwei ausziehbare Griffe und nennt Tablets bis 216 mm beziehungsweise 8,8 Zoll.

**Korrigiert:** Produktseite (Text, Schwächen, FAQ, Schema), Universal-Hub, `claim`,
`worksOn` mit `tablet`. `/controller/tablet/` führt jetzt vier Modelle, der günstigste ist
dort zugleich der bestbewertete. Der Tablet-Ratgeber ist an elf Textstellen nachgezogen,
drei Aussagen darin waren schon vorher falsch. Der Turtle Beach Atom hat sein Gewicht mit
Beleg zurück (`Gew.: 181 g`). Preise und Bewertungen sind unverändert die vom 06.10.

**Folgen an anderen Stellen.** Vom Prüfer gefunden: Preisartikel, zwei Ratgeber, Universal- und
Android-Hub, die Vorlage eines Pinterest-Pins. Selbst gefunden: iPhone-Hub und zwei
Archivseiten. **Der veröffentlichte Pin
(„Nur 3 von 28 Controllern passen ans Tablet") und die Pinnwand-Beschreibung sind damit überholt**,
siehe LOOP-STATE.

**Lücke geschlossen:** `gen_tablet_hub.py`, `gen_zubehoer_sections.py` und `gen_pins.py` tragen
eigene Prüfungen, aber kein Gate rief sie auf. `verify.py` ruft jetzt alle drei.

**Alle 44 Abzüge sind gelesen.** Was unseren Seiten widerspricht, steht je Produkt in
`03-research/raw/amazon/2026-12-22-juli-abzuege-teil-2.md`. Das Wichtigste: Vier Controllern
werfen wir vor, das Handy beim Spielen nicht zu laden, obwohl ihr Listing es nennt.

**Nächster Schritt:** läuft, siehe G8-Plus-Eintrag darüber.

## 22.12.2026 (Site): Black-Friday-Seite gilt jetzt ohne Termin

Protokoll: `05-protokoll/2026-12-22-site-black-friday-ohne-termin.md`. Die Seite versprach
für den 27.11.2026 Live-Preise, die nie kamen. Die Preisschwellen bleiben und gelten für
jeden Sale, die Ankündigung ist raus, das FAQ sagt ehrlich, dass wir die Preise 2026 nicht
erfasst haben. `verify.py` rechnet den nächsten Termin nach (26.11.2027) und warnt, wenn er
vorbei ist.

**Nächster Schritt:** läuft, siehe S8-Eintrag darüber.

## 22.12.2026 (Site): Fotos auf 13 Übersichtsseiten, Blog-Bilder ein Siebtel so schwer

Teil zwei des Designs. Protokoll: `05-protokoll/2026-12-22-site-mehr-leben-teil-2.md`.

**Zu sehen:** 13 Übersichtsseiten haben ein Foto im Kopf. Die Startseite zeigt acht
Kategorie-Karten mit Bild statt sechs mit Emoji (neu: Tablet, Kühler, Geschenke), die
Zubehör-Übersicht vier. Diese Bilder sind als KI-erzeugt gekennzeichnet (§A7), und unter dem
Blog-Raster steht jetzt auch ein Hinweis. Die Köpfe der 16 Artikel und die Black-Friday-Seite
bleiben offen (Punkt 8 unten).

**Ladezeit:** Blog-Übersicht 2.811 → 376 KB, Startseite 545 → 374 KB bei doppelt so vielen
Bildern. `scripts/sync_bilder.py` bindet die kleinen Fassungen ein, `verify.py` prüft es.

**Nebenbei behoben:** `hall-effect.jpg` war ein AVIF mit falscher Endung. Die Karte
„Mini-Joysticks" im Zubehör führte auf eine Seite ohne Joysticks.

**Nächster Schritt:** erledigt, siehe Black-Friday-Eintrag darüber.

## 22.12.2026 (Site): Mehr Leben auf der Seite, halb so hohe Kopfzeile auf dem Handy

Zweiter Teil von „bring mehr Leben, Reichweite, Traffic, Design rein". Protokoll:
`05-protokoll/2026-12-22-site-mehr-leben.md`.

**Startseite:** Foto im ersten Bildschirm (Hände mit Controller im Wohnzimmer), davor die
Testsieger-Liste, deren Zeilen jetzt zu den Tests führen. Drei weitere Fotos ersetzen die
zwei dunklen PNG-Bilder und ein Produktbild. Diese vier Fotos sind KI-erzeugt und im Bild
beschriftet; die 17 älteren erzeugten Bilder sind es nicht (Punkt 8 unten, deine
Entscheidung). Eigene Bilder je Aufruf: 3.483 → 545 KB.

**Kopfzeile, alle Seiten:** Auf dem Handy 246 → 131 px. Beim Scrollen läuft die blaue Leiste
aus dem Bild. Die Seite springt beim Laden nicht mehr (Desktop 0 bis 0,091 → 0 bis 0,007).
Der Navigationspunkt der Seite ist markiert und auf dem Handy ins Bild gerollt; bisher
fehlte die Markierung auf 103 von 113 Seiten. Auf dem Handy gibt es jetzt eine Suche.

**Aufgeräumt, mit Gate:** „500 Suchen/Monat" und „meistgesucht" standen an acht Stellen für
Besucher da. Startseite und `/controller/` nannten den Kishi V3 als Platz 2,
`/controller/beste/` begründet dort den X5 Lite; jetzt gilt überall dieselbe Reihenfolge.

**Schmale Handys:** Jede Seite ließ sich bei 320 px seitlich schieben. Jetzt passen alle 113, gemessen
bei 320 und 360 px. Bei zehn Seiten waren zusätzlich breite Tabellen schuld.

**Nicht gebaut, obwohl es fertig war:** Einblenden beim Scrollen. §A7 schließt es seit dem
08.07. bewusst aus. Gefunden beim Nachlesen im Gesetz, seitdem prüft es `verify.py`.

**Nächster Schritt:** erledigt, siehe Teil zwei darüber.

## 21.12.2026 (Site): Die Fusszeile steht jetzt im HTML · GSC Lauf 9

Auftrag: „geh die Seite noch mal durch, optimier, bring mehr Leben, Reichweite, Traffic,
Design rein." Dieses Paket ist die Reichweite.

**GSC Lauf 9, selbst gelesen** (`brain/03-research/raw/gsc/2026-12-21.md`): 28 Tage 0
Klicks, 54 Impressionen (Lauf 7: 184, Lauf 8: 82), Position 50,9. **61 Seiten indexiert, von
den 111 indexierbaren stehen 50 nicht im Index:** 38 nie abgerufen, 12 abgerufen und
verworfen, darunter der Testsieger-Test, die drei Bestenlisten unter `/vergleich/` und fünf
der sieben Duelle.

**Ursache im Unterbau gefunden:** Die Link-Spalten der Fusszeile gab es nur mit JavaScript.
Statisch verlinkte die Startseite 27 andere Seiten (jetzt 42), drei Seiten waren gar nicht
erreichbar, sechs lagen drei Klicks tief. Seiten mit 0 bis 2 eingehenden Links: 71 % nicht
im Index, mit 11 und mehr: 13 %.

**Gebaut:** `sync_footer.py` schreibt die ganze Fusszeile aus `main.js` statisch in alle
Seiten (fünf Link-Spalten, 34 Links auf 33 verschiedene Ziele; nur „Cookie-Einstellungen"
bleibt JS). Tiefe vorher 1/27/75/6 plus drei unerreichbare, nachher 1/42/68/0, unerreichbar
nur `/suche/` (noindex). Drei neue Gates in `verify.py`: Links aus JS-Dateien zählen nicht
mehr als Verlinkung. Kein Link in Kopf- oder Fusszeile darf auf Weiterleitung, noindex oder
ins Leere zeigen, erlaubt sind dort vier Schreibweisen (`/pfad/`, `#anker`, `mailto:`/`tel:`,
`https://` mit fremder Domain). Und Kopf- und Fusszeile sagen mit JavaScript dasselbe wie
ohne: Dafür führt `scripts/kopf_fuss_probe.js` die `main.js` für jede Seite in node aus,
statt ihren Quelltext zu deuten, und `main.js` darf beide nur an festgelegten Zeilen
anfassen. Das ist die achte Fassung, sieben Prüfläufe haben Lücken oder falsche Aussagen gefunden. Gemessen mit 220 Gegenproben und 92 Angriffen des Prüfers, einzeln im
Protokoll-Anhang. Was die Gates nicht können, steht als Liste am Gate.

**Ehrlich dazu:** Das löst einen Teil. Position 50 ist ein Autoritätsproblem, das die Site
nicht von innen behebt (Yasins Feld: Reddit, Gutefrage).

**Braucht Yasin:** Ja oder Nein zu „Indexierung beantragen" in der Search Console für die
wichtigsten nicht indexierten Seiten (sein Konto, sein Klick oder seine Freigabe).

**Nächster geplanter Schritt:** Design-Paket (Kopfzeile auf dem Handy von 246 auf 130 px,
Kopfzeile springt beim Laden nicht mehr, Startseiten-Hero mit Foto, leichtere Bilder). Danach die Korrekturen aus Yasins 44 Amazon-Abzügen
(`SPC-Gaming-Visuals/PDF/`, inzwischen alle gelesen): abxylute S8 und GameSir G8 Plus tragen
eine falsche Bauform beziehungsweise Variante. Nach der ersten Lesung werfen wir außerdem
mehreren Controllern ein fehlendes Laden während des Spielens vor, das ihr Listing nennt; das
wird vor der Korrektur am Bild gegengeprüft. Danach Duell-Links auf Produkt- und Testseiten,
danach zwei neue Artikel (CoD Mobile, Samsung).

## 21.12.2026 (Content): Fuenf Gewichtsangaben ohne Beleg entfernt, Gate dahinter

Naechster Punkt aus der Liste. **Pruefen ging nicht:** amazon.de ist fuer mich in Chrome
seit heute gesperrt („Claude cannot access this site. Don't retry it or try this site
another way."). Nicht umgangen. Die Beleg-Dateien vom 30.09./06.10. nennen fuer keines der
Produkte ein Gewicht.

**Gemessen statt der Liste vertraut:** LOOP-STATE zaehlte vier offene Stellen, ueber alle
129 Seiten waren es **fuenf**. Die fuenfte („Ultrakompakt (138 g)" beim Backbone One PS)
trug das belegte Gewicht des Geschwisters und sah deshalb gedeckt aus. Ausserhalb der
Detailseiten stehen 52 sichtbare Gramm-Angaben und eine im FAQ-Schema (das Gate liest
beides, also 53), alle vom Datenkern gedeckt.

**Nachtrag, selber Tag:** „Pruefen ging nicht" stimmt nur fuer Amazon selbst. Unter
`SPC-Gaming-Visuals/PDF/` liegen 44 Abzuege von Amazon-Produktseiten vom 07./08.07.2026,
die niemand ausgewertet hatte. Der Abzug des Atom nennt 181,44 Gramm: die gestrichenen
„ca. 181 g" waren richtig, die „140 g" falsch. Auswertung mit Beleg-Datei ist das naechste
Daten-Paket. **Pruefer (frischer Kontext): Freigabe**, dazu 13 offene, nicht blockierende
Punkte, sie stehen im Protokoll und als Zeile in der Warteschlange des LOOP-STATE.

Raus sind: X3 Pro 250 g · Turtle Beach Atom 181 g UND 140 g (Selbstwiderspruch auf einer
Seite) · Backbone Pro 160 g · Backbone One PS 138 g. Wo das Adjektiv die Gewichtsaussage
war („Leicht", „Schwer"), ging der ganze Punkt.

**Neu in `verify.py`:** zweistufiges Gewichts-Gate. Eigene Detailseite: nur das eigene
Gewicht aus dem Datenkern. Ueberall sonst: das Gewicht irgendeines Produkts. Stufe 2 prueft
die Zuordnung nicht; ihr Deckungsraum wird gemessen (4 von 581 Werten).

Verify: gruen · sechs Proben (vier rot mit je genau einem Befund, zwei Kontrollen gruen).

**Braucht Yasin:** Screenshots, falls die Gewichte zurueck sollen (ASINs in LOOP-STATE),
und Titel plus Feature-Bullets von B0FJ1GGMMZ fuer den abxylute-S8-Widerspruch.

**Naechster geplanter Schritt:** Durchgang ueber die ganze Site (Yasin, 21.12.: „geh die
seite noch mal durch, optimier, bring mehr leben, reichweite, traffic, design rein").
Reihenfolge: erst messen (GSC-Lauf 9, Sichtpruefung Desktop und Handy, Ladegewicht), dann
in Paketen bauen, jedes mit verify, Pruefer und eigenem Commit.

## 21.12.2026 (Site): Der Controller-Finder liefert jetzt ohne JavaScript

`/controller-finder/` sagte eine Empfehlung zu und lieferte sie nur per JS:
`<div id="finderMatches">` ging **leer** raus. Die einzige Produktseite des Hauses ohne
eine einzige statische Karte (§A2). Neu: `scripts/gen_finder.py` rendert alle **36
Antwortkombinationen** als Tabelle plus die **16 empfehlbaren Modelle** als echte Karten.

**Die Bauentscheidung:** Der Generator rechnet `score()` NICHT nach, sondern **fuehrt
`assets/js/finder.js` aus** (ueber das vorhandene `scripts/finder_probe.js` gegen den aus
`dom_baum.py` geparsten Baum der echten Seite). Eine Python-Portierung waere die dritte
Fassung derselben Regel gewesen und ab Tag eins eine Divergenzquelle. Ich habe sie
geschrieben, weggeworfen und als Gegenprobe benutzt: Sie fand unabhaengig dieselben 16
Modelle.

**Fund neben der Aufgabe:** Das No-JS-Gate zaehlte `class="pcard"` als Teilstring, und der
steht **neunmal pro Karte**. `min 20` war faktisch `min 3`: Man haette **21 der 24 Karten**
von `/controller/ios/` loeschen koennen, Lauf gruen. Gemessen: 14 echte Karten = 126
Treffer. Zaehler korrigiert, bestehende Mindestzahlen passen weiter.

**Pruefer hat blockiert**, fuenf Befunde, alle berechtigt und abgearbeitet: hartcodierte
„28" im Text (kein Gate faengt sie) · Kartenschwelle 16 ohne Luft (eine Bewertungsaenderung
haette Fehlalarm ausgeloest) · ohne node behauptete mein Gate eine Abweichung statt
„ungeprueft" und haette den Deploy-Vertrag gebrochen · ASCII-Umschrift in sichtbarer Copy ·
Grammatik plus §A6-Unschaerfe (der Satz schrieb den Schwellen-Ausschluss der Rangfolge zu).
Danach **FREIGABE**.

Dabei zwei eigene Messfehler gefunden: ein `PATH`-Test, der ein aelteres Python waehlte und
fremde Syntaxfehler als meine Befunde zeigte, und ein `git diff`-Test, der gegen HEAD
verglich statt gegen den Zustand vor dem Lauf. Und die erste Tabellenfassung war auf 375 px
unbrauchbar (805 px in 335 px Fenster); jetzt klappt sie unter 700 px zu Bloecken auf.

Verify: gruen, 129 Seiten, **266** JSON-LD-Bloecke · 4 Laeufe identischer Hash · Rot-Tests
alle gefeuert, ohne node Exit 0 mit 2 Warnungen.

**Naechster geplanter Schritt:** Offene Site-Punkte in dieser Reihenfolge: (1) die **vier
ungedeckten Gewichtsangaben**, inkl. Turtle Beach Atom (181 g Spec-Tabelle gegen 140 g
Pro-Liste) und (2) der **abxylute-S8-Widerspruch im Datenkern** - beide brauchen Yasins
Amazon-Screenshots, also Stopp-Punkt. (3) Der sechste Satz-D-Pin, sobald das Bildkontingent
zurueck ist. (4) Enhanced Match bei Pinterest.

## 21.12.2026 (Abschluss Kanal): Pinnwand-Beschreibungen waren leer

Letzte ungepruefte Textflaeche. Befund war kein Fehler, sondern eine Luecke: **beide
Pinnwand-Beschreibungen waren leer**. Gefuellt, jede Aussage vorher gezaehlt.

**Das Zaehlen hat einen Fehler abgefangen:** Mein Entwurf sagte „Trigger, Finger Sleeves,
Kuehler **und Huellen**". Die 14 Zubehoerteile sind 4 Sleeves, 3 Kuehler, 7 Trigger.
**Null Huellen** im Sortiment, der Huellen-Text ist ein Blogartikel. Haette ich das
plausibel gelesen statt gezaehlt, waere der naechste falsche Kanaltext fertig gewesen.

**Der Pinnwand-Name „Handy Controller Test und Vergleich" bleibt**, mit Begruendung: Ein
Name ist ein Themen-Etikett ohne Mengenangabe. Falsch waren „42 Modelle im Test" und „14
Zubehoerteile im Test", weil sie alle Produkte als getestet auswiesen. 13 Produkte haben
einen eigenen Test, die Vergleichsseiten gibt es auch.

Verify: 8 Zahlen, jede gegen eine namentlich benannte Seite, **0 Befunde**. Preis 28/28 und
14/14, Bewertung 28/28 und 14/14, Tablet 3, Hall-Effect 11, Gruppen 4+3+7=14.

**Damit ist der Pinterest-Kanal vollstaendig geprueft:** 23 Pin-Bilder, 23 Pin-Titel, 23
Pin-Beschreibungen, 2 Pinnwand-Beschreibungen, 1 Profilbeschreibung.

**Naechster geplanter Schritt:** (1) Der sechste Satz-D-Pin fuer `/controller/beste/`,
sobald das ChatGPT-Bildkontingent zurueck ist. (2) Enhanced Match, sobald Pinterest den Tag
als installiert erkennt. (3) Danach keine offene Pinterest-Baustelle mehr; naechster
Schwerpunkt waere wieder die Site selbst (offene Punkte: abxylute S8, vier ungedeckte
Gewichtsangaben, `/controller-finder/` ohne statische Produktkarten).

## 21.12.2026 (zuletzt): Zwoelf Pins auf Pinterest ersetzt, zwei neue Befunde dabei

Yasin: „ersetz die alten pins auf pinterest." Erledigt. **23 Pins stehen jetzt im Profil**:
17 neu hochgeladen (12 Ersatz + 5 aus Satz D), 6 unveraendert, 12 geloescht. Loeschen kostete
nichts, die Analytics sagten fuer beide Pinnwaende „Keine Daten in den vergangenen 30 Tagen".

**Die Pinterest-Felder sind eine eigene Fehlerflaeche.** Beim Kuehler-Pin war das **Bild
sauber**, aber Titel und Beschreibung sagten „Handy-Kuehler im Test" — auf einer Seite, die
das Wort „Test" **kein einziges Mal** enthaelt. Dieselbe Wendung stand auch in der
**Profilbeschreibung** des Kontos. Beide live korrigiert, die Profilbeschreibung Wort fuer
Wort aus der Selbstbeschreibung der Seite. Damit stand „im Test" an **vierzehn** Stellen des
Kanals, nicht an sieben.

**Dieselbe Pruefung wie bei den Bildern auch auf die Pinterest-Texte angewandt**:
`steht_drin()` gegen den sichtbaren Seitentext, 17 Texte, 28 Zahlen, **0 Befunde**, bevor der
erste Upload rausging. Danach das Profil maschinell ausgelesen: 23 Pins, **null Treffer** fuer
„im Test", „Schwaechen pro Modell", „abraten", „Fuenf gegen drei", „haeufigste Enttaeuschung".

KI-Kennzeichnung bei allen 17 gesetzt; die Unterkennzeichnung „KI-generierte Person" bei den
sechs Pins mit sichtbarem Menschen (fuenf Satz-D-Fotos plus `de3-zubehoer`, Finger in Nahaufnahme).

**Naechster geplanter Schritt:** (1) Die **Pinnwand-Beschreibungen** gegen dieselbe Vorschrift
pruefen, die letzte ungepruefte Textflaeche des Kanals. (2) Der sechste Satz-D-Pin fuer
`/controller/beste/`, sobald das ChatGPT-Bildkontingent zurueck ist. (3) Enhanced Match, sobald
Pinterest den Tag als installiert erkennt.

## 21.12.2026 (spaeter): Alle 18 Altpins geprueft, zwoelf waren falsch

Yasins Auftrag nach dem Satz-D-Befund: „ja mach die restlichen 18 auch." Alle 18 gegen
den **sichtbaren** Text ihrer Zielseiten geprueft. **Zwoelf von achtzehn mussten korrigiert
werden**, zwei Drittel, nach aehnlicher Quote wie bei Satz D (vier von sechs).

Die schwersten: `de-tablet` sagte „nur bei **einem einzigen** steht die Groessengrenze",
die Seite sagt „**alle drei** nennen eine Grenze". `de3-finder` versprach „nennt die
Schwaechen dazu", im ganzen Quelltext der Finder-Seite steht **kein** Schwaechen-Wort.
`de2-lohnt` warb mit „28 Modelle im Test", die 28 kommt dort **nirgends** vor.

Die Wendung „im Test" stand in **sieben** der achtzehn Pins und verursachte fuenf Befunde
allein. Die Seiten sagen „42 Modelle im Sortiment", und `ueber-uns/index.html:67` sagt
13 Tests + 29 Kurzchecks. Jetzt null Treffer
fuer „im Test" im Generator. Merksatz: Ein Superlativ kann stimmen und sein Bezugswort
trotzdem falsch sein.

**Zwei Fehler von mir, vom Pruefer gefunden:** Bei `de2-geschenk` habe ich eine **belegte**
Aussage gestrichen („wovon wir abraten"), weil meine Wortliste den Abschnitt „Die zwei
klassischen Fehlkaeufe" nicht traf. §A5 in der Gegenrichtung. Bei `de3-duell` habe ich mich
verzaehlt: Die Seite nennt drei Backbone, nicht zwei; ungedeckt war nur die 5 und das
Verhaeltnis „5:3".

**Neues Gate `pruefe_zielseiten()`**, das selbst zweimal nachgeschaerft werden musste:
(1) Es prueefte die **Heldenzahl nicht**, wenn sie reine Ziffern war, also genau das Feld
von Regel 3. (2) Es suchte **Teilstrings** und fand „elf" in „helfen" — der Fehler, vor dem
§A5 Vorschrift 3 warnt, im Pruefwerkzeug selbst. Jetzt 26 statt 24 geprueften Zahlen, mit
Wortgrenzen, und der Docstring nennt den gemessenen Deckungsraum statt „zuverlaessig".

**Pinterest ist eine eigene Fehlerflaeche.** Titel und Beschreibungen dort tragen dieselben
Behauptungen wie die Bilder, auch bei Pins, deren Bild haelt. `de-iphone` versprach in der
Beschreibung „mindestens zwei echten Schwaechen pro Modell" bei 5 Karten und 0 Schwaechen,
`de-budget` „den Abstrichen" bei 3 Karten und 0 Schwaechen. **Beide live korrigiert.**

**Naechster geplanter Schritt:** (1) **Zwoelf Pins auf Pinterest ersetzen** (Bild laesst
sich dort nicht tauschen, also loeschen und neu hochladen; Analytics sagt „Keine Daten in
den vergangenen 30 Tagen", es geht nichts verloren) und die fuenf neuen aus Satz D
hochladen, alle mit KI-Kennzeichnung. (2) Der sechste Satz-D-Pin, sobald das
ChatGPT-Kontingent zurueck ist.

## 21.12.2026: Satz D, Lebensfotos, und ein Pruefbefund, der weiter reicht

Recherchepunkt 6 der Pinterest-Analyse ("Menschen und echte Raeume statt freigestelltem
Produkt im Nichts") ist bedient. Vorher nachgesehen statt geraten: Alle 14 Keyvisuals in
`assets/img/blog/` sind dunkle Studio-Renderings, kein einziges mit einem Menschen.

**Fuenf Lebensfotos** in `SPC-Gaming-Visuals/pins/` (nicht in `assets/`: dort waeren sie
mit deployt worden, obwohl keine Seite sie nutzt; `SPC-Gaming-Visuals/` ist versioniert
und steht schon auf der Ausschlussliste des Deploys). **Vorlage D**: Foto randfuellend,
Text auf einer eigenen hellen Flaeche unten. **Satz D**: fuenf Pins, 23 Vorlagen gesamt.

**Der wichtigere Teil ist der Pruefbefund.** Der Pruefer blockierte, und zu Recht: **vier
von sechs** Pin-Texten versprachen etwas, das auf der Zielseite nicht steht. Darunter
"Aus 28 getesteten Modellen" (die Seite sagt sichtbar 27 gewaehlt und 13 ausfuehrlich
getestet; die 28 war im Repo schon einmal wegkorrigiert worden) und "was ein Bann kostet"
auf einer Seite, die genau diese Frage mit "Nein" beantwortet. Ursache war die Methode:
Ich hatte gegen die **Meta-Beschreibungen** geprueft statt gegen den sichtbaren Seitentext.

**Neue Vorschrift daraus, zwei Haelften** (steht in der Docstring von `pins4`, nicht nur
im Protokoll): (1) Jede Aussage auf einem Pin muss im **sichtbaren** Text der Zielseite
stehen; Meta-Beschreibung, og:description und Titel zaehlen nicht. (2) Eine Aussage ueber
**„jedes" oder „alle" wird ausgezaehlt, nicht gelesen.** Die zweite Haelfte kam aus dem
zweiten Prueflauf: Ich hatte Regel 1 befolgt und trotzdem wieder danebengegriffen.
„Jedes mit Preis und Amazon-Bewertung" steht sichtbar auf `/produkte/`, gilt aber nur fuer
27 von 42 Karten. Derselbe Massstab wie §A4 fuer Schema-Werte, nur haerter, weil der Pin
die Tuer ist.

Zwei **alte** Pins fielen dabei mit auf und sind korrigiert (`de-android` und
`de3-sortiment` behaupteten Schwaechen-Angaben, die ihre Zielseiten nicht zeigen).

**Bildquelle, Stand heute:** Canva gibt ueber den Connector nur 133x200-Vorschaubilder
heraus, der Weg zur vollen Aufloesung braucht AI-Credits, die nach einer Generierung leer
waren. Figma liefert eine Download-URL, aber das Konto ist starter mit Sitz View.
Geliefert hat **ChatGPT** in Yasins Chrome, 1024x1536 im Pin-Verhaeltnis, Download in der
Grossansicht oben rechts. Wer hier weitermacht: ChatGPT nehmen, nicht Canva.

**Naechster geplanter Schritt:** (1) Der sechste Pin fuer `/controller/beste/`, sobald das
ChatGPT-Kontingent zurueck ist (war bis 14:20 erschoepft). Motiv ohne Haende, Controller
im oberen Bilddrittel; das erste hatte eine Hand mit drei Fingern, Geraete auf der Kante
der Textflaeche und ein Konsolen-Pad statt eines Handy-Controllers. (2) **Die uebrigen 18
Pins gegen ihre Zielseiten pruefen.** Zwei fielen heute nur zufaellig auf. Bei vier
Treffern aus sechs im neuen Satz ist mit weiteren zu rechnen.

## 20.12.2026 (Abend): Pinterest-Kanalrecherche, Vorlage C, 18 Pins

Yasins Einwand "die Bilder sind zu statisch und weniger emotional" hielt der Pruefung
stand. Vier Suchen im Kanal zeigen durchgehend: heller Grund, grosse Zahl in der
Schlagzeile, Text ueber die halbe Flaeche, sichtbarer Handlungsknopf. Unsere dunklen
Navy-Pins mit kleinem Textblock unter dem Foto treten dagegen zurueck. Daraus
**Vorlage C** (hell, Zahl als Held) und sechs neue Pins auf Ziele ohne bisherigen Pin.
Stand jetzt: **18 Pins**, 13 auf "Handy Controller Test und Vergleich", 5 auf
"Mobile Gaming Zubehoer". Alle sechs direkt bei der Erstellung als KI-modifiziert
markiert, das spart das Nachziehen.

Verworfen und im Protokoll begruendet: das nummerierte Produktraster, das
zweithaeufigste Format der Geschenke-Kategorie. products.json fuehrt unter `img` nur
Amazon-CDN-Adressen, eigene Produktbilder haben wir sechs. Amazon-Bilder auf Pinterest
hochzuladen verstoesst gegen die PartnerNet-Bedingungen. Dafuer braeuchten wir eigene
Produktfotos, das waere ein eigenes Vorhaben.

## 20.12.2026 (Abend): Die Marke steht jetzt auf der eigenen Seite

Die Bildmarke lag seit dem Pinterest-Konto im Repo und war auf smartphone-controller.com
nirgends zu sehen; im Tab stand gar nichts, in Kopf und Fuss ein generisches Gamepad-Icon.
Beides behoben (Commits `5e99c90` und `623287d`, beide live). Favicon-Satz aus
`assets/img/brand/logo-mark.svg`: `favicon.ico` (16/32/48), `favicon.svg`,
`apple-touch-icon.png`, zwei PWA-Stufen und `site.webmanifest`, live geprueft, alle 200,
das Manifest als `application/manifest+json`. Kopf und Fuss tragen die echte Marke, inline
und per Gate an die Datei gebunden.

**Betriebsregel, die daraus folgt:** Wer die Bildmarke je aendert, muss
`logo-mark-1024.png` neu rendern, dann `python3 scripts/gen_favicon.py --marke-bestaetigen`,
dann `python3 scripts/gen_favicon.py`. Sonst weigert sich der Generator und verify wird rot.
Grund: Kopf und Fuss haengen an der SVG, der ganze Rastersatz an der PNG, und vorher konnte
das lautlos zu zwei verschiedenen Marken auf derselben Seite fuehren. `marke-stand.json`
bindet beide aneinander.

**Drei Gate-Funde nebenbei, alle ungefragt und alle belegt.** (1) Das §B5-Linkgate hatte
Loch und Fehlalarm aus derselben Zeile: Es kannte drei Wurzeldateien als Namensliste, hielt
jede andere fuer kaputt (516 Fehlalarme) und pruefte seine drei Namen nie gegen die Platte,
ein geloeschtes robots.txt waere gruen geblieben. (2) Das Markengate verglich nur den Inhalt
zwischen `<svg>` und `</svg>`; eine geaenderte `viewBox` haette die Marke auf 129 Seiten
zerschnitten, bei gruenem verify. (3) Die Marke hatte zwei Quellen, nur eine war gegated.
Alle drei nachgestellt, bestaetigt, geschlossen.

**Offen, bewusst zurueckgestellt:** `sizes="48x48"` am ICO koennte ehrlicher
`"16x16 32x32 48x48"` lauten; folgenlos, wuerde aber alle 129 Seiten neu schreiben. Und der
statische No-JS-Header traegt weiter nur den Schriftzug ohne Bildmarke, weil sie dort rund
129 kB ausgeliefertes Gewicht kostete fuer ein Zeichen, das `main.js` sofort danach setzt.
Fuer JS-lose Crawler bleibt die Marke damit unsichtbar. Das Favicon steht statisch im
`<head>` und ist davon nicht betroffen.

# SPC STATUS

> Lebendiges Session-Gedächtnis. Hält fest, was zuletzt passiert ist, was läuft und was als Nächstes kommt.
> Regel: Nach jedem abgeschlossenen Schritt aktualisiert. Bei Widerspruch gewinnt das Repo, dann wird diese Datei korrigiert.
> Lesereihenfolge für neue Sessions: INDEX.md → diese Datei → gezielt weiter.
> Historie vor dem Brain (Juni bis 11.07.2026) ist unten als Kompakt-Archiv erhalten; Details liegen in den Chat-Verläufen.

**Letzte Aktualisierung:** 2026-12-20 (**Pinterest Satz B: zwölf Pins stehen.** Sechs neue Pins mit neuer **Vorlage B**: Foto oben 1000x790 in voller Stärke, Text darunter. Satz A deckte dieselben Keyvisuals unter 72 bis 96 Prozent Navy zu, weil 1600x900 auf 1000x1500 hochgerechnet werden musste; Vorlage B verkleinert statt hochzurechnen und bleibt scharf. Themen aus drei Quellen: KeywordTool-Fragencluster, stärkster GSC-Cluster (hall effect, 22 Impressionen) und Geschenkeratgeber. Fünf neue Zahlen am Datenkern, BELEGE prüft jetzt 14 Werte. Nebenbefund: eine Volltextsuche nach „hall“ zählt 12 von 28 Controllern, richtig sind 11 (der Razer Kishi Ultra führt Hall-Trigger, keine Sticks); /blog/hall-effect-erklaert/ hatte recht, mein Schnellzähler nicht. Davor am selben Tag: **Kanalwechsel auf Pinterest**, weil Google messbar nicht liefert: GSC selbst ausgelesen, 3 Monate 19.09.-18.12. ergeben **1 Klick, 222 Impressionen, Position 49,2** und **keine einzige von 80 Queries in den Top 20** (beste: 23,0 bei 1 Impression). Maßnahme 5 damit endgültig tot. Dafür steht jetzt ein Pinterest-Unternehmenskonto mit verifizierter Domain, erstem Logo der Marke überhaupt, zwei Pinnwänden und sechs Pins, deren Zahlen `scripts/gen_pins.py` gegen products.json prüft. Davor 2026-11-01: **Tablet-Hub ausgebaut**, zweiter dünner Fund aus derselben Messung: 131 → 650 Wörter, fünf Prüfrunden, dabei drei live falsche Aussagen im Nachbarartikel gefunden. Davor am selben Tag: **Zubehör-Ast ausgebaut** — die Maßnahme aus GSC-Lauf 8. Vier Thin Pages auf Standard, neuer Generator mit sechs bewiesenen Mechanismen, Pattern P-19. Sieben Prüfrunden, 15 Blocker, alle berechtigt, keiner live. Davor am selben Tag: **GSC-Lauf 8 ausgewertet**: erster Klick seit Anfang August, Impressionen minus 55 % — fast vollständig die Startseite —, und zum dritten Mal in Folge liegt die stärkste Nachfrage auf der dünnsten Seite. Maßnahme 5 geparkt, Zubehör-Ast als nächster Bauschritt. Davor 2026-10-18: Vergleichsseiten. Davor 2026-10-06: **Vollabgleich über alle 42 Produkte**, selbst bei Amazon gelesen: 12 Preise · 29 Bewertungen · 6 Produkte nicht neu kaufbar · Datenstand auf Oktober 2026. Verfügbarkeit kommt jetzt aus dem Datenkern (`stock`), `scripts/preiswelle.py` zieht den Fließtext nach, `scripts/datenstand.py` hält den Datenstand an EINER Stelle. Vierzehn prüfbare Gates plus das neue Black-Friday-Schwellen-Gate, alle exit 0)

---

## Wo wir stehen

**Site:** LIVE, 127 Seiten (inkl. 16 Redirect-Stubs), Sitemap 109 URLs, 42 Produkte, 8 Vergleichsseiten, Q4-Seiten seit 07.08., GTM/GA4 end-to-end verifiziert (19.07.), Search Console aktiv (Sitemap non-www eingereicht), Bing + IndexNow aktiv, Zusatz-Domains .de/.info/.store leiten auf die .com.

**Marktdaten (GSC-Lauf 8, Paket 01.11., 28T 03.10.-30.10. — Details raw/gsc/2026-11-01.md):**
28 Tage: **1 Klick** (erster seit Anfang August) · **82 Impressionen (von 184, minus 55 %)** · **Ø Position 52,3** · CTR 1,2 %.
**Kern-Erkenntnisse Lauf 8:** (1) **Der Verlust ist fast vollständig die Startseite:** 93 → 13 Impressionen, das sind 80 der 102 verlorenen. Gleichzeitig steigen die Unterseiten mit Kaufabsicht (handy-kuehler +17, controller/android +9, produkte +10, zwei Vergleichsseiten und der Controller-Finder neu). Keine Kollaps-Kurve, eine Umverteilung. Mitgedacht und nicht wegdiskutiert: Zwischen den Läufen liegen 20+ Commits, die fast jede Seite angefasst haben; ob die Umverteilung von uns oder von Google kommt, entscheiden diese Daten nicht. (2) **Der einzige Klick ging auf eine Vergleichsseite** (`g8-galileo-vs-kishi-v3`, 1 Impression, 1 Klick); die Query ist von Google anonymisiert. (3) **Thin-Page-Muster zum dritten Mal in Folge:** Die stärkste Seite des Fensters, `/zubehoer/handy-kuehler/` mit 18 Impr., hat **163 Wörter**. Geschwister sofort mitgemessen (Lektion Lauf 7): Der ganze Zubehör-Ast ist dünn (Hub **41 W**, finger-sleeves 168, trigger 294), dazu `/controller/tablet/` mit 131 W neben Geschwistern von 482 bis 1138. (4) **Kühler ist das stärkste Query-Cluster** (14 von 82 Impr. = 17 %) und damit erstmals Zubehör statt Controller. (5) 83 % der Impressionen aus Deutschland (Lauf 7: 73 %), der Streuverlust nach BR/RU/ID ist weg.
**Historie:** Lauf 6 (28T): 197 Impr., Pos. 52,1 · Lauf 7 (28T): 184 Impr., Pos. 49,2 · 7-Tage-Positionen Lauf 4-7: 56,4 → 55,9 → 43,5 → 41,8.
**Kern-Erkenntnisse Lauf 7 (vorheriger Lauf, 29.09. — Punkt 1 ist durch Lauf 8 überholt):** (1) **Trendwende bestätigt:** Position über drei Läufe 55,9 → 43,5 → 41,8, Impressionen erstmals seit dem Einbruch wieder steigend. (2) **Indexierungs-Frage abschließend geklärt** (Gründe-Tabelle endlich da): Der Rückgang auf 66 ist vollständig strukturell, 72 der 129 nicht indexierten Seiten sind unsere eigenen absichtlichen Ausschlüsse (Stubs, www-Duplikate, robots); der echte Engpass liegt stabil bei 35 (Lauf 3: 47). Kein Handlungsbedarf. (3) **Das Thin-Page-Muster aus Lauf 6 galt für alle vier Marken-Seiten** (59-138 Wörter), obwohl marken/razer mit 11 Impr./28T die viertstärkste Seite ist → alle vier auf 331-470 Wörter ausgebaut, mit FAQs, Schemas und erstmals vollständigem Produktbestand (vorher nur 9 von 14 Produkten gelistet). (4) §A6: Razer Phone Cooler (3,2) jetzt mit expliziter Warnung gelistet statt verschwiegen. (5) "mini gamepad android" wächst weiter (15 → 20 Impr./28T), der am 22.09. ausgebaute Hub liegt bei 23 Impr./28T. (6) Q4-Seiten weiter ohne Impressionen, Saison läuft ab Oktober an.

**Strategie:** Sichtbarkeits-Plan mit Blöcken A–H steht (Framework Teil VI). Block E (Reddit/Gutefrage) von Yasin freigegeben und bei ihm in Arbeit. Spec A+B am 18.07. freigegeben; **Block A und Block B umgesetzt + deployed (18.07.)** — Spec #1 damit komplett abgearbeitet (`06-specs/SPEC-sichtbarkeit-blockA-B.md`).

**Brain:** Am 18.07. aufgesetzt (Framework, Constitution, Patterns, Loops, Specs, verify.py, CLAUDE.md). Ersetzt das ZIP-/STATUS-Handoff-Verfahren. Stand-Korrektur (Repo gewinnt): Der im Brain-Setup dokumentierte Actions-Deploy war NIE im Repo (.github/ fehlte komplett) — nachgeholt am 18.07. abends samt Pages-Umstellung.

**Arbeitsmodell (seit 18.07. abends, Yasins Entscheidung):** VOLLAUTONOMIE. Claude Code committet und pusht selbst; Push auf main deployt automatisch via GitHub Actions. Hartes Maschinen-Gate: verify.py grün vor jedem Commit, nie einen roten Stand pushen. Menschen-Gates nur noch: Geld-/ASIN-Änderungen ohne Screenshot-Beleg · .github/workflows · .claude/settings.json. Yasin: Live-Stichproben + Rollback via git revert. Nachtrag (18.07. spät): Permission-Prompts komplett abgeschafft (settings.json: bypassPermissions, deny nur rm -rf/sudo) + Kontext-Schnitt-Regel etabliert (Constitution v1.2): Sessions enden nur an sauberen Schnitten — Teilstück fertig, verify grün, gepusht, Folgeschritt in STATUS.

## Todo-Landkarte (wo liegt was — ein Blick von hier reicht)
| Art des Todos | Ort | Aktuell dort |
|---|---|---|
| Entscheidungen & Handgriffe für Yasin | **hier unten: "Braucht Yasin"** | 3 Punkte: GSC-Paket Lauf 6 (~02.-05.09., mit Gründe-Tabelle) · 2 Key-Visuals für die Q4-Seiten · Termin 27.-30.11. BF-Screenshots |
| Offene Mängel mit Gesetzes-Bezug | **hier: Befund-Tabelle** | 1 offen (Rechtstexte-Abnahme durch Yasin); Rating-Divergenzen und geschätzte reviewCounts am 21.07. geschlossen |
| Fernes / bewusst Geparktes | **hier: Später-Merkposten** | Clarity, ATP-Anfragen, Pinterest, Unboxings, Loop-Automatisierung |
| Freigegebene/wartende Bauvorhaben | `06-specs/` | SPEC-q4-saat: freigegeben + UMGESETZT 07.08. · SPEC-sichtbarkeit-blockA-B komplett |
| Laufende Arbeits-Warteschlangen | `04-loops/LOOP-STATE.md` + Loop-Dateien | content-loop: Hall-Cluster (Prio gesenkt nach Lauf 5), Zitier-Pass-Folgeläufe · preis-loop: **Vollabgleich gelaufen 06.10.**, Belegstand aktuell; nächster fällig ~Anfang November |
| Große Roadmap (Blöcke A–H) | `SPC-FRAMEWORK.md` Teil VI | E läuft (Yasin), A+B umgesetzt, C–H danach |
| Detail-Doku alles Gemachten (Was+Wie) | `05-protokoll/` (+ `marketing-log.md` für Block E/F) | #1 Brain-Setup · #2 Block A · #3 Vollautonomie (alle 18.07.) |
Regel: Ein Todo steht an genau EINEM Ort; diese Tabelle verlinkt nur. Neue Todos landen zuerst hier in STATUS (Braucht Yasin / Befund / Merkposten) oder in einer Loop-Warteschlange — nie in Chat-Verläufen.

---

## Befund-Status
| Befund | Gesetz | Status |
|---|---|---|
| **brain/ + Root-STATUS.md + SPC-Gaming-Visuals/ waren LIVE öffentlich** (Pages im Legacy-Modus deployte den ganzen Branch; /brain/STATUS.md lieferte HTTP 200; der dokumentierte Actions-Workflow existierte nie) | §B2 / Governance 5 | **behoben 18.07. abends:** deploy.yml erstellt (Option A), Pages auf GitHub Actions umgestellt, Root-STATUS-Zombie gelöscht, Push + Live-Check /brain/ → 404 |
| /ratgeber/ lag als Duplikat neben /blog/ live; kehrte per Bulk-Upload (Commit "1.1") ein DRITTES Mal zurück | §B2 | **behoben + deployed 18.07. abends, live 404-verifiziert** — Ursache war Deploy per GitHub-Web-Upload; künftig NUR git push |
| marken/ipega/ + marken/mocute/ als Zombie-Seiten live (am 08.07. beschlossen gelöscht, per Upload-Deploy zurückgekehrt) | §B2 | **behoben im Brain-Commit, deployed 18.07. abends** — von verify.py gefunden (Sitemap-Rückabgleich) |
| .nojekyll war laut Git-Historie NIE committet (Web-Upload nimmt keine Dotfiles) | §B2 | **erneut angelegt + deployed 18.07.** (unter Actions-Deploy ohnehin obsolet, bleibt als Belt-and-Braces) |
| Preisdivergenzen HTML vs. products.json auf Geld-Seiten — Welle 1: 12 Kaufbox-Stellen (behoben 18.07.) · Welle 2: 42 weitere Stellen in 27 Seiten (Vergleichs-Tabellen mit 2 gekippten "günstiger"-Aussagen, related-/cat-cards aller Reviews, FAQ/Metas/Schema-offers, X2s-Variantenfehler) — die 18.07.-Nachkontrolle prüfte nur Kaufboxen | §A1 | **behoben 19.07. in 3 Wellen** (W2: 42 Stellen Vergleiche/Reviews · W3: 27 Karten-price-rows Hubs/Marken/Startseite, pcard-Parser als neues Standard-Audit; Gegen-Audit je 0 Reststellen; Checklisten-Rückfluss im preis-loop) |
| iOS-Hub-FAQ behauptet, CoD Mobile unterstütze keine Controller — Widerspruch zu blog/welche-spiele-controller (Blog ist korrekt) | §A6 | **GESCHLOSSEN 18.07.** (Verlauf 7: Schema + Text + gen_hubs.py synchron korrigiert; Repo-Nachprüfung 19.07.: iOS-Hub sagt "Controller werden offiziell unterstützt" — Befundzeile war nur nicht nachgeführt) |
| Tracking-Events erreichten GA4 nie (gtag statt dataLayer.push, keine Delegation) | §A8 | **GESCHLOSSEN 19.07.:** Live-Test auf Netzwerk-Ebene — Consent-Gate korrekt, dataLayer-Push korrekt, /g/collect-Hit mit en=affiliate_click + ep.product_name an G-Q1EK5X7PTC gesendet. (1 Test-Event vom 19.07. in den GA4-Daten) |
| 5 Reviews mit geschätzten reviewCounts | §A4 | **GESCHLOSSEN 21.07.:** Rating-Welle hat alle Schätzwerte durch exakte Amazon-Zahlen ersetzt (die "Plus"-Angaben waren durchweg zu hoch) |
| **Rating-Divergenzen products.json vs. Review-Seiten** (21.07. gefunden) | §A1/§A4 | **GESCHLOSSEN 21.07. (gleicher Tag):** Rating-Welle über alle 42 Produkte — 16 Preise + 42 Ratings neu belegt, rund 330 Stellen in 90 Dateien gesynct, 4 akute §A4-Verstöße behoben (u. a. Schema-Preis 99 € bei sichtbaren 63 €). Details: 05-protokoll/2026-07-21-preis-rating-welle.md |
| **products.json widersprach den eigenen Review-Seiten bei 3 Produkten** (30.09. beim Faktencheck gefunden, am selben Tag per Amazon-Abgleich in Yasins Chrome geklärt) | §A1/§A5 | **GESCHLOSSEN 30.09.** Ergebnis gemischt: Beim **8BitDo Ultimate 2C** und beim **X3 Pro** hatte die Review-Seite recht (der 2C ist der *Wired*-Controller für Windows und Android, kein Bluetooth/iOS/Switch; der X3 Pro ist ein reiner Android-Controller). Beim **Kishi V3** und **X5 Lite** hatte products.json recht, die Review-Seiten behaupteten iPad-mini-Eignung, die Amazon nicht hergibt (Nachtrag 22.12.: Beim X5 Lite hatte die Review-Seite recht, eine Grafik im Listing nennt das iPad mini 6/7. Beim Kishi V3 widerspricht sich das Listing, er bleibt ohne `tablet`). Beim **Kishi V3 Pro** lagen beide daneben, er kann Tablets bis 8 Zoll. Alles korrigiert und über ~30 Seiten gesynct. Belege: `03-research/raw/amazon/2026-09-30-datenkern-klaerung.md` |
| **Preis- und Bewertungsstand von products.json war erheblich veraltet** | §A1 | **GESCHLOSSEN 30.09.:** Vollabgleich über alle 42 Produkte in Chrome. **36 von 42 wichen ab**, teils drastisch (Kishi Ultra 119 → 63 €, Turtle Beach 87 → 45 € und 4,0 → 3,5, Razer Phone Cooler 40 → 70 €). products.json korrigiert, ~50 Dateien gesynct, Schemas auf allen 37 Produktseiten nachgezogen, §A6-Warnungen für 2 neu abgerutschte Produkte gebaut und 1 hinfällige entfernt. Beleg: `03-research/raw/amazon/2026-09-30-vollabgleich-42.md` |
| **Backbone Pro (190 €, unser teuerstes Gerät) ist bei Amazon derzeit nicht verfügbar** | §A1/§A6 | **braucht Yasin, Lage am 06.10. verschärft:** Die Seite sagt „Derzeit nicht verfügbar", und `canonical` wie `#ASIN` nennen **B0GN92GV2Z** statt unserer B0DQM23MLZ — unser Affiliate-Link zeigt also auf ein Listing, das umleitet und nicht kaufbar ist. Seit 06.10. trägt er `stock: nein`, die Karte sagt „Nicht verfügbar", das Schema `OutOfStock`. Die Sortimentsfrage bleibt: mit Hinweis weiterführen, auf die neue ASIN umstellen oder aus den Empfehlungen nehmen? Er steht auf mehreren Seiten als Premium-Empfehlung, und die Black-Friday-Matrix führt eine Schwelle für ihn. |
| **HELLCOOL Controller: Amazon zeigt 447,50 € neben 19,99/42,99/22,99 € für Varianten** | §A1/§A5 | **offen, am 06.10. nicht klärbar:** Beim Vollabgleich meldet die Seite „Derzeit nicht verfügbar", kein Add-to-cart, kein Buybox-Preis — die Variantenfrage lässt sich daran nicht entscheiden. Der Eintrag behält `ab 50 €` als letzten belegten Wert und trägt jetzt `stock: nein`. Klärung erst, wenn das Listing wieder kaufbar ist. |
| **Sechs von 42 Produkten sind bei Amazon nicht neu kaufbar** (06.10. beim Vollabgleich belegt) | §A1/§A5 | **braucht Yasin (Sortiment):** `backbone-pro` und `gamesir-x3-pro` und `hellcool-controller` und `toaluea-trigger-joystick` → „Derzeit nicht verfügbar" · `turtle-beach-atom` → nur gebraucht (10,55 €, kein Neuangebot) · `shanwan-metallic` → keine Buybox, nur Drittanbieter. **Die Site sagt die Wahrheit** (Badge, Schema und Datenkern nennen die Lage), aber ob sie im Sortiment bleiben, ist eine Geschäftsentscheidung. Beleg: `03-research/raw/amazon/2026-10-06-vollabgleich-42.md` |
| **„Verfügbar" stand 197 Mal im Markup und kam aus nichts** | §A1/§A5 | **GESCHLOSSEN 06.10.:** products.json hat jetzt `stock` mit vier Werten (`ja` · `nein` · `gebraucht` · `drittanbieter`), `produktdaten.py` hält Label, CSS-Klasse und `schema.org/ItemAvailability` an einer Stelle, und alle fünf Renderer plus `offers.availability` lesen es. Ein fehlendes oder unbekanntes `stock` ist selbst ein Befund (`formfehler()`) und ergibt **kein** „Verfügbar". Vorher war die Aussage für 6 von 42 Produkten nachweislich falsch, darunter das teuerste. |
| **Der Datenstand stand in fünf Zeilen in vier Dateien, das Gate behauptete „EINE Zeile"** | §A5/§D | **GESCHLOSSEN 06.10.:** Nach dem Umstellen der Konstante in verify.py haben `gen_pages`, `gen_longtail` und `gen_preisfrage` den alten Monat in 35 Seiten ZURÜCKgeschrieben, und `md_to_pdf.py` stempelte weiter September auf Oktober-PDFs. Jetzt `scripts/datenstand.py` (`MONAT`, `TAG`, `ISO`), von allen fünf importiert; `_DS_ISO` wird nicht mehr zweitabgeleitet. Das Gate hat den Rückfall korrekt gemeldet (es liest auch `scripts/gen_*.py`) — es fehlte keine Prüfung, sondern ein Kommentar beschrieb eine Absicht und wurde als Zustand gelesen. |
| **Drei Wertklassen wurden seit dem 30.09. geprüft und nie geschrieben** | §A1/§A4 | **GESCHLOSSEN 06.10.:** `sync_product_values.py --audit` meldete Schema-Preis, Schema-Bewertung und `data-price`; ein Schreiber existierte für keines. Beim Vollabgleich waren **15 Schema-Werte** auf 13 handgepflegten Review-Seiten und **6 `data-price`** auf dem Controller-Hub falsch — Schema-Preis „45", während die Seite sichtbar 36 € zeigte, und eine Preissortierung, die mit alten Zahlen rechnete. Jetzt `sync_schemas()` und `sync_maschinenwerte()` in derselben Datei, über `produkt_der_seite()` mit demselben Auflöser wie das Audit. **Lehre: Wer ein Audit baut, baut den Schreiber mit** — sonst bleibt die Arbeit bei dreistelligen Stückzahlen liegen, und genau das hat den preis-loop zweieinhalb Monate angehalten. |
| **Der redaktionelle Fließtext hatte kein Werkzeug, nur ein Audit** | §A1 | **GESCHLOSSEN 06.10.:** Nach dem Vollabgleich meldete `audit_prosa.py` **418** veraltete Stellen, und `--rename` konnte nur vollständige Bewertungs-Strings der Form „4,2 (1.953)" ersetzen — im Text steht „4,2 von 5 Sternen aus 1.953 Bewertungen". Jetzt `scripts/preiswelle.py`: Tabelle aus `git show HEAD:products.json` abgeleitet (nach dem Commit leer und ein No-Op), jede Fundstelle vor dem Schreiben **zugeordnet** mit derselben Regel, die das Audit prüft (importiert, nicht nachgebaut: Name davor · Name dahinter · der Ort). Ohne Zuordnung wird berichtet, nicht geschrieben. Gemessen: 356 Stellen geschrieben, **159 korrekt abgelehnt** (der Wert gehört dem Produkt, das danebensteht) — ein globales Replace hätte diese 159 zerstört, und 10 der 30 geänderten Werte sind heute der Wert eines anderen Produkts. Rest von Hand: 47. |
| **Abgeleitete Zahlen kippen bei jeder Preiswelle stumm** | §A5/§A6 | **GESCHLOSSEN 06.10.:** 22 Differenzsätze („8 € günstiger" bei 10 € Differenz, „13 € teurer" bei 9 €, „152 € sind 72 € mehr" bei 124/52) und die **siebenzeilige Black-Friday-Schwellen-Matrix**, die 4 Prozent Rabatt behauptete, wo sie 20 versprach — auf einer Seite, deren erster Absatz Transparenz zusichert. Sie stehen in keinem Produkt und werden daher von keiner Wertprüfung erfasst. Alle nachgerechnet; **neues Gate** für die Matrix, das die Deal-Regel aus der Seite selbst liest und die ANZAHL der lesbaren Zeilen gegen die Tabelle hält (12 Fälle gemessen, 0 falsch). |
| **Das Hall-Effect-Gate las einen verneinten Satz als Versprechen** | §A6/§D | **GESCHLOSSEN 06.10.:** „Potentiometer-Sticks (kein Hall-Effect) und eine Haptik, die man für 23 € erwarten darf" wurde als „verspricht Hall-Effect ab 23 EUR" gemeldet. Ausgelöst hat es eine Preisänderung (34 → 23 €, die den Abstand zur Schwelle umdrehte), der Fehlalarm lag aber vorher im Muster: Es kannte keine Verneinung. Jetzt mit Verneinungs-Ausnahme, 11 Fälle gemessen (5 rot, 6 grün), 0 falsch. **Fehlalarme sind nicht die harmlose Richtung** — ein Gate, das wahre Sätze rot macht, wird umgangen. |
| **„4 Rücktasten" stand 11 Mal auf der Site und ist widerlegt** | §A5 | **GESCHLOSSEN 06.10.:** Am Morgen desselben Tages war bei Amazon belegt: 2 Rücktasten (M1/M2) plus 2 Klauengriff-Bumper, zusammen „4 frei belegbare Tasten". Der Spec-Chip-Pass hat nur `products.json` korrigiert, nicht die Prosa. Jetzt überall „vier frei belegbare Zusatztasten" bzw. „zwei Rücktasten plus zwei Bumper", in der Vergleichstabelle „2 Rücktasten + 2 Bumper". **Nachtrag 22.12.:** Die Vier stimmt nur für den V3 Pro. Der einfache Kishi V3 hat zwei belegbare Rücktasten; die zwei Bumper in seiner Tabelle sind L1 und R1. |
| **Der Scuf Nomad kostet fast das Doppelte (40 → 75 €) und drei Aussagen kippten mit** | §A6 | **GESCHLOSSEN 06.10.:** Der einzige gestiegene Preis des Abgleichs. Falsch geworden sind: „mit 75 € günstig für die Ausstattung", der PRO-Punkt „günstiger als die meisten iPhone-Controller im Sortiment" (tatsächlich sind 18 von 23 anderen günstiger, also das Gegenteil) und „Für 36 € mehr bietet der G8 Plus" (der ist jetzt 3 € BILLIGER). Alle drei neu geschrieben. **Lehre: Bei fallenden Preisen ist eine veraltete Zahl peinlich, bei steigenden ist sie eine falsche Kaufempfehlung.** |
| **Sechs Renderstellen tragen Produktdaten, fünf davon waren ungeprüft** (30.09. in drei Prüfrunden aufgedeckt) | §A1/§A4 | **GESCHLOSSEN 30.09.:** Karte, Hero-Lead, Schema, Technik-Tabelle plus CTA-Leiste, Empfehlungskacheln und Vergleichstabellen sind jetzt alle im Sync und im Audit. Schwerster Einzelfund: Die Vergleichsseite kishi-ultra-vs-g8-plus markierte den teureren Controller als Preissieger und argumentierte durchgehend über "29 € günstiger" — neu geschrieben. Dazu 25 §A4-Verstöße behoben (Schema-Wert ohne sichtbare Entsprechung, Ursache war eine zweite Label-Variante "Amazon-Bewertung"). Details: `05-protokoll/2026-09-30-renderstellen-vollsync.md` |
| **Der Prosa-Text der Detailseiten kam aus einer zweiten, veralteten Quelle** (`gen_content.py`), ein Feld speist fünf Renderziele | §A1/§A4 | **GESCHLOSSEN 30.09.:** Quelle korrigiert, Regen abgesichert, `verify.py` 6c vergleicht jede generierte Seite zeichengleich mit `build()`. Damit sind alle fünf Ziele mit EINER Invariante abgedeckt, und eine Handkorrektur am Output kann nicht mehr stumm verloren gehen. |
| **Testsieger-Bild zeigte das Konkurrenzprodukt** (ASUS-ROG-Werbebild als GameSir G8 Galileo) | §A5/§C3 | **GESCHLOSSEN 30.09.:** Drei Stellen, darunter der Review-Hero, unter der Überschrift "Echte Fotos statt Pressebilder". Alle lokalen Pressebilder durch Amazon-Produktbilder ersetzt. **Offen für Yasin:** Die fünf Dateien in `assets/img/products-real/` liegen weiter im Repo und werden nicht mehr referenziert — löschen oder Lizenz dokumentieren? |
| **Footer behauptete "Bestpreis-Links" und "Offizieller Amazon-Partner"** auf 109 Seiten | §A3/§C | **GESCHLOSSEN 30.09.:** Es gibt genau einen Händler, und die PartnerNet-Bedingungen untersagen die Bezeichnung. |
| **Impressum, Datenschutz und Affiliate-Hinweis existierten ohne JavaScript nicht** | §A2/§C2 | **GESCHLOSSEN 30.09.:** Statischer Pflicht-Footer in allen 109 Seiten und in beiden Generatoren, mit Gate. Vorher: Impressum-Link auf 4 von 109 Seiten, Datenschutz-Link auf 1. |
| **`main.js` ohne Versionsparameter** — korrigierte Rechtstexte hätten Cache-Besucher nicht erreicht | §D | **GESCHLOSSEN 30.09.:** Inhalts-Hash als Parameter, `scripts/bump_asset_version.py`, Gate. In der eigenen Browser-Gegenprobe aufgefallen. |
| **Prozess- und Datumsaussagen waren von keinem Gate erfasst** | §A5 | **GESCHLOSSEN 30.09.:** "Preise wöchentlich geprüft" bei zehn Wochen Abstand, fünf Datenstände gleichzeitig live, 19 Seiten "Stand Juli" mit September-Preisen. Datenstand jetzt eine Konstante plus Invariante über 27 Stellen; Frequenz-Zusagen werden rot. |
| **Zwei Produkte unter identischem Namen in den vorgerenderten Seiten** | §A1/§A2 | **GESCHLOSSEN 30.09.:** 8 Stellen in 3 Dateien, eine im ItemList-Schema. Ohne JS stand der alte Name, mit JS der neue — ein Widerspruch zwischen statischer und hydratisierter Fassung. |
| **`/redaktion/` und `/ueber-uns/` beschreiben ein Testverfahren, das ich nicht prüfen kann** | §A5/§C | **TEILWEISE GESCHLOSSEN 05.10. (B11), Rest braucht Yasin:** Die All-Aussage ist weg, weil sie gegen die eigene Site stand: "Jeder Controller wird über mindestens 2 bis 3 Wochen getestet" gegen 13 von 42 Seiten mit eigenem Test. Beide Seiten sagen jetzt beide Zahlen. Ebenfalls raus, weil unbelegt: "Wir messen Input-Latenz" bzw. "Wir messen Latenz" und dieselbe Aussage in der Autorenbox — **keine der 42 Produktseiten nennt eine Millisekunden-Zahl**. §B11 hält die All-Aussage künftig fest (Muster auf den bekannten Formen, Grenzen im Code benannt). **Offen für dich:** Die verbliebenen Prozessaussagen kann nur du bestätigen — "Diese Controller spielen wir über mehrere Wochen im Alltag, in PUBG Mobile, CoD Mobile, Cloud-Gaming-Sessions und Emulation", "prüfen Stick-Präzision, Verbindungsstabilität und Hüllen-Kompatibilität an echten Geräten", "Die meisten Produkte kaufen wir selbst". Findet das so statt? Und wenn Latenz gemessen wird: Die Zahl gehört auf die Produktseite, dann kann der Satz zurück. |
| **§A6-Schwellenprüfung stand in der falschen Schleife** (141 Meldungen, NameError bei fehlender Datei) | §D | **GESCHLOSSEN 30.09.:** Ausgerückt, fehlende `main.js` wird jetzt als Fehler gemeldet statt als Absturz. |
| **`llms.txt` nannte 28 iPhone-Controller gegen fünf Stellen mit 24** | §A5 | **GESCHLOSSEN 30.09.:** Bestandszahl-Invariante von `index.html` auf repoweit umgestellt. |
| **Unbelegter Mess-Claim "wir messen die Latenz für jeden Controller"** | §A5 | **GESCHLOSSEN 30.09.:** Vier ms-Werte im ganzen Repo, keiner auf einer Produktseite. Ersetzt durch das, was belegt ist. Für eine deutsche Affiliate-Seite die rechtlich heikelste Stelle des Berichts. |
| **`gen_longtail.py` ohne `__main__`-Guard, drei Generatoren ungeprüft** | §A1 | **GESCHLOSSEN 30.09.:** Guard und `generierte_seiten()` ergänzt; die 10 Longtail-Seiten stehen jetzt unter dem Zeichenvergleich, alle `gen_*.py` im Fließtext-Audit. |
| **Affiliate-Tag nur an einer von drei Stellen geprüft** | §A3 | **GESCHLOSSEN 30.09.:** `gen_pages.py` und ein Product-Schema ließen sich unbemerkt auf einen fremden Tag umbiegen. Jetzt repoweit auf Abwesenheit jedes fremden `tag=` in HTML, Python und JS. |
| **`gen_hubs.py` haengte bei jedem Lauf an: Schemas und SEO-Text doppelt auf allen drei Haupt-Hubs** | §A4 | **GESCHLOSSEN 30.09.:** Selbst eingeschleppt und selbst uebersehen — verify meldete 256 statt 247 JSON-LD-Bloecke, ich habe die Zahl als Generator-Output verbucht statt nachzusehen. Marker-Idempotenz (P-11) plus Aufraeumregel fuer den markerlosen Altbestand, drei Laeufe hash-identisch. Neues Gate: doppelte Schema-Typen auf einer URL werden rot. |
| **Derselbe Generator uebersprang seine Hauptaufgabe stumm** | §A1 | **GESCHLOSSEN 30.09.:** Das Karten-Muster verlangte ein LEERES Grid. Ein zweiter Lauf war folgenlos, aber eine Aenderung an products.json waere auf vier Seiten mit 118 Karten nie angekommen. Nicht-Idempotenz und stilles Nichtstun sehen von aussen gleich aus. |
| **products.json hielt eine HTML-Entity statt Klartext** | §A1 | **GESCHLOSSEN 30.09.:** `"Tablet/iPad &lt;10mm"` wurde vom Generator ein zweites Mal zu `&amp;lt;` escapt. Fiel erst auf, als das Grid tatsaechlich neu renderte. Datenkern haelt jetzt Klartext, die Renderer escapen; das Audit verglich ausserdem escapte Seitenwerte gegen rohe JSON-Werte. |
| **Preise, die per Link an ein Produkt gebunden sind, prueft niemand** | §A1 | **GESCHLOSSEN 30.09.:** Beide Audits binden ueber Namen und Aliase. Auf `blog/mobile-gaming-setup/` standen deshalb ein Kuehler mit 18 statt 16 € (3x), ein Trigger-Link auf ein 20-€-Produkt neben "ab 9 Euro" und eine Setup-Summe von 90 statt 87 €, waehrend alle drei Gates gruen waren. Neues Gate ueber `href="/produkte/<slug>/"` + Preis, mit Abschnitt am naechsten fremden Produkt. |
| **Header-Gate fand nur den LEEREN, nicht den fehlenden Header; Navigation nur an den hrefs geprueft** | §A2/§A5 | **GESCHLOSSEN 30.09.:** Ein Nav-Label liess sich durch beliebigen Text ersetzen, der Trust-Strip mit drei Aussagen auf 109 Seiten war voellig ungeprueft. Jetzt Zeichenvergleich gegen `sync_header.header_html()`, Stubs ueber `http-equiv="refresh"` abgegrenzt. Dazu: das Bestandszahl-Gate nutzte `re.search` und kannte zwei Dateien — seit dem statischen Header steht die Zahl auf fast jeder Seite, `index.html` allein traegt sie viermal (gemessen). **Wie VIELE Stellen es sind, steht hier nicht mehr:** Die Zahl stand als 112, dann 119; drei Nachmessungen ergaben 115, 117 und 120, je nach Dateimenge und Textbildung. Das Gate zaehlt sie selbst, eine Zahl ohne Messvorschrift gehoert nicht in diese Datei (Lehre 4 dieses Pakets). |
| **`_SCHWELLE` stellte jede „ab N €"-Behauptung prueffrei** | §A5 | **GESCHLOSSEN 30.09.:** Mein eigenes `re.I` aus derselben Session hat die Ausnahme verbreitert statt verengt, und `und` exemptierte eine grosse Klasse normaler Prosa. `und` gilt jetzt nur als zweite Haelfte einer Spanne; fuer „ab N €" gibt es ein eigenes Gate, das ausdruecklich benennt, was es nicht kann (es kennt die gemeinte Menge nicht). |
| **§A6 erster Satz (jedes Review nennt mindestens zwei Schwaechen) hatte nie ein Gate** | §A6 | **GESCHLOSSEN 01.10.: Der zweite Satz der Regel war seit Langem gegated und hat den ersten verdeckt. Faktisch erfuellen ihn alle 13 Handseiten und 29 Produktseiten, aber ein neuer Eintrag mit null Schwaechen waere durch jedes Gate gelaufen. Jetzt Gate in verify.py PLUS Abbruch im Generator. Beinahe-Fehler: Meine erste Zaehlung nutzte doppelte Anfuehrungszeichen und meldete 19 angeblich leere Seiten — die Handseiten nutzen einfache.** |
| **Der Controller-Finder konnte ein Produkt unter 3,8 als Kaufempfehlung ausspielen** | §A6 | **GESCHLOSSEN 01.10.: finder.js zeigt die Top 3 mit Badge "Bester Match", ohne Bewertung und ohne Warnung; der Turtle Beach Atom (3,5) konnte dort landen. Schwelle als benannte Konstante mit Filter vor der Ausgabe, verify haelt sie gegen A6_SCHWELLE. **Korrektur 02.10. (zehnter B5-Pruefbericht):** Dieser Satz stand hier, bevor er stimmte. In `finder.js` lag die 3.8 nur als Ranking-Gewicht in `score()`, es gab weder Konstante noch Filter, und `A6_SCHWELLE` wurde ausschliesslich gegen den Footer-Text in `main.js` gehalten. Dass kein Modell unter 3,8 in die Top 3 kam, war ein Ergebnis der Gewichtung, keine Garantie (nachgemessen ueber alle 36 Antwortkombinationen (platform 3 x budget 4 x prio 3): 0 Faelle). Jetzt stehen `const A6_SCHWELLE = 3.8` und ein Filter vor der Ausgabe in `finder.js`, verify prueft Konstante UND Filter (drei Proben rot). Betroffen ist genau ein Produkt: Turtle Beach Atom mit 3,5. Im Browser durchgeklickt. Der gemeldete Befund war falsch benannt (die Zahlen in score() sind Ranking-Gewichte, kein Schwellwert) — der echte Fehler lag daneben.** |
| **Das Verwaisten-Gate stuerzte in genau seinem Anlassfall ab** | §A1/§D | **GESCHLOSSEN 01.10.: Ein Produkt zu entfernen loeste einen KeyError in gen_longtail.py aus (13 der 42 Produkte sind als Alternative verdrahtet); ein breites except ersetzte daraufhin 40 Pruefungen durch eine Zeile, die keine davon nannte. Jetzt laesst der Generator die unbekannte Alternative weg, ein eigenes Gate meldet den haengenden Verweis, und das except zaehlt auf, was es mitgerissen hat.** |
| **_gebaut nutzte das detail-Feld statt der Generator-Ausgabe** | §A1 | **GESCHLOSSEN 01.10.: Fehlt der CONTENT-Eintrag, baut kein Generator die Seite (29 auf 28), sie faellt stumm aus dem Zeichenvergleich — und das Gate schwieg, waehrend seine Meldung genau das zu pruefen behauptete. Vierte Auflage derselben Klasse: ein Stellvertreter statt der Sache.** |
| **Das <-Gate meldete korrektes Markup mit falscher Begruendung** | §A2 | **GESCHLOSSEN 01.10.: Drei Fehlalarme auf < in Attributwerten, mit html.parser als intakt nachgemessen. Attributwerte werden jetzt maskiert, die beiden Fehlerklassen haben getrennte zutreffende Begruendungen. 16 von 16 Proben gegen den echten Gate-Code.** |
| **detail hatte keine Eindeutigkeitspruefung** | §A1 | **GESCHLOSSEN 01.10.: Seit Runde 16 ist es die externe Identitaet; slug und asin werden laengst geprueft, detail nicht. Ein doppelter Pfad machte Bildpruefung und Schema-Pflicht still wirkungslos — der Lauf wurde rot, aber keine der 21 Meldungen nannte die Ursache.** |
| **Keines der vier Gates lief in CI** | §D | **GESCHLOSSEN 01.10. (Yasin freigegeben):** `.github/workflows/deploy.yml` hat jetzt einen eigenen Job `verify`, von dem der Deploy per `needs` abhaengt — strukturell, nicht positionell, damit die Abhaengigkeit kein Umsortieren der Schritte uebersteht. Seit 01.10. laufen dort **drei** Gates: `verify.py`, `audit_prosa.py` und `sync_product_values.py --audit`. Alle drei brauchen nur die Standardbibliothek und enden mit Exit 1, sobald sie etwas finden; ein roter Stand kann damit nicht mehr live gehen. `mess_bilder.py --check` bleibt bewusst draussen: Es laedt jedes Bild bei Amazon nach und wuerde in CI an deren Bot-Schutz scheitern — das Gate bleibt Handarbeit. Vorher geprueft: frischer Klon laeuft gruen durch, eingeschleuster Defekt liefert Exit 1, alle von verify gelesenen Dateien sind getrackt, YAML validiert. Python auf 3.12 festgelegt (die Skripte nutzen nichts oberhalb von 3.9, die Festlegung dient der Reproduzierbarkeit). |
| **Zwei Workflow-Aussagen stimmen nicht mehr, und das staerkste §A6-Gate haengt still an `node`** | §D | **braucht Yasin (Stopp-Punkt `.github/workflows/`).** Zwei Befunde aus dem 22. B5-Pruefbericht, beide in `.github/workflows/deploy.yml`, das ich nicht anfasse: (1) Der Kommentar dort sagt, alle Gates brauchten "nur die Standardbibliothek" und die Skripte nutzten "nichts oberhalb von 3.9". Beides ist nicht mehr wahr: `scripts/gen_brand_sections.py` braucht Python ≥ 3.12 (Backslash im f-String-Ausdruck, PEP 701) — die Festlegung auf 3.12 im Workflow deckt das, nur die Begruendung daneben ist falsch. (2) Die Ausfuehrungsprobe des Controller-Finders (`scripts/finder_probe.js`) braucht `node`. Fehlt es, bleibt verify GRUEN und setzt eine sichtbare Warnung — CI bricht bei Warnungen nicht ab, also liefe der Deploy mit dem staerksten Teil des §A6-Gates ungeprueft durch. Dass `ubuntu-latest` node mitbringt, ist wahrscheinlich, aber NICHT gemessen (kein CI-Lauf von hier aus). Vorschlag: einen Schritt `node --version` vor den Gates, dann ist das Fehlen rot statt still. |
| **Pflicht-Footer lag als Literal an vier Orten, geprueft wurde nur seine Anwesenheit** | §A2/§C2 | **GESCHLOSSEN 01.10. (Yasin: "bevor die fuenfte Kopie kommt"):** `scripts/sync_footer.py` leitet den Footer aus `buildFooter()` in main.js ab, Gate prueft zeichengleich. Vorher gemessen: alle 111 Fassungen noch bitgleich, also kein Schaden, nur die Gelegenheit dazu. **Nebeneffekt:** Statisch und per JS waren nicht deckungsgleich ("Affiliate-Hinweis" ohne Sitemap-Link gegen "Affiliate" mit); jetzt beides aus derselben Quelle. Rot-Probe 3 (Quelle geaendert, Seiten nicht nachgezogen) meldet alle 111 Seiten. |
| **Rohe Lesestellen auf products.json brechen ab statt zu melden** | §D | **GESCHLOSSEN 02.10., nach acht Pruefberichten.** Die Klasse: Jede Stelle, die ein Feld ohne Typschutz liest, bricht bei einem falschen Typ mit `TypeError`/`ValueError`/`AttributeError` ab. Das Gate faellt dabei geschlossen aus (Exit 1, nichts Rotes geht live), aber **alles hinter der Abbruchstelle laeuft nicht mehr** und keine Meldung nennt die Ursache. **Der Verlauf ist die eigentliche Lehre:** Runde 12-15 haben sechs Stellen einzeln gehaertet, danach stand hier "`verify.py` ist sauber" -- und das war zweimal falsch. Runde 17 fand fuenf weitere (alle `specs`-Lesarten: `dict(specs)` und `for k, v in specs` brechen bei einem Eintrag ab, der nicht genau zwei Elemente hat). Runde 18 fand vier Felder mehr (`name`, `brand`, `claim`, `img`); die daraufhin verbreiterte Probe fand sieben weitere. Runde 19 fand elf weitere in genau den drei Feldern, die ich in den Feldlisten vergessen hatte (`platformLabel`, `gallery`, `video`) -- **und einen Fall, der schlimmer ist als ein Abbruch:** Ein einziges Produkt mit `"name": ""` liess den Lauf HAENGEN (`re.escape('')` trifft an jeder Zeichenposition, der Belegt-Scan in `audit_prosa.py` wird quadratisch), und verify rief das Script ohne `timeout` auf. Der leere Name war als Fehler erkannt, die Meldung kam nie, weil der Lauf nicht endete. **Strukturell geschlossen statt weiter geflickt:** Die Leseregeln stehen in `scripts/produktdaten.py` (`spec`, `spec_wie`, `spec_paare`, `preis_zahl`, `text`, `liste`, `formfehler`), geteilt mit `kompat.py`. Alle 15 Felder sind als Text-, Listen- oder Objektfeld deklariert, und **ein Feld, das in keiner Liste steht, ist selbst ein Befund** -- sonst fehlt beim naechsten neuen Feld wieder eines, genau wie dreimal zuvor. `audit_prosa.py` nimmt keine Namen unter drei Zeichen mehr in die Alias-Tabelle, und der Unterprozess-Aufruf in verify hat ein `timeout` samt Meldung. **Belegter Stand (Messvorschrift, nicht Behauptung):** alle deklarierten Felder x 7 falsche Typen plus 12 Sonderformen, jede ueber alle 42 Produkte — am 02.10. waren das 15 Felder und **117 Defektformen**, seit `stock` (06.10.) sind es 16 und **124**. **Nachtrag 06.10.:** Die Probe fuehrte ihre Feldliste als eigene Kopie und hat `stock` deshalb NICHT geprueft, waehrend sie weiter "117 Defektformen, keine bricht ab" meldete — dieselbe Klasse, die `produktdaten.py` fuer den Datenkern selbst schliesst. Sie liest die drei Feldlisten jetzt von dort; ein neues Feld erweitert sie von allein. Die Vorschrift liegt als `scripts/robustheitsprobe.py` IM REPO (vorher nur im Session-Scratchpad, also nach der Session nicht nachfahrbar -- Hinweis aus Runde 20). Ergebnis: **0 Abbrueche, 0 Haenger, 0 stumm gruen, unveraendert exit 0.** Nicht in CI: ein Durchlauf startet verify.py 117 Mal. Was diese Matrix nicht enthaelt, ist nicht geprueft. **Offen bleibt `gen_brand_sections.py`:** Es bricht bei einem Spec-Wert als Liste mit Traceback ab. verify MELDET diesen Abbruch inzwischen als Fehler ("Generator-Abgleich abgebrochen (TypeError: ...) -- damit sind der Zeichenvergleich ALLER generierten Seiten, das Verwaisten-Gate und die Zaehlung der handgepflegten Seiten in diesem Lauf NICHT gelaufen"), stirbt also nicht mit. Eigenes Paket: einmal durch dieses eine Script. |
| **5 Titles ueber dem §B1-Band, kein Gate** | §B1 | **OFFEN, Befund 02.10. (achter/neunter B5-Pruefbericht).** §B1 nennt Title bis 62 Zeichen ohne Marken-Suffix. Gemessen liegen **5 Seiten darueber**, **keine unter Freeze**, und `verify.py` hat keine Laengenpruefung fuer Titles: `produkte/ozkak-trigger-l1r1` 75, `produkte/toaluea-trigger-joystick` 74, `blog/cloud-gaming-smartphone` 73, `produkte/ozkak-trigger-set` 67, `produkte/risoka-trigger` 63. Vier davon sind generierte Datenblaetter, die Korrektur liegt also in `gen_pages.py`. Meine eigene Preisfrage-Seite vom 01.10. lag mit 63 einen Zeichen darueber und ist in `gen_preisfrage.py` auf 50 korrigiert. *Messhinweis:* Meine erste Zaehlung nannte 9 Seiten mit 63 bis 79 Zeichen. Sie war am rohen HTML gemessen, wo `&` als `&amp;` steht, also je 4 Zeichen zu lang; alle Datenblatt-Titles enden auf "Kurzcheck & Preis". Richtig gemessen wird entity-aufgeloest. **Gehoert als EIN Paket mit den 14 zu langen Descriptions und der Em-Dash-Altlast**, weil alle drei denselben Pass brauchen; bei den generierten Seiten liegt die Korrektur im Generator, nicht im HTML. |
| **14 Descriptions ueber dem §B1-Band, kein Gate** | §B1 | **OFFEN, Befund 01.10. (Nebenprodukt des B5-Pruefberichts).** §B1 nennt 70 bis 165 Zeichen. Gemessen ueber alle 111 Seiten mit Description liegen **14 darueber** (167 bis 193), und `verify.py` hat dafuer keine Laengenpruefung — der Befund fiel nur auf, weil der Pruefer meine eigene B5-Description mit 247 Zeichen als laengste der Site erwischte (korrigiert auf 160). **Davon 11 frei, 3 unter Freeze** (`controller/universal/gamesir-g8-galileo-review`, `controller/ios`, `controller/android`). Laengste der 11 freien: `vergleich/kishi-ultra-vs-g8-plus` 193, `controller/ios/backbone-one-2-review` 187, `black-friday` 181; die insgesamt zweitlaengste Seite der Site ist `gamesir-g8-galileo-review` mit 190 und liegt unter Freeze. **Zur Abgrenzung:** Vier weitere Seiten liegen UNTER 70 Zeichen (impressum 37, kontakt 35, datenschutz 48, redaktion 52). §B1 bindet das Band an kommerzielle Seiten, diese vier sind keine; sie gehoeren nicht in die Altlast, sollen aber bei der Gate-Formulierung bewusst ausgenommen werden statt zufaellig durchzufallen. **Warum nicht sofort gegatet:** Mit 14 Verstoessen im Bestand laesst sich das Gate nicht scharf stellen, und 3 davon darf ich bis zur Freeze-Aufhebung nicht anfassen. Genau die Lage der Em-Dash-Altlast. Gehoert deshalb als EIN Paket nach Lauf 8: Descriptions kuerzen, Em-Dashes aus den Metas, Laengen-Gate und Em-Dash-Invariante im selben Commit. |
| **B5 umgesetzt: Problem-Content ausgebaut** | §B1/§B | **ERLEDIGT 02.10. (gebaut 01.-02.10., Pruefläufe bis zum 02.10.):** `/blog/controller-verbindet-nicht/` von 803 auf 1232 Woerter (gezaehlt nach der Regel in `scripts/lesezeit.py`: `<main>` ohne Skript/Stil/Breadcrumb, `\w+`), drei neue Abschnitte fuer die Faelle, die der Leser als dasselbe Problem erlebt, die aber eine andere Ursache haben: gekoppelt und das Spiel reagiert trotzdem nicht (HID statt Kopplung), Verbindung bricht nach Minuten ab, Controller laedt angeblich nicht (11 der 28 Controller sind kabelgebunden und haben keinen Akku). Erweitert statt drei neue Seiten gebaut, weil "verbindet nicht", "wird nicht erkannt" und "trennt sich" fast synonym sind und sich kannibalisiert haetten (§B1). **Befund zur Massnahme selbst:** Ihre Begruendung war "solche Seiten haben schon Impressionen" — das stimmt nicht mehr. Die 47-56 Impressionen stammen aus Juli/August, in den Lauf-7-Zahlen taucht die Seite unter den Seiten gar nicht auf und keine Problem-Anfrage steht in der Query-Liste. Umgesetzt auf dem eigenen Wert der Massnahme, nicht auf der alten Praemisse. Gate: die Kabelquote wird aus products.json nachgerechnet, in beiden Anspruchsrichtungen. **Offengelegte Annahme:** "kabelgebunden" wird mit "kein Akku" gleichgesetzt, obwohl products.json kein Akkufeld fuehrt (1 der 42 Produkte hat eines, also 1 der 28 Controller). Heute traegt das, weil jedes kabelgebundene Modell seinen Strom aus dem Handy zieht. Ein kabelgebundenes Modell MIT Akku wuerde das Gate die falsche Zahl erzwingen lassen; dieser Fall wird jetzt gemeldet (verify prueft, ob eine als kabelgebunden gefuehrte Seite eine Akkulaufzeit nennt). |
| **Lesezeit stand an drei Orten getippt** | §A1 | **GESCHLOSSEN 01.10.: Nebenbefund aus B5, und der groessere von beiden.** Die Lesezeit stand in der Byline des Artikels, in seiner Karte auf `/blog/` und bei drei Artikeln zusaetzlich auf der Startseite — nie nachgerechnet. **17 von 19 Seiten waren falsch**, meist zu hoch, einmal 8 Minuten fuer einen 5-Minuten-Text; `/blog/trigger-erlaubt-pubg/` hatte drei verschiedene Werte gleichzeitig (3 auf der Startseite, 5 in der eigenen Byline, 4 in Wahrheit). 12 Seiten nannten in Byline und Karte eintraechtig dasselbe Falsche, ein Gate, das nur Kopien vergleicht, haette nichts gefunden. Jetzt eine Regel in `scripts/lesezeit.py` (`<main>` ohne Skript/Stil/Breadcrumb, 200 Woerter je Minute), benutzt von `gen_preisfrage.py` zum Bauen, `sync_lesezeit.py` zum Nachziehen und `verify.py` zum Pruefen. Drei Proben rot, darunter die eigentliche: 600 Woerter in den Artikel geschoben, ohne eine Zahl anzufassen — rot an beiden Orten. |
| **Zwei Meta-Freeze-Texte im Brain, der strengere veraltet** | Doku | **GESCHLOSSEN 01.10.:** STATUS trug noch "keine Title/Description-Aenderungen an Seiten mit Impressionen", waehrend LOOP-STATE seit dem 15.08. die differenzierte Fassung fuehrt (gesperrt sind nur die 10 Impressions-Traeger). Bei B5 haette der veraltete Text mich dazu gebracht, eine erlaubte und sachlich noetige Description-Korrektur zurueckzunehmen. Leitplanke steht jetzt an einem Ort, STATUS verweist nur. |
| **B3 umgesetzt: ein Handlungsaufruf pro Seite** | §B3 | **ERLEDIGT 01.10.:** Die naheliegende Messung war die falsche — alle Buttons gezaehlt ergibt 85 fuer eine Listenseite und beschreibt nichts; Kartenbuttons gehoeren zum Eintrag. Gezaehlt werden verschiedene primaere ZIELE ausserhalb von Karten. **Echte Befunde:** ein Startseiten-Button mit der Beschriftung "Passenden Controller finden" und dem Ziel `/produkte/` (Etikettenschwindel, schlimmer als Redundanz), und drei Zubehoer-Artikel mit je zwei primaeren Aufrufen, waehrend 16 von 19 genau einen hatten. Die fuenf Vergleichsseiten waren bereits korrekt gewichtet, nachgeprueft inklusive der Frage, ob der primaere Button auf das empfohlene Produkt zeigt. **Eigener Fehler nebenbei gefunden:** Meine 404-Seite von heute behauptete "In vier Fragen zur Empfehlung" — der Finder fragt drei Dinge ab, jede Stelle im Repo, die "3 Fragen" oder "drei Fragen" zusagt, wird gegen `answers` in finder.js geprueft (die ANZAHL stand hier als 26 und ist nicht reproduzierbar: drei Messungen ergaben 26, 27 und 28, je nach Dateimenge und Textbildung -- eine getippte Zahl ohne angegebene Messvorschrift ist genau der Fehler, den P-13 verbietet, deshalb steht hier keine). Gate: eine Seite fuehrt an genau ein Ziel. |
| **B4 umgesetzt: Preisfrage-Seite, selbstaktualisierend** | §A1/§B | **ERLEDIGT 01.10.:** `/blog/was-kostet-ein-handy-controller/` aus `scripts/gen_preisfrage.py` — keine Zahl im Quelltext, alles gerechnet (Spanne, Median, Baender, Merkmalsgrenzen, Zubehoer, sogar die Lesezeit). **Kernbefund:** Der bestbewertete Controller ist der guenstigste (30 €, 4,6 aus 2.188); das 190-€-Modell liegt bei 4,4. Hall-Effect ab 30 €, kabellos ueber die ganze Spanne — eine echte Preisgrenze ist nur die Tablet-Breite ab 63 €. Fuer eine Affiliate-Seite die unangenehmste Auskunft, und genau Sheridans Punkt. Keyword-Abgrenzung dokumentiert. **Nebenbefund:** Die neue Seite war beim ersten Lauf dreifach rot (Sitemap, Pflichtangaben, kein interner Link) — die Gates haben genau das gefangen, was man bei neuem Content vergisst. |
| **B1 umgesetzt: Kompatibilitaets-Antwort auf jeder Produktseite** | §A1/§B | **ERLEDIGT 01.10.:** Massnahme 1 der Buecher-Synthese (Jaeckel, Sheridan): die Frage, die Amazon offenlaesst. Abgeleitet aus `worksOn` und `Verb.` statt getextet — 42 handgepflegte Bloecke waeren genau die Sorte Text, die diese Session reihenweise veraltet vorgefunden hat. Auf 33 von 42 Seiten; neun Zubehoerteile bleiben ohne, weil sie keine Massangabe fuehren und "passt an alle Smartphones" unbelegt waere. **Befund dabei:** Der Backbone One PS ist ein Lightning-Geraet und passt NICHT an iPhone 15+ — die Umkehrung des Normalfalls, bisher nur im Fliesstext. Sechs Controller bekamen ihr fehlendes `Verb.` aus der eigenen Review-Seite, wo es laengst stand. |
| **robots.txt wurde nur auf Existenz geprueft** | §B | **GESCHLOSSEN 01.10.: Ein versehentliches "Disallow: /" haette die komplette Domain aus dem Index genommen, alle vier Gates waeren gruen geblieben. Geprueft werden jetzt: kein Disallow-Slash fuer "User-agent: *", die Sitemap-Zeile zeigt auf unsere Sitemap, keine Sitemap-URL ist gesperrt.** |
| **Sitemap-Rueckrichtung war nur eine Warnung** | §B | **GESCHLOSSEN 01.10.: Jetzt err statt warn. Vor der Verschaerfung gemessen: 0 Seiten betroffen.** |
| **longtail.json wurde nur als Rohtext gelesen** | §A1 | **GESCHLOSSEN 01.10.: Leere Pflichtfelder, doppelte Slugs, doppelte Keywords und Slug-Kollisionen mit products.json haette keins der Gates gemerkt — products.json hat diese Pruefungen seit Langem.** |
| **platform und type waren nur auf Nicht-Leer geprueft** | §A1 | **GESCHLOSSEN 01.10.: Beide steuern im Browser Filterleiste und Label; ein Wert ausserhalb von PLAT_ORDER erzeugt gar keinen Filter-Chip. Neue Regel: platformLabel ist genau das Label zu platform. **Befund dabei:** viture-8bitdo trug platform "universal" und label "Android" — meine halbe Korrektur aus Runde 16. Auf "android" angeglichen, wie seine zwei Geschwister mit identischem worksOn. Meine damalige Annahme war ausserdem falsch: worksOn "universal" heisst nicht "laeuft auf iPhone", sondern ist Kategoriezugehoerigkeit — alle 14 Zubehoerteile tragen sie.** |
| **Verwaiste Seiten wurden nur gegen die Generatoren geprueft, nicht gegen die Verlinkung** | §B | **GESCHLOSSEN 01.10.: **Befund:** produkte/gamesir-g4s/ war indexierbar, in der Sitemap und von keiner Seite verlinkt; die neun anderen Longtail-Datenblaetter haengen alle an einem Marken-Hub. Im GameSir-Hub ergaenzt. Beinahe-Fehler: Die erste Messung meldete 19 Waisen, weil sie nur das nav-Array aus main.js las und nicht den Footer.** |
| **video.url, video.poster und video.duration standen nie gegen products.json** | §A1 | **GESCHLOSSEN 01.10.: duration kam in keinem der vier Gates vor, wird aber sichtbar als "Laenge N Min." ausgespielt.** |
| **Es gab keine eigene 404-Seite** | §A2/§B | **GESCHLOSSEN 01.10.: GitHub lieferte seine generische. Jetzt eine eigene mit statischer Navigation, Pflicht-Footer, noindex und vier Einstiegskacheln. verify.py, sync_header.py und bump_asset_version.py nehmen sie mit — sonst waere sie die einzige ausgelieferte HTML ohne Gate gewesen. Das canonical-Gate gilt jetzt fuer indexierbare Seiten: Eine 404 hat keine eigene URL.** |
| **Das `<`-Gate war eine Freigabeliste und versagte in beide Richtungen** | §A2 | **GESCHLOSSEN 01.10.:** Genau die Bauart, die der eigene Pattern-Katalog verbietet — am selben Tag gebaut, an dem die Warnung entstand. Durchgelassen: `<b 200 Gramm`, `<a 20 Millimeter` und ein Tag ohne schliessendes `>` (Parser frisst ~140 Zeichen, alle Gates gruen). Falsch gemeldet: 21 gueltige Elemente (`<abbr>`, `<mark>`, `<clipPath>`) mit einer Anweisung, die das Markup zerstoert haette. Ersetzt durch eine STRUKTURELLE Regel ohne Liste: zwischen tag-eroeffnendem `<` und dem naechsten `<` muss ein `>` stehen. 0 Bestandsbefunde, 10/10 Gegenprobe. |
| **Audit und Schreiber, dritter Riss an einem Tag** | §A1 | **GESCHLOSSEN 01.10.:** Gemeinsames Muster seit Runde 16, aber verschiedene VERGLEICHSREGEL: Das Audit strich Tags vor dem Vergleich weg, der Schreiber ersetzt den ganzen Bereich. Ein `<strong>` im Spec-Chip war unsichtbar und wurde vom naechsten Sync geloescht. Jetzt roher Vergleich. |
| **„Listenfest" erreichte 3 von 6 Stellen** | §A4 | **GESCHLOSSEN 01.10.:** Ueber `"@type": ["Product"]` liessen sich GSC-Invariante, ItemList-Zaehler und Schema-Preispruefung abschalten; der Helfer stand ausserdem erst ab Zeile 660 und war davor unerreichbar. |
| **Eine Vorbedingung, die der Prueffling selbst stellt** | §A5/§A4 | **GESCHLOSSEN 01.10.:** Das og-Gate begann mit „hat die Seite ein Product-Schema?". Schema entfernen oder `@type` auf `Thing` setzen schaltete die komplette Bildpruefung ab — alle vier Bilder fremd, verify gruen. Vorbedingung haengt jetzt an Pfad/`detail`, und eine Produktseite OHNE Product-Schema ist selbst ein Befund. |
| **Verwaiste Detailseiten hatten kein Gate** | §A1 | **GESCHLOSSEN 01.10.:** Die Liste wurde seit Langem berechnet und nie benutzt. Beim Einbau meldete sie prompt alle 10 Longtail-Seiten falsch — sie werden von `gen_longtail.py` gebaut, meine Bekannt-Menge kannte nur products.json. Korrigiert und an einer echten Waise rot bewiesen. |
| **Das og:image-Gate liess sich mit einem Leerzeichen abschalten** | §A5 | **GESCHLOSSEN 01.10.:** `if '"@type": "Product"' not in _h` — ein Leerzeichen mehr (`"@type" : "Product"`) und das Gate war still. Damit stand der Ursprungsbefund wieder offen: fremdes Bild als og:image, twitter:image UND sichtbares Foto, alle vier Gates gruen. 15 Zeilen darueber parst das Schwestergate korrekt. Jetzt wird geparst. |
| **Identitaetspruefung deckte 41 von 42 Seiten ab** | §A5 | **GESCHLOSSEN 01.10.:** `_name_passt()` stand hinter `if not _bilder: continue`. Ein Product-Schema OHNE image-Feld konnte beliebig behaupten, ein anderes Produkt zu sein — genau eine Seite im Repo hat so eins, und genau deshalb fiel es nicht auf. Dazu neu: `offers.url` traegt eine ASIN, die niemand pruefte, waehrend fuer `data-asin` genau das laengst geprueft wird. |
| **`CHIP_REST`-Fix verengte die Pruefung** | §A1 | **GESCHLOSSEN 01.10.:** Ohne DOTALL fand das neue Muster zwei Faelle nicht mehr, die das alte meldete: Chipinhalt auf eigener Zeile und fehlendes `</span>` (dort frass der Schreiber zusaetzlich den naechsten Chip). Jetzt `[\s\S]`, Abbruch am oeffnenden `<span`, else-Zweig fuer "Label da, Chip nicht abgrenzbar". |
| **Das Rohes-`<`-Gate war gegenueber seiner Begruendung invertiert** | §A2 | **GESCHLOSSEN 01.10.:** Es meldete `<10mm` (harmlos, der Parser behaelt den Text) und liess `<ab 20` durch (schaedlich, der Parser frisst bis zum naechsten `>`). Mit `html.parser` nachgemessen. Geprueft wird jetzt gegen die tatsaechlich verwendeten Elementnamen. |
| **Review-Seiten hingen fuer ihre Identitaet an einer Behauptung der Seite** | §A1 | **GESCHLOSSEN 01.10.:** Allein ueber `data-asin` aufgeloest. Ein zweiter, legitimer Kauf-Button machte verify rot UND liess das og-Gate still durchlaufen. verify und sync loesen jetzt gleich auf: Pfad, dann `detail` aus products.json, erst dann ASIN. Dazu listenfest gegen `"@type": ["Product"]`, das verify mit TypeError abstuerzen liess. |
| **Das Schema-Gate band an den Schema-Namen statt an die Seite** | §A5 | **GESCHLOSSEN 01.10.:** Die Korrektur aus Runde 14 loeste ueber den Namen auf; der versprochene `data-asin`-Zweig war bei allen 41 Schemas toter Code. Wer `name` UND `image` gemeinsam auf ein fremdes Produkt stellte, kam durch. Identitaet kommt jetzt aus Pfad bzw. `data-asin`, und ein Schema, das ein anderes Produkt behauptet als die Seite verkauft, wird eigens gemeldet. |
| **`CHIP_REST` verschluckte bei rohem `<` das schliessende `</span>`** | §A1/§A2 | **GESCHLOSSEN 01.10.:** Das Reparaturwerkzeug machte denselben Fehler wie ein HTML-Parser: `<10mm</span>` als ein Tag gelesen, `</span>` geloescht, alle vier Gates gruen, zweiter Lauf idempotent — der Defekt war dauerhaft. Der Chip wird jetzt an seinem EIGENEN `</span>` begrenzt; drei Defektformen durchgespielt, alle rot, Reparatur byte-identisch. Dazu neues Gate gegen rohes `<` (die Tag-Bilanz zaehlte nur `<div>`). |
| **og:image, twitter:image und das sichtbare Produktfoto waren an nichts gebunden** | §A1/§A5 | **GESCHLOSSEN 01.10.:** Der urspruengliche Bildbefund nannte beide Felder ausdruecklich, ein Gate bekam nur der Schema-Zweig. Alle drei Stellen liessen sich auf ein fremdes Produkt umstellen. Jetzt an das Produkt der Seite gebunden (nur auf Seiten mit Product-Schema, sonst drei Fehlalarme auf den Vergleichsseiten). |
| **Reparaturanweisung zeigte fuer 10 von 39 Seiten ins Leere** | §D | **GESCHLOSSEN 01.10.:** Die Meldung nannte fuer alle generierten Seiten `gen_pages.py --regen`; fuer die Longtail-Seiten gibt das "0 regeneriert" aus. Jetzt nennt jede Seite ihren eigenen Generator und ihre eigene Quelle. |
| **Neu: canonical und Video-Herkunft hatten kein Gate** | §B/§A5 | **GESCHLOSSEN 01.10.:** Ein falscher canonical nimmt eine Seite still aus dem Index (109/109 waren korrekt, geprueft hat es nichts). Video-Poster standen weder in `img` noch in `gallery` und fielen damit nicht unter die §A5-Herkunftsregel. |
| **Das Schema-Bild-Gate war eine Freigabeliste statt einer Bindung** | §A5 | **GESCHLOSSEN 30.09.:** `if _b not in _HAUPTBILDER` pruefte "irgendein Hauptbild aus dem Sortiment". Der Pruefer tauschte das ASUS-ROG-Bild ins Schema des G8 Galileo — alle drei Gates gruen, also genau der Fehler, der die ganze Bildarbeit ausgeloest hat. Dritter Auftritt des `ALLE_PREISE`-Bauplans an einem Tag. Jetzt ueber Schema-`name` + `data-asin` an das Produkt gebunden; laesst es sich nicht aufloesen, ist DAS der Fehler. Betraf 12 handgepflegte Review-Seiten ohne anderes Gate. |
| **Spec-Chip: Audit und Schreiber hatten verschiedene Reichweite** | §A1 | **GESCHLOSSEN 30.09.:** Der Schreiber greift ueber Fremdtags hinweg, das Audit endete am ersten `<`. Sichtbarer Zusatztext in einer Karte war fuer alle drei Gates unsichtbar UND wurde vom naechsten Sync-Lauf spurlos geloescht. Beide benutzen jetzt die gemeinsame Konstante `CHIP_REST` — ein Riss ist nur noch moeglich, wenn man beide Seiten zugleich aendert. |
| **Werbebanner sind eine Klasse, keine drei Bild-IDs** | §A5/§C3 | **GESCHLOSSEN 30.09.:** Nach dem Razer-Fund fand der Pruefer dieselbe Sorte beim ROG Tessen (alle drei Galeriebilder), bei GameSir und bei Backbone; 4 von 6 stichprobenartig angesehenen Nicht-Razer-Bildern waren Banner. Bei 116 Galeriebildern schliesst eine ID-Sperrliste das nicht. Gezogene Grenze: **`Product.image` fuehrt nur noch das Amazon-Hauptbild** (59 Schemas, mit Gate) — es ist die einzige Klasse, die garantiert werbefrei ist, weil Amazon weissen Hintergrund ohne Text vorschreibt. **ENTSCHIEDEN (Yasin, 30.09.): Galerien bleiben wie sie sind, Banner werden nicht einzeln geprueft.** Die Kishi-V3-Galerie, die ich deswegen entfernt hatte, ist wiederhergestellt — sonst waere ausgerechnet ein Produkt ohne Galerie. Die drei Bild-IDs sind aus der VERBOTEN-Liste raus. Was bleibt: falsche Alt-Texte sind weiter gesperrt, und `Product.image` fuehrt nur das Amazon-Hauptbild — dort liest Google DAS Produktbild, das ist eine andere Frage als die sichtbare Galerie. |
| **`platformLabel` wurde beim worksOn-Fix nicht mitgezogen** | §A1 | **GESCHLOSSEN 30.09.:** `viture-8bitdo` behielt "Universal", was ueber ALT_PLATFORM zu "fuer Android & iPhone" wird — auf derselben Seite, deren Lead "Kein iOS, kein Bluetooth" sagt. Das Feld kam in keinem der drei Pruefskripte vor; jetzt Gate gegen worksOn. |
| **Vier Regressionen aus den eigenen Runde-12-Fixes** | §A1/§D | **GESCHLOSSEN 30.09.:** (1) Audit auf `esc()` umgestellt, Schreiber vergessen — `sync_product_values.py` schrieb roh und vervielfachte den Wert bei jedem Lauf. (2) `gen_pages.py` escapte Label, nicht Wert. (3) Das Link-Preis-Gate konsumierte seinen Kontext und uebersprang dadurch Treffer: 22 statt 232 geprueften Stellen, beide Male gruen. (4) Sein Fenster reichte ueber die Blockgrenze in die naechste Tabelle. |
| **Zwei Werbebanner liefen als redaktionelle Produktfotos** (Razer-A+-Banner mit eingebrannter Werbezeile) | §A5/§C3 | **GESCHLOSSEN 30.09.:** Alt „TMR-Thumbsticks im Detail" und Label „Stick-Check" an einem Bild, das eine Person auf einem Sofa zeigt; dasselbe Bild als Review-Hero. Ersetzt durch das Amazon-Hauptbild, das als einziges garantiert werbefrei ist. **Gelernt:** Auch das zweite Galeriebild ist ein Banner — die Kishi-V3-Galerie besteht überwiegend aus A+-Marketing. Galeriebilder gehören vor dem Einsatz angesehen. **Erledigt durch Yasins Entscheidung vom 30.09.** (siehe Zeile darueber). |
| **Zwei weitere Alt-Texte beschrieben ein Bild, das es nicht gibt** | §A5 | **GESCHLOSSEN 30.09.:** Tessen-Hero „in den Händen beim Spielen" an einem freigestellten Produktfoto; `usb-c-vs-bluetooth.jpg` behauptete zwei Geräte, zeigt eines. |
| **width/height trugen die Maße früherer Bildquellen** | §A1 | **GESCHLOSSEN 30.09.:** Alle vier Amazon-Bilder mit Maßangabe waren falsch, darunter 1920x700 an einem 1500x1500-Banner und 1366x910 an einem quadratischen Foto. Maße jetzt gemessen und in `assets/data/bildmasse.json` belegt (`scripts/mess_bilder.py`), Gate prüft das Seitenverhältnis. |
| **„Bessere Sticks" widersprach der eigenen Tabelle und dem eigenen Ratgeber** | §A6 | **GESCHLOSSEN 30.09.:** Fünf Stellen, zwei davon im FAQPage-Schema. Die Vergleichstabelle nennt beide Sticks „magnetisch, driftfrei", `blog/hall-effect-vs-tmr/` sagt „Auf dem Datenblatt gewinnt TMR" — also das Gegenteil. Kein Datenabgleich findet so etwas; das bleibt Handarbeit. |
| **Ohne JavaScript hatte keine Seite eine Navigation** | §A2/§B | **GESCHLOSSEN 30.09.:** `<header id="site-header">` war auf allen 109 Seiten leer, die zehn wichtigsten internen Links existierten für nicht-JS-Crawler nicht. `scripts/sync_header.py` leitet das statische Markup aus dem `nav`-Array in main.js ab (eine Quelle), Gate prüft die Deckungsgleichheit. Gleiche Bauart wie die Footer-Lücke, eine Ebene höher. |
| **Cache-Busting galt nur für main.js** | §D | **GESCHLOSSEN 30.09.:** style.css entscheidet über die Lesbarkeit der Pflichtangaben, finder.js/hub-render.js/produkte.js rendern Preise. Alle fünf Assets tragen jetzt den Inhalts-Hash. |
| **Attribut-Ebene (meta/og/alt/title) von keinem Gate gelesen** | §A1 | **GESCHLOSSEN 30.09.:** `maskiere_tags()` warf Attributinhalte weg. Werte werden jetzt zusätzlich geprüft und als "Attributwert" ausgewiesen. |
| **Startseite warb mit "100+ Controller getestet"** neben "40+ Modelle im Sortiment" | §A5 | **GESCHLOSSEN 30.09.:** 42 Modelle, 13 ausführliche Tests; Kategorie-Kacheln von 7/9/6 auf den Hub-Bestand 24/26/26. Mit Invariante, die beide gegen products.json rechnet. |
| **Siebte Datenquelle `assets/js/*.js`** (Footer in 109 Seiten, Affiliate-Tag) | §A1/§A3/§A6 | **GESCHLOSSEN 30.09.:** Footer behauptete "nur Controller mit 4★+" gegen die eigene Schwelle 3,8 bei 11 Produkten darunter; der Affiliate-Tag `ygmedia-21` stand ungeprüft und ließ sich unbemerkt tauschen. Beides korrigiert, `assets/js/` im Audit, Tag und Schwelle als Invarianten. |
| **ItemList-Zähler waren von keinem Gate erfasst** | §A4 | **GESCHLOSSEN 30.09.:** Mein eigener VITURE-Fix ließ `numberOfItems: 25` neben 24 Einträgen stehen. `numberOfItems` wird jetzt gegen die Listenlänge geprüft. |
| **Sechste Datenquelle: `worksOn` selbst war gegen nichts geprüft** | §A1/§A5 | **GESCHLOSSEN 30.09.:** `viture-8bitdo` trug `ios`, während sein eigener claim "Kein iOS" sagt — als Karte im iPhone-Hub. Jetzt Prüfung gegen claim und specs. Runde 4 hatte `data-platform` daraus gesetzt und den falschen Wert damit nur propagiert: Synchronisieren ist nicht prüfen. |
| **Ein selbst gebauter Freibrief deckte einen Fehler vier Prüfrunden lang** | §A1 | **GESCHLOSSEN 30.09.:** `w in ALLE_PREISE` erlaubte jeden Wert, der zu irgendeinem Produkt gehört. Gestrichen; die Folge-Fehlalarme gelöst, indem Markengeschwister zum Seitenkontext zählen. |
| **X2s-Reviewseite widersprach sich seit 21.07.** (46 statt 53 €, 3,8 statt 3,9) | §A1 | **GESCHLOSSEN 30.09.:** Beide Werte korrigiert, das Pro-Argument "Günstiger Preis" bei 53 € neu gefasst. |
| **ShanWan Schwarz und Metallic tragen identisch 4,2 (826) bei verschiedenen ASINs** | §A5 | **braucht Yasin:** Kann eine Amazon-Variantenfamilie sein (geteilte Rezensionen), passt aber nicht zur weißen Variante mit 4,1 (996). Mit Screenshot gegenprüfen. |
| **Fünfte Datenquelle `data-platform`** (Live-Filter des Controller-Hubs), 5 von 8 Werten falsch | §A1 | **GESCHLOSSEN 30.09.:** Aus `worksOn` gesetzt, eigenes Gate. Der kabelgebundene Ultimate 2C erschien im iPhone-Filter — dieselbe Aussage, die zuvor aus dem Text entfernt wurde. |
| **Sternwerte wurden repoweit statt seitenbezogen geprüft** | §A1 | **GESCHLOSSEN 30.09.:** Bei zwölf belegten Sternwerten im Sortiment war ein falscher praktisch unsichtbar. Jetzt eigene Produktseite → eigenes Produkt, Vergleichsseite → die zwei verglichenen, Blogseite → das nächstgenannte. |
| **Jeder fettgesetzte Preis hebelte die Fließtext-Prüfung aus** | §A1 | **GESCHLOSSEN 30.09.:** Tags werden positionserhaltend durch Leerzeichen ersetzt statt den Bezug an `<` zu brechen. Schließt zugleich Wert-in-Liste, Nachbarzelle und durchgekoppelte Namen. |
| **Mein eigener Schwellen-Filter schaltete 101 Preisprüfungen stumm** (`und` ohne Wortgrenze traf "r-und") | §A1 | **GESCHLOSSEN 30.09.:** Wortgrenzen ergänzt, an einem echten Altwert rot bewiesen. Alle 101 Stellen waren zufällig korrekt. |
| **Zwei weitere Datenquellen ungeprüft: `gen_hubs.py` (Literale) und `data-price` (Preissortierung)** | §A1 | **GESCHLOSSEN 30.09.:** `gen_hubs.py` ins Fließtext-Audit, `data-price` als eigenes Gate. 4 von 8 Sortierwerten waren veraltet, während die sichtbaren Preise stimmten. |
| **`@graph`-Blöcke waren im Schema-Gate unsichtbar** (38 von 42 Schemas geprüft) | §A4 | **GESCHLOSSEN 30.09.:** Rekursion ergänzt; betroffen waren die vier meistbesuchten Reviews. |
| **Widerlegte Aussagen waren an je EINE Datei gebunden** | §A5/§A6 | **GESCHLOSSEN 30.09.:** VERBOTEN-Liste und Hall-Invariante repoweit und auf Abwesenheit des falschen Werts. Hat vier Befunde überleben lassen (Ultimate 2C als Bluetooth-Gamepad fürs iPhone auf sechs Seiten). |
| **`verify.py` 6c bewies nur `Datei == Generator`, nicht `Generator == products.json`** | §A1 | **GESCHLOSSEN 30.09.:** Vom Prüfer belegt (veralteter Wert in `gen_content.py` + Regen = alle Gates grün). `audit_prosa.py` liest jetzt auch die generierten Seiten, damit hängt die Kette products.json → Generator → Datei. |
| **Zweite Generator-Quelle `assets/data/longtail.json` war ungeprüft** | §A1 | **GESCHLOSSEN 30.09.:** Trug noch "Ultimate 2C Wireless" und "20 Euro"; die HTML war von Hand nachgezogen, die Quelle nicht. Korrigiert, regeneriert, und die Datei steht jetzt im Fließtext-Audit. |
| **`llms.txt` (GEO-Datei für KI-Crawler) wurde von keinem Gate gelesen** | §A1/§B | **GESCHLOSSEN 30.09.:** Drei veraltete Werte korrigiert, Datei ins Fließtext-Audit aufgenommen. |
| **HELLCOOL: Bewertungszahl von 100 auf 64 gefallen** | §A5 | **braucht Yasin:** Bewertungszahlen wachsen normalerweise. Der Wert stammt aus der Chrome-Extraktion vom 30.09. Möglich sind ein Varianten-/Listingwechsel oder von Amazon entfernte Rezensionen. Gehört zusammen mit der offenen HELLCOOL-Preisfrage (447,50 € neben 19,99/42,99/22,99) mit einem Screenshot geklärt. |
| **Preise und Bewertungen im Fließtext waren von keinem Gate erfasst** | §A1 | **GESCHLOSSEN 30.09.:** 51 Stellen in 21 Dateien korrigiert, `scripts/audit_prosa.py` prüft sie dauerhaft (an 10 echten Altwerten rot bewiesen). Mehrfach keine Zahlendifferenz, sondern ein gekipptes Urteil. |
| **§A6-Warnungen waren handgetextet und alterten in beide Richtungen** | §A6 | **GESCHLOSSEN 30.09.:** Der Warnkasten wird aus der Bewertung gerechnet. Schloss 4 fehlende Warnungen und entfernte 1 hinfällige (MGPXPRO trug "keine Kaufempfehlung" bei 4,3 Sternen). |
| **Sieben datenabgeleitete Superlative wurden von verify nicht nachgerechnet** | §A6 | **GESCHLOSSEN 30.09.:** `verify.py` Abschnitt 8 rechnet sie bei jedem Lauf neu und wird rot, wenn einer kippt. Rot/grün bewiesen. |
| Rechtstexte ohne anwaltliche Abnahme | §C4 | offen (Yasin) |
| 3 Zusatz-Domains (.de/.info/.store) waren ungenutzt | — | **GESCHLOSSEN 19.07.:** Weiterleitungen auf die .com eingerichtet (Yasin, IONOS) und verifiziert (http+https, alle 6 Pfade, Ziel korrekt). IONOS setzt 302 statt 301 — optionaler Feinschliff, unkritisch ohne Bestands-Rankings |
| GSC-Kritikmeldung Produkt-Snippets (Mail WNC-10030322, 20.07.): 10 Longtail-Datenblätter mit Product-Schema ohne offers/review/aggregateRating | §A4 | **GESCHLOSSEN 20.07. (gleicher Tag):** Product-Schema von den 10 Seiten entfernt (gen_longtail + Regeneration), verify-Invariante + §A4-Zusatz als Rückfluss. Details: 05-protokoll/2026-07-20-dev-gsc-product-schema-fix.md |

## Braucht Yasin (Entscheidungen & Handgriffe)
1. **ERLEDIGT 29.09. (Lauf 7 gefahren).** Nächstes Paket für Lauf 8 ~Mitte Oktober. Ablauf bleibt: Button "7 Tage" + Button "28 Tage" + Indexierung mit Gründe-Tabelle, kein eigener Zeitraum nötig. Neu als Standard: **immer 7-Tage- UND 28-Tage-Fenster** (die Wochensicht allein hat in Lauf 6 das stärkste Cluster verschleiert). Weiterhin offen: die **Gründe-Tabelle** der Indexierung (fehlt zum 4. Mal, jetzt wirklich nötig — die indexierten Seiten sind erstmals rückläufig). Alte Anforderung: Diesmal wichtig: (a) Leistung als SAUBERES 7-Tage-Fenster (nicht 3 Monate) + einmal 28 Tage zum Vergleich, (b) Indexierungs-Bericht MIT der Gründe-Tabelle unten (fehlte am 07.08.), (c) im Seiten-Tab einmal nach "vergleich" und "kishi-ultra" filtern (Screenshot), damit wir die neuen Seiten sehen. Kernfrage des Laufs: Erholt sich die Sichtbarkeit nach dem 25.07.-Einbruch?
2. **ERLEDIGT 20.12. — beide Keyvisuals sind gebaut, du musst nichts mehr liefern.** Mit deinen eigenen Prompts in ChatGPT erzeugt, nachdem das Bildkontingent wieder offen war: (a) `geschenke-fuer-mobile-gamer` ersetzt den 1,3-KB-Platzhalter, (b) `black-friday` hatte vorher gar kein Bild. Dazu kam ungeplant (c) `was-kostet-ein-handy-controller`, die ebenfalls kein Bild hatte und Ziel des Preis-Pins ist. Alle drei 1600x900 JPG, og:image und twitter:image zeigen jetzt auf das eigene Bild statt auf og-default.jpg.
3. **Termin 27.-30.11. (Black-Friday-Wochenende):** Amazon-Screenshots der echten Preise unserer Top-Modelle → ich pflege die Deal-Sektion auf /black-friday/ live.
4. **ERLEDIGT 06.10. (deine Entscheidung): Die sechs nicht kaufbaren Produkte bleiben im Sortiment** — „lass die kommen bestimmt wieder auf lager dann". Das trägt, weil die Seiten die Lage jetzt selbst sagen: Badge, Kaufleiste und `offers.availability` kommen aus `stock` und werden von Gates gehalten. **Offen bleibt davon nur die ASIN-Frage beim Backbone Pro:** Unser Affiliate-Link zeigt auf B0DQM23MLZ, und Amazon leitet von dort auf **B0GN92GV2Z** um. Solange das Produkt nicht lieferbar ist, kostet das nichts; sobald es zurückkommt, sollte die ASIN im Datenkern stimmen, sonst zählt ein Kauf womöglich nicht auf unser PartnerNet-Konto. Beim nächsten Vollabgleich (Anfang November) prüfe ich das mit und melde mich, wenn die Umleitung bestehen bleibt. Alter Stand (zur Nachvollziehbarkeit): `backbone-pro` · `gamesir-x3-pro` · `hellcool-controller` · `toaluea-trigger-joystick` → „Derzeit nicht verfügbar" · `turtle-beach-atom` → nur gebraucht (10,55 €) · `shanwan-metallic` → nur Drittanbieter. Beleg: `03-research/raw/amazon/2026-10-06-vollabgleich-42.md` Die Seiten sagen die Wahrheit, aber die Frage „drin lassen oder raus" ist deine: `backbone-pro` (nicht verfügbar **und** die ASIN leitet auf B0GN92GV2Z um — unser Affiliate-Link zeigt ins Leere) · `gamesir-x3-pro` · `hellcool-controller` · `toaluea-trigger-joystick` · `turtle-beach-atom` (nur gebraucht, 10,55 €) · `shanwan-metallic` (nur Drittanbieter, keine Buybox). Beim Backbone Pro hängt zusätzlich eine Black-Friday-Schwelle und mehrere Premium-Empfehlungen daran.
5. **ERLEDIGT 20.12. (deine Entscheidung): Pins bleiben immer deutsch.** „Bitte weiterhin auf weitere Pins machen, immer auf Deutsch“. Kein englischer Strang. Deckt sich mit der Begründung: Links zeigen auf amazon.de, die Zielseiten sind deutsch.
6. **ERLEDIGT 20.12. — Pinterest-Tag ist eingebaut, hinter der Einwilligung.** Anzeigenkonto 549771126677, **Tag-ID 2613130703481**. Das Pixel laedt nur nach aktiver Zustimmung, gemeinsam mit GTM ueber eine einzige Stelle (`loadTracking`). Pinterests mitgelieferter Baustein wurde um zwei Teile gekuerzt: `{em: '<user_email_address>'}` (Enhanced Match, uebertraegt E-Mail-Adressen) und den `<noscript>`-Zaehlpixel, der ohne JavaScript und damit ohne Einwilligung feuern wuerde. Banner-Text deckt jetzt Statistik UND Marketing ab, Datenschutzerklaerung Abschnitt 7 entsprechend ergaenzt. **Neu dabei und eigentlich ueberfaellig: ein echter Widerruf.** Fusszeilen-Link „Cookie-Einstellungen“ holt das Banner zurueck, loescht bei Ablehnung die gesetzten `_ga`- und `_pin`-Cookies und laedt neu, damit bereits geladene Dienste nicht weiterlaufen. **Zusaetzlich raeumt `initConsent()` bei JEDEM Seitenaufruf mit `declined` erneut** -- das ist die Massnahme, die den Widerruf robust macht: Ein Pruefer hat gemessen, dass GA4 seine Sitzungskennung beim Entladen schreibt, also nach dem Raeumen, und der Rueckstand 400 Tage liegen bleibt. Lokal nicht nachstellbar, deshalb nicht weggewogen, sondern gegenstandslos gemacht. Geraeumt wird ueber eine **Positivliste** (`CONSENT_KEEP_COOKIES`, heute leer): beim Widerruf faellt alles ausser dem, was dort ausdruecklich steht. Grund: Welche Cookies entstehen, entscheidet der GTM-Container, der in einer Weboberflaeche bearbeitet wird, ohne eine Zeile in diesem Repo. Eine Namensliste waere dort lautlos veraltet und haette die Zusage auf der Rechtsseite mit veralten lassen. Vorher versprachen Banner und Datenschutzseite „jederzeit widerrufen“, der einzige Weg dahin war aber, die Browserdaten zu loeschen (Art. 7 Abs. 3 DSGVO). **Offen und nur mit Yasins Blick zu klaeren:** Im Pinterest-Konto ist „Automatisches Enhanced Match“ standardmaessig AN (E-Mail, Telefon, externe ID, Name, Anschrift, Geschlecht, Geburtsdatum). Zweimal abgeschaltet, beide Male stand es beim naechsten Oeffnen wieder an: Der Einrichtungsdialog setzt auf Standard zurueck, solange Pinterest das Tag nicht als installiert fuehrt. Deshalb behauptet die Datenschutzseite dazu NICHTS mehr, sondern nur noch das Beweisbare (unser Code uebertraegt keine Nutzerfelder). **Stand 21.12.:** Das Tag ist live und hat auf der echten Domain gefeuert (`pintrk` 3.0, GTM geladen, Cookies gesetzt, nach Widerruf alles weg). Pinterest fuehrt es in der Oberflaeche aber weiterhin als nicht installiert, die Erkennung braucht offenbar laenger als einen Seitenaufruf. Solange das so ist, bleibt der Einrichtungsdialog der einzige Zugang zu Enhanced Match, und der setzt zurueck. **Zu tun, sobald Pinterest das Tag erkennt:** Einstellung oeffnen, abschalten, neu laden, nachsehen ob sie haelt. Erst dann darf die Datenschutzerklaerung dazu etwas behaupten. Praktisch ist heute nichts zu ernten: Die Seite hat kein einziges Formular, das einzige Eingabefeld ist die Suche.
7. **ERLEDIGT 20.12. (deine Entscheidung): KI-Kennzeichnung ist gesetzt.** „Ja, sind KI-generiert, zieh die Kennzeichnung nach“. „Als KI-modifiziert markieren“ steht jetzt auf allen zwölf Pins, Label pro Pin nachgesehen. Die Unter-Checkbox „KI-generierte Person oder Stimme“ bleibt aus. Der Schalter sitzt auch im Bearbeiten-Dialog veröffentlichter Pins: Drei-Punkte-Menü, „Pin bearbeiten“; die URL /pin/<id>/edit/ funktioniert nicht.
8. **NEU 20.12. — KI-Kennzeichnung auf der Website selbst** (seit 22.12. nur noch für den älteren Bestand offen: 12 Motive auf 12 Seiten, elf Artikelköpfe und Black Friday; neue Fotos sind im Bild beschriftet, §A7): Auf Pinterest tragen jetzt alle Pins „KI-modifiziert“. Auf der Website steht an den Keyvisuals nichts, und das gilt nicht nur für die drei neuen, sondern für alle. Ob das reicht, ist eine Rechtsfrage (§C) und deine Entscheidung, nicht meine. Ich habe von mir aus nichts ergänzt, weil eine Kennzeichnung an jedem Artikelbild auch ein sichtbarer Eingriff ins Seitenbild wäre. Sag mir, ob ein knapper Hinweis rein soll, zum Beispiel eine Zeile in der Bildunterschrift oder ein Satz im Impressum, dann baue ich es.
9. **Dauerhinweis:** Chrome offen lassen genügt — Bild-/Video-/Daten-Beschaffung läuft autonom (P-9/P-10).
(Erledigt & ausgetragen 27.07.: **6 Indexierungs-Anträge von Yasin gestellt 27.07.** (Kontrolle = gsc-loop Lauf 3 Punkt 3) · Autoren-Paket 19.07. (Foto-Tausch jederzeit möglich: autor.jpg in Downloads) · Rich-Results-Test 19.07. · alle Key-Visuals 19.07. — Prompt-Muster für künftige Artikel: Motiv + "auf dunkler navy-blauer Fläche, blaues Akzentlicht, Produktfotografie, 16:9", Download slug-benannt.)

## Später-Merkposten
- **Em-Dash-Altlast** (22.09. quantifiziert): 0 von 42 products.json-Claims (beim B2-Pass am 30.09. mit erledigt) und 111 von 127 HTML-Seiten enthalten Em-Dashes, überwiegend in Titles/Descriptions aus der Zeit vor der Regel. Wegen Meta-Freeze nicht angefasst; nach Freeze-Ende als kleiner Pass (Claims zuerst, sie schlagen über die Karten sitewide durch). **Offen dabei:** Ein Gate gegen NEUE Em-Dashes fehlt — solange der Bestand rot wäre, lässt sich keins scharf stellen. Sobald der Pass läuft, gehört die Invariante mit in denselben Commit.
- **Kontextuelle Links auf GEN-Seiten unmöglich:** gen_pages.py escaped alle Texte (`esc()`), HTML in desc/faqs geht nicht. Falls je gebraucht: Generator-Änderung als eigenes Paket, nie Hand-Edits an generierten Seiten.
- **Video-Indexierung (GSC meldet 8/0):** bewusst kein VideoObject-Schema in v1 (uploadDate nicht belegbar, §A5) — nur angehen, falls ehrlich belegbare Felder verfügbar werden.
- **offers-Feld in 6 Review-Schemas nachrüsten** (razer-kishi-v3-pro, backbone-pro, backbone-one-ps, gamesir-x3-pro, turtle-beach-atom, asus-rog-tessen): Diese älteren Reviews tragen kein `offers` im Product-Schema, damit fehlt das Preis-Snippet in den Suchergebnissen. Kein Verstoß (review + aggregateRating vorhanden), aber verschenkte Sichtbarkeit. Preise sind seit 21.07. alle belegt.
- **Microsoft Clarity** (Heatmaps) via GTM nachrüsten — kein Code-Deploy nötig, erst wenn genug Traffic für auswertbare Daten da ist.
- **3 freie AnswerThePublic-Anfragen** ungenutzt — aufheben für gezielte Keyword-Vertiefung (z. B. vor Blog-Neuartikeln).
- ~~Pinterest-Mini-Test (Q4)~~ **erledigt 20.12.**, Konto steht und ist bestückt · TikTok/Shorts-Unboxings · Scheduled-Loop-Automatisierung (nach 2–3 manuellen Läufen je Loop).

---

## Verlauf (chronologisch, neueste zuletzt — Kompakt; Details je Schritt in `05-protokoll/`)

1. **Kompakt-Archiv Juni–10.07.** Site-Aufbau in 5 Phasen (Keywords → Architektur → 57 Seiten → QA), Deployment auf GitHub Pages + IONOS-DNS, GTM/GA4 über Consent Mode v2 live (Lehre: Container VERÖFFENTLICHEN, nicht nur speichern), Search Console Domain-Property + Sitemap, Produkt-Review-Workflow per Screenshots (13 Reviews + Karten aktualisiert, iPega/Mocute entfernt), Shop-Umbau (/produkte/ mit Filtern, products.json 40 Produkte, Hubs dynamisch), Blog konsolidiert (13 Artikel, /ratgeber/ aufgelöst), Cookie-Banner, Finder interaktiv, SEO-Paket (OG sitewide, Product-Schema 13 Reviews, 5er-Skala-Fix).
2. **11.07. Tiefen-Optimierung (Fable 5), deployed.** GEO-Pre-Rendering der Hubs + /produkte/ (statische Karten, SEO-Editorial, FAQs, ItemList), 27 generierte Produkt-Detailseiten (alle 40 Produkte haben "Mehr erfahren"), Tracking-Fix (dataLayer.push + Delegation), products.json bereinigt (Preise, Slugs, Marken), 14 tote Buttons repariert, \x02-Korruption in 13 Reviews gefixt, BreadcrumbList auf 48 Seiten, Organization-Schema, llms.txt, Sitemap 87, Titles/Descriptions auf 21 Seiten, Startseiten-Fotostrip. Alles Playwright-verifiziert.
3. **18.07. GSC-Auswertung + Sichtbarkeits-Plan.** Erste 7 Klicks analysiert (alle via Blog), Plan A–H aufgestellt, Block E freigegeben (Yasin), Pinterest/Unboxing als Später-Merkposten, Alt-Texte + Mehrbild als Block H notiert.
4. **18.07. Brain gebaut.** Zwei Live-Befunde bei der Repo-Inspektion gefunden und behoben: /ratgeber/-Duplikat (Deploy-Prozess-Fehler: Gelöschtes wurde auf GitHub nie entfernt) + fehlendes .nojekyll. verify.py fand beim Erstlauf zwei weitere Zombie-Seiten (marken/ipega, marken/mocute — gleiche Deploy-Fehlerklasse wie ratgeber, beschlossener Zustand vom 08.07. wiederhergestellt). brain/-Struktur nach USELY/YOU-Muster aufgesetzt (Framework v1.0, Constitution v1.0, Patterns v1.0, 4 Loops + LOOP-STATE, Spec Block A+B, Keyword-Destillat), Generator-Scripts nach scripts/ überführt (repo-relative Pfade), verify.py als maschinelles Gate gebaut, CLAUDE.md, GitHub-Actions-Deploy (Option A: brain/ bleibt privat). Altes Root-STATUS.md hierher migriert und entfernt.

5. **18.07. Block A umgesetzt (diese Session, Deploy ausstehend).** Spec A+B von Yasin freigegeben (nur A in dieser Session). Baseline-Reparatur vorweg: /ratgeber/-Zombie (3. Rückkehr via Bulk-Upload-Commit "1.1") gelöscht + nie committetes .nojekyll angelegt → verify GRÜN. Dann: A1 Finder-Seite auf "controller finden" (Title/H1/Description, statischer SEO-Block mit 5 internen Links, 3 FAQs mit FAQPage-Schema, 7 CTA-Anker sitewide umgestellt) · A2 die drei klickenden Artikel verstärkt (Titles ≤62 Zeichen, je +3 FAQs, PUBG-Faktenfehler korrigiert, hall-effect auf P-5-Standard gehoben inkl. Article-Schema) · A3 alle 13 Blog-Artikel auf ≥3 kontextuelle Geld-Links gebracht (7 nachgerüstet, Finder-CTAs vereinheitlicht) · A4 Alt-Text-Pass (67 Bilder: 45 Produktbild-Alts auf Formel Name+Merkmal+Kontext, Formel auch in gen_pages.py verankert; End-Audit 0 Verstöße). Nebenbefunde in Befund-Tabelle + LOOP-STATE (12 Preisdivergenzen → preis-loop, CoD-FAQ-Widerspruch → content-loop). verify.py GRÜN. Details: `05-protokoll/2026-07-18-content-block-a.md`.

6. **18.07. abends: Vollautonomie + Namenskorrektur + Leak-Fix (diese Session).** Yasins Entscheidung: Claude Code committet/pusht künftig selbst, verify.py ersetzt als hartes Gate das Deploy-Menschen-Gate (CLAUDE.md, Constitution v1.1 Teil D, Framework v1.1, deploy-loop, settings.json umgestellt). Namenskorrektur projektweit: Projektinhaber heißt Yasin (bisheriger Name war Transkriptionsfehler). Dabei KRITISCHEN Befund gefunden und behoben: brain/ war live öffentlich (Pages Legacy-Modus, Actions-Workflow existierte entgegen Doku nie) — deploy.yml erstellt, Pages per API auf "GitHub Actions" umgestellt, Root-STATUS-Zombie gelöscht, erster autonomer Push. Details: `05-protokoll/2026-07-18-system-vollautonomie.md`.

7. **18.07. spät: Erster voll autonomer Arbeitslauf — Loop-Fixes + Block B (deployed).** Ohne Rückfragen umgesetzt und gepusht: (a) CoD/PUBG-FAQ in iOS- und Android-Hub faktisch korrigiert (Schema + Text + gen_hubs.py synchron; gen_hubs ist NICHT idempotent, deshalb Hand-Sync). (b) 12 Preisdivergenzen auf products.json-Werte gesynct. (c) Block B komplett: 10 Longtail-Datenblätter (P-6) via neuem gen_longtail.py aus longtail.json — ehrliche Verfügbarkeits-Hinweise, Specs als Herstellerangaben gekennzeichnet, KEINE erfundenen Preise/Ratings, je 3 kaufbare Alternativen als Konversionspfad, Sitemap 97 URLs, Keyword-Vergabe dokumentiert. verify GRÜN (98 Seiten, 204 Schemas). Details: `05-protokoll/2026-07-18-content-block-b.md`.

8. **18.07. spät: content-loop Lauf 1 — alle 8 Kurz-Artikel auf P-5 (deployed).** Autonomer Batch auf Yasins Anweisung: usb-c-vs-bluetooth, mobile-gaming-setup, trigger-erlaubt-pubg, was-ist-ein-smartphone-controller, finger-sleeves-sinnvoll, handy-kuehler-sinnvoll, huellen-kompatibilitaet je komplett ausgebaut (Article+FAQPage-Schema, Byline, 4-5 Prosa-Sektionen, 4 FAQs, Related, Finder-CTA), hall-effect nur Prosa-Ergänzung (rankt bereits, A2-Ausbau blieb unangetastet). Dabei 2 weitere Faktenkorrekturen (CoD-Behauptung in usb-c-vs-bluetooth, veraltete Zubehör-Preise in mobile-gaming-setup auf JSON-Werte). Maschinelles Gate: 13/13 Artikel ≥700 W netto, ≥3 Geld-Links, Schema-Spiegel. Sitemap-lastmod aktualisiert. Details: `05-protokoll/2026-07-18-content-blog-ausbau.md`.

9. **18.07. spät: Wachstums-Recherche + Emotions-Redesign Startseite (deployed).** Web-Recherche zu AI Overviews (48 % der Suchen, CTR -34-61 %, aber Klicker konvertieren um Vielfaches besser → BOFU + Zitierfähigkeit), E-E-A-T 2026 (Erste-Hand-Erfahrung = stärkstes Signal, ~2,3x häufiger zitiert) und emotionalem Design (Storytelling-Bänder, authentische Fotos, Statement-Typo). Destillat mit priorisierten Maßnahmen: `03-research/2026-07-18-wachstums-recherche.md`. Umgesetzt: 3 neue Emotions-Bänder auf der Startseite (Navy-Gradient-Statement "Echte Konsolen-Spiele" mit G8 auf weißer Karte, graues Ehrlichkeits-Statement mit /redaktion/-Link, helles Foto-Band mit eigenem G8-Testfoto), Apple-Rhythmus in Corporate-Farben, §A7-konform, rein statisch, Browser-verifiziert. Details: `05-protokoll/2026-07-18-dev-emotions-redesign.md`.

10. **19.07. (Nacht): Key-Visuals für alle Blog-Artikel (deployed).** 8 Artikel hatten nur Emoji-Platzhalter im Blog-Index und kein Hero-Bild. Da keine Fotos verfügbar: 8 eigene SVG-Illustrationen im Corporate-Look erstellt (Navy/Blau-Verläufe, Glow, klare Motive je Thema, KEIN Text im Bild, je ~8 KB) — Teleskop-Controller, iPhone+USB-C, Pairing-Wellen, unterbrochene Verbindung (Amber), Sleeve-Fingerkuppe, Kühler-Lüfter, Hüllen-Klemme, Setup-Konstellation. Als article-hero-img in die 8 Artikel + als Thumbs in den Blog-Index (Emoji-Divs ersetzt). Browser-verifiziert (alle 8 Kompositionen gesichtet). Nebenfix: 2 falsche "30 Min. Lesezeit"-Angaben → 5 Min. og:image bleibt JPG (SVG für Social ungeeignet). Alle 13 Artikel haben jetzt ein Key-Visual. Details: `05-protokoll/2026-07-19-dev-blog-key-visuals.md`. **Nachtrag 19.07. vormittags:** Yasin hat mit den 8 Prompts fotoreale Bilder generiert (Downloads, slug-benannt) — von Claude Code auf 1600x900 JPG optimiert (130-270 KB), SVG-Illustrationen in Artikeln + Blog-Index ersetzt, og:image/twitter:image/Article-Schema pro Artikel auf das eigene Bild umgestellt, Foto-Alt-Texte gesetzt, SVGs entfernt. Prompt-zu-Bild-Workflow damit bewiesen.

11. **19.07. Betriebs-Tag (Yasin + Claude Code im Wechsel, alles verifiziert).** Bing Webmaster Tools verifiziert + IndexNow live (Erst-Ping 97 URLs, HTTP 202) · GSC: Sitemap non-www eingereicht, 2 Prio-URLs zur Indexierung beantragt, gsc-loop Lauf 1 mit Vorher-Baseline (5 Klicks/315 Impr./Pos. 16,8, Fenster 11.-17.07.) + Indexierungs-Baseline (53/65, Stand 10.07.) archiviert, 6-Punkte-Checkliste für Lauf 2 · GA4-Tracking end-to-end bewiesen (§A8 geschlossen: /g/collect mit en=affiliate_click) · 3 Zusatz-Domains als Redirect angebunden und verifiziert · Blog-Key-Visuals auf fotoreale Yasin-Bilder umgestellt. Protokolle: bing-indexnow, ga4-verifikation, blog-key-visuals (Nachtrag).

12. **19.07. content-loop Lauf 2: CTR-Rettung controller-verbindet-nicht (deployed).** Title neu: "Controller verbindet nicht mit Handy? Meist in 2 Min. gelöst" (60 Z., Zeitversprechen statt generischem "5 Lösungen die helfen") · Description neu auf Angst-Nehmer "Meist ist es kein Defekt" + Checkliste-Versprechen (154 Z., 4 Meta-Stellen synchron: meta/og/twitter/Article-Schema). Beide Claims wörtlich durch die Prosa gedeckt, Prosa/H1/Lead unangetastet, Sitemap-lastmod 19.07., Article-dateModified bewusst belassen. Erfolgskontrolle: gsc-loop Lauf 2 Punkt 6 (Baseline 0/47). Nebenbei: LOOP-STATE "Braucht Yasin" entrümpelt (4 erledigte Einträge ausgetragen). Details: `05-protokoll/2026-07-19-content-ctr-verbindet-nicht.md`.

13. **19.07. Preis-Sync Welle 2 (außerplanmäßig, deployed).** Beim Vorbereiten des Marken-Vergleichs gekippte Preis-Aussage im bestehenden G8-vs-Backbone-Vergleich gefunden ("G8 20 € günstiger" — real 15 € teurer). Projektweiter Audit: 42 veraltete Stellen in 27 Seiten, alle auf products.json gesynct (Vergleichs-Tabellen, related-/cat-cards aller Reviews, FAQ/Metas, X5-Schema-offers 32→38, X2s-Variantenfehler Type-C→Bluetooth, Startseiten-Claims). Zwei deterministische Skript-Pässe mit Trefferzahl-Assertions, Gegen-Audit 0 Reststellen, Sitemap-lastmod 27 URLs. Rückfluss: 7-Klassen-Preis-Träger-Checkliste im preis-loop. Details: `05-protokoll/2026-07-19-content-preis-sync-vergleiche.md`.

14. **19.07. content-loop Lauf 3: Marken-Vergleich "GameSir oder Backbone?" (deployed).** Neuer P-5-Artikel `/blog/gamesir-oder-backbone/` fürs GSC-Cluster aus Lauf 1 (de+en-Varianten): 1.034 W netto, Kernthese aus belegten Sortiments-Daten (GameSir = Technik pro Euro, Backbone = Gesamterlebnis + Abo-Haken), je Marke 3 ehrliche Schwächen (§A6), 4 FAQs (eine spiegelt die englische Query), 10 Geld-Link-Ziele, eigenes SVG-Key-Visual (Browser-verifiziert; og:image = og-default bis Yasins Foto kommt). Blog-Index Pos. 1 + ItemList 14, Sitemap 98 URLs, llms.txt, Keyword-Vergabe mit Abgrenzung zum Modell-Duell dokumentiert. Alle 8 Preis-Nennungen maschinell gegen products.json geprüft. Erfolgskontrolle: gsc-loop Punkt 7. Details: `05-protokoll/2026-07-19-content-gamesir-oder-backbone.md`.

15. **19.07. Statement-Bänder auf 3 Geld-Seiten (Wachstums-Recherche S2, deployed).** Je ein Navy-Statement-Band (emo-Muster Startseite) als Abschluss-Sektion auf /controller/beste/ (Test-Philosophie + /redaktion/-Link), /controller/ios/ ("Dein iPhone ist eine Konsole", USB-C/Pass-Through-These, G8) und /controller/android/ (Preis-Leistung "20-Euro-Gamepad bis 80-Euro-Testsieger", X5 Lite). CSS zentral in style.css, Bänder außerhalb aller gen_hubs-Muster (Generator unangetastet, nicht idempotent), rein statisch, Browser-verifiziert. Details: `05-protokoll/2026-07-19-dev-statement-baender-hubs.md`.

16. **19.07. Block H2 gestartet: Galerie-Beschaffung via Chrome + gen_pages-Galerie (P-9 neu, deployed).** Yasins Chat-Delegation umgesetzt: Amazon-hiRes-URLs erstmals autonom über seine Chrome-Extension gezogen (Amazon blockt nur programmatische Zugriffe, der echte Browser kommt durch; CDN liefert frei). Batch 1: 11 Produkte × 3 validierte Bilder als gallery-Feld in products.json, gen_pages.py um Produktbilder-Sektion + Schema-image-Array + --regen-Modus erweitert (Fund: Normalmodus überspringt alle Bestandsprodukte, hätte nie regeneriert), 10 Detailseiten live, Alt-Texte bewusst ohne unbesichtigte Merkmale. Pattern-Katalog v1.1. Noch in derselben Session Batch 2: 16 weitere GEN-Produkte gezogen + live (48 URLs validiert; magnet-peltier-cooler hat auf Amazon nur 1 hiRes-Bild → ohne Galerie). 26/27 GEN-Seiten haben jetzt Galerien. Und Batch 3: 11 Review-Produkte als Datenvorrat (33 URLs validiert; backbone-one-2 = 2. Ausnahme, nur 1 Amazon-Bild). **Beschaffung komplett: 38/40.** Danach in derselben Session der Review-Einbau: alle 36 Bilder per Kontaktbogen gesichtet, Merkmals-Alts nach A4-Formel, Galerie + Schema-Array auf 12/12 Review-Seiten (Fund: X5-Schema hatte kein image-Feld, ergänzt). **Block H2 damit KOMPLETT.** Details: `05-protokoll/2026-07-19-dev-galerie-block-h2.md`.

17. **19.07. content-loop Lauf 4: Budget-Kuratierung (deployed).** X2s Bluetooth (53 €) verletzte nach dem Preis-Sync sichtbar den "unter 50 €"-Rahmen der Budget-Liste — auf #3 gegen 8BitDo Ultimate Mobile (45 €, Hall-Effect-Sticks und -Trigger, Kurzcheck-Link statt Review) getauscht. Lehre: Kuratierungs-Check gehört ans Ende jedes Preis-Syncs. Details: `05-protokoll/2026-07-19-content-budget-kuratierung.md`.

18. **19.07. content-loop Lauf 5: Technik-Artikel "Hall-Effect oder TMR?" + TMR-Faktenkorrekturen (deployed).** Neuer P-5-Artikel `/blog/hall-effect-vs-tmr/` (841 W, ehrliche Einordnung: beide Magnet-Techniken driftfrei, TMR feiner aber kein K.-o.-Kriterium; Sitemap 99, Blog-Index Pos. 1, Keyword-Abgrenzung zu hall-effect-erklaert). Dabei 3 Bestandsseiten der Artikel-Logik angepasst: irreführende Cons "Keine Hall-Effect-Sticks" aus beiden Kishi-Reviews entfernt (TMR ist gleichwertig bis feiner), Duell-Sticks-Zeile G8-vs-Kishi von winner/loser auf "beide driftfrei" neutralisiert. Site: 100 Seiten. Details: `05-protokoll/2026-07-19-content-hall-vs-tmr.md`.

19. **19.07. content-loop Lauf 6: Budget-Frage-Artikel (deployed).** `/blog/guenstige-handy-controller/` (765 W, P-5): ehrliches Ja zur Budget-Klasse mit Belegen (Hall ab 20 €, U2C 4,5/828), drei ehrliche Abstriche, belegtes Warnbeispiel MGPXPRO (3,3, "keine Kaufempfehlung" wörtlich gegengeprüft), zwei Warnsignale als Kaufregel. §B1-Muster etabliert: Frage-Artikel + transaktionale Liste als wechselseitig verlinktes Paar. Site: 101 Seiten, Sitemap 100. Details: `05-protokoll/2026-07-19-content-guenstige-controller.md`.

20. **19.07. content-loop Lauf 7: Tablet-Artikel — Content-Kalender KOMPLETT (deployed).** `/blog/controller-fuer-tablet/` (756 W, P-5): ehrliche Spannweiten-Regel (Teleskop endet bei iPad-mini-Klasse, belegt über beide Kishi-Kompatibilitätslisten; ab normalem iPad Bluetooth-Gamepad + Ständer mit G8 Plus 76 € / U2C 20 €), Frage/Hub-Paar-Keyword dokumentiert. Blog jetzt 18 Artikel, Site 102 Seiten, Sitemap 101. Damit sind alle drei Kalender-Artikel (Läufe 5-7) an einem Tag entstanden; neue Artikel ab jetzt GSC-getrieben. Details: `05-protokoll/2026-07-19-content-tablet-controller.md`.

21. **19.07. Galerie-Kacheln vergrößert + Video-Machbarkeit geklärt (deployed; Yasins Wunsch aus dem Chat).** Bilder: Galerie-Raster 170 → 240er minmax, Bildhöhe 230 px, CTA-Foto 260 px, beide CSS-Orte synchron, alle 27 GEN-Seiten regeneriert, Reviews ziehen zentral. Videos: Amazon-Produktvideos liegen hotlink-stabil auf dem Bilder-CDN (curl-bewiesen, 20-Jahre-Cache), Extraktion via Chrome-Klick funktioniert — ABER der globale mp4-Scan mischt Amazons "ähnliche Videos" ein (identische URL bei zwei Produkten nachgewiesen), deshalb bewusst NICHTS eingebaut. Nächster Schritt mit produktgebundenem Extraktor in STATUS. Details: `05-protokoll/2026-07-19-dev-galerie-groesser-video-recherche.md`.

22. **19.07. abends: Produkt-Videos live — Block H3 KOMPLETT (deployed, P-10 neu).** Produktgebundener Extraktor gebaut (ImageBlock-State per same-origin fetch, `videos`-Array balanced geparst, BTF-Fallback), Pilot G8 vierfach gegen den abgespielten Player bewiesen (Titel/Thumb-Panel, mp4-HEAD, Dauer 54,3 s = 00:54, Frame-Sichtung; zugleich bestätigt: alle productVideoOptimized-URLs im DOM sind Fremdvideos des multi-brand-Widgets). Batch über alle 40 ASINs via Chrome: **19/40 Produkte mit eigenem Amazon-Video**, mp4-Ableitung `default.jobtemplate.mp4.480.mp4` aus dem HLS-Artefakt, 19/19 maschinell validiert (HEAD, Dauer-Match ±1 s, projektweite Eindeutigkeit) + Poster-Kontaktbogen gesichtet (jedes Poster = richtiges Produkt). `video`-Feld in products.json, Sektion "Produktvideo" (video controls preload=none poster, kein VideoObject v1) auf 16 GEN-Seiten + 3 Reviews (G8, Kishi V3, V3 Pro), CSS zentral + inline, Hotlink-Praxisbeweis von eigener Seite (readyState 4, 3,3 s gepuffert). Sitemap-lastmod 19 URLs, verify GRÜN, IndexNow 101 URLs HTTP 200. Die 21 Produkte ohne Amazon-Video bleiben ehrlich ohne Sektion. Details: `05-protokoll/2026-07-19-dev-produkt-videos.md`.

23. **19.07. abends: Rich-Results-Test (autonom, 0 kritische Fehler) + E-E-A-T-Autoren-Paket (deployed).** Rich-Results: 4 Live-URLs im Google-Tool getestet (kein Login nötig, per ?url=-Parameter) — G8-Review und MGPXPRO je 4 gültige Typen inkl. Rezensions-Snippets (Sterne technisch frei), risoka-trigger 3, Finder 1; FAQPage ist seit 2023 generell kein Rich-Result-Typ mehr für normale Sites (Schema bleibt korrekt). Autoren-Paket auf Yasins Zuruf "Pseudonym": Yannick Gerber (YG-Anker an YG MEDIA) — Profil-Sektion "Wer hier testet" + Person-Schema auf /redaktion/, 17 Blog-Bylines auf "Von Yannick Gerber" + Article-author als Person, 13 Reviews mit "Getestet von"-Hero-Byline + Autoren-Box vor "Ähnliche Modelle" (Anker vorher als uniform bewiesen), Monogramm-Avatar-SVG in Corporate-Farben. Ehrlichkeits-Rahmen: kein KI-Gesicht, keine erfundenen Credentials, Bio = reale Testpraxis + Impressums-Verweis. Reviews-Schemas unangetastet (kein Review-Schema, §A4-Risiko). verify GRÜN (231 Schemas), Sitemap 31 lastmods, IndexNow. Protokolle: system-rich-results-test, dev-autoren-paket.

24. **19.07. abends: Letzte 4 Key-Visuals eingebaut (deployed).** Yasin lieferte die 4 generierten Fotos (Marken-Duell, Stick-Module-Makro, Budget-Münzen, Tablet-Setup) slug-benannt; Einbau nach Routine-Workflow (1600x900 JPG, Hero/Thumb/og/Schema, Foto-Alts, SVGs raus). Alle 17 Blog-Artikel haben jetzt fotoreale Key-Visuals. "Braucht Yasin" damit auf 1 Punkt: GSC-Paket ~26.07. Details: Nachtrag in `05-protokoll/2026-07-19-dev-blog-key-visuals.md`.

25. **20.07.: GSC-Kritikmeldung Produkt-Snippets am selben Tag geschlossen (deployed).** Google-Mail meldete Product-Schemas ohne offers/review/aggregateRating; Repo-Scan fand exakt die 10 Longtail-Datenblätter (Minimal-Product aus Block B). Fix: Product-Schema dort ersatzlos entfernt (Breadcrumb + FAQ bleiben; Preise/Ratings wären ohne Beleg §A5-widrig), gen_longtail.py angepasst, 10 Seiten regeneriert. Rückfluss: verify.py-Invariante (Product ohne Pflichtfelder = ROT; Beweis: vor Regeneration 10 Fehler, danach grün) + Constitution §A4-Zusatz. Optional für Yasin: in der GSC-Mail "Validierung starten" klicken. Details: `05-protokoll/2026-07-20-dev-gsc-product-schema-fix.md`. **Nachtrag:** Yasin hat die Validierung am 20.07. gestartet; Kontrolle = gsc-loop Punkt 8.

26. **20.07.: Sichtbarkeits-Strategie entschieden (Yasin) + Zitier-Pass Lauf 1 (deployed).** Yasins Entscheidung auf die Wachstums-Beratung: Outreach-Paket + Presseanfragen DAUERHAFT GESTRICHEN (nie wieder vorschlagen; auch als Claude-Memory gespeichert) · S1 Zitierfähigkeit freigegeben (läuft als content-loop-Serie, Warteschlange in LOOP-STATE) · sein Fokus = Off-Google-Reichweite über Block E (Reddit/Gutefrage, macht er selbst). Lauf 1: welche-spiele-controller (Impressions-Champion) auf eigenständige Direktantworten geschärft (8-Titel-Zahl gegen die eigene Liste geprüft, Key-Mapping-Definition); verbindet-nicht bewusst ungeschoren bis zur CTR-Kontrolle (Experiment-Schutz), hall-effect war durch A2 schon auf Muster. Marktdaten-Asset: nicht kommentiert, nicht gebaut. Details: `05-protokoll/2026-07-20-content-zitier-pass-lauf1.md`.

27. **20.07.: Reddit-Strategie recherchiert + geschrieben (Block E operativ).** Yasins Wunsch war Recherche + Strategie inkl. Multi-Account-Umsetzung durch Claude; Letzteres klar abgelehnt (Konten anlegen = harte Claude-Grenze; Astroturfing = belegtes Sitewide-Ban- + Domain-Blacklist-Risiko + UWG + §A6-Bruch). Geliefert: Regel-Recherche 2026 (Ratio ~5-10 %, Karma-Gates 50-500, Affiliate-Links auto-blockiert, 2× gleicher Link/24 h = Shadowban, verknüpfte Accounts = ein Akteur) + Drei-Schichten-Strategie für EINEN echten Yasin-Account (Gutefrage = Konversion · EN-Subs = Autorität mit 2-4 Wochen Link-freiem Warmup · deutsche Threads = Anlass), Content-Pillars aus GSC-Daten mit belegten Zahlen, Wochen-Routine 30-45 Min, Messung über marketing-log + GA4-Referrals im gsc-loop. Reddit war aus allen Claude-Werkzeugen gesperrt (old.reddit/www/WebFetch/Extension) — Thread-Ebene aus GSC abgeleitet, Sub-Größen verifiziert Yasin beim ersten Besuch. Doc: `03-research/2026-07-20-reddit-strategie.md`, Verweis im marketing-log.

29. **21.07.: Sortiment auf 42 Produkte, Datenbeschaffung erstmals komplett autonom (deployed).** Yasin lieferte zwei Amazon-Links plus die Anweisung, die Daten selbst über seine Chrome-Extension zu ziehen: **Razer Kishi Ultra (119 €, 4,0/110)** und **Scuf Nomad (73 €, 4,0/157)**, beide inkl. Galerie und Produktvideo (alle URLs validiert, Video-Dauer-Match). Content lief durch eine adversariale Workflow-Prüfung (10 Agents), die drei produktbegünstigende Falschaussagen der Entwürfe abfing, welche die eigene Site widerlegt hätte (Rücktasten-Exklusivität, Hall-als-Premium-Argument, Passthrough-Kontrast). Finaler Content nennt je 4 echte Schwächen, beim Kishi Ultra klar: Hall nur bei den Triggern, Sticks sind TPSiV, und er ist teurer als der besser bewertete Kishi V3. Integration über neues idempotentes `scripts/sync_new_products.py` (Karten, Zähler, ItemList-Schemas; gen_hubs.py dafür importierbar gemacht), Hand-Einbau in Tablet-Hub und marken/razer (Lead-Text korrigiert), Zählaussagen sitewide nachgezogen. Bewusst NICHT in die Bestenliste aufgenommen. Details: `05-protokoll/2026-07-21-dev-sortiment-kishi-ultra-scuf-nomad.md`.

30. **21.07.: Rating-Welle über alle 42 Produkte (deployed, 3 Commits).** Der Befund vom selben Tag komplett aufgelöst: alle 42 ASINs frisch über Chrome ausgelesen (Ground Truth in `03-research/raw/amazon/2026-07-21-rating-welle.md`), 16 Preise und 42 Ratings korrigiert. Härteste Funde: Testsieger G8 Galileo war mit 4,4 (1.200+) statt echten 4,2 (688) ausgewiesen, Backbone One 2. Gen mit 4,4 (900+) statt 4,1 (51); alle geschätzten "Plus"-Counts waren zu hoch. Dazu 4 akute §A4-Verstöße (Schema-Preis 99 € bei sichtbaren 63 € u. a.). Sync über Generator-Läufe + neuen `--refresh`-Modus + Workflow (4 Bereichs-Agents, unabhängiges Gegen-Audit): rund 330 Ersetzungen in 90 Dateien, gekippte Aussagen inhaltlich neu formuliert (X5 Lite verliert den Budget-King-Titel, G8 Plus liegt jetzt über dem Testsieger). §A6: 3 neue Produkte unter 3,8 haben explizite Warnungen. Zum Schluss Generator-Drift behoben (Agents hatten GEN-Seiten statt der Quelle korrigiert). Details: `05-protokoll/2026-07-21-preis-rating-welle.md`. **Nachtrag gleicher Abend:** Yasin lieferte die richtige ASIN für die Backbone One PlayStation Edition (B0BHH8DT37 statt des preislosen Familien-Listings B0CT17GPNT). Eingebaut: 59 € statt 66 €, produktgenaue 4,2 (312) statt Familien-Schätzung 4,3 (500+), ASIN in Karten/Review/Schema, 0 Reststellen. Damit ist die Rating-Welle für alle 42 Produkte belegt abgeschlossen.

28. **20.07.: Ziel-Klärung mit Yasin (Richtungs-Entscheidung).** Sein Wunsch nach kurzfristigem Umsatz über Foren-Links geklärt: Abkürzung existiert mechanisch nicht (frische Accounts mit Shop-Links werden gelöscht/gebannt, Blacklist-Risiko). Festgelegte Linie: **Umsatz-Pfad = BOFU-Rankings heben** (Sterne-Snippets seit 20.07. frei, GSC-getriebene Nachschärfung ab Paket 2, preis-loop-Hygiene) **+ Q4-Saat im August/September** (Geschenke-Guides, Deal-Seiten für Black Friday/Weihnachten = wichtigste Umsatz-Entscheidung des Jahres). Foren = Beilage auf Sparflamme (max. 2 Antworten/Woche auf Zuruf; 2 fertige Entwürfe warten auf Yasins Einkopieren). Danach: warten aufs GSC-Paket.

31. **27.07.: gsc-loop Lauf 2 + Direktvergleich G8 Plus vs. Kishi V3 Pro (deployed).** Erstes Fenster nach den 18./19.07.-Deploys: **Position 16,8 → 13,6, CTR 1,6 → 2,3 %**, Klick-Träger drehen vom Blog auf Startseite (4 Klicks) und Zubehör-Hubs (Trigger 1/23, Sleeves 1/13). Razer-Cluster in den Daten → Warteschlangen-Kandidat gebaut: `/vergleich/g8-plus-vs-kishi-v3-pro/` (ehrliches Duell: G8 Plus Preis-Leistungs-Sieger 90 €, V3 Pro besser bewertet 4,4 vs. 4,1; unbelegte Haptik-Zeile vor Publish entfernt), Duell-Links aus beiden Reviews, §A1-Fix G8-Plus-Verbindungszeile (BT+USB-C), Sitemap 104. www-Verdacht diagnostiziert und entkräftet (301+Canonical sauber). verbindet-nicht nach Title-Änderung abgetaucht (Neubewertung, Lauf 3 entscheidet), Indexierungs-Bericht hinkt (Stand 10.07.) → 6 Indexierungs-Anträge an Yasin. Checkliste Lauf 3: 8 Punkte. Details: `05-protokoll/2026-07-27-gsc-lauf2-vergleich.md`.

32. **07.08.: gsc-loop Lauf 3 — Einbruch diagnostiziert, ratgeber-404-Fix deployed.** Kernbefund: Sichtbarkeit ab 25./26.07. auf nahe 0 (nach Peak 24.07.); Dreiklang-Diagnose: Technik-Ausschluss bestanden · externe Aug-Volatilität (unbestätigt, ab 01.08.) dokumentiert · Haupthypothese New-Site-Boost-Ende + Neubewertung nach Rating-Welle. Gegengewichte: Meilenstein 10 Klicks/28T (04.08.), 109 Queries, Indexierung 53→69. Maßnahmen: (1) 14 /ratgeber/-Redirect-Stubs gegen belegte 404-Klicks (verify-§B2-Invariante präzisiert: Stubs erlaubt, Voll-Content bleibt ROT — beide Richtungen bewiesen), (2) Meta-Freeze an Impressions-Trägern bis Lauf 4, (3) Q4-Saat vorgezogen als nächstes Bauvorhaben. Details: `05-protokoll/2026-08-07-gsc-lauf3-einbruch-diagnose.md`.

33. **07.08.: Q4-Saat gebaut (Spec freigegeben + umgesetzt am selben Tag, deployed).** Drei Seiten: **/geschenke/** (14 kuratierte Empfehlungen in 4 Preisklassen aus den 42 belegten Produkten, nur ≥3,8-Sterne-Produkte, Wichtel-Sektion, Karten driftfrei über gen_hubs.card_html, ItemList+FAQ) · **/blog/geschenke-fuer-mobile-gamer/** (P-5, Frage/Hub-Paar, 4 FAQs, 11 Geld-Links, Fehlkauf-Warnungen inkl. Lightning-Falle) · **/black-friday/** (ehrlicher Deal-Guide: Schwellen-Matrix aus belegten Regulärpreisen, 3 BF-Fallen, transparent KEINE Deal-Behauptungen vor dem 27.11., Live-Pflege am BF-Wochenende per Yasin-Screenshots). Blog-Index Pos. 1 (18 Artikel), Sitemap 107, llms.txt +2. SVG-Platzhalter; 2 Bild-Prompts bei Braucht-Yasin. Details: `05-protokoll/2026-08-07-content-q4-saat.md`.

34. **15.08.: gsc-loop Lauf 4 — Einbruch verfestigt, Kurs: Geduld + gezielte Nadelstiche.** 7-Tage-Fenster 09.-15.08.: 0 Klicks, 44 Impressionen, Position 56,4. Boost-Ende-Hypothese bestätigt; bewusst KEINE Panik-Umbauten. Maßnahmen: Freeze auf die 10 Impressions-Träger reduziert (Rest frei), Hall-Cluster-Verlinkung als nächster kleiner content-Lauf, Checkliste Lauf 5 mit Boden-Kontrolle + Q4-Erstmessung. Details: Rohdaten raw/gsc/2026-08-15.md (kein eigenes Protokoll, Doku-Lauf).

35. **26.08.: gsc-loop Lauf 5 + Duell "Kishi Ultra vs. G8 Plus" (deployed).** Datenlage: 0 Klicks / 25 Impr. / Position 55,9 (stabil). In der Dürre ein klares Signal: zwei Duell-Queries, beide gegen den GameSir G8 Plus. Für "razer kishi ultra vs gamesir g8 plus" fehlte die Seite → gebaut nach P-7-Muster mit eindeutigem, belegtem Urteil (G8 Plus gewinnt: 29 € günstiger, besser bewertet 4,1/457 vs 4,0/110, Hall-Sensorik bei Sticks UND Triggern, während der Kishi Ultra nur Hall-Trigger und TPSiV-Sticks hat; Kishi-Ultra-Argumente ehrlich benannt: Klinke, RGB, Haptik, Nexus). Hub-Karte, Duell-Links aus beiden Produktseiten, Sitemap 108. Maschinelle Faktenkontrolle gegen products.json bestanden. Details: Rohdaten raw/gsc/2026-08-26.md.

36. **22.09.: gsc-loop Lauf 6 — erste Erholung, Thin-Page-Fund im stärksten Cluster (deployed).** Position 55,9 → 43,5. Die 28-Tage-Sicht deckte auf, dass "mini gamepad android" (15 Impr.) unsere stärkste Nachfrage ist und auf einem 118-Wörter-Hub landete: ausgebaut auf 499 Wörter mit SEO-Sektion, 4 FAQs, ItemList- und FAQPage-Schema, driftfrei neu gerenderten Karten und ehrlich begrenzter Kuratierung (3 statt 6 Produkte, weil "kompakt genug" bei den anderen nicht belegbar war). Dabei Geister-Karte `abxylute-retro` beseitigt (für alle Sync-Skripte unsichtbar gewesen). Zweite Maßnahme: Hall-Cluster über 4 gezielte Prosa-Links aus den Hand-Reviews gestärkt. Meta-Freeze durchgehend eingehalten (kein Title/Description angefasst, per git diff belegt). Details: `05-protokoll/2026-09-22-gsc-lauf6-mini-hub-hall-cluster.md`.

37. **29.09.: gsc-loop Lauf 7 — Trendwende bestätigt, alle Marken-Seiten ausgebaut (deployed).** Position 41,8 (dritter Lauf in Folge besser), Impressionen erstmals steigend. Das Thin-Page-Muster aus Lauf 6 erwies sich als systematisch: Alle vier Marken-Seiten hatten 59 bis 138 Wörter, zeigten zusammen nur 9 von 14 Produkten und trugen trotzdem messbare Nachfrage (marken/razer 11 Impr./28T). Ausgebaut auf 331-470 Wörter mit Überblicks-Sektion, je 3 FAQs, ItemList- und FAQPage-Schema, vollständigem Produktbestand und driftfrei gerenderten Karten. Der Razer Phone Cooler (3,2 Sterne) steht jetzt mit ausdrücklicher Warnung drin. Die Faktenkontrolle fing einen falschen Superlativ ab ("meistbewertetes Gerät des Sortiments" für den X5 Lite, tatsächlich Platz 3) und ersetzte ihn durch die belegbare Aussage. Indexierungs-Rückgang per Gründe-Tabelle als unkritisch bestätigt. Details: `05-protokoll/2026-09-29-gsc-lauf7-marken-hubs.md`.

38. **30.09.: Fremdquelle gelesen — Wolf-of-SEO-Framework (92 Seiten).** Yasin schickte das Lead-Magnet-Dokument der Agentur Wolf of SEO (Niels Stuck). Vollständig gelesen (Canvas-Doc, nur per Screenshot lesbar), eingeordnet und als `03-research/2026-09-30-wolf-of-seo-framework.md` abgelegt. Kern: Bottom Funnel zuerst, Priorität Kategorien > Produkte > Blog, Cluster-Prinzip (eine Seite rankt für 200–500 Keywords). Bestätigt unabhängig unseren Thin-Page-Befund aus Lauf 6+7. Wichtigster verwertbarer Punkt: sein "Ziel 3 Brand Ownership" ist aus Shop-Sicht geschrieben und benennt dabei die offenen Flanken, durch die eine Vergleichsseite wie unsere reinkommt (Marken-Erfahrungs- und Angebots-Keywords). Nicht übernommen: kompletter Linkbuilding-Block (Outreach dauerhaft abgelehnt) und alle ROAS-Rechnungen (gelten für Shops mit eigener Marge).

39. **30.09.: Marken-Keyword-Offensive (deployed).** Umsetzung des Wolf-of-SEO-Befunds auf Yasins Anweisung. Alle vier Marken-Hubs um zwei Sektionen erweitert, die bisher nirgends bedient wurden: "Wie gut sind [Marke]-Controller wirklich?" (Erfahrungs-Intent, aggregierte Bewertungslage plus Vier-Marken-Vergleichstabelle) und "[Marke] an Android-Handy, iPhone und Tablet" (Plattform-Intent). 331-470 → 782-940 Wörter, FAQs 3 → 5 je Seite. Alle bedienten Queries sind aus unseren GSC-Rohdaten belegt, nicht angenommen. Gebaut als Generator (`scripts/gen_brand_sections.py`), weil der Fließtext Preise und Bewertungen trägt und von Hand gepflegt beim nächsten preis-loop divergiert wäre (§A1). Drei Schutzmechanismen, alle rot/grün bewiesen: Idempotenz per Marker, Drift-Gate gegen erfundene Zahlen, verify-Invariante gegen products.json-Drift. **Vier Prüfrunden in frischem Kontext waren nötig**: Meine eigene Kontrolle fand vier Falschaussagen vom Typ "richtige Zahl, falscher Geltungsbereich", der unabhängige Prüfer danach zwölf weitere (sechs nachweislich falsch, darunter die Tablet-Eignung der Kishi V3, die Verbindungsart des G8 Plus und eine frei erfundene Kundenrückmeldung zum X2s), dann drei Fehler aus meinen eigenen Korrekturen samt drei seitenintern Widersprüchen, dann eine Regression durch ein `git checkout` über eine Handkorrektur. Durchgehende Ursache: products.json als Quelle für Sachaussagen benutzt, statt die eigenen Review-Seiten zu lesen. Mitgenommen: zwei Bestandsfehler, die auch in strukturierten Daten standen. Rückfluss: Pattern P-11 (mit Quellenregel und Bestandstext-Regel), §A6-Superlativ-Regel, verify-Abschnitt 7 gegen die Rückkehr widerlegter Formulierungen. Details: `05-protokoll/2026-09-30-marken-keyword-offensive.md`.

40. **30.09.: Amazon-Abgleich klärt den Datenkern-Konflikt (deployed).** Auf Yasins Anweisung die fünf strittigen Produkte selbst in Chrome geprüft. Ergebnis gemischt und damit lehrreich: Zweimal hatte die Review-Seite recht (8BitDo Ultimate 2C ist der *Wired*-Controller für Windows und Android, der X3 Pro ist ein reiner Android-Controller), zweimal products.json (Kishi V3 und X5 Lite können kein iPad mini, unsere Review-Seiten behaupteten es; Nachtrag 22.12.: Beim X5 Lite stimmt das nicht, eine Grafik im Listing nennt das iPad mini 6/7, beim Kishi V3 widerspricht sich das Listing), einmal lagen beide daneben (Kishi V3 Pro kann Tablets bis 8 Zoll). products.json korrigiert, ~30 Seiten gesynct, 3 fehlplatzierte Karten aus iOS- und Mini-Hub entfernt, fünf Review-Seiten und der Tablet-Blog nachgezogen. Zwei meiner Vergleichsaussagen kippten durch die neuen Zahlen, obwohl jede einzelne Zahl belegt war; daraus ist ein **Aussagen-Gate** entstanden, das sieben Vergleichsrelationen prüft und den Generator abbricht, wenn eine nicht mehr trägt. Neu: `scripts/sync_product_values.py`. **Nebenbefund: Bei 5 von 5 Produkten wichen Preis oder Bewertung ab** (X3 Pro 90 statt 45 Euro, 2C 854 statt 2.188 Bewertungen) — der preis-loop-Vollabgleich ist damit überfällig. Details: `05-protokoll/2026-09-30-amazon-datenkern-klaerung.md`.
41. **30.09.: Amazon-Vollabgleich aller 42 Produkte (deployed).** Auf Yasins Anweisung nach dem Teilabgleich. **36 von 42 Produkten wichen ab.** Beim ersten Versuch lieferte das Extraktionsskript für fünf verschiedene Produkte identische Werte, weil es lief, bevor die Seite geladen war; ohne die daraufhin eingebaute ASIN-Verifikation wären 37 Produkte mit den Daten einer einzigen Seite überschrieben worden. Auffälligste Bewegungen: Kishi Ultra 119 → 63 €, Turtle Beach Atom 87 → 45 € bei gleichzeitigem Absturz von 4,0 auf 3,5 Sterne, Razer Phone Cooler 40 → 70 €, G8 Plus 90 → 76 €. §A6: zwei Produkte neu unter der 3,8-Schwelle (Warnungen gebaut), eines darüber (MGPXPRO von 3,6 auf 4,3, Warnung entfernt und fünf Fremdverweise korrigiert, die ihn als Negativbeispiel führten). Zwei Sonderfälle bleiben offen und stehen in der Befund-Tabelle: Der Backbone Pro ist nicht verfügbar, beim HELLCOOL ist der Amazon-Preis unbrauchbar. Details: `05-protokoll/2026-09-30-amazon-datenkern-klaerung.md` und die Belegdatei.
42. **30.09.: Marketing-Bücherrecherche und Synthese (abgelegt).** Auf Yasins Auftrag 66 Titel über sieben Kategorien auf Amazon recherchiert (SEO, Affiliate, Online-Marketing, E-Commerce, Content, Copywriting, Nischenseiten), je Kategorie nach Bewertungszahl sortiert. Zehn ausgewählt, nicht nach Bewertungszahl allein: Der deutsche SEO-Buchmarkt ist so klein, dass das Standardwerk 37 Bewertungen hat, während ein US-Marketingbuch auf 10.567 kommt. Zu den zehn recherchiert und eine Synthese gebaut, die vier gemeinsame Aussagen herausarbeitet und daraus **zehn konkrete Maßnahmen für unser Projekt** ableitet. Sieben davon stehen jetzt als B1 bis B7 in der content-loop-Warteschlange. Wichtigster Befund: Die "After"-Phase (was nach dem Klick passiert) ist bei uns strukturell leer, das ist die größte unbesetzte Fläche im Modell. PDF: `07-wissen/2026-09-30-marketing-synthese-10-buecher.pdf`, Quellen: `03-research/2026-09-30-buecher-synthese.md` und `raw/amazon/2026-09-30-buecher-recherche.md`.
43. **30.09.: Maßnahme B2 umgesetzt, drei Audit-Blindflecken geschlossen (deployed).** Alle 42 `claim`-Felder von Merkmalsaufzählung auf Nutzen umgestellt. Dabei kamen zwei Befunde raus, die vorher niemand gesehen hatte: **Sieben Produkte hatten gar keinen Claim** (ihre Karten zeigten keine Beschreibung), und zwei trugen einen Preis im Text, der bei jeder Preisänderung driftet. Der Prüflauf fand danach **drei Blindflecken im eigenen Audit**: (1) Der Kartenscan begann bei `data-product`, das in 29 von 202 Karten erst im Kauf-Button sitzt, also hinter Claim und Preis — dadurch standen **23 falsche Preise seit dem Vollabgleich live** (Kishi Ultra 119 statt 63 €), während verify grün meldete. (2) Drei Karten trugen Slugs, die products.json nicht kennt, und wurden stumm übersprungen. (3) `gen_pages.py` rendert den Claim ein zweites Mal als Hero-Lead außerhalb jeder Karte: **42 von 42 Leads** trugen alte Claims, darunter zwei bereits zurückgezogene Aussagen. Alle drei geschlossen, Audit prüft jetzt Karten, Leads und verwaiste Slugs. Dazu geklärt: Der Turtle Beach Atom hat laut Amazon-Titel ("Für Android 8.0+ Geräte") **kein iOS**; products.json war falsch, die Karte ist aus dem iPhone-Hub entfernt. Endstand: 201/201 Karten und 42/42 Leads deckungsgleich mit products.json, 0 Em-Dashes, 0 Preise in Claims. Details: `05-protokoll/2026-09-30-b2-claims-nutzen.md`.
44. **30.09.: Sechs Renderstellen unter ein Gate gebracht (deployed).** Folgepaket aus dem B2-Prüflauf. Produktdaten werden im Repo an sechs Stellen gerendert; das Werkzeug kannte eine. Behoben: 16 Technik-Tabellen-Preise, 28 Tabellen-Bewertungen, 17 CTA-Leisten, 35 Empfehlungskacheln, 8 Vergleichstabellen-Werte, 20 Meta-Descriptions, 4 FAQ-Schemas. **25 §A4-Verstöße geschlossen** (Schema-Werte ohne sichtbare Entsprechung, Ursache war die zweite Label-Variante "Amazon-Bewertung", die der Sync nicht kannte). Schwerster Fund: Die Vergleichsseite kishi-ultra-vs-g8-plus markierte den teureren Controller als Preissieger; die ganze Seite argumentierte über einen Preisvorsprung, den es nach dem Vollabgleich nicht mehr gibt, und wurde neu geschrieben. **Mein eigenes Werkzeug hat dabei Inhalt zerstört**: `sync_kacheln` ordnete über Produktnamen zu, ein Label wie "G8 Galileo vs. Kishi V3" endet auf einen Produktnamen, vier redaktionelle Teaser wurden durch Preise ersetzt. Aus HEAD zurückgeholt, Zuordnung auf den href-Slug umgestellt. Neu: verify Abschnitt 8 rechnet sieben datenabgeleitete Superlative nach. Details: `05-protokoll/2026-09-30-renderstellen-vollsync.md`.
45. **30.09.: Den Generator statt der Seiten korrigiert, Fließtext unter Gate (deployed, zehn Prüfrunden).** Der Prüflauf zum Renderstellen-Paket war ein NEIN mit drei Blockern derselben Klasse. Ursache war keine siebte Renderstelle, sondern die falsche Ebene: **Der Prosa-Text der 29 Detailseiten gehört `scripts/gen_content.py`**, und EIN Feld (`verdict`) speist fünf Ziele — meta/og/twitter description, Schema-`description`, sichtbare Einordnungs-Box, dazu Fließtext, Stärken/Schwächen und FAQs aus den Nachbarfeldern. Meine Meta-Korrektur der Vorrunde hatte nur das HTML gepatcht; ein Regen hätte sie restlos zurückgedreht. **Der Fix war nicht durable, er sah nur so aus.** Jetzt: Quelle korrigiert (inklusive vier gekippter Urteile — der Kishi Ultra war als "der teurere" beschrieben, obwohl er mit 63 € der günstigste Razer ist; der Razer-Kühler "gleichauf" mit dem Black Shark bei 70 gegen 32 €; der MGPXPRO trug "keine Kaufempfehlung" bei 4,3 Sternen), Regen gegen einen Snapshot abgesichert (er hätte zwei handgepflegte Inhalte vernichtet, beide sind jetzt im Generator), **§A6-Warnkasten wird aus der Bewertung gerechnet statt getextet** (schließt 4 fehlende Warnungen, entfernt 1 hinfällige, altert nicht mehr in beide Richtungen), und **51 Fließtext-Stellen in 21 Dateien** korrigiert. Neue Gates, alle rot/grün bewiesen: **Generator-Abgleich** (Datei zeichengleich mit `build()` — deckt alle fünf Ziele mit einer Invariante ab und fängt sowohl veraltete Quelle als auch verlierbare Handkorrektur), §A6-Schwelle in beide Richtungen, `scripts/audit_prosa.py` (10 von 10 echten Altwerten erkannt), Karten-Kurzwertung, gewichteter Marken-Ø, Tag-Bilanz. **Zwei Prüfer-Befunde waren falsch:** Die 16 Marken-Ø-Zellen stimmen (der Prüfer rechnete den einfachen Schnitt, die Tabelle führt laut Fußnote den gewichteten) — ungeprüft übernommen hätte ich 16 korrekte Werte zerstört. Der zweite falsche Befund zeigte trotzdem auf ein echtes Loch: Mein Prosa-Audit übersprang pauschal den Ordner `produkte/` und fand nach der Umstellung dort sofort zwei falsche Preise. Nebenbefund: Zwei Hub-Seiten schlossen ihren container-`<div>` nie (Browser holt es nach, deshalb jahrelang unsichtbar) — repariert, im Browser gegengeprüft, Gate ergänzt. Details: `05-protokoll/2026-09-30-prosa-und-generatorquelle.md`. **Zweite Prüfrunde, acht weitere Blocker:** Der entscheidende Befund war eine Lücke in meiner eigenen Argumentation — `verify.py` 6c beweist `Datei == Generator`, aber **niemals `Generator == products.json`**. Der Prüfer hat es belegt: veralteten Preis in `gen_content.py`, regenerieren, alle Gates bleiben grün. Geschlossen, indem `audit_prosa.py` jetzt auch die generierten Seiten liest; damit hängt die Kette durchgehend. Dabei eine **zweite Generator-Quelle** gefunden: `assets/data/longtail.json` speist die zehn verwaisten Datenblätter und trug noch "Ultimate 2C Wireless" und "20 Euro" — die HTML war von Hand nachgezogen, die Quelle nicht, ein Generatorlauf hätte beides wieder live geschrieben. Dazu drei Blocker in `llms.txt` (die GEO-Datei für KI-Crawler, von keinem Gate gelesen) und ein kompletter Vor-Abgleich-Absatz auf einer Vergleichsseite, die an vier anderen Stellen die richtigen Werte trug. **Vier Fehler fand der Prüfer nicht**, sie fielen beim Nachbauen der Gates heraus: der 2C als "Bluetooth-Gamepad, läuft auch an Switch" (er ist kabelgebunden, die eigene Review sagt "nicht Switch"), ein Aufpreis des G8 Plus gegenüber dem G8 Galileo, den es nicht mehr gibt (76 gegen 80 €), eine FAQ, die für 20 Euro einen vollwertigen Controller versprach, und Titel plus Description desselben Artikels mit "Hall-Effect ab 20 €" (günstigster Hall-Controller: 30 €). Endstand: **13 von 13 Rot-Tests über `verify.py` erkannt**, je einer pro Fehlerklasse, 0 Fehlalarme. Die 54 weichen Hinweise einzeln geprüft: alle Nachbarzahlen, kein echter Fund. **Dritte Prüfrunde, zehn weitere Stellen — und der schwerste Befund war wieder mein eigener Fehler:** Ein fehlendes `\b` in meinem Schwellen-Filter ließ `und` das Ende von **"r-und"** treffen, womit **jeder** Preis der Form "rund 40 €" als Schwellenwert übersprungen wurde — **101 Stellen im Repo**, davon 19 in `gen_content.py`. Ich hatte den Filter in derselben Session gegen Fehlalarme eingebaut und damit die Prüfung auf genau den Seiten deaktiviert, für die sie gebaut war. Dazu **zwei weitere Datenquellen**: `scripts/gen_hubs.py` trägt Produktwerte als Literal und ist laut eigenem Kommentar nicht idempotent (ein Regen deckt den Fehler also nie auf), und die `data-price`-Attribute auf dem Controller-Hub steuern die Preissortierung — 4 von 8 waren veraltet, während die sichtbaren Preise daneben alle stimmten. **`@graph` war ein blinder Fleck im Schema-Gate:** 38 von 42 Product-Schemas wurden geprüft, genau die 4 in `@graph` nicht, und das sind die vier kommerziell wichtigsten Reviews. **Die Bindung jeder widerlegten Aussage an EINE Datei** hat vier Befunde überleben lassen: Der Ultimate 2C stand auf sechs weiteren Seiten als Bluetooth-Gamepad fürs iPhone, zwei davon in FAQPage-Schemas, obwohl er kabelgebunden ist und unsere eigene Review "nicht Switch" und "Kein iOS-Support" sagt. VERBOTEN-Liste und Hall-Invariante jetzt repoweit und auf **Abwesenheit des falschen** Werts statt Anwesenheit des richtigen — die Umstellung fand sofort zwei weitere Stellen in `llms.txt`, die keine der drei Prüfrunden gefunden hatte. Dazu sieben **Fehlalarme** auf korrektem Text entschärft (Skalenwerte, Anzahl-Schwellen, Näherungen, Marken-Summen, Fremdprodukte, Versandkosten) und als Proben festgehalten. Endstand: **19/19 Rot-Tests erkannt, 8/8 Fehlalarm-Proben grün**, falsche Differenzen werden erkannt, die einzige Prozentaussage im Repo hat eine eigene Invariante. **Vierte Prüfrunde, zehn Stellen und eine fünfte Datenquelle:** `data-platform` steuert den Live-Filter auf dem Controller-Hub — **5 von 8 Werten wichen von `worksOn` ab**, darunter der kabelgebundene Ultimate 2C mit `ios`, also **genau die Aussage, die eine Runde zuvor aus dem TEXT entfernt worden war**. Im Attribut hat sie überlebt und dort funktional gewirkt. Dazu zwei Gate-Lücken, die ich selbst eingebaut hatte: Die Freigabeliste für Sternwerte war repoweit, und weil das Sortiment fast jeden Wert zwischen 3,3 und 4,6 belegt, war ein falscher Sternwert praktisch unsichtbar — ein veralteter Wert in `gen_content.py` stand sechsmal auf der erzeugten Seite, während deren eigene Tabelle den richtigen zeigte, und alle Gates blieben grün. Und die Lückenregel verbot `<`, wodurch **jeder fettgesetzte Preis** die Prüfung aushebelte. Beides behoben (seitenbezogene Mengen, Tags werden positionserhaltend zu Leerzeichen), was gleich fünf weitere Schreibweisen mitnahm. Außerdem: `vergleich_produkte()` verlangte `<tr><th>` und übersprang damit stumm 5 von 8 Vergleichsseiten, und `gen_brand_sections.py` verdrahtete das Wort "unter", sodass marken/backbone behauptete, 63 Euro lägen unter 63 Euro. Endstand: **13/13 Fehlerklassen rot, 17/17 Fehlalarm-Proben grün.** **Fünfte Prüfrunde, drei falsche Stellen und die sechste Datenquelle:** Eine Ausnahme, die ich selbst gebaut hatte, deckte einen Fehler **vier Prüfrunden lang** — `pruefe_detailpreise` erlaubte jeden Wert, der zu irgendeinem Produkt gehört, und so überlebte auf der X2s-Reviewseite "Günstiger Preis (ca. 46 €)" neben vier korrekten 53-€-Angaben derselben Seite (46 € ist der Preis der abxylute S8). Direkt daneben "Bewertung (3,8)" statt 3,9 — diese nackte Klammerform verlangte kein Muster, alle wollten "Stern", "von 5" oder "/5". **Sechste Quelle ist `worksOn` selbst:** Runde 4 hatte `data-platform` daraus gesetzt und damit einen falschen Wert nur sauber ins Attribut propagiert. `viture-8bitdo` trug `ios`, während der `claim` DESSELBEN Eintrags "Kein iOS, kein Bluetooth" sagt — das Produkt stand als Karte im iPhone-Hub, mit genau diesem Satz sichtbar darauf. `worksOn` wird jetzt gegen `claim` und `specs` geprüft, Karte entfernt (24 statt 25 Modelle). Dazu zwei stille Abschaltungen: `fremdbezug` akzeptierte fremde **Marken**, die auf fast jeder Seite stehen, und der Universal-Hub fehlte in der Hub-Prüfung. Und `verify.py` 6c weist jetzt aus, was es NICHT abdeckt: 13 der 42 Detailseiten sind handgepflegt, genau dort saß der X2s-Fehler. Endstand: **17/17 Fehlerklassen rot, 22/22 korrekte Sätze grün.** **Sechste Prüfrunde, zwei Blocker und die siebte Datenquelle:** `assets/js/*.js` las kein Gate — und dort behauptete `main.js` im Footer, der per JS in **109 Seiten** injiziert wird: "Wir empfehlen nur Controller mit 4★+ auf Amazon", während 11 Produkte darunter liegen und unsere eigene Schwelle bei 3,8 steht; dazu zeichnete der Footer 4,5 Sterne ohne Datengrundlage. Ersetzt durch die tatsächliche Regel. Im selben File steht der **Affiliate-Tag `ygmedia-21`** als einzige Quelle — der Prüfer tauschte ihn gegen einen fremden Tag, alle Gates blieben grün. Das ist die Geldleitung der Site und hat jetzt eine Invariante. Zweiter Blocker: **Mein eigener Fix war unvollständig** — nach dem Entfernen des VITURE aus dem iPhone-Hub stimmten Karte, Listeneintrag, sichtbarer Zähler und Attribute, aber `"numberOfItems": 25` blieb neben 24 Einträgen stehen. Dazu drei halbe Reparaturen aus Runde 5, die ich als geschlossen geführt hatte: Der `ALLE_PREISE`-Freibrief lebte in `pruefe_vergleiche` weiter, die Markengeschwister gaben **368** zusätzliche Werte frei (jetzt 66), und die 10 Longtail-Seiten fielen aus der Preisprüfung heraus. Endstand: **21/21 Fehlerklassen rot über sieben Quellen, 25/25 korrekte Sätze grün.** **Siebte Prüfrunde:** Die Geldleitung war nur zu einem Drittel gesichert — der Affiliate-Tag steht an drei Stellen (`main.js`, `gen_pages.py`, ein Product-Schema), geprüft wurde eine, auf **Anwesenheit** statt Abwesenheit. Das ist wörtlich Lehre 11 aus dem eigenen Protokoll, bei der Hall-Invariante umgesetzt und beim Tag zwei Runden später nicht angewendet. Dazu die **Attribut-Ebene**: `maskiere_tags()` ersetzt Tags samt Attributinhalt durch Leerzeichen, womit `meta description`, `og:description`, `alt` und `title` auf allen handgepflegten Seiten für jede Prüfung unsichtbar waren — obwohl der eigene Docstring Meta-Descriptions als Prüfziel nennt. Zwei Synonyme schalteten Prüfungen still ab: Die Hall-Invariante kannte "driftfrei" nicht ("ab 20 € mit driftfreien Sticks" stand live), und `fremdbezug` übersprang 42 von 286 Wertstellen, sobald irgendein fremder Produktname in der Nähe stand. Meine **Geschwisterregel war dreifach falsch beschrieben**: als "Varianten desselben Modells" dokumentiert, tatsächlich Marke+Typ, womit fünf GameSir-Produktlinien wechselseitig als Varianten galten. Und auf der Startseite standen an vier Stellen **"100+ Controller getestet"** neben "40+ Modelle im Sortiment" — wir führen 42 und haben 13 getestet; die Kategorie-Kacheln nannten 7/9/6 gegen einen Hub-Bestand von 24/26/26. Alles auf gerechnete Werte mit Invariante. Endstand: **27/27 Fehlerklassen rot, 26/27 korrekte Sätze grün** (der eine Treffer war das Drift-Gate auf einer generierten Seite, also ein Messartefakt). **Achte Prüfrunde:** Ein **Einrückungsfehler in meinem eigenen Gate** — die §A6-Schwellenprüfung stand in der Tag-Schleife, meldete denselben Fehler 141 Mal und starb mit `NameError`, wenn `main.js` fehlt: Das Gate hätte genau dann geschwiegen, wenn die Datei weg ist, die es bewacht. **Lehre 11 zum dritten Mal nicht angewendet:** `llms.txt` nannte als einzige Stelle "28 Controller für iPhone" gegen fünf andere Stellen mit 24 — die Bestandszahl-Invariante war auf `index.html` festgenagelt; der Affiliate-Check las products.json, sitemap.xml und style.css nicht. Beides jetzt repoweit. **Die Hall-Invariante kannte 3 von 13 Schreibweisen** im Bestand (`Hall-Effekt` mit k 19×, `Driftfreie` groß 48×, `Hall-Sensorik` 17×) und nur Beträge in Fünferschritten. **Unbelegter Mess-Claim:** Runde 7 hatte "100+ Controller getestet" korrigiert und zwei Zeilen weiter "wir messen die Latenz für jeden Controller" stehen lassen — im ganzen Repo stehen vier ms-Werte, keiner auf einer Produktseite. Dazu verlinkte "Alle 13 getesteten Controller" auf eine Top-10-Seite. **Drei Generatoren las kein Gate**, und `gen_longtail.py` hatte keinen `__main__`-Guard — ein Import schrieb Dateien, deshalb gab es für die 10 Longtail-Seiten keinen Zeichenvergleich. Jetzt hat es beides. Endstand: **32/32 Fehlerklassen rot über acht Quellen, 30/30 korrekte Sätze grün.** **Neunte Prüfrunde — eine ganz neue Ebene:** Acht Runden haben Produktwerte geprüft, keine Zeile las je die **Aussagen darüber, wie und wann sie entstehen**. Genau dort lagen die schwersten Befunde: "Preise wöchentlich geprüft" bei zehn Wochen Abstand (21.07. → 30.09.), "Preise & Specs laufend geprüft" im Footer von 109 Seiten, **fünf verschiedene Datenstände gleichzeitig live** (Juni/Juli/August/September/30.09.) und 19 Seiten mit "Stand Juli 2026", die Preise tragen, die erst am 30.09. entstanden. Dazu "Über 100 Geräte getestet" auf der Bestenliste und "42 getesteten Produkten" an drei Stellen. Der Datenstand hat jetzt **eine** Quelle plus Invariante über alle 27 Stellen, Frequenz-Zusagen werden rot. **Zweiter Einrückungsfehler, spiegelbildlich zu Runde 8:** Die Hall-Schleife lief außerhalb ihres Guards und starb mit `NameError`, sobald kein Hall-Produkt gefunden wurde — alles danach lief nie. **Die Wortliste war zum zweiten Mal unvollständig:** Ich hatte in Runde 8 "per grep gesammelt" notiert, aber nach den Begriffen gegrept, die ich schon kannte — `Hall-Sticks` mit **98 Vorkommen** fehlte. Und die in Runde 4 getrennten Ozkak-/Toaluea-Namen standen in den **vorgerenderten** Seiten noch identisch (8 Stellen, eine davon im ItemList-Schema, dazu ein §A2-Widerspruch zwischen statischer und hydratisierter Fassung). **Zehnte Prüfrunde — die schwersten Funde standen im Bild und im Footer:** `assets/img/products-real/gamesir-g8.jpg` und `-2.jpg` sind **ASUS-ROG-Werbebilder** (ROG-Logo auf dem Display, "FOR THOSE WHO DARE", ROG-Mauspad) und liefen an drei Stellen als GameSir G8 Galileo — darunter als **Hero des Testsieger-Reviews** und auf der Startseite unter "Testsieger · GameSir G8 Galileo". Darüber stand die Überschrift "**Echte Fotos statt Pressebilder**". Alle sechs Verweise auf lokale Pressebilder zeigen jetzt auf die Amazon-Produktbilder, die Claims sind ersetzt. Im Footer aller 109 Seiten standen "**Bestpreis-Links / Direkt zum günstigsten Händler**" (es gibt genau einen Händler) und "**Offizieller Amazon-Partner**" (von den PartnerNet-Bedingungen untersagt). **Pflichtangaben existierten ohne JavaScript nicht:** Der Footer wurde ausschließlich per `main.js` injiziert, statisch fand sich ein Impressum-Link auf 4 von 109 Seiten, ein Datenschutz-Link auf 1 — §A2 und §C2. Jetzt statisch in allen 109 Seiten und in beiden Generatoren, mit Gate. **Aus der eigenen Browser-Gegenprobe:** `main.js` wurde ohne Versionsparameter eingebunden, wiederkehrende Besucher hätten die korrigierten Claims erst nach Cache-Ablauf gesehen — jetzt Inhalts-Hash plus `scripts/bump_asset_version.py` plus Gate. Dazu 18 `dateModified` und 88 Sitemap-`lastmod` auf Juli/August, während die sichtbare Fassung September sagt (Google liest die maschinenlesbare), "laufend gepflegt" als Frequenz-Zusage an 5 Stellen, eine doppelt gegen `worksOn` falsche Tablet-Schwelle, "Backbone Backbone Pro" auf 8 Seiten (Generator-Verkettung), und "Testsieger" für drei verschiedene Produkte.

---

## Nächster geplanter Schritt

**Stand 20.12.: Pinterest steht, Google ist als Hauptkanal abgeschrieben.** Die Messung ist
eindeutig: drei Monate, 1 Klick, 222 Impressionen, Ø Position 49,2, und von 80 Queries
liegt keine in den Top 20. Die beste steht auf 23,0 mit einer Impression. Es gibt nichts,
was sich über Titel oder Snippets heben ließe, weil nichts in Reichweite ist.

**Das Konto ist vollständig eingerichtet:** `de.pinterest.com/smartphonecontroller`,
Unternehmenskonto (Typ Content-Creator, Ziel Website-Traffic), Bildmarke als Profilbild
(`assets/img/brand/logo-mark.svg` — die Marke hatte vorher **kein** Logo), Kurzinfo mit
Keywords, Domain über Meta-Tag in `index.html` verifiziert. Zwei Pinnwände, sechs Pins,
alle mit Ziel-URL und von Pinterest selbst angehängtem `utm_source=Pinterest`.

**Stand nach Satz B (20.12., zweites Paket):** Zwölf Pins stehen, zwei Pinnwände,
Vorlage B zeigt das Foto statt es zuzudecken. Pin-Sprache ist entschieden: immer deutsch.
Die sechs neuen Pins zielen auf Blog-Seiten, nicht auf Vergleichs-Hubs, also auf
Informationsabsicht statt Kaufabsicht. Das ist Absicht: Pinterest-Nutzer sammeln, sie
kaufen nicht im ersten Klick.

**Nächster Schritt, unverändert ein Warten:** In 7 bis 14 Tagen die ersten
Pinterest-Zahlen lesen (Impressionen und Outbound-Klicks pro Pin, Satz A gegen Satz B)
und daraus entscheiden, welche Pin-Sorte nachgebaut wird. Erst danach mehr Pins, nicht
vorher auf Verdacht. Beide Vorlagen stehen, ein weiterer Satz kostet nur noch Text.
Der Vergleich ist jetzt belastbar, weil Satz A und Satz B dasselbe Bildmaterial
unterschiedlich einsetzen.

**Wartungspunkt:** Veröffentlichte Pins tragen Preise. Ändert sich der Datenkern, meldet
`gen_pins.py --check` das zwar, die bereits hochgeladenen Pins müssen aber von Hand
ersetzt werden. Betroffen sind de-sleeves, de-kuehler, de-budget, de2-hall, de2-preis
und de2-geschenk.

**Braucht Yasin:** die Pin-Sprache (Deutsch zuerst oder Englisch parallel, Begründung im
Protokoll), die Pinterest-Tag-Frage (Conversion-Pixel = Consent-Thema), dazu weiterhin die
abxylute-S8-Frage und die vier unbelegten Gewichtsangaben.

**Offener Merkposten:** Die Pins tragen Preise. Ändert sich `products.json`, meldet
`python3 scripts/gen_pins.py --check` das, aber die **bereits veröffentlichten** Pins auf
Pinterest ändern sich nicht von selbst und müssen dann ersetzt werden.

---


**Stand 01.11. (drittes Paket): `/controller/tablet/` ist gebaut, 131 → 650 Wörter.** Neu `scripts/gen_tablet_hub.py` und `scripts/seitenbau.py` als geteiltes Modul (Grammatik aus P-19, Schema-Renderer, Mass-Gate, Beleg-Umgebungsprüfung). Die Extraktion ist AST-geprüft verhaltensneutral, `gen_vergleich.py` und `gen_zubehoer_sections.py` erzeugen unverändert dieselben Dateien.

**Zwei Bestandsfehler waren wichtiger als die Wortzahl.** Der Hinweiskasten der Seite empfahl für Tablets ein Modell, das zugleich ihre erste Karte ist, als Alternative zu Clip-Controllern. Und `blog/controller-fuer-tablet/` behauptete an vier Stellen, zwei davon im FAQPage-Schema, es gebe unterhalb des G8 Plus keine Tablet-Angabe (der Kishi Ultra kostet 63 €) und driftfreie Sticks plus Tablet-Freigabe verbinde „genau ein Modell" (der V3 Pro hat TMR). Vier Stellen korrigiert, vier VERBOTEN-Einträge dagegen.

**Fünf Prüfrunden, 11 Blocker, alle berechtigt.** Zwei Lehren wiegen schwer: Ich habe in Runde 2 den gemeldeten Absatz repariert und den strukturgleichen danebenstehen lassen (dieselbe Lehre wie beim Zubehör-Ast, am selben Tag). Und ich habe „18 Gates exit 0" gemeldet, während die Idempotenzprobe von 0 auf 1 Befund gestiegen war, weil ein Beleg auf eine Datei unter `brain/` zeigte. Rückfluss: **P-19 Mechanismen 6 bis 8**, Katalog v5.9.

**Deployed** als `579d56e`, CI grün, beide Seiten HTTP 200, über beide 0 Treffer für die vier widerlegten Sätze, IndexNow 111 URLs HTTP 200.

**Nächster Schritt:** GSC-Lauf 9 abwarten (Checkliste in `04-loops/gsc-loop.md`, Punkt 1 ist die Positions-Spalte). **Braucht Yasin:** die abxylute-S8-Frage (Datenkern widerspricht sich selbst, Details in LOOP-STATE) und die vier unbelegten Gewichtsangaben.

---

**Stand 01.11. (zweites Paket des Tages): Der Zubehör-Ast ist gebaut.** `/zubehoer/handy-kuehler/` 163 → 986 Wörter, `/zubehoer/finger-sleeves/` 168 → 881, `/zubehoer/trigger/` 294 → 1327, der Hub 41 → 484. Alles aus `scripts/gen_zubehoer_sections.py`, redaktionell bleibt nur die Textführung.

**Der Inhalt ist ein Befund, kein Fülltext:** Zubehör ist der am schwächsten bewertete Teil des Sortiments (vier der 14 Artikel unter 3,8 Sternen, in der Tabelle grau), in zwei der drei Kategorien ist das teuerste Produkt das am schlechtesten bewertete, und das meistbewertete Produkt der ganzen Site ist ein 14-Euro-Set Finger Sleeves mit 3.167 Bewertungen.

**Sieben Prüfrunden, 15 Blocker, alle berechtigt.** Vier davon waren Aussagen, die stärker waren als die Daten (eine behauptete Akku-Abwesenheit, „die einzige erlaubte Hardware-Hilfe", eine Dickenangabe für sieben Sets, von denen nur vier eine nennen, ein Superlativ mit zu weitem Geltungsbereich). Acht waren Fehler, die ich beim Beheben des vorigen eingebaut habe. Keiner ging live. Rückfluss: **Pattern P-19, zahlgebundene Prosa**, Katalog v5.8.

**Die benannte Grenze:** Drift- und Mass-Gate prüfen Zahlen, das Aussagen-Gate prüft Verhältnisse im Datenkern. Ein Satz ohne Zahl und ohne Produktverhältnis passiert alle drei. Rund ein Dutzend stehen im Text (Regeln fremder Spiele, Technik-Allgemeinplätze), zweimal gegen die eigenen Blog-Artikel gekreuzt und heute widerspruchsfrei. Sie driften unbemerkt, falls sich die Spielregeln ändern.

**Deployed** als `48cce16`, CI grün, alle vier Seiten live mit HTTP 200 geprüft, IndexNow 111 URLs HTTP 200.

**Nächster Schritt:** GSC-Lauf 9 abwarten (Checkliste in `04-loops/gsc-loop.md`, Punkt 1 ist die Positions-Spalte). Erfolgskontrolle für dieses Paket: Wächst `/zubehoer/handy-kuehler/` über seine 18 Impr./28T? In der Warteschlange stehen zwei Folgefunde aus derselben Messung: die 6-Finger-Beschreibung auf `produkte/ozkak-6finger/` und `/controller/tablet/` mit 131 Wörtern.

---

**Stand 01.11. (erstes Paket): GSC-Lauf 8 ausgewertet. Der nächste Bauschritt heißt Zubehör-Ast, nicht Titles.**

Die Daten haben die Reihenfolge umgeworfen. Geplant war Maßnahme 5 der Bücher-Synthese (Titles auf Klickrate). **Die ist mit Ø Position 52,3 und 82 Impressionen in 28 Tagen nicht machbar** und bleibt geparkt, bis eine Seite in den Positionen 5-20 steht: Position 52 ist Ergebnisseite 5 bis 6, eine Title-Änderung dort erzeugt über Monate kein vom Rauschen unterscheidbares Signal.

**Korrektur eines eigenen Fehlers (18.10.):** Ich hatte geschrieben, Maßnahme 5 ziele auf „Positionen um 18". Diese Zahl stammt aus der CLAUDE.md-Kurzfassung vom 18.07., also aus der New-Site-Boost-Phase vor dem Einbruch am 25.07. Seit Lauf 4 liegen die Positionen zwischen 41,8 und 56,4. Der Unterschied entscheidet über den nächsten Hebel: Bei 18 wäre #5 richtig gewesen, bei 52 ist sie Arbeit ohne Messpunkt.

**Stattdessen gebaut wird der Zubehör-Ast** (Begründung und Messung in `raw/gsc/2026-11-01.md`): `/zubehoer/handy-kuehler/` ist mit 18 Impr./28T die stärkste Seite der Site und hat 163 Wörter, der Hub darüber 41. Dasselbe Muster wie Lauf 6 (mini-gamepad, 118 W) und Lauf 7 (vier Marken-Seiten, 59-138 W), beide Male hat der Ausbau die Nachfrage gehalten. Reihenfolge: handy-kuehler zuerst (trägt die Nachfrage), dann finger-sleeves und der Hub, dann `/controller/tablet/` (131 W). Meta-Freeze beachten: handy-kuehler ist jetzt Impressions-Träger, also Body ausbauen, Title/Description nicht anfassen.

**Offen bei Yasin, blockiert nichts:** (a) die vier unbelegten Gewichtsangaben inkl. des Selbstwiderspruchs auf der Turtle-Beach-Atom-Seite (181 g in der Spec-Tabelle gegen 140 g in der Pro-Liste), (b) für Lauf 9 die Positions-Spalte pro Query — sie allein entscheidet, ob Maßnahme 5 wiederbelebt wird.

---

**Stand 06.10. (zweites Paket des Tages): Maßnahme 9 der Bücher-Synthese ist gebaut — die Vergleichsseiten.** Damit sind **13 von 15** Maßnahmen erledigt; offen bleiben nur noch #5 (Titles auf Klickrate, braucht GSC-Daten und das Ende des Meta-Freeze) und #6 (die „After"-Phase, als einzige mit Aufwand „hoch" eingestuft).

**Die Prämisse war verfallen, und das hat die Reihenfolge bestimmt.** Die Synthese begründete die Maßnahme mit „die GSC-Daten zeigen Nachfrage nach mehr". Nachgemessen über alle sieben Läufe: Duell-Queries gab es **genau einmal** (Lauf 6, zwei Queries, je eine Impression), für beide existiert längst eine Seite, und in Lauf 7 taucht keine Vergleichsseite mehr auf. Also erst die fünf vorhandenen gut machen, dann zwei neue — statt zehn weitere thin Pages zu bauen. Zweites Mal nach B5 derselbe Fall.

**Der Befund war die achte Renderstelle.** Die fünf Duelle waren handgeschrieben: 100 bis 384 → 321 bis 391 Wörter, **beide Spannen nach derselben Vorschrift** (Text in `<main>`, `<script>`/`<style>` entfernt, Tags durch Leerzeichen, Tokens über einem Zeichen). Die erste Fassung nannte „103 bis 428" aus einer Messung ohne angegebene Vorschrift — und ein Prüfer konnte sie deshalb nicht reproduzieren. Drei der fünf Seiten lagen mit 100, 111 und 186 Wörtern unter der B6-Marke von 190, es waren also drei Thin Pages (drei davon dünner als die Bestenlisten vor B6), **18 verschiedene Zeilen-Labels** über fünf Tabellen, **die Amazon-Bewertung auf zwei von fünf Seiten**, Verfügbarkeit auf keiner — obwohl der Backbone Pro in einem Duell steht und nicht kaufbar ist. Jetzt kommen Tabelle, Siegerbox und Gegenrede aus `scripts/gen_vergleich.py`; redaktionell bleiben Paarung, Sieger und Urteil. **In vier von sieben Duellen ist der gewählte Sieger der schwächer bewertete** — das steht jetzt auf jeder Seite. Umfang 321 bis 391 Wörter (Messvorschrift: Text in `<main>`, `<script>`/`<style>` entfernt, Tags durch Leerzeichen ersetzt, Tokens mit mehr als einem Zeichen gezählt — ohne angegebene Vorschrift ist eine Wortzahl nicht nachprüfbar, und drei Prüfrunden haben genau daran Zeit verloren), je drei Abschnitte, drei Header-Zellen, mindestens drei interne Links. Pattern **P-18** (jetzt mit sechs Pflicht-Mechanismen), Katalog v5.7, Gate 15.

**Zwei neue Duelle**, beide markenintern und beide mit Bewertungs-Umkehr: Kishi V3 vs. Kishi V3 Pro (46 € Aufpreis, der günstigere ist besser bewertet) und G8 Galileo vs. G8 Plus (vier Euro, 4,2 gegen 4,1). Neue Duelle entstehen ab jetzt als Definition, nicht als kopierte Datei.

**Dabei aufgefallen (§A5, eigenes Arbeitspaket):** **Sieben Gewichtsangaben stehen in der Prosa und in keinem Feld des Datenkerns** — 230 g (G8 Galileo), 195 g (Kishi V3), 250 g (X3 Pro), 181 g (Turtle Beach), 160 g (Backbone Pro), 245 g (G8 Plus), 140 g. Belegt sind nur 135 g und 138 g. Die 230 g hatte ich am Morgen desselben Tages selbst als unbelegt protokolliert und den Chip entfernt — die Zahl stand weiter in sechs Prosa-Stellen, und ich hätte sie beim Schreiben fast ein siebtes Mal übernommen.

**Prüflauf Runde 3: FREIGABE NEIN, vier Blocker — und er hatte in allen vier recht.** Zwei davon waren Widersprüche zwischen einer neuen Vergleichsseite und einer eigenen Testseite, also der Schaden, den eine Vergleichsseite anrichten kann: Sie stellt zwei Produkte nebeneinander und widerspricht dabei dem, was die Site über dieselben Produkte schon sagt.
- **B1 Pass-Through beim G8 Plus.** Meine neue Seite schrieb „✗ Nein" und darauf aufbauend „Der G8 Plus hat beides nicht", die Testseite „✓ Pass-Through-Charging". Selbst am Listing nachgesehen: **B0FYQ1SHHS sagt „unterstützt das Durchladen"** — die Testseite hatte recht, meine Seite lag falsch, der ganze zweite Absatz stand auf der falschen Prämisse. Korrigiert, Prosa neu.
- **B1b die Klinke ohne Beleg in beide Richtungen.** Dieselbe Testseite sagte im Urteilskasten „3,5-mm-Audio" und drei Zeilen weiter „✗ Kein 3,5-mm-Anschluss" — sichtbarer Selbstwiderspruch auf einer Kaufseite. Das Listing nennt keines von beidem, also ist **beides** weg und die Tabelle sagt „keine Angabe". Dasselbe im Kishi-Ultra-Duell.
- **B2 die 230 g ein zweites Mal.** Die Vergleichsseite sagte korrekt „GameSir nennt gar kein Gewicht", die Testseite „✗ Mit ~230 g etwas schwerer". Fehler saß in der Testseite. Nachbarfund: Die G8-Plus-Review verglich „schwerer als G8 Galileo (245 g)" gegen ein Gewicht, das es nicht gibt. Beide durch belegte Schwächen ersetzt (§A6 bleibt bei ≥2). Und weil dieselbe Zahl zweimal im Blog stand, ist sie auch dort raus.
- **B3 die Kauf-Knöpfe ohne Styling.** `.cta-pair` stand im Markup **aller sieben** Seiten, die CSS-Regel nur im `<style>` von zwei: Auf fünf Seiten klebten die Affiliate-Knöpfe aneinander, direkt auf dem Geldweg. Regel jetzt einmal in `style.css`.
- **B4 messbar falsche Exklusivaussage.** „der einzige Controller in unserem Sortiment, der sich auch kabellos koppeln lässt" — **17 von 42** tragen Bluetooth oder BT in `Verb.`. Satz raus, samt „und dabei 40 Stunden durchhält" (unbelegt) und der Stelle im `claim`.

Nachgezogen: Der **`claim` des G8 Plus** behauptete „der einzige der Marke mit Switch-Betrieb" (am Listing nicht auffindbar, weg; die andere Hälfte stimmt nachgemessen: fünf GameSir, einer mit BT). **„Zusatztasten: 0"** behauptete auf drei Seiten Abwesenheit aus einer Datenlücke, heißt jetzt „keine Angabe". **Fünf Generator-Fehler**, die kein Gate gesehen hätte: Kopfzeile ohne `<th>` (drei Seiten verloren ihre Header-Zellen), ein zweites Markerpaar wäre unbemerkt stehen geblieben, `if befunde:` gegen die globale Liste übersprang nach dem ersten Fund alle weiteren Duelle, `len()` verglich Zeichen statt Plattformen, und die Prosa konnte von der Definition abdriften (beim Korrigieren von B1 selbst passiert). **Drei davon mit eigenem Gate** (zweites Markerpaar, Prosa-Drift, Header-Zellen), die zwei anderen sind Logikkorrekturen ohne Befund und werden nur als Blockdrift rot — die erste Fassung dieser Zeile behauptete Gate-Schutz für alle fünf. Rot/Grün: **6 Fälle, 0 falsch.**

**Prüflauf Runde 4: wieder NEIN, und der Satz aus dem Bericht trifft den Kern — „fünf der sechs Blocker liegen in Bereichen, die kein Gate abdeckt (freie Prosa, `merkmale`-Zellen)."** Alle Gates waren grün. Der Generator hatte die Rechenfehler geschlossen, die Behauptungsfehler nicht.
- **Lehre 7 aus dem eigenen Protokoll selbst verletzt, auf derselben Seite, auf der ich sie aufgeschrieben hatte.** „Switch-Betrieb" beim G8 Plus aus products.json entfernt und an **zehn weiteren Stellen** stehen gelassen (`kurzurteil` und `urteil` der Definition, zwei Vergleichsseiten, dreimal Marken-Hub inkl. FAQPage-Schema, Product-Schema-`description` der Testseite, Tablet-Blog, Scuf-Nomad-Seite). Dasselbe bei den **„40 Stunden"** des Backbone Pro: aus dem Claim raus, auf drei Seiten weiter behauptet, eine wieder in einem FAQPage-Schema. Alles nachgezogen.
- **Zweite falsche Exklusivaussage, diesmal von mir gebaut:** „der einzige GameSir, der auch kabellos kann" — der X2s Bluetooth kann es auch. Richtig ist nur „kabelgebunden **und** kabellos". Meine eigene Gegenmessung hatte sie bestätigt, weil ich auf `BT` in `Verb.` geprüft habe und beim X2s dort `Bluetooth` steht. **Ein Messfehler in der Gegenprobe ist schlimmer als keine Gegenprobe.**
- **Die Prosa behauptete weiter, was die Tabelle als „keine Angabe" führte** (drei Stellen: „hat davon nichts", „gar nicht hat", „hat beides nicht") — dasselbe Muster wie B1, eine Zeile tiefer.
- **Das Loch, durch das B1 kam, ist jetzt zu.** `merkmale` nahm der Generator ungeprüft („ein Premium-Look ist keine Messung"). Nur ist ein „✗" keine Einschätzung, sondern eine Tatsachenaussage. **Von 17 `✗`-Zellen hielten sieben der Prüfung stand.** Neue Regel als Gate: Jede `✗`-Zelle braucht `belege: {Label: (Datei, Suchtext)}`, das Gate liest die Datei und verlangt den Text; ohne Beleg heißt die Zelle „keine Angabe". Vier Kabellos-Zeilen ganz gestrichen, weil die abgeleitete Zeile „Verbindung" dasselbe aus products.json sagt.
- Drei weitere Gate-Löcher: vertippter Slug bei einer neuen Seite blieb stumm (Reihenfolge gedreht: erst Daten, dann Datei) · die Drift-Prüfung deckte 2 von 7 Seiten ab und nur `abschnitte`, jetzt auch `lead` und `kurzurteil` (dort stand einer der Switch-Sätze) · zwei Auskünfte über dasselbe Bauteil in einer Tabelle („Sticks: keine Angabe" neben „Hall bei den Sticks: nur bei den Triggern").
- **Beim Aufräumen fing das Gate zwei meiner Handkorrekturen:** Der Marken-Hub-Satz gehört `gen_brand_sections.py`, der Scuf-Nomad-Satz `gen_content.py`. Ein Generatorlauf hätte beide zurückgedreht. §A1, zum zweiten Mal nach dem 30.09. von der Maschine gefunden, nicht von mir.
- Rot/Grün für das Beleg-Gate: **4 Fälle, 0 falsch.** **`verify.py` ist das Pflicht-Gate und startet acht Prüfungen selbst** (`gen_bestenliste`, `gen_brand_sections`, `gen_preisfrage`, `gen_vergleich`, `sync_guenstiger`, `sync_hublinks`, `sync_positionierung`, `sync_zeitversprechen`). Von Hand laufen davor `audit_prosa`, `sync_product_values --audit`, `sync_footer`, `sync_lesezeit`, `sync_kompat`, `css_kaskade`, `gen_pages`, `sync_header` und `preiswelle`. Alle exit 0. **Gezählt statt geschätzt: 17 Skripte haben ein wirksames `--check`/`--audit`**, zwei (`gen_hubs`, `gen_longtail`) lehnen das Flag jetzt ausdrücklich ab, statt es zu ignorieren und zu schreiben.
- **Ehrlicher offener Punkt:** Für `✗`-Zellen steht die Lehre jetzt in einem Gate. **Für freie Prosa gibt es weiter keins** — die Switch- und 40-Stunden-Sätze hat ein Prüfer gefunden, keine Maschine.

**Prüflauf Runde 5: drittes NEIN, fünf Blocker, und der Bericht nennt den gemeinsamen Nenner — „Die fünf Blocker liegen samt und sonders außerhalb dessen, was die Gates prüfen: Meta-Tags, Prosa gegen Tabelle und `✓`-Behauptungen ohne Beleg."**
- **Die Beleg-Pflicht hatte eine Hälfte vergessen.** Sie griff bei `✗` am Zellenanfang. Zwei falsche **positive** Behauptungen liefen durch: **`Chroma-RGB ✓ Ja`** für den Kishi V3 Pro (Chroma ist im Repo nur für den Kishi **Ultra** belegt; der einzige Chroma-Eintrag im Datenkern ist der *Phone Cooler Chroma*) und **`App: GameSir Nexus`** (genau ein Treffer im ganzen Repo, nämlich diese Zelle, während die eigene Testseite „✓ Keine App-Pflicht, kein Abo" sagt und meine Zeile diese belegte Aussage ersetzt hatte). **Jetzt braucht jede der 23 `merkmale`-Zeilen einen Beleg** — `{'a': (Datei, Suchtext), 'b': …}`, seitengebunden, weil eine Zeile meist auf beiden Seiten etwas behauptet. Für echte Einschätzungen steht `'EINSCHAETZUNG'`, und die darf dann kein Häkchen tragen.
- **Nach dem Pass-Through-Fix trugen zwei von drei Urteilen die alte Prämisse weiter.** Wenn beide G8 durchladen, kann „Laden während des Spielens entscheidet" nicht stehen bleiben. Absatz umgeschrieben, `kurzurteil` und `urteil` übersehen. Jetzt entscheiden Klinke, vier Euro und die bessere Bewertung.
- **„40 Stunden" lebte in drei Meta-Tags derselben Datei weiter**, aus der ich die Angabe aus Lead und Vorteilsliste entfernt hatte. Drei Stellen, die kein Leser sieht und jede Suchmaschine.
- **„Zwei Dinge, die der Backbone nicht hat"** auf der ältesten Vergleichsseite: Pass-Through belegt, Klinke nicht. *(Nachtrag 22.12.: Der Beleg war unsere eigene Nachteilsliste, und die war falsch. Der Backbone One lädt beim Spielen.)*
- **Informationsverlust in die andere Richtung:** „Sticks: keine Angabe" für den Backbone Pro, während seine Testseite „✗ Keine Hall-Effect-Sticks" sagt. Jetzt als belegte Zeile drin.
- Fund in meinem eigenen Fix: Die Unterdrückung doppelter Bauteilzeilen prüfte 60 Zeichen des gerenderten HTML und griff in den ersten Wert hinein; ein Spec-Text wie „TMR-Sticks + Hall-Effect-Trigger" hätte eine fremde Zeile **still** gelöscht. Jetzt nur das Label.
- Rot/Grün für die ausgeweitete Pflicht: **5 Fälle, 0 falsch.** Repoweite Gegenprobe über alle Blocker-Klassen: 0 Treffer. **Alle sieben „einzige"-Aussagen im Repo einzeln gegen products.json nachgezählt und korrekt.**

**Prüflauf Runde 6: viertes NEIN, sechs Blocker — und der Bericht nennt die Diagnose: „`verify.py`, `gen_vergleich.py --check` und `idempotenzprobe.py` sind gleichzeitig grün, während sechs Blocker live gehen würden."** Fünf saßen in Feldern, die der Generator genau einmal schreibt und danach nie wieder vergleicht.
- **Der schwerste Fund war mein eigener Beleg.** `RGB: ✓ Chroma` für den Kishi Ultra, belegt mit `('produkte/razer-kishi-ultra/index.html', 'Chroma-RGB')`. Diese Zeichenfolge steht auf der Seite **genau einmal**, nämlich unter `<h3>Schwächen</h3>`: „✗ Chroma-RGB ist Geschmackssache und für das Spielgefühl ohne Nutzen". Ein Häkchen auf einem dokumentierten Nicht-Vorteil, als Beweis die Zeile, die das sagt. Zeile entfernt. **Das Gate prüft jetzt die Umgebung des Treffers** (`✗`, `con-item`, `<h3>Schwächen`), und nur wenn die Zeile gar keine `✗`-Seite hat.
- **Vier Gate-Umgehungen, einzeln vorgeführt und alle exit 0:** leere Beleg-Liste (Schleife lief null mal) · leerer Suchtext (`'' in text` ist immer wahr) · verwaister Beleg ohne Zeile · falsch getypter Eintrag. Alle vier werden jetzt rot.
- **Die Lücke hinter Blocker 1:** Der Em-Dash im Titel war im Code behoben und stand weiter in **sechs Meta-Tags** der zwei neuen Seiten, weil der Generator bei bestehenden Dateien nur den Markerblock pflegt. „baumstabil=True" beweist genau das und nicht mehr. Das Gate vergleicht jetzt `<title>`, `og:title` und `twitter:title` gegen das `titel`-Feld.
- **Drei Urteile widersprachen der eigenen Seite:** „Klinke … überlegene Wahl" gegen eine Tabelle, die „keine Angabe" sagt · „Die Klinkenbuchse, vier Euro weniger … entscheiden" gegen einen Lead, der sagt „Die Entscheidung fällt woanders" · „deckt mehr Einsatzfälle ab" gegen eine identische Plattformen-Zeile und einen Gegner, der zusätzlich an Windows 11 läuft. **Das zweite habe ich in Runde 5 selbst eingebaut, beim Beheben des vorigen Widerspruchs.**
- **Ein Blocker war eine Korrektur, die ich zu weit getrieben hatte:** „✓ 2 Rücktasten + 2 Bumper" auf „✓ 2 Rücktasten" verkürzt, weil der Datenkern nur `Extra: 2 Rücktasten` führt. Der Beleg für die Vier stand in zwei FAQ-Stellen der Testseite („zwei Rücktasten plus zwei Bumper"), und 14 Seiten nennen vier. Zurückgenommen. **Eine belegte Zahl zu halbieren ist derselbe Fehler wie eine zu erfinden, nur in die andere Richtung.** *(Nachtrag 22.12.: Beim V3 Pro stimmt die Vier, beim einfachen Kishi V3 waren zwei richtig. Vierzehn eigene Seiten sind kein Beleg.)*
- Dazu zwei Scheinbelege: `'Gewicht'` war mit dem **Feldnamen** `"Gew."` belegt und hätte auch bei „999 g" gehalten (jetzt `'138 g'`); der Abo-Beleg nannte weder „Backbone+" noch den Monatstakt. Und eine Dopplung, die meine eigene Unterdrückungsregel nicht erfasste („Sticks" und „Hall-Trigger" über dasselbe Bauteil).
- Rot/Grün für die Umgehungen: **6 Fälle, 0 falsch.** 23 `merkmale`-Zeilen, 23 Beleg-Einträge, deckungsgleich. **`verify.py` ist das Pflicht-Gate und startet acht Prüfungen selbst** (`gen_bestenliste`, `gen_brand_sections`, `gen_preisfrage`, `gen_vergleich`, `sync_guenstiger`, `sync_hublinks`, `sync_positionierung`, `sync_zeitversprechen`). Von Hand laufen davor `audit_prosa`, `sync_product_values --audit`, `sync_footer`, `sync_lesezeit`, `sync_kompat`, `css_kaskade`, `gen_pages`, `sync_header` und `preiswelle`. Alle exit 0. **Gezählt statt geschätzt: 17 Skripte haben ein wirksames `--check`/`--audit`**, zwei (`gen_hubs`, `gen_longtail`) lehnen das Flag jetzt ausdrücklich ab, statt es zu ignorieren und zu schreiben.

**Nachlauf derselben Runde: zwei Blocker blieben, beide halb gemacht** — im generierten Feld behoben, in der ungegateten Prosa derselben Seite stehen gelassen („ist der flexiblere Controller … läuft auch am Tablet" neben einem Urteil, das genau diese Aussage verwirft; Chroma als „zweiter von zwei guten Gründen", nachdem Tabellenzeile und Kurz-Urteil bereinigt waren). Behoben. **Dazu zwei Gate-Löcher, die der Prüfer einzeln nachgemessen hat:** Ein Beleg durfte von einem **fremden** Produkt kommen (Probe: „V3 Pro ✓ Chroma" belegt auf der Kishi-**Ultra**-Seite, exit 0) und die **Zahl in der Zelle** hing an nichts (Probe: Zelle „999 g", Beleg weiter „138 g", exit 0). Beide jetzt rot, Rot/Grün 3 Fälle 0 falsch. Die erste Regel fand beim Einbau sofort zwei echte Fälle: Mein Rücktasten-Beleg kam von der **V3**-Seite und stand in zwei Duellen, an denen der V3 nicht teilnimmt. Daraus die bessere Fassung: **„✓ 4 frei belegbare"**, belegt auf der eigenen Seite jedes beteiligten Geräts. **Offen:** products.json führt als Chip `Extra: 2 Rücktasten` — eine Abkürzung, kein Widerspruch (zwei Rücktasten plus zwei Bumper), gehört beim nächsten Listing-Abgleich geklärt.

**Eigener Prozessfehler, zweimal:** Ich habe in den Arbeitsbaum geschrieben, während ein Prüfer darin gelesen hat. In Runde 4 waren zwei Befunde beim Nachmessen schon weg; in Runde 6 schrieb der Prüfer seinen Bericht gegen einen Stand, der fünf Minuten später nicht mehr existierte, sah dabei ein sekundenlang **rotes** `verify.py` und bekam vier falsch-rote Fälle in der Links-Batterie. **Macher ≠ Prüfer heißt auch: Während der Prüfer liest, wird nicht geschrieben.** Die mutierenden Batterien machen es noch gefährlicher — sie hätten meine Edits überschreiben können.

**Prüflauf Runde 7: fünftes NEIN, fünf Blocker — diesmal auf einem nachweislich stehenden Baum** (Hash und Inhaltshash identisch am Anfang und Ende der Prüfung; der Prozessfix hat gehalten).
- **Der wichtigste Fund trifft die Regel von Runde 6.** „Ein Beleg muss zu `a` oder `b` gehören" prüfte `v['a'] in quelle` — und `'razer-kishi-v3'` steckt in `'razer-kishi-v3-pro-review'`. **Die Regel war durch einen Slug-Präfix umgehbar und wurde in genau diesem Stand umgangen:** Die Zusatztasten-Zeile von `g8-galileo-vs-kishi-v3` behauptete etwas über den Kishi **V3** und war auf der Seite des **V3 Pro** belegt, bei grünem Gate. Jetzt wird der Ordnername exakt verglichen; die reparierte Regel hat den Fall beim ersten Lauf selbst gemeldet.
- **Zwei Umgehungen derselben Bauart:** `'38' in '138 g'` ließ eine halbierte Zahl als Teilstring durch (jetzt mit Wortgrenzen), und `'EINSCHAETZUNG'` befreite jede Zahl von der Belegpflicht (Probe: Zelle „12 g" gegen „4000 g", null Befunde).
- **Noch ein „Sensa".** Nachdem Chroma vom V3 Pro genommen war, schrieb ich dem Kishi **Ultra** „Sensa HD Haptik" zu. Alle 14 „Sensa"-Treffer im Repo gehören dem V3 Pro; die Ultra-Seite nennt das Wort nie. Dieselbe Fehlerklasse, in Spiegelrichtung, auf der Seite, die dafür schon zweimal nachgebessert war.
- **Ein Kaufgrund ohne Tabellenzeile wurde zur Tabellenzeile:** „Windows-11-Betrieb" stand nur in der Prosa, weil `worksOn` keinen Windows-Schlüssel kennt. Jetzt als belegte redaktionelle Zeile. Das ist der Zweck von `merkmale`.
- **Die Heuristik, die still gelöscht hätte:** Meine Unterdrückung doppelter Bauteilzeilen arbeitete auf Teilstrings im Label — ein Label „Preis-Leistung" hätte die gerechnete Preiszeile ohne Befund entfernt. Jetzt deklariert die Definition sie ausdrücklich (`'ersetzt'`), selbst gegatet. **Die Umstellung legte sofort eine Dopplung frei, die die Heuristik zufällig verdeckt hatte.**
- **Drei eigene Gates abgeschossen beim Schließen eines vierten Lochs:** `gen_hubs` und `gen_longtail` nahmen `--check` schweigend an und schrieben (der Prüfer hat damit beim Prüfen geschrieben). Meine Wache stand auf Modulebene und griff beim **Import** — `sync_guenstiger`, `sync_positionierung` und `sync_hublinks` importieren `gen_hubs` und laufen selbst mit `--check`. Sie gehört in `__main__`.
- **Meine eigene Dokumentation hatte drei falsche Zahlen:** „alle 23 Zeilen" bei damals 22, eine kaputte Mechanismus-Nummerierung in P-18 (1, 2, 3, **5, 6, 4**) und **drei verschiedene Gate-Zahlen in zwei Dateien**. Jetzt nennt sie die **Liste** der Gates statt einer Zahl.
- Rot/Grün: **6 Fälle, 0 falsch.** Siebter Proben-Durchgang, 41 Fälle insgesamt, 0 falsch.

**Prüflauf Runde 8: sechstes NEIN — und der schwerste Befund wiegt mehr als die drei Blocker: Die Beleg-Regel prüfte, aus welcher DATEI ein Beleg kommt, nie über WELCHES PRODUKT darin er etwas sagt.** `products.json` war unbedingt freigegeben, also war eine Datei mit allen 42 Produkten ein Freifahrtschein für jede Zeichenfolge. Der Prüfer hat fünf Umgehungen vorgeführt, alle exit 0: „Chroma 12 LEDs" für den V3 Pro (gehört dem *Phone Cooler*), „138 g" für den V3 Pro (gehört dem *Backbone One*), „Windows 11" für den G8 Plus belegt auf der Seite des **V3 Pro**, „Sensa HD" für den V3 statt den Pro, „TPSiV" für den G8 Plus von der **Ultra**-Seite. **Genau so sind Chroma und Sensa entstanden.** Die Regel ist jetzt **seitengebunden** (`{'a': (Datei, Suchtext), 'b': …}`): eigener Beleg je behauptender Seite, Ordnername muss zu *ihrem* Produkt passen, und in products.json wird nur das Objekt dieses Produkts durchsucht. Die Entwicklung dieser einen Prüfung über sechs Runden steht als Kommentar im Code, weil jede Stufe von einem echten Fehler erzwungen wurde.
- **Das Urteil ist nicht mehr ungegatet.** Probe: ein `urteil` mit „9000 mAh Akku, Chroma-RGB und wiegt 12 g" ergab null Befunde — für die Zeile, die den Kauf trägt. Jetzt muss jeder **Messwert** (Zahl plus Einheit) in `lead`, `kurzurteil` und `urteil` in der Tabelle oder im Datenkern der beiden Produkte stehen. Bewusst nur messende Zahlen: Jede Ziffer zu prüfen hätte sieben Fehlalarme erzeugt (Modellnamen „G8", „V3", Jahreszahl), die enge Fassung null.
- **Markennamen gehören ihrem Gerät** — die Prüfung, die beide Namensfehler dieses Pakets gefangen hätte: `Sensa` → V3 Pro, `Chroma` → Kishi Ultra und Phone Cooler, `TPSiV` → Kishi Ultra, `Backbone+` → die zwei Backbones.
- **Drei Blocker:** `kishi-ultra-vs-g8-plus` nannte vier Kaufgründe ohne Tabellenzeile (drei stehen wörtlich in der Stärken-Liste der eigenen Produktseite und sind jetzt belegte Zeilen; der vierte stand nur in einer FAQ und ist raus) · **das Backbone+-Abo ist für den Backbone One keine Pflicht** (eigene FAQ: „du kannst den Controller problemlos ohne Abo nutzen", Spec `App: kostenlos` auf zehn Seiten) — meine Zelle und mein Satz machten daraus eine Pflicht · „was ein Handy-Aufsatz sonst nicht kann: haptisches Feedback" ist vom eigenen Repo widerlegt, der Kishi Ultra hat sie, und eine Seite **dieses Pakets** verkauft sie.
- **Vier falsche Zahlen in meiner eigenen Dokumentation:** „elf von 42 tragen Bluetooth" (es sind **17**, die Elf entstand durch genau den Messfehler, den dieselbe Datei zwei Absätze weiter als Lehre notiert), „19 verschiedene Zeilen-Labels" (**18**), kaputte Mechanismus-Nummerierung, und `verify.py` sprach von „fünf Direktvergleichen" bei sieben. Dazu der Rückweg aus Runde 7 auf drei von sieben Seiten **außerhalb** des `.container`, also randlos über die volle Breite.
- Rot/Grün: **6 + 4 Fälle, 0 falsch.** Neun Proben-Durchgänge, 51 Fälle, 0 falsch.
- **Offen und benannt:** Der Chip `Sticks: "TMR + Sensa-HD-Haptik"` vermischt zwei Eigenschaften, weshalb auf zwei Seiten „Sticks" und „Haptik" dasselbe Wort tragen. Gehört in den nächsten Listing-Abgleich.

**Prüflauf Runde 9: siebtes NEIN, vier Blocker — einer davon mein Fix aus Runde 8.** Zum dritten Mal habe ich beim Beheben eines Widerspruchs den nächsten erzeugt: „das der Backbone Pro **laut seiner eigenen Testseite nicht hat**: haptisches Feedback" — die Testseite nennt Haptik an **null** Stellen, sagt also nichts und kann keine Abwesenheit dokumentieren. Wörtlich der §A5-Punkt, den dieses Paket neu in die Constitution geschrieben hat.
- **Zwei Blocker auf einer Zeile, die neun Runden niemand gelesen hat:** `Abo nötig? | ✗ Backbone+ (€/Mon.)` behauptete eine Pflicht. Dagegen: die eigene FAQ („du kannst den Controller problemlos ohne Abo nutzen"), der Spec `App: kostenlos`, drei weitere Repo-Stellen — und **der eigene Beleg**, der den Qualifier trägt, den die Zelle weggelassen hat („für Cloud-Gaming"). **Das Gate prüfte, dass der Belegtext existiert, nicht dass die Zelle seinen Geltungsbereich wiedergibt.**
- **Und einmal die Gegenrichtung:** `Sticks | keine Angabe` für den Backbone One, während die Site „✗ Keine Hall-Effect-Sticks" an vier Stellen dokumentiert — auf der Entscheidungszeile. Denselben Fall hatte ich ein Duell weiter schon gelöst und hier stehen gelassen.
- **Vier Gate-Löcher:** die Umgebungsprüfung lief nur für `✓` (ein `✗` ließ sich mit einer Zeile aus der **Vorteile**-Liste belegen) · `_MESSZAHL` kannte „€", aber nicht „Euro", und `abschnitte` fehlte in der Prüfliste · abgeleitete Zahlen mussten rechenbar werden („46 Euro oder 59 Prozent" steht nirgends als Literal; das Gate rechnet jetzt Differenzen und Prozente nach, wie P-13 es verlangt) · **das Codebeispiel in P-18 zeigte noch die alte Beleg-Form, die das Gate inzwischen zurückweist** — wer der Dokumentation gefolgt wäre, hätte sie rot gemacht.
- Rot/Grün: **4 Fälle, 0 falsch.** Zehn Durchgänge, 55 Fälle, 0 falsch. 27 `merkmale`-Zeilen, 27 Beleg-Einträge, 38 belegte Seiten.
- **Die ehrliche Grenze:** Für die Sachprüfung der Urteilsfelder gegen die Tabelle gibt es weiter kein Gate — ein `urteil` mit „OLED-Display und kabelloses Laden" ergibt null Befunde. **Alle vier Blocker dieser Runde waren nur durch Lesen findbar.**

**Prüflauf Runde 10: achtes NEIN — und der schwerste Befund des ganzen Pakets trifft die Prüfung, die ich eine Runde vorher gebaut hatte.** Die Messwert-Prüfung war ein Freibrief: `_abgeleitet()` nahm als Basis alle Ziffernfolgen aus Tabelle **und** JSON-Dump beider Produkte (inklusive ASINs, Bild-URLs, Video-Hashes), bildete alle Differenzen und darauf alle Prozentverhältnisse. **Nachgemessen: 96 bis 100 Prozent aller Zahlen von 1 bis 2000 waren zulässig** (auf einer Seite 13.709 Werte, 100,0 %). „9000 mAh", „999 Euro", „230 g", „40 Stunden", „195 g" liefen durch — genau die Zahlen, deren Entfernung dieses Paket mehrere Runden gekostet hat.
- **Und meine eigene Rot/Grün-Probe hatte sie als wirksam ausgewiesen**, weil sie den **Exitcode** gelesen hat. Der ist in `--check` schon 1, sobald sich der Block ändert — also bei jeder Änderung eines Urteilsfelds. Das korrekte „59 Prozent" und das erfundene „999 Euro" gaben beide exit 1 bei 0 Befunden. Das ist Lehre 8 dieses Protokolls, angewendet auf mein eigenes Gate.
- **Umbau in fünf gemessenen Stufen:** 96–100 % → 7–14 % → 3–6 % → 1,6–2,8 % → **0,5 %**. Endstand **16 Proben, 0 falsch**: zwölf Erfindungen gefangen, vier korrekte Aussagen grün. Drei Einzelfunde unterwegs: „40" galt durch `a40cb261` in einer Video-URL als gedeckt und „1" durch `eu-west-1-prod` · `\b` allein reichte nicht, weil „1" in „4,1" eine Wortgrenze hat · „1 Stunde" kam durch, weil die Einheitenliste nur „Stunden" kannte — **nicht die Deckung war zu weit, die Erkennung war zu eng.**
- **Derselbe Doku-Befund wie in Runde 9, zum zweiten Mal halb behoben:** Das **erste** Codebeispiel in P-18 zeigte noch die alte Beleg-Form, die das Gate zurückweist. Ich hatte nur den zweiten Block nachgezogen.
- **Dritter Blocker: drei Sätze behaupteten, ein HERSTELLER schweige** („gibt Backbone nicht an", „sagt Razer nichts"), belegt ist nur, dass **das Repo** schweigt. Für den G8 Galileo ist das Listing nachgelesen und protokolliert — dort bleibt der Satz. Für die anderen heißt es jetzt „ist nicht dokumentiert".
- Fünf Nebenbefunde mitgenommen: auf drei von sieben Seiten verlinkte **nur der Verlierer** seinen Test (jetzt beide, mit Gate) · `<h2>Specs-Vergleich</h2>` stand handgeschrieben auf fünf Seiten und fehlte auf zwei (jetzt im Generator) · „Handy, Tablet und iPhone" · unbelegte Haptik beim Kishi Ultra, die das Gate sofort als §A1-Verstoß meldete, weil ich sie im HTML statt in `gen_content.py` korrigiert hatte.
- **Rückfluss: Constitution v1.6** mit drei Vorschriften für Gegenproben — Deckungsraum zählen statt schätzen · Rot-Proben zählen Befunde, nicht Exitcodes · Teilstring ist nie Deckung (derselbe Präfix-Fehler trat an einem Tag in **vier** verschiedenen Prüfungen auf).

**Prüflauf Runde 11: neuntes NEIN — aber zum ersten Mal mit anderer Lage: Der Prüfer hat auf den sieben Seiten selbst nichts Falsches gefunden.** Jede Zahl, jeder Beleg, jede Abwesenheits-, Exklusivitäts- und Quellenaussage, jeder Kaufgrund gegen die Tabelle gemessen: sauber. Die drei Blocker liegen in einer Gate-Prüfung und in meiner Dokumentation.
- **Der bitterste Blocker des Pakets: Meine Zellzahl-Prüfung benutzte `\b` allein — genau das verbietet §A5 v1.6, die ich in diesem Paket geschrieben habe**, 130 Zeilen weiter unten im selben File richtig umgesetzt. Der Belegtext „4,4 von 5 aus 157 Bewertungen" deckte damit erfundene Zellen `✓ 4 Hall-Trigger`, `✓ 157 Stunden` und `✓ 5 Zoll`, je 0 Befunde. Fix in zwei Stufen: Token statt Wortgrenze, **und die Einheit muss mitstimmen** — „157" steht wirklich im Beleg, nur als „157 Bewertungen" statt „157 Stunden". **Eine Zahl ohne ihre Einheit ist kein Beleg.** 7 Proben, 0 falsch.
- **Meine Dokumentation behauptete Gate-Schutz, den es nicht gab:** „Jede dieser fünf Stellen hat jetzt einen Befund im Gate" — nachgezählt waren es zwei. Für die Kopfzeile ist jetzt ein echtes Gate da (drei `<th scope="col">` je Seite, rot/grün bewiesen), die anderen zwei stehen als Logikkorrekturen ohne Gate da. **Eine Dokumentation, die mehr verspricht als die Maschine hält, ist schlimmer als keine.**
- **„Umfang 305 bis 383 Wörter" war nicht reproduzierbar** (gemessen 321 bis 391). Drei Prüfrunden haben an dieser Zahl Zeit verloren, weil keine Messvorschrift dabeistand. Jetzt steht sie dabei.
- **Drei weitere Gate-Lücken geschlossen:** `'EINSCHAETZUNG'` befreite eine Tatsachenbehauptung (`('Wasserdicht','Ja','Nein')` lief durch) · die Polaritätsprüfung griff nur bei `✓`/`✗` am Zellenanfang, jetzt auch bei „Kein/ohne/nicht" · `ersetzt` konnte still eine **fremde** Zeile löschen (`{'Haptik': ['Amazon-Bewertung']}` entfernte die Bewertungszeile).
- **Eine Grenze, die bleibt:** Trägt der Belegtext irgendeine Negation, akzeptiert das Gate ihn für jede Abwesenheitsbehauptung. Dass sich die Negation auf eine andere Sache bezieht, kann eine Textprüfung nicht sehen. Was sie kann, ist belegt: ein „Kein X" mit rein positivem Beleg wird rot.

**Prüflauf Runde 12: zehntes NEIN, drei Blocker — und der erste war mein eigener B3-Fix, nur eine Klasse daneben.** `.cta-row` hatte nach meiner Arbeit **drei Zustände** über sieben Seiten: Regel plus Markup (3), **Markup ohne jede Regel** (2, Knöpfe klebten aneinander), **Regel ohne Markup** (2, tote Regel). Bei B3 hatte ich `.cta-pair` global gelegt und `.cta-row` — die daneben im selben `<style>` stand und dasselbe Problem hatte — **nicht angesehen**. Der Prüfer nennt den Grund: `css_kaskade.py` prüft nur die 39 hinterlegten Selektorfälle, Blocker 1 hatte also kein Gate. Jetzt eine Regel in `style.css`, dasselbe Markup überall, **und ein Gate für alle drei Zustände** (rot/grün bewiesen). Der Lauf meldete sofort 113 Asset-Version-Fehler, weil `style.css` sich geändert hat.
- **P-18 schrieb „Zahlen mit `\b`-Grenzen" vor — was §A5 v1.6 im selben Commit verbietet und der Code nicht tut.** Dritte Dokumentationsstelle dieser Art in diesem Paket. Wer P-18 folgt, baut den Fehler neu, der eine Prüfrunde gekostet hat.
- **Meine Trefferquote war falsch gezählt und falsch gemessen:** „Zwölf Erfindungen" bei **dreizehn** in der Liste — und ich hatte jede nur auf **einer** Seite geprüft. Auf allen sieben getestet, fand der Prüfer zwei Lücken: „3,5 Sterne" wurde von „3,5-mm-Klinke" gedeckt (Bindestrich fehlte in der Ausschlussmenge), „30 Minuten" von `"duration": "0:30"` im Datenkern. Endstand jetzt **13 Erfindungen x 7 Seiten = 91 Fälle, 0 Lücken.**
- **Die Lehre ist die Messvorschrift:** Eine Prüfung, die auf einer Seite greift, kann auf sechs anderen offen sein, weil der Deckungsraum je Seite aus deren Tabelle und deren Datenkern entsteht. **Eine Trefferquote gilt nur für die Menge, auf der sie gemessen wurde.**

**Prüflauf Runde 13: elftes NEIN, zwei Blocker, beide ein Einzeiler — und beide im Pfad, der eine NEUE Seite anlegt.** Zum dritten Mal in Folge waren die sieben Seiten selbst sauber. Der Prüfer hat eine Methode erfunden, die ich hätte haben müssen: **Seite im Spiegel löschen, Generator laufen lassen, gegen den Repo-Stand diffen.** Ergebnis: Die Überschrift „Specs-Vergleich" kam **doppelt** (ich hatte sie in Runde 10 in `block()` verlegt, aber nicht aus dem Rahmen in `neue_seite()` entfernt), und **`.cta-row` lag weiter als lokale Dublette in `SEITEN_STIL`** — der Generator erzeugte also genau den Zustand, den sein eigenes Gate seit Runde 12 verbietet.
- **Das heißt: Die zwei neuen Seiten waren nach der Generierung von Hand korrigiert und ließen sich aus dem Generator nicht reproduzieren.** Genau die §A1-Divergenz, die dieses Paket beseitigen sollte.
- **Warum das elf Runden überlebt hat:** Der Pfad läuft im Alltag nie — die sieben Seiten existieren, also nimmt der Generator immer den Markerblock-Zweig. **Ein Zweig, der nur beim ersten Mal läuft, wird nur beim ersten Mal geprüft.**
- **Deshalb ist die Methode jetzt ein Skript:** `scripts/rundreise.py`, **sechste stehende Batterie**. Sie löscht jede Seite mit Rahmenfeldern, erzeugt sie neu, verlangt Zeichengleichheit (bis auf die Asset-Version) und 0 Befunde im Schreib- und Nachlauf. 2 Seiten, 0 falsch.
- **Dabei ein Reihenfolgefehler in meinem eigenen Gate:** Die Prüfungen auf CSS-Klassen, Header-Zellen und Markennamen lasen die Datei **vor** dem Blockeinbau und schlugen auf einer frisch angelegten Seite falsch an; der Markennamen-Check griff ohnehin erst im Folgelauf. Alle drei lesen jetzt die Endfassung.
- **Fünf weitere echte Befunde:** P-18 zitierte die Token-Regex um ein Zeichen zu schwach · ein Gate-Kommentar behauptete „jede Klasse" und prüfte zwei · die Vorher-Wortspanne „103 bis 428" war unter meiner eigenen Messvorschrift nicht reproduzierbar (gemessen **100 bis 384**; der Schluss hält) · und **zwei Listing-Lesungen standen nur als Prosa, nicht in einer Beleg-Datei**, obwohl auf ihnen live stehende Sätze ruhen. Nachgetragen mit der protokollierten Suche als Beleg: **Eine Aussage über das, was ein Hersteller nicht sagt, ist genauso belegpflichtig wie eine über das, was er sagt** — nur belegt sie kein Zitat, sondern die Suche selbst.

**DEPLOYED 18.10.2026 — Commit `8cf7603`, CI grün, live geprüft.** Yasins Entscheidung: committen und pushen, nachdem dreizehn Prüfrunden blockiert hatten und die letzten drei auf den Seiten selbst null inhaltliche Fehler fanden. 131 Dateien, 2.987 Zeilen dazu.
- **Live-Check auf beiden neuen Seiten:** HTTP 200 · Titel mit Doppelpunkt statt Em-Dash · drei `<th scope="col"` je Seite · **0 Em-Dashes** im sichtbaren Text · „Switch", „Chroma", „230 g", „40 Stunden", „3,5-mm-Audio" je **0 Treffer** · `.cta-pair` und `.cta-row` je einmal · Rückweg vorhanden. „Sensa" erscheint zweimal auf dem V3-Duell — beide Treffer in der **Pro**-Spalte, wo der Name hingehört, einzeln nachgelesen.
- **IndexNow: 111 URLs, HTTP 200.**
- **Die Anzeigen-Frage ist beantwortet und verneint, mit Rechnung:** Median der 36 kaufbaren Produkte **38 €**, daraus bei niedrigen einstelligen Provisionssätzen **0,40 bis 1,50 € je Verkauf**. Wert eines bezahlten Klicks, optimistisch gerechnet (30 % klicken den Affiliate-Link, 10 % konvertieren im 24-h-Fenster): **rund 0,03 €**, schöngerechnet 0,07 €. Deutsche CPCs auf kommerzielle Controller-Keywords liegen zehn- bis fünfzigfach darüber. **Das Sortiment ist für bezahlte Klicks zu günstig.** Dazu: PartnerNet schränkt Suchanzeigen ein (Markengebote, Direktverlinkung) — Wortlaut steht in Yasins Konto, nicht von mir bestätigt. Und der Engpass ist ohnehin nicht die Monetarisierung, sondern dass fast kein Traffic ankommt (GSC-Lauf 7: keine Vergleichsseite in der Seitenliste, Positionen um 18).

**Nachfix 18.10.: Der eng gefasste Prüflauf kam nach dem Push zurück und hatte in zwei Punkten recht — beide waren live.**
- `vergleich/g8-plus-vs-kishi-v3-pro/index.html:87` sagte „der einzige GameSir, der kabelgebunden und kabellos kann" **ohne „im Sortiment"**. products.json und **zwölf** Renderstellen tragen den Qualifier, genau diese eine nicht — und der eigene **T4 Pro** widerlegt die absolute Form („Bluetooth, am PC auch Kabel/Empfänger"). Die Invariante in `verify.py` kann das nicht sehen, weil sie nur gegen products.json rechnet.
- `controller/ios/backbone-pro-review/index.html:93` trug **die fünfte „40 Stunden"-Stelle**, in der Spec-Tabelle: „USB-C + Bluetooth (bis 40 Std.)". Vier Stellen derselben Datei hatte ich entfernt, diese übersehen. Am 06.10. selbst am Listing geprüft und als unbelegt protokolliert.
- **Beide behoben, und der Fehlertyp hat jetzt ein Gate:** Eine Exklusivaussage auf einer Vergleichsseite muss ihren Geltungsbereich im Satz nennen („im Sortiment", eine Zahl, oder „der beiden" — ein Duell hat zwei Teilnehmer). Rot/Grün **5 Fälle, 0 falsch**: genau die drei Formen, die in diesem Paket falsch waren, werden rot, die zwei korrekten bleiben grün. **Dritter Anlauf an diesem Fehlertyp** nach „einziger kabelloser Controller" und „einziger mit Switch-Betrieb".
- **Die Lehre, die zählt:** Beide Fehler lagen in Prosa, die kein Gate liest, bei grünem `verify.py`. Der Prüfbericht sagt es präzise: **„Grün heißt hier nicht richtig."** Und: Ein Prüflauf, der nach dem Push zurückkommt, ist kein verlorener Lauf — er ist ein Nachfix-Commit.

**Offen für Yasin (§A5, braucht je einen Blick aufs Listing):** noch **vier** unbelegte Gewichtsangaben — 250 g (X3 Pro), 181 g **und** 140 g (Turtle Beach Atom, **zwei verschiedene Gewichte für dasselbe Produkt auf derselben Seite**, Spec-Tabelle gegen Pro-Liste), 160 g (Backbone Pro). Entweder am Listing belegen oder löschen.


**Stand 06.10. (NEUESTER STAND): Vollabgleich über alle 42 Produkte ist durch, deployed und live geprüft.** Commit `ae9f591`, CI beide Jobs grün. Live-Check bestanden: Datenstand Oktober 2026, Badges 36 verfügbar / 4 nicht verfügbar / 1 gebraucht / 1 Drittanbieter, Scuf Nomad 75 €, Backbone Pro zeigt „Nicht verfügbar" und führt OutOfStock im Schema. IndexNow: 109 URLs, HTTP 200. 42 Produkte selbst auf amazon.de gelesen, Datenstand auf **Oktober 2026 (06.10.)**. 12 Preise, 29 Bewertungen, 6 nicht neu kaufbar. Drei Strukturbefunde mitgelöst: Verfügbarkeit kommt aus dem Datenkern (`stock`), der Datenstand steht an EINER Stelle (`scripts/datenstand.py`), und der Fließtext hat endlich ein Werkzeug (`scripts/preiswelle.py`). Dazu zwei Schreiber, die seit dem 30.09. fehlten (`sync_schemas`, `sync_maschinenwerte`), ein neues Gate für die Black-Friday-Schwellen-Matrix und eine Verneinungs-Ausnahme im Hall-Effect-Gate. Beleg: `03-research/raw/amazon/2026-10-06-vollabgleich-42.md`, Protokoll: `05-protokoll/2026-10-06-daten-vollabgleich-42-produkte.md`.

**Prüflauf in frischem Kontext: 14 Blocker in Runde 1, FREIGABE NEIN.** Der Datenabgleich
selbst war sauber (alle 42 Produkte in beide Richtungen gegen den Beleg, 0 Abweichungen;
„September 2026" repoweit 0 Treffer). Falsch war, was daneben lag: zwölf Prosa-Stellen,
die der Nachzug nicht erreicht hat (drei Meta-Descriptions mit „für 88 €", sechs falsche
Summen, davon zwei im FAQPage-Schema, „Hall-Effect ab 30 €" auf fünf Seiten, ein
`claim`, der dem eigenen Spec-Chip widersprach) **und zwei Fehler in meinem eigenen
Werkzeugbau**: Die neue Kommentar-Maskierung hat vier Generatoren lautlos aus dem
Prüfumfang geworfen (124 kB, Audit blieb grün), und `md_to_pdf.py` war durch meine eigene
Datenstand-Korrektur kaputt. Beide behoben und gegatet. **Sechs neue Gates aus dem
Prüflauf**, jedes rot/grün gemessen: Kaufleiste gegen `stock` (7 Fälle) · Preis in
Attributwerten · Badge nur an bekannten Karten (3) · Datenstand-Sweep über alle
`scripts/*.py` mit Kommentar-Ausnahme (5) · BF-Matrix über ALLE Tabellen (3) ·
Preisband-Überschriften (4).

**Prüflauf Runde 2 auf dem korrigierten Stand: acht Blocker, fünf davon aus meinen
Korrekturen von Runde 1.** Eine Ersetzung ging verloren, weil mein Skript an einem
`assert` abbrach und die Datei nie schrieb; ein Edit traf den Generator-Output statt die
Quelle; eine Umformulierung strich einen Geltungsbereich; die von mir verschobene Karte
landete außerhalb ihres Grids; eine Sammelkorrektur ließ eine Stelle stehen. Dazu der
schwerste Gate-Befund des Tages: **Das Fließtext-Gate konnte lautlos ausfallen** —
verify las nur stdout von `audit_prosa.py`, und ein Traceback landet auf stderr. Alle
acht behoben, **sieben weitere Gates** gebaut (Titel-Fassungen · Attributpreise über alle
Seiten · Kaufleiste alle Instanzen · BF-Matrix mit Zusatzklasse · Datenstand klein
geschrieben und in `.js` · Preisbänder auch über Prosa-Links), jedes rot/grün gemessen.
Ein Gate wurde bewusst NICHT gebaut (Verfügbarkeit im Fließtext: Fehlalarm-Generator;
stattdessen gemessen, dass es heute 0 solche Aussagen gibt). **Nebenbefund wurde zur
Datenfrage:** Zehn Claims warben mit Hall-Effect, die Specs kannten fünf. Am Listing
geklärt, **sechs belegt** und eingetragen (der ROG Tessen sagt selbst „Ohne
Hall-Sticks"); das S1-Gate hat die Folge sofort gemeldet, „Fünf der 28 Controller" ist
jetzt elf.

**Und ein dritter eigener Fehler, den erst die stehende Messreihe fand:** Weil verify.py
`audit_prosa.py` für die neuen Gates IMPORTIERT statt wie bisher als Unterprozess zu
starten, wurden dessen alte Schwachstellen zu verify-Abbrüchen — `robustheitsprobe.py`
meldete **10 Abbrüche** statt 0, an drei Lesestellen, die seit Monaten so dastanden.
Gehärtet an der Quelle plus ein try/except um den neuen Gate-Block, das einen künftigen
Ausfall meldet statt den Lauf mitzureißen. Lehre in P-7: Wer eine Abhängigkeit vom
Unterprozess in den Prozess holt, erbt ihre Zerbrechlichkeit.

**Messreihen gegen den Endstand** (alle 0 Befunde): `robustheitsprobe.py` **124 Defektformen** (vorher 117 — `stock` fehlte, weil die Probe ihre Feldliste selbst führte) · `finder_batterie.py` 111 · `idempotenzprobe.py` 17 Schreiber · `besten_batterie.py` 36 · `links_batterie.py` **130** (94 rot / 36 grün, um 19 Fälle gewachsen: Verfügbarkeit und BF-Matrix). Drei Proben führten Preise und Bewertungen als Literale und haben nach der Welle stillschweigend **9 Fälle ohne Beweiswert** gemeldet; alle leiten ihre Werte jetzt aus der Quelle ab.

**Nächster Schritt:** Das GSC-Paket für Lauf 8 (~Mitte Oktober) steht weiter aus; der nächste S1-Kandidat kommt daraus. Bis dahin sind die größten offenen Posten: die **Sortimentsentscheidung zu den sechs nicht kaufbaren Produkten** (braucht Yasin, Punkt 4) und das Meta-Paket (5 zu lange Titles · 14 zu lange Descriptions · Em-Dash-Altlast), das als EIN Pass nach Lauf 8 geplant ist. Der nächste Vollabgleich ist ~Anfang November fällig; er läuft jetzt deutlich schneller, weil `preiswelle.py` die Prosa übernimmt.

**Stand 01.10.: Das Bildebenen-/Chrome-Paket ist deployed** (2b5a0fa, 6a04778), IndexNow gemeldet, Live-Check bestanden. Neunzehn unabhängige Prüfrunden, Freigabe in Runde 19. Pruefbare Gates (Stand 02.10., jedes mit exit 0): `verify.py`, `audit_prosa.py`, `sync_product_values.py --audit`, `sync_footer.py --check`, `sync_lesezeit.py --check`, `sync_kompat.py --check`, `css_kaskade.py`, `gen_preisfrage.py --check`, `gen_brand_sections.py --check`; dazu `mess_bilder.py --check` (braucht Netz, nicht in CI). Hier stand "Sechs pruefbare Gates" mit der Liste von sechs -- die Zahl war schon zu ihrem eigenen Stichtag unvollstaendig (gen_brand_sections und gen_preisfrage existierten am 01.10. bereits), und mein "repoweit gegriffen" aus Runde 28 war ein case-sensitives grep: STATUS schreibt "Sechs" gross (R29).

**Stand 04.10.: B5 ist durch, dreißig Prüfrunden, Freigabe in Runde 31.** Runde 30 brachte sechs Befunde und zum ersten Mal keinen einzigen am ausgelieferten Inhalt und keinen in der Gate-Logik -- alle sechs waren falsche Aussagen ÜBER den Stand: eine handgezählte Namensliste im Docstring der Idempotenzprobe (fünf Namen, in beide Richtungen falsch, gemessen neun), zwei auseinandergelaufene `CLAUDE.md`-Kopien (von mir selbst erzeugt), eine arithmetisch unmögliche Runden-Spanne in der P-13-Überschrift (vierzehn Nummern aus dreizehn Runden), zwei veraltete Runden-Spannen im Protokoll, §A1 mit 40 statt 42 Produkten, und eine Aufzählung, die Vollständigkeit behauptete ("die einzigen Punkte stehen in 'ca. 40 €'" -- gemessen 7 Preise mit Punkt in 6 Schreibweisen). Alles behoben; dazu zwei neue Gates in verify.py: **die zwei `CLAUDE.md`-Kopien müssen identisch bleiben** (rot mit Diff in der Meldung) und **kein Preis darf einen Tausenderpunkt tragen** (sonst rechnen `produktdaten.preis_zahl()` und `gen_preisfrage.preis()` still verschieden: 1299 gegen 1). Beide rot/grün in beide Richtungen nachgemessen. P-13 steht bei 24 Pflicht-Mechanismen, Katalog v4.5.

**Beobachtung ohne Befundcharakter (nicht in Runde 30 gemeldet, hier notiert):** Ein einziger Nicht-Objekt-Eintrag in products.json lässt den `try`-Block um die Produkt-Invarianten fliegen, und `items` wird auf `[]` gesetzt. Alle nachgelagerten Produkt-Gates laufen dann gegen eine leere Liste -- der Lauf wird trotzdem rot (gemessen: 283 Fehler), aber über Kollateralschaden statt über die Ursache. Dieselbe Form wie der `detail`-Doppler, der 30.09. gefunden wurde. Kein Risiko für Live (rot bleibt rot), aber die Meldung nennt die Ursache nicht.

**Stand 04.10. (zweites Paket des Tages): B6 Bestenlisten ist gebaut.** Die vier Bestenlisten (`/controller/beste/` und drei unter `/vergleich/beste-*/`) waren handgeschrieben und damit die **siebte Renderstelle fuer Produktdaten, die einzige ungegatete** — sechs andere sind am 30.09. geschlossen worden. Gemessen: Die einzige genannte Sortier-Regel lautete "Preis, Sticks, **Ergonomie** und Kompatibilitaet", und "Ergonomie" kommt in products.json unter keinem Spec-Schluessel vor; die drei /vergleich/-Seiten nannten gar keine Regel; auf **keiner der vier Seiten stand eine einzige Bewertung**; drei hatten kein ItemList-Schema, obwohl ihre Titel "Top 5" versprechen; 14 Spec-Chips nannten Werte ohne Grundlage im Datenkern. Jetzt: `scripts/gen_bestenliste.py` besitzt den Ranking-Abschnitt, redaktionell bleiben **Reihenfolge und Badge je Platz**, alles andere kommt aus products.json. Jede Position zeigt Bewertung mit Anzahl, Plattformen und Stick-Technik; ein abgeleiteter Abschnitt nennt offen, wer nach Sternen vorn laege und was in seinen DATEN dagegen spricht. Umfang am sichtbaren <main>-Text **1.196 → 1.947 Woerter** (die drei /vergleich/-Seiten waren mit 123–190 Woertern Thin Pages, jetzt 299–373; die erste Fassung nannte 1.783 → 2.821, das war die Rohdatei inklusive JSON-LD). Pattern **P-14 · Begruendete-Rangfolge-Pattern**, Katalog v5.0. Neue Gates: `gen_bestenliste.py --check` (jetzt das zehnte), Sortier-Regel nur innerhalb des Blocks, ItemList-Reihenfolge gegen die Karten, und **seitenweit: die position-Werte jeder ItemList und jeder BreadcrumbList muessen 1..n sein** (124 Listen-Schemas, 0 kaputt). Messvorschrift: `scripts/besten_batterie.py` — 36 Faelle, 24 muessen rot werden, 12 muessen gruen bleiben.

**Pruefrunde zu B6 (Runde 31): acht Blocker, sieben davon in meinem eigenen Bau.** Jede Zahl auf den vier Seiten war bestaetigt, die Fehler lagen woanders: ein Superlativ bei GLEICHSTAND (Kishi V3 und Backbone Pro teilen sich 4,4, beide stehen auf der iPhone-Liste, mein Text behauptete Alleinstellung) · ein zweiter Schreiber fuer den Kartenpreis, der mit `sync_product_values.py` ein unaufloesbares Gate-Patt ergab, sobald ein Preis mit "ca." auf eine Liste kommt · "None €" auf der Seite bei gruenem `--check`, weil der Generator gegen seine eigene Ausgabe prueft · Traceback mitten im Schreiben bei unlesbarer `Bew.` · eine Position ohne Bewertung rutschte durch, also genau der Pflicht-Mechanismus, um den das Paket gebaut ist · ein Ueberschriften-Sprung h1 → h3 auf drei Seiten, von mir eingefuehrt · und **die eigene Batterie hat einen Defekt als LEGITIM zertifiziert** (Position entfernen liess viermal "Top 10" ueber neun Karten stehen). Alles behoben. Neue seitenweite Gates daraus: **Ueberschriften-Hierarchie** (127 Seiten, 0 Spruenge) und **Top-N-Zusage gegen die Kartenzahl**. `A6_SCHWELLE` liegt jetzt einmal in `produktdaten.py` statt viermal im Repo. Batterie auf **36 Faelle** (24 rot, 12 gruen), mit zwei neuen Erwartungen: `ROT_B6` und `ROT_NACH_GENERATOR` verlangen, dass der GEMEINTE Pruefer den Befund nennt — drei Faelle wurden vorher aus dem falschen Grund rot und bewiesen damit nichts.

**Die Reihenfolge wurde bewusst NICHT umgerechnet.** 27 der 28 Controller liegen zwischen 3,8 und 4,6 Sternen, allein sieben teilen sich 4,2 — eine Rangfolge aus Zehntelsternen waere Scheingenauigkeit. Das Urteil bleibt redaktionell, es ist jetzt nur als solches erkennbar.

**Stand 04.10. (drittes Paket des Tages): B7 interne Verlinkung ist gebaut.** Zuerst gemessen, nicht gebaut: der INHALTSLINK-Graph (Links in `<main>`, ohne Breadcrumb, Navigation und Footer — die stehen auf jeder Seite und tragen kein thematisches Signal). **Der Befund war nicht "zu wenig Links", sondern "nur in eine Richtung":** 777 Inhaltslinks auf 109 Seiten, aber alle vier Marken-Hubs verlinkten lueckenlos ihre Produkte und **0 von 14** Produkten verlinkten zurueck; **13 der 28 Controller** nannten keinen einzigen Plattform-Hub. Dazu: **drei Longtail-Datenblaetter waren faktisch verwaist** — ihre einzige Quelle war je eine noindex-Weiterleitung (die zu Stubs zurueckgebauten Hubs /marken/ipega/ und /marken/mocute/), und das Waisen-Gate zaehlte solche Links mit.

Jetzt: `scripts/hublinks.py` traegt die Regel *"jede Produktseite verlinkt zurueck auf jede Taxonomie-Seite, die sie listet"*. **Zuordnung und Beschriftung werden aus dem bestehenden Linkgraph GELESEN, nicht gepflegt** (Beschriftung aus der `<h1>` der Zielseite) — eine neue Marke oder ein neuer Hub wirkt beim naechsten Lauf von allein. Zwei Wege, eine Quelle, wie bei B1: `gen_pages.py` rendert fuer die 29 generierten Seiten, `scripts/sync_hublinks.py` setzt in die 13 handgepflegten Reviews. Die 10 Longtail-Datenblaetter stehen jetzt unter "Aeltere und Nischenmodelle" auf `/produkte/`, abgeleitet aus longtail.json.

**Wirkung, gegen HEAD gemessen:** Inhaltslinks **777 → 869** · Seiten ohne eingehenden Inhaltslink **9 → 6** (die sechs uebrigen sind Rechts- und Index-Seiten aus der Navigation) · `/produkte/`-Seiten ohne eingehenden Link **3 → 0** · Produkte der vier Marken MIT eigenem Hub ohne Rueckweg dorthin **14 → 0** · Controller ohne Plattform-Hub-Link **13 → 0** (von 28).

**Pruefrunde 33: sechs Blocker**, der schwerste mit vier falschen Saetzen live. Der Code las JEDEN Link in `<main>` statt nur die Produktkarten — damit galt ein redaktioneller Vergleichssatz als Zuordnung, und die Black-Shark-KUEHLER-Seite sagte "steht auch in dieser Uebersicht: Razer Controller 2026" (ihr einziger Hub-Link). Die zu weite Regel hat ausserdem einen echten Defekt VERDECKT: Auf /zubehoer/handy-kuehler/ zeigten zwei von drei Karten mit "Mehr erfahren" auf den Hub selbst — behoben, plus neues Gate gegen solche Selbstlinks. Dazu: `ist_stub()` war ein Substring ueber die ganze Datei (ein Hub, dessen Prosa "noindex" erwaehnt, verlor alle Produkte), `einfuegepunkt()` zaehlte `<aside` auch in Kommentaren, fehlendes `html.unescape` haette "&amp;amp;" sichtbar gemacht, ein Hub ohne h1 haette die nackte URL als Satzbaustein gezeigt, und "29 von 42" mischte zwei Populationen. Alles behoben.

**Neue Gates:** `sync_hublinks.py --check` (das elfte) · §B7 am ausgelieferten Stand (jede Produktseite verlinkt zurueck auf jede Uebersicht, die sie fuehrt — geprueft wird die EIGENSCHAFT, weil zwei verschiedene Wege den Block setzen) · **Waisen-Gate korrigiert: Links von noindex-Seiten und Weiterleitungen zaehlen nicht mehr.** Messvorschrift `scripts/links_batterie.py`: **20 Faelle**, 11 muessen rot werden, 9 muessen gruen bleiben.

**Offen, redaktionell:** Blog-Artikel bleiben der am schwaechsten verlinkte Seitentyp (Median 3 eingehende Inhaltslinks gegen 18 bei Reviews) — und das sind die Seiten, ueber die laut GSC der Traffic kommt. B7 hat die TAXONOMISCHE Richtung geschlossen; welcher Artikel welchen anderen sinnvoll verlinkt, ist nicht ableitbar und gehoert in einen eigenen Durchgang.

**Stand 04.10. (viertes Paket): B8 Bewertungszahl ist gebaut.** Der Kern war nicht "die Zahl fehlt", sondern **"die Zahl ist zur Fussnote gesetzt"**: Im Bewertungs-Badge von **29 generierten** Produktseiten stand der Wert in **26px/800**, die Anzahl in **11px im schwaechsten Farbton des Systems** (`--ink-dim`); die vier handgepflegten Review-Seiten hatten ein anderes Badge (28px in `--blue`) und nannten **gar keine Anzahl** — Faktor 2,4 in der Groesse, blassester Ton, formuliert als "Amazon (566 Bew.)". Cialdinis Punkt ist genau das: "4,8 aus 12 Bewertungen" und "4,4 aus 3.147" sind zwei verschiedene Aussagen, und wer die Anzahl klein setzt, zeigt die halbe. Jetzt: eigene Klasse `.rb-count`, 13px, `--ink-soft`, ausgeschrieben als "566 Bewertungen bei Amazon" (im Browser nachgemessen).

**Zweiter Befund, gefunden beim Messen:** Auf den vier handgepflegten Review-Seiten zeigte das Badge einen **Redaktions-Score auf ZEHNER-Skala** (8,5 bis 9,3 von 10) — und daneben **fuenf volle Sterne**, auf allen vier. Fuer den Leser heisst ★★★★★ "perfekt". Die Glyphen werden jetzt aus dem Verhaeltnis gerechnet (`_sterne(wert, skala)`), und das Badge nennt dort zusaetzlich die Amazon-Bewertung mit ihrer Anzahl. Der Redaktions-Score selbst bleibt — er ist redaktioneller Inhalt.

**Gate §B8** prueft am ausgelieferten Stand und ueber ALLE Badges einer Seite: (1) wo ein Badge steht, steht die Anzahl in `.rb-count`, (2) sie ist nicht als Inline-Fussnote gesetzt, (3) die Sterne-Glyphen passen zur genannten Skala. Batterie von 20 auf **35 Faelle** (22 rot, 13 gruen).

**Fuer Yasin:** Der **Redaktions-Score** steht auf 4 der 13 Review-Seiten, auf einer Zehner-Skala, und nirgends ist erklaert, wie er zustande kommt — entweder auf alle Reviews ausweiten und die Methode nennen, oder streichen. Dazu: `Bew.` als Spec-Schluessel wird auf jeder Hub-Karte sichtbar ("Bew. 4,1 (996)"); ausgeschrieben waere es lesbarer, der Schluessel ist aber Datenkern.

**Stand 05.10.: B9 Autoritaetssignal ist gebaut.** Die Aufgabenbeschreibung in LOOP-STATE nannte als Ausgangslage *"bisher nur im Header: 100+ Controller getestet"* — **diese Behauptung existiert nirgends auf der Site**. Die Site sagt "42 Modelle im Sortiment, 13 davon ausfuehrlich getestet", und das stimmt. Eine Massnahme faengt also mit der Messung an, nicht mit ihrer eigenen Beschreibung.

**Gemessen ueber alle 200 Produktkarten:** 66 zeigten auf einen eigenen Test und sagten "Mehr erfahren" (Signal verschenkt), 95 auf ein Datenblatt und sagten dasselbe (nichtssagend), **2 sagten "Zum Test" ueber ein Datenblatt** (falsch). Und **`main.js` benannte jeden Detail-Knopf zur Laufzeit in "Mehr erfahren" um** — die Regel traf `/zum test|details/i` und loeschte 35 der 37 richtigen Beschriftungen; die zwei "Zum Kurzcheck" ueberlebten. Mit JavaScript war die Unterscheidung damit auf **2 von 200** Karten da, ohne JavaScript auf 37. Das Signal war also nicht abwesend, sondern vorhanden und wurde aktiv geloescht.

Jetzt leitet **eine** Regel (`produktdaten.detail_label`) die Beschriftung aus dem Ziel ab: beide Generatoren importieren sie, die drei JS-Renderer fuehren eine gepruefte Zweitfassung (wie bei `A6_SCHWELLE`), `main.js` benennt nicht mehr um, und `sync_product_values` zieht die handgepflegten Seiten nach (vom HEAD-Stand aus: 10 Dateien, 45 Beschriftungen). **101x "Zum Test", 99x "Zum Kurzcheck", 0 Abweichungen** — im Browser mit laufendem JavaScript nachgemessen.

**Vier neue Gates:** Beschriftung gegen Ziel · JS-Fassungen gegen die Python-Regel (Konstanten UND Verwendung im Karten-Markup, nicht nur Erwaehnung) · `main.js` darf nicht ueberschreiben (§A2) · die Prosa-Zahl "13 davon ausfuehrlich getestet" gegen die Zahl der Testseiten (die Stat-Bloecke waren gegatet, die zwei Prosa-Stellen nicht). Batterie von 35 auf **49 Faelle** (31 rot, 18 gruen).

**Pruefrunde 35: zwei Blocker, beide im mitgelieferten Code.** (1) Ich hatte den B9-Block VOR die IIFE der drei JS-Renderer gesetzt — drei globale `const`, und zwei dieser Skripte im selben Scope ergeben "Identifier 'LABEL_TEST' has already been declared", womit das zweite Skript GAR NICHT laeuft. Heute laedt keine Seite zwei davon, aber eine Mine, die es vor B9 nicht gab. (2) Das main.js-Gate suchte woertlich `detailLink.textContent =` — `innerHTML`, `innerText` und ein anderer Variablenname blieben still gruen. Dazu zwei blinde Flecken (404.html fiel aus dem Gate, obwohl sie ausdruecklich in `pages` steht; dasselbe Anker-Muster stand zweimal zeichengleich) und zwei falsche Zahlen in meiner Doku ("die 37, die stimmten" — es waren 35 von 37, zwei "Zum Kurzcheck" ueberlebten; "neun Seiten, 42 Labels" — die Reichweite der Sync-Funktion ist 10 Dateien, 45 Beschriftungen). Alles behoben.

**Stand 05.10.: B10 ueberraschende Faelle ist gebaut.** Gemessen ueber die 28 Controller mit Preis und Bewertung: **sechs** Produkte haben ein guenstigeres Geschwister DERSELBEN MARKE mit BESSERER Bewertung — Kishi V3 Pro (152 €, 4,2) gegen Kishi V3 (88 €, 4,4), G8 Plus gegen X5 Lite, Backbone One PS gegen Backbone One 2, X2s gegen X5 Lite, Ultimate Mobile gegen Ultimate 2C, MGPX gegen MGP-BT2. **Keine** ihrer Seiten sagte es; vier nannten das guenstigere Modell irgendwo im Text, keine nannte es besser bewertet. Die Daten lagen vor, die Ueberraschung nicht.

Jetzt steht ein abgeleiteter Hinweis VOR dem Kurz-Urteil (dieselbe Stelle wie der B1-Kompatibilitaetsblock — wer erst danach erfaehrt, dass es ein besseres Angebot gibt, hat schon entschieden). `scripts/guenstiger.py` traegt die Regel, `gen_pages.py` und `scripts/sync_guenstiger.py` setzen sie. Beide Bewertungen stehen mit ihrer Anzahl da (B8).

**Zwei Befunde beim Bauen:** (1) Die erste Fassung filterte nur auf `type` und verglich deshalb einen RISOKA-Trigger mit RISOKA-Finger-Sleeves — genau der schiefe Vergleich, den der eigene Docstring ausschliesst. Die Kategorie kommt jetzt aus der B7-Taxonomie (gemeinsame Uebersichtsseite = vergleichbar). Von neun Treffern bleiben sechs, und das gehoert BEIDEN Filtern: Kategorie allein ergibt 8, die §A6-Schwelle allein 7, zusammen 6. (2) Mein `block()` umhuellte auch LEEREN Inhalt und schrieb damit auf jede GENERIERTE Produktseite ohne Hinweis ein leeres Markerpaar — 27 Stueck, und genau damit wurde das B10-Gate beim ersten Lauf rot. Die 13 handgepflegten Reviews waren nie betroffen (`sync_guenstiger.py` ruft `block()` bei leerem Inhalt gar nicht auf). Derselbe Fehler steckte seit B7 in `hublinks.block()`, dort latent, beide behoben.

**Gate §B10** prueft in beide Richtungen: wo die Regel zutrifft, steht der Hinweis; wo nicht, steht keiner — und das zweite ueber alle 127 Seiten, nicht nur die 42 aus products.json. Der Hinweis muss das guenstigere Modell im Linktext auf dessen Seite nennen, beide Zahlen mit Ziffergrenzen. Batterie von 49 auf **59 Faelle** (40 rot, 19 gruen).

**Pruefrunde 36 (B10): ein Blocker, acht Hinweise, alle behoben.** Der Blocker war meiner: `_h10.index(END)` brach mit `ValueError` ab, wenn nur der START-Marker stand — verify.py starb mit Traceback und nahm **250 der 301 Pruefstellen** mit, die hinter §B10 liegen. Genau die Klasse, die `produktdaten.py` seit Runde 20 als Gesetz fuehrt. Dazu: Teilstring-Tests liessen „88 €" in „188 €" und „4,4" in „14,4" durch; die Schleife ueber products.json sah einen eingeschmuggelten Hinweis auf einer Blog- oder Hub-Seite nicht; `min(…, key=preis_zahl)` liess bei zwei gleich teuren Geschwistern die Reihenfolge von products.json entscheiden; der Kasten stand auf zwei der sechs Seiten HINTER dem Urteil, waehrend die Doku dreimal das Gegenteil begruendete; „kostet 30 €" stand da, wo products.json „ca. 30 €" fuehrt (jetzt Preis-String plus „rund … mehr"); und drei Zahlen in meiner Doku waren falsch (die Reduktion neun→sechs, „auf jede Produktseite", „36 leere Markerpaare"). Neun B10-Defektformen loesen jetzt je eine EIGENE §B10-Meldung aus, nicht nur den Zeichenvergleich daneben.

**S1-Lauf 2 ist deployed (c36d269, 05.10.), CI gruen, die Direktantwort steht live, IndexNow 1 URL.**

**S1-Lauf 3 ist deployed (e2f2210), aber erst im dritten Anlauf -- und der Grund ist ein Betriebsbefund, kein Code-Problem.** Lauf 1: Gate-Job komplett gruen (alle elf Schritte), **Deploy-Job bekam keinen Runner** und wurde abgebrochen. Neustart: schon der Gate-Job bekam keinen (`steps: []`, `runner_group_name: ""`, 20:06:23 bis 20:21:25 = **15 Minuten Wartezeit, dann cancelled**). Dritter Anlauf per `workflow_dispatch`: Gate und Deploy gruen, Site live. Zum Vergleich: Die vier Laeufe davor brauchten 80 bis 130 Sekunden von Start bis Ende.

**Zwei Lehren daraus, beide fuer kuenftige Sessions:**
1. **"failure" am Lauf heisst nicht "Fehler im Repo".** Ein Deploy-Job ohne Schritte und ohne Runner-Namen ist Runner-Verfuegbarkeit auf GitHub-Seite. Erst die Job-Details lesen (`gh api .../jobs --jq '.jobs[] | {name, conclusion, steps}'`), dann handeln -- und nicht blind neu pushen.
2. **Der IndexNow-Ping gehoert HINTER den Live-Check, nicht hinter das Warten.** Mein Hintergrund-Befehl hat auf den Lauf gewartet und dann unabhaengig vom Ergebnis gemeldet: Die Seite existierte, war aber noch unveraendert. Harmlos, aber die Reihenfolge war falsch. Richtig ist: Lauf gruen -> Live-Check -> Ping.

**Stand 05.10.: S1-Zitier-Pass Lauf 3 (controller/mini-gamepad, 23 Impr.).** Die staerkste Query der Site zeigt hierher ("mini gamepad android", 20 von 184 Impr.), und der Sektions-Einstieg begann mit dem Nachteil der KONKURRENZbauform ("Teleskop-Controller spannen das Handy fest ein und sind unterwegs sperrig") statt mit einer Antwort. Jetzt: "**Zwei Mini-Gamepads fuehren wir im Sortiment, beide per Bluetooth und beide an Android wie am iPhone nutzbar**: den 8BitDo Ultimate Mobile fuer 45 Euro und den abxylute M4 Snap-On fuer 50 Euro." Zahl und Plattformen aus `worksOn` abgeleitet, Preise aus products.json, neue §A5-Invariante dazu. **Nebenbefund:** Die Loop-Notiz "Hubs nur mit gen_hubs-Sync, Generator nicht idempotent" war doppelt ueberholt -- diese Seite ist handgepflegt, und gen_hubs ist seit der Idempotenzprobe nachweislich idempotent. Eine Notiz altert wie jede andere Aussage ueber den Stand.

**Stand 05.10.: S1-Zitier-Pass Lauf 2.** Seite nach GSC-Daten gewaehlt (Lauf 7, 29.09.): blog/hall-effect-erklaert ist mit **28 Impressionen in 28 Tagen** unsere staerkste Inhaltsseite, und die Queries dazu ("hall effect controller", "hall effect joystick", "hall joystick") bringen 9 der 31 Impressionen der 7-Tage-Sicht. Gemessen: Fuenf der sechs H2-Einstiege antworten bereits eigenstaendig -- **einer gar nicht**: Unter "Welche Smartphone-Controller haben Hall-Effect-Sticks?" stand kein einziger Satz, sondern direkt drei Karten. Fuer ein Snippet oder eine Sprachausgabe existierte die Antwort nicht. Jetzt steht dort eine Direktantwort: **fuenf der 28 Controller** fuehren Hall-Effect im `Sticks`-Spec, einer (Kishi V3) TMR. Die Zahl kommt aus dem DATENKERN, nicht aus dem Text -- mit den unbelegten Chips aus B6 waeren es acht gewesen, die Antwort waere zitierfaehig und falsch. Neue §A5-Invariante prueft beide Zahlen plus die TMR-Aussage; sechs Defektformen gemessen, Batterie 102 -> 106 Faelle.

**X2s-Entscheidung ist deployed (dae3ebd, 05.10.), CI gruen, der korrigierte Satz steht live, IndexNow 1 URL.**

**Stand 05.10.: X2s-Retro-Winkel geprueft, NICHT gebaut.** Das Markt-Signal vom 21.07. (zwei YouTube-Rankings nennen den X2s "guenstig/Retro") haelt der eigenen Datenlage nicht stand: Der X2s ist **Rang 15 von 17** Bluetooth-Controllern nach Bewertung (3,9 aus 103), **12 sind guenstiger UND besser bewertet**, und die zwei naheliegenden Retro-Kandidaten liegen beide bei 4,3 (8BitDo Ultimate Mobile 45 €, abxylute M4 SnapOn 50 € -- letzterer traegt "Fuer Retro-Emulatoren unterwegs gebaut" schon im claim). Die Site deckt das Thema an 19 Stellen ab, und der X2s ist an 45 Stellen positioniert, darunter vier Longtail-Seiten, die ihn als zeitgemaessen Teleskop-Nachfolger fuehren. Ein Markt-Signal ist ein Grund nachzusehen, kein Beleg.

**Dabei gefunden und behoben:** Auf `marken/gamesir/index.html` stand "X3 Pro (4,0) und **X2s (3,8)** liegen unter dem **gleich teuren** X5 Lite (4,2)" -- zwei Fehler in einem Satz (3,9 laut products.json; 53 € gegen 45 €), waehrend dieselbe Seite zwei Absaetze weiter korrekt "der X2s bei 3,9" sagt. Kein Gate hat es gesehen, weil 3,8 als Zahl GEDECKT ist (§A6-Schwelle, Scuf Nomad). **Neues §A1-Gate:** Eine Bewertung in Klammern hinter einem Produktlink muss die dieses Produkts sein. Repoweit genau eine Stelle dieser Form, und sie war falsch. Batterie 98 -> 102 Faelle.

**B12 ist deployed (bb12f78, 05.10.).** CI gruen, Live-Check: alle 42 Produktseiten tragen ihre Lesezeit, IndexNow 109 URLs HTTP 200 (die Byline steht auf 71 Seiten, deshalb der Voll-Ping). **Damit ist die Buecher-Synthese B1 bis B12 abgearbeitet.** Der content-loop laeuft damit nur noch mit dem S1-Zitier-Pass weiter (Laeufe 2 und 3 am 05.10. erledigt; der naechste Kandidat kommt aus GSC-Paket Lauf 8).

**Stand 05.10.: B12 Zeitversprechen ist gebaut — damit ist die Buecher-Synthese (B1 bis B12) abgearbeitet.** Gemessen: **19 von 127** Seiten nannten ihre eigene Lesezeit, **keine einzige davon eine Produktseite**, waehrend die 42 Produktseiten gerechnet bei 1 bis 3 Minuten liegen (Median 2). Das Zeitversprechen zum Finder stand an **sieben** Stellen, alle "60 Sekunden", und war ungegatet. Jetzt tragen **alle 52 Produktseiten** ihre Lesezeit aus derselben Regel wie die Blog-Artikel (13 vom Sync, 29 von gen_pages, 10 von gen_longtail, beide Generatoren zweistufig). Die Byline sagt dabei auch, was fuer eine Seite das ist ("Kurzcheck ohne eigenen Test · 2 Min. Lesezeit") -- dieselbe Unterscheidung wie der Knopf aus B9 und der Methodik-Absatz aus B11.

**Zwei neue Pruefungen plus ein neues Gate (`sync_zeitversprechen.py --check`, das vierzehnte):** §A1/B12 verlangt die Lesezeit auf einer ABGELEITETEN Menge von Seiten (alle Produktseiten aus products.json, alles unter /produkte/, jeder Blog-Artikel ausser der Listenseite) -- vorher prueefte das Gate nur, wo eine Zahl stand, und eine Seite, die ihre verlor, blieb stumm gruen. §A5/B12 haengt das Finder-Zeitversprechen an EINE Quelle (`scripts/zeitversprechen.py`): Der Sync schreibt die Zahl an alle sieben Stellen, das Gate vergleicht zeichengleich und verlangt jede Stelle genau einmal; ob 60 Sekunden stimmen, prueft es ausdruecklich nicht. Batterie von 85 auf **98 Faelle** (69 rot, 29 gruen). P-13 steht bei 25 Mechanismen, Katalog v5.4.

**Pruefrunde 39 (B12): zwei Blocker, dreizehn Hinweise, alle behoben.** Blocker 1 und 2 trafen dieselbe Zeile: Meine erste Fassung SUCHTE das Zeitversprechen per Muster und entschied am Umfeld. Fuenf Umformulierungen blieben gruen ("in zwei Minuten", "in 90 s", "in neunzig Sekunden", Zusage entfernt, Kachel ersetzt), eine zusaetzliche Zusage auf der Finder-Seite ebenso -- und ein Fehlersuche-Artikel wurde faelschlich rot, weil "Wahl" und "Ergebnis" Alltagswoerter sind. Jetzt eine Quelle, ein Sync, ein Zeichenvergleich. Von den Hinweisen die drei wichtigsten: Die **Byline zaehlte sich selbst mit** und hat auf zwei Seiten die Lesezeit von 1 auf 2 Minuten gekippt (eine Messung, deren Ergebnis in die gemessene Menge zurueckfliesst); das BYLINE-Muster war **unbegrenzt**, womit eine Lesezeit irgendwo auf der Seite die Byline-Pflicht erfuellte; und die Byline stand mit **2,74:1** Kontrast unter WCAG AA (4,5:1) -- eine Altlast auf 19 Seiten, die durch B12 auf 71 gewachsen waere; jetzt **5,79:1**, im Browser nachgemessen.

**Dabei selbst gebaut und selbst gefunden:** Beim Ersetzen des Heuristik-Blocks habe ich die Anwesenheitspflicht mitgeloescht, und verify blieb gruen -- eine geloeschte Pruefung meldet nichts. Genau das ist dem Finder-§A6-Gate zweimal passiert, die Lehre stand im selben File. Der Block hat jetzt Trennmarken.

**B11 ist deployed (0127ae0, 05.10.).** CI gruen, Live-Check auf allen drei Seiten bestanden, IndexNow 3 URLs HTTP 200. Naechste Baustelle: **B12 Zeitversprechen als Nutzenargument** (Hormozi, gering), danach X2s-Retro-Winkel und der S1-Zitier-Pass (wartet auf GSC-Paket).

**Stand 05.10.: B11 Positionierung ist gebaut.** Gemessen ueber alle 127 Seiten: "YouTube" stand auf **0** Seiten, "Amazon" auf der Startseite dreimal im Seiteninhalt und jedes Mal als DATENQUELLE (mit Footer vier, die vierte ist der Provisionshinweis), auf /ueber-uns/ zweimal, beide der Provisionshinweis. Positioniert wurde gegen "klassische Affiliate-Seiten" und "Marketing-Blabla", also gegen einen Gegner, den der Leser gar nicht erwaegt (Dunford). Jetzt steht auf der Startseite ein Abschnitt "Warum nicht einfach bei Amazon schauen?" mit drei abgeleiteten Antworten (33 von 42 Seiten mit Kompatibilitaets-Kasten, 42 Seiten mit mindestens zwei Schwaechen, 1 von 28 Controllern unter der Schwelle, 6 Seiten mit dem B10-Hinweis) und einem Schlusssatz zum Video (Lesezeit der Testseiten: 1 bis 2 Minuten). `scripts/positionierung.py` traegt die Regel, `sync_positionierung.py` setzt sie auf drei Seiten.

**Zweiter Befund, groesser als die Massnahme:** /ueber-uns/ und /redaktion/ sagten beide "**Jeder** Controller wird ueber mehrere Wochen im echten Gaming-Alltag getestet", /redaktion/ sogar "mindestens 2 bis 3 Wochen". Daneben sagt die Startseite "42 Modelle, 13 davon ausfuehrlich getestet", und gemessen tragen 13 der 42 Produktseiten einen eigenen Test. Beide Seiten sagen jetzt beide Zahlen und benennen, was die uebrigen 29 Seiten sind. Dazu raus: "Wir messen Input-Latenz" (/redaktion/) bzw. "Wir messen Latenz" (/ueber-uns/) -- **keine einzige der 42 Produktseiten** nennt eine Millisekunden-Zahl, und die ms-Angaben im Repo stehen in EINEM Blog-Artikel und EINEM Hub, alle als allgemeine Spanne. Derselbe Satz stand in der Autorenbox auf /redaktion/ ("Verbindung und Latenz") und ist dort mit raus. **Fuer Yasin:** Wenn gemessen wird, gehoert die Zahl auf die Produktseite, dann kann der Satz zurueck.

**Gate §B11** prueft fuenf Eigenschaften: genau ein Block je Seite und BEIDE Marker genau einmal, jede gemessene Zahl drin UND keine ungedeckte Zahl (Drift-Gate), die Alternative benannt plus Lesezeit und Mindestzahl der Schwaechen, keine All-Aussage ueber eigene Tests auf den Methodenseiten, und der Gegentest ueber alle 127 Seiten. Dazu **neu §A6**: Jede der 42 Produktseiten muss mindestens zwei Schwaechen nennen (Parser, nicht Regex) -- Verfassungsrecht seit dem ersten Tag und bis heute von NICHTS geprueft; Beleg: eine handgepflegte Review-Seite von 4 auf 1 Schwaeche gekuerzt, Lauf blieb gruen. Batterie von 59 auf **85 Faelle** (58 rot, 27 gruen), dazu 23 einzeln gemessene Saetze fuer die All-Aussagen-Pruefung und 10 Markup-Formen fuer die Schwaechen-Zaehlung. Pattern **P-16 Positionierungs-Pattern** mit sechs Mechanismen, Katalog v5.3.

**Pruefrunde 37 (B11): zwei Blocker, zehn Hinweise, alle behoben.** Blocker 1: Die All-Aussagen-Pruefung nannte sich im Kommentar "Eigenschaft statt Satz" und fing von zehn echten All-Aussagen EINE, waehrend neun wahre Saetze rot wurden -- darunter die ehrliche Korrektur "NICHT jeder Controller ist von uns getestet", bei der die Meldung das "Nicht" abschnitt. Jetzt zwei Satzstellungen, Fuellwoerter, "Test" als Substantiv, die Form "kein X ohne Test", Ausnahmen fuer Verneinung, Frage und genannte Zahl, und die Schwelle haengt an der genannten Klasse (Controller gegen Controller). Die GRENZE steht jetzt im Code und in P-16: Stichprobe auf die bekannten Formen, kein Beweis. Blocker 2: der §A6-Satz auf der Startseite war ungegatet (siehe oben). Dazu zehn Hinweise, darunter drei falsch aufgeschriebene Messungen von mir (Amazon-Stellen, ms-Angaben, das Zitat aus /ueber-uns/) und die Autorenbox, in der die Latenz-Aussage noch stand. **Runde 38 (Nachpruefung): Freigabe, mit fuenf weiteren Befunden** -- die Verb-zuerst-Alternative machte 7 von 14 legitimen Saetzen rot, die Zahl-Ausnahme galt jeder nackten 13, die Schwaechen-Zaehlung kannte keine Void-Tags (ein `<img>` im Kasten haette jedes spaetere `<li>` mitgezaehlt), und die Meldung zitierte Pilcrow-Zeichen mit. Alle vier behoben und einzeln nachgemessen; die zwei verbleibenden Grenzen des Musters stehen im Code.

**B10 ist deployed (c860906, 05.10.).** CI gruen, Live-Check an allen sechs Seiten bestanden, IndexNow 6 URLs HTTP 200. Damit sind B6 bis B10 draussen; die naechste Baustelle ist **B11 Positionierung gegen Amazon und YouTube** (Startseite + /ueber-uns/, Quelle Dunford), danach B12 Zeitversprechen.

**Hinweis fuer kuenftige Sessions:** Am 05.10. war `git` auf diesem Rechner nach dem macOS-Update (Darwin 27) blockiert — jeder Aufruf meldete *"You have not agreed to the Xcode license agreements"*, und es gibt nur `/usr/bin/git` (den Xcode-Shim), kein Homebrew-git. Yasin hat `sudo xcodebuild -license` ausgefuehrt, danach lief es wieder. Wenn git nach einem OS-Update erneut streikt: genau dieser Befehl, er braucht sudo und damit Yasin.

**Claude Code (nächste Session, autonom — Reihenfolge):**
0. **Erledigt 01.10.:** Die Liste der ungegateten Flächen ist abgearbeitet (robots.txt, Sitemap-Rückrichtung, longtail.json als Struktur, platform/type gegen das JS-Vokabular, verwaiste Seiten über die Verlinkung, video gegen products.json, eigene 404-Seite). Offen bleiben nur noch Kleinigkeiten ohne Befundcharakter: `.nojekyll` und `CNAME` fallen aus der Tag-Dateiliste, `style.css` wird nur gehasht, kein Feed/RSS.

1. **Title-Rückbau-Experiment `controller-verbindet-nicht` neu spezifizieren, bevor es läuft.** In `04-loops/gsc-loop.md` liegt es als nächster Schritt nach dem Freeze: Der Title wurde in content-loop Lauf 2 von "5 Lösungen die helfen" auf "Meist in 2 Min. gelöst" geändert (Commit 1b92526, Baseline 0 Klicks / 47 Impressionen), seither ist die Seite unsichtbar. Die Seite steht **nicht** auf der Freeze-Liste, das Experiment ist also nicht blockiert. **Aber der Rückbau-Kandidat passt nach B5 nicht mehr:** Die Seite behandelt jetzt nicht mehr nur fünf Kopplungs-Ursachen, sondern vier Symptomklassen; "5 Lösungen die helfen" wäre eine falsche Beschreibung. Vor dem Experiment also entscheiden, ob zurückgebaut oder ein dritter Title gegen die alte Baseline getestet wird. **Nicht im selben Commit wie ein Content-Ausbau** — sonst ist die Ursache wieder nicht zuordenbar, genau die Lehre aus Lauf 3. Hinweis zur Sauberkeit: Die Description dieser Seite wurde am 01.10. mit dem Ausbau angepasst (der alte Text versprach nur eine von fünf Ursachen). Bei 0 Impressionen im aktuellen Zeitraum ist dabei nichts zu verlieren, es gehört aber in die Bewertung des Experiments.
2. **gsc-loop Lauf 8**, sobald Yasins Paket kommt (~Mitte Oktober; Checkliste Lauf 8 steht in `04-loops/gsc-loop.md`). Schwerpunkt: hält die Erholung (41,8 → ?), greifen die Q4-Seiten ("geschenk"/"black friday"-Queries), und **zeigen die Marken-Seiten nach der Offensive vom 30.09. mehr Impressionen auf Marken-Queries?** Konkret zu beobachten: `razer controller`, `razer controller android`, `backbone android`, `gamesir vs backbone`, `8bitdo controller`, dazu die Seitenzeilen `marken/razer` (Basis 11 Impr./28T), `marken/gamesir`, `marken/8bitdo`, `marken/backbone`.
3. **preis-loop Voll-Abgleich** — überfällig, Datenstand 21.07.; braucht Yasins Screenshots (§A5). Neu zu beachten: Nach jeder products.json-Änderung `python3 scripts/nachziehen.py` laufen lassen, sonst wird verify rot (die Marken-Hubs tragen jetzt Preise und Bewertungen im Fließtext).
**Leitplanke: Meta-Freeze** — gültig ist die differenzierte Fassung in `04-loops/LOOP-STATE.md` Zeile 7 (seit Lauf 4, 15.08.): gesperrt sind **nur die 10 Impressions-Träger** aus `raw/gsc/2026-08-15.md` (Startseite, hall-effect-erklaert, Hubs ios/android/mini, gamesir-oder-backbone, g8-galileo-review, marken/8bitdo+gamesir, universal-Hub). Alle übrigen Seiten: Optimierung frei. Bauen und Content-Ausbau überall ja. Q4-Seiten ohnehin ausgenommen (neu, ohne Historie).
*Korrektur 01.10.:* Hier stand bis dahin die alte undifferenzierte Fassung ("keine Änderungen an Seiten mit Impressionen"), die seit dem 15.08. überholt war. Bei B5 hätte sie mich dazu gebracht, eine erlaubte und sachlich nötige Description-Korrektur zurückzunehmen. Zwei Leitplanken-Texte im Brain, einer davon veraltet und strenger: Ab jetzt steht die Leitplanke an genau einem Ort, hier nur der Verweis.
Longtail-Batches 2–5 bleiben geparkt. Nach jedem Paket: verify grün, Commit+Push, indexnow_ping, STATUS/LOOP-STATE/Protokoll.

**Yasin, aus B6 (3 Punkte):**
1. **ERLEDIGT 06.10.: alle 14 Spec-Chips sind geklaert** -- auf Yasins Anweisung ("geh selber mit chrome auf amazon") habe ich die sieben Produktseiten selbst gelesen. **Von acht belegpflichtigen Aussagen waren zwei belegt, drei FALSCH und drei unbelegt.** Falsch: "4 Ruecktasten" bei Kishi V3 und V3 Pro (es sind 2 Ruecktasten plus 2 Bumper) und "Switch/PC" beim Ultimate 2C (das Listing ist die Wired-Variante fuer Windows PC und Android, die Switch-Version ist ein anderes Produkt). Unbelegt und entfernt: Gewicht beim G8 Galileo (kein Produktgewicht auf der Seite), Akku beim Backbone Pro, "Switch/PC" beim G8 Plus. Die belegten Werte stehen jetzt IN products.json, nicht nur auf der Karte -- gemessen: **0 ungedeckte Chip-Werte**. Beleg: `03-research/raw/amazon/2026-10-06-spec-chips-selbst-geprueft.md`.

**NEU UND DRINGEND, braucht deine Entscheidung:** (a) Der **Backbone Pro ist bei Amazon nicht kaufbar** ("Derzeit nicht verfuegbar"), und unsere ASIN B0DQM23MLZ leitet auf **B0GN92GV2Z** um -- unsere Seiten bewerben ihn mit 190 € und "Verfuegbar". (b) **"Verfuegbar" steht 234 Mal im Markup und kommt aus nichts**: products.json hat kein Verfuegbarkeits-Feld, kein Gate prueft es, und in mindestens einem Fall ist es falsch. (c) Alle sieben abgelesenen **Preise weichen ab** (Kishi V3 Pro 123,72 € statt 152 €, G8 Galileo 67,99 € statt 80 €) -- bewusst NICHT eingetragen, weil der Datenstand eine Konstante fuers ganze Repo ist: entweder Vollabgleich ueber alle 42 oder keiner. Die Zahlen liegen im Beleg-Protokoll bereit.

*Der urspruengliche Befund (B6):* -- die Liste mit ASINs und Links steht in `03-research/raw/amazon/SCREENSHOT-LISTE-spec-chips.md`. Von den urspruenglich 14 gemeldeten Chips brauchten **fuenf keinen Beleg** und sind am 06.10. erledigt: zwei waren nur andere Schluessel-Schreibweisen (`Gewicht` statt `Gew.`, `Typ: Vergold. Kontakte` statt `Kontakte: vergoldet`), einer war ein Messfehler von mir (`&lt;` gegen `<` verglichen), und zwei Plattform-Chips sind aus `worksOn` ableitbar und wahr -- die haengen jetzt an einem eigenen §A5-Gate, statt ungeprueft zu bleiben. Der urspruengliche Befund: Sie standen auf den Bestenlisten und stehen weiter auf den Review-Seiten: `Gew. 135 g` (x5-lite) · `Extra 4 Ruecktasten` (kishi-v3) · `Sticks TMR+Haptik` und `Extra Haptik` (kishi-v3-pro) · `Sticks Hall-Effect` (x2s) · `Sticks Hall-Effect` (ultimate-mobile) · `Fokus Shooter` (rog-tessen) · `Akku 40 h` (backbone-pro). Mehrere bestaetigt products.json im `claim`-Feld desselben Produkts, fuehrt sie aber nicht in `specs` — **der Datenkern widerspricht sich selbst**. Ich habe sie NICHT eingetragen: eine unbelegte Produktaussage in die Quelle der Wahrheit zu schreiben, verbietet §A5.
2. **Soll umgerankt werden?** Der sitewide "Testsieger" GameSir G8 Galileo (4,2 aus 706, 80 €) ist nach geglaetteter Bewertung **Platz 12 von 28**. Platz 5 der Gesamtliste, der 8BitDo Ultimate 2C, hat 4,6 aus 2.188 zu 30 €. Es gibt gute Gruende fuer die heutige Ordnung (der 2C ist kabelgebunden und laeuft nicht am iPhone), und sie stehen jetzt auf der Seite. Die Entscheidung selbst ist redaktionell und kommerziell und gehoert dir — im Generator ist sie eine Zeile.
3. **Sieben der 17 nicht gelisteten Controller liegen nach Sternen ueber mindestens drei der 11 gelisteten** (die Schwelle gehoert dazu, sonst bedeutet die Zahl nichts: ueber mindestens zwei sind es 14, ueber mindestens vier noch 3). Es sind abxylute-s8 (4,3/273), abxylute-m4-snapon (4,3/417), marsgaming-mgpxpro (4,3/16), trust-gxt-rgb (4,2/355), shanwan-teleskop-black und shanwan-metallic (je 4,2/826) und marsgaming-mgp-bt2 (4,2/40). Die erste Fassung nannte "fuenf" und zaehlte ein gelistetes Produkt mit, die zweite "vier" — beide ohne Schwelle und damit nicht nachrechenbar.

**Yasin, Stopp-Punkt `.github/workflows/` (4 gemessene Punkte, alle am 05.10. von Yasin freigegeben und umgesetzt):**
1. **ERLEDIGT 05.10. (von Yasin freigegeben):** Die vier Gates, die nirgends in CI liefen, fahren jetzt mit (`sync_footer.py --check`, `sync_lesezeit.py --check`, `sync_kompat.py --check`, `css_kaskade.py`; zusammen 1,6 Sekunden). Damit laufen alle vierzehn Gates in CI: sieben als eigener Schritt, sieben als Unter-Gate ueber verify.py. Der urspruengliche Befund: Der Workflow fuhr **drei** Gates, das Repo hatte **vierzehn** mit Exit 0/1. **Fünf** laufen über `verify.py` mit, weil es sie als Unter-Gate startet (`gen_brand_sections`, `gen_preisfrage`, `gen_bestenliste`, `sync_hublinks`, `sync_guenstiger` — gemessen an den `_gate(`-Aufrufen). **Nur lokal, nirgends in CI: `sync_footer.py --check`, `sync_lesezeit.py --check`, `sync_kompat.py --check`, `css_kaskade.py`.** Ein Push, der eines dieser vier bricht, deployt grün. (`sync_positionierung.py --check` und `sync_zeitversprechen.py --check` laufen seit B11/B12 als Unter-Gate über verify.py mit.)
2. **ERLEDIGT 05.10. (von Yasin freigegeben):** `node` wird jetzt mit `actions/setup-node@v4` angefordert und auf Hauptversion 22 festgelegt, und der verify-Schritt faellt zusaetzlich, wenn die Warnung "node fehlt" im Lauf steht -- damit kann ein spaeterer Umbau den Schritt nicht stillschweigend entfernen. Der urspruengliche Befund: `node` kam im Workflow nicht vor, und das §A6-Gate braucht es. **Gemessen am Lauf von f6fbad8: es läuft heute** -- verify.py meldet in CI "0 Fehler, 0 Warnungen", und die "node fehlt"-Warnung wäre eine. Node steckt also im `ubuntu-latest`-Image, nicht im Workflow. Fixiert ist nichts, geprüft ist nichts, und derselbe Lauf warnt: **"The ubuntu-latest label will migrate to Ubuntu 26 beginning October 19, 2026"** -- in gut zwei Wochen wechselt genau das Image, aus dem diese Abhängigkeit stillschweigend kommt. Fällt Node dabei weg, wird aus dem stärksten §A6-Gate eine Warnung bei Exit 0 und der Deploy bleibt grün (nachgemessen ohne `node` im PATH: Exit 0 mit sichtbarer Warnung, genau wie gebaut). Ein `actions/setup-node` oder ein `command -v node ||` im Gate-Job würde das festnageln.
3. **ERLEDIGT 05.10. (von Yasin freigegeben):** Alle fuenf Actions stehen jetzt auf einer Hauptversion, die auf node24 laeuft (checkout@v5, setup-python@v6, setup-node@v5, upload-pages-artifact@v5, deploy-pages@v5) -- geprueft an `runs.using` in der jeweiligen action.yml, nicht am Versionsnamen. Besonderheit: `upload-pages-artifact@v4` pinnt INTERN `upload-artifact@v4.6.2` und haette die Warnung stehen lassen, erst v5 zieht auf v7.0.0. Der urspruengliche Befund aus dem CI-Lauf 37357463288: GitHub warnte am Ende jedes Jobs *"Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: actions/checkout@v4, actions/setup-node@v4, actions/setup-python@v5."* Das betrifft die Laufzeit der Actions, nicht unser node 22. Laeuft heute, steht aber auf einem Auslaufpfad -- irgendwann auf @v5 ziehen.
4. **ERLEDIGT 05.10. (von Yasin freigegeben):** Der Kommentar über `python-version: '3.12'` sagte "die Skripte nutzen keine Konstrukte oberhalb von 3.9, die Festlegung dient nur der Reproduzierbarkeit". Gemessen falsch: `gen_brand_sections.py:200` hat einen Backslash im Ausdrucksteil eines f-Strings (erst ab PEP 701 / 3.12 erlaubt) und ist unter 3.9 nicht parsebar -- 37 der 38 Skripte parsen, dieses nicht. Die 3.12 ist **tragend**; der Kommentar sagt das jetzt. Der Nachsatz "Alle drei Gates brauchen nur die Standardbibliothek" ist mit dem node-Punkt mitkorrigiert.

**Yasin (asynchron, 4 Punkte):** GSC-Paket für Lauf 8 (~Mitte Oktober, 7-Tage + 28-Tage + Indexierungsbericht) · **NEU: Amazon-Screenshots für 3 widersprüchliche Produkte** (8BitDo Ultimate 2C B0D72WYT8Z zuerst, dazu GameSir X3 Pro und die Tablet-Frage bei Kishi V3 / V3 Pro / X5 Lite — siehe Befund-Tabelle) · 2 Key-Visual-Prompts für die Q4-Seiten (geschenke-fuer-mobile-gamer, black-friday) · Black-Friday-Screenshots am 27.–30.11. Dazu jederzeit: Amazon-Screenshots für preis-loop.

*(Wiederherstellungs-Notiz 01.10.: Diese zwei Textzeilen samt Leerzeile fehlten ab `5b84ba7` (dort endet die Datei bereits mit "Longtail-Batc"), abgeschnitten wurde also in dem Fenster zwischen `a530f1c` und `5b84ba7`. Abgeschnitten wurde mitten im Wort, bei einem meiner eigenen Schreibvorgänge an dieser Datei in jenem Fenster. Welcher es war, ist nicht mehr feststellbar; `sync_footer.py` war es nicht (es schließt `brain/` aus, nachgemessen per Hash-Vergleich). Diese Ursachenangabe stand hier zuerst falsch, also derselbe Fehler ein zweites Mal in derselben Notiz. Schwerer als der Verlust war ohnehin meine Reaktion: Ich habe die Stelle als "seit Monaten abgeschnitten, Rest auch in der Git-Historie nicht mehr vorhanden" gekennzeichnet, ohne die Historie zu befragen. `git show a530f1c:brain/STATUS.md` liefert den vollen Text, und verloren waren nicht ein halber Satz, sondern zwei Zeilen plus Yasins vier offene Punkte. Diagnose vor Fix heisst auch: eine negative Aussage ist eine Messung, nicht ein Eindruck.)*
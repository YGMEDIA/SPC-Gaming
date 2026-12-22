# Anhang zu 2026-12-21 · Site · Statischer Fuss: die Proben

Erzeugt aus den Ausgabedateien des Laufs vom 22.12.2026 (Python 3.14, node 26), nicht
abgetippt. Jede Probe ändert die Quelle in einer Wegwerfkopie, lässt die Syncs laufen und
zählt die Fehlermeldungen von `verify.py`. 0 heißt grün. 114 heißt: 1 aus dem neuen Gate,
113 aus den älteren Linkprüfungen, die je Seite einmal melden. „Stub" ist immer
`/marken/ipega/`. Das Protokoll selbst: `2026-12-21-site-statischer-fuss.md`.
Die Namen der Proben gelten nur innerhalb ihres Abschnitts.

## Aus der zweiten Fassung (33 Proben, 6 grün)

F0 Kontrolle unveraendert: 0 · F1 Stub /marken/ipega/: 1 · F2 Stub ohne
Schluss-Schraegstrich: 1 · F3 Attribut vor href: 1 · F4 verschachteltes Markup: 1 · F5
einfache Anfuehrungszeichen: 1 · F6 Zeilenumbruch im Tag: 1 · F7 Grossschreibung: 1 · F8
absolute Adresse der eigenen Domain: 1 · F8b absolute Adresse mit www: 1 · F9 /404.html: 1 ·
F10 Stub mit Anker: 1 · F11 Stub mit Query: 1 · F12 noindex /suche/: 1 · F13 fehlende Seite:
114 · F14 echte Seite ohne Schluss-Schraegstrich: 1 · F15 Link ohne Ziel (#): 1 · F16
relativer Pfad: 1 · F17 Kontrolle: externer Link: 0 · F18 Kontrolle: weitere echte Seite: 0
· F19 Gedankenstrich im Fuss: 1 · F20 <a> ohne href: 1 · F21 index.html im Pfad: 114 · F22
Kontrolle: echte Seite mit Anker: 0 · H1 Kopfzeile: Stub im nav-Array: 1 · H2 Kopfzeile:
noindex /suche/: 1 · H3 Kopfzeile: ohne Schluss-Schraegstrich: 1 · H4 Kontrolle Kopfzeile:
andere echte Seite: 0 · F23 Vorlage, die sync_footer nicht uebersetzen kann (geschweifte
Klammer): 1 · F24 Nicht geschlossenes <a> im Fuss: 1 · W1 /redaktion/ nur noch in einem
Inline-Skript verlinkt: 1 · W2 /redaktion/ nur noch in einem HTML-Kommentar verlinkt: 1 · W3
Kontrolle: /redaktion/ nur noch von EINER Seite per <a> verlinkt: 0.

## Formen aus dem zweiten Prüflauf (25 Proben, 7 grün)

G0 Kontrolle unveraendert: 0 · K6 nav-Eintrag in doppelten Anfuehrungszeichen auf den Stub:
1 · K6b Kontrolle: doppelte Anfuehrungszeichen, echte Seite: 0 · K7 auskommentierter
nav-Eintrag auf den Stub: 0 · K7b Blockkommentar um einen nav-Eintrag: 0 · K11 nav.push nach
dem Array: 1 · K12 nav-Eintrag mit Backticks: 1 · K13 nav-Eintrag mit Variable als Wert: 1 ·
A28 zwei href, das erste auf den Stub: 2 · B22 zwei href, das zweite auf den Stub: 1 · A17
eigene Domain mit Port 443: 1 · A19 https:/ mit einem Schraegstrich: 1 · B04 eigene Domain
mit Benutzerteil: 1 · A20 Host mit Punkt am Ende: 1 · A25 <area href> auf den Stub: 1 · A35
javascript:void(0): 1 · B15 Kontrolle: Seitenanker #site-header: 0 · D1 /README.md (nicht
ausgeliefert): 1 · D2 /brain/STATUS.md (nicht ausgeliefert): 1 · D3 /scripts/verify.py
(nicht ausgeliefert): 1 · D4 Kontrolle: /sitemap.xml: 0 · D5 Kontrolle: /llms.txt: 0 · E1
Gedankenstrich als &mdash;: 1 · E2 Gedankenstrich als &#8212;: 1 · E3 Gedankenstrich als
&#x2014;: 1.

## Schreibweisen von noindex auf der Zielseite, Waisen-Zähler (15 Proben, 3 grün)

M1 /kontakt/ noindex, Hausnotation: 1 · M2 /kontakt/ noindex, content vor name: 1 · M3
/kontakt/ noindex, einfache Anfuehrungszeichen: 1 · M4 /kontakt/ noindex, ohne
Anfuehrungszeichen: 1 · M5 /kontakt/ noindex fuer googlebot: 1 · M6 /kontakt/ content=none:
1 · M7 /kontakt/ refresh ohne Anfuehrungszeichen: 1 · M8 Kontrolle: /kontakt/ index, follow:
0 · W5 /redaktion/ nur noch als data-href: 1 · W6 Kontrolle: /redaktion/ nur noch per <area
href>: 0 · W7 /redaktion/ nur noch in <template>: 1 · W8 Kontrolle: Attribut mit > vor href:
0 · W9 /redaktion/ nur noch in <textarea>: 1 · W10 Kontrolle: absolute Adresse der eigenen
Domain: 1 · W11 Zielseite nennt das WORT noindex im Text, ist aber echt und unverlinkt: 1.

## Pfadform, Verweise nur mit JavaScript, Ausschlussliste des Deploys (28 Proben, 6 grün)

P1 Prozent-Kodierung im Pfad (nav-Array): 114 · P2 Punktsegment /blog/../marken/ipega/: 114
· P3 doppelter Schraegstrich /marken//ipega/: 114 · P5 Tabulator im href: 114 · P6 Host
prozent-kodiert (nav-Array): 1 · P7 Schema und Host gross geschrieben: 1 · P8 <a xlink:href>
auf den Stub: 1 · P9 /Sitemap.xml (falsche Grossschreibung): 114 · P10 <base> auf einer
Seite: 1 · P11 Blog-Knopf (nur mit JavaScript) auf den Stub: 1 · P12 Linkziel aus einem
Ausdruck in buildHeader(): 1 · P12b zweite Schleife mit ${n.href} in buildHeader(): 1 · P13
nav[0].href nach dem Array zugewiesen: 1 · P13b nav.concat nach dem Array: 0 · P18 zweite
Liste ueber die eine Schleife gerendert: 1 · P19 Kontrolle: nav.find und nav.filter (nur
lesen): 0 · P20 Zuweisung an .href ueber nav.find: 1 · P21 zweite Schleife ueber
nav.filter(…).map: 0 · P14 nicht geschlossenes <a> auf den Stub: 2 · P15 ///marken/ipega/:
114 · P16 http:/blog/ (echte Seite, ein Schraegstrich): 1 · P17 https:///blog/ (echte Seite,
drei Schraegstriche): 1 · K14 Kontrolle: nav.push in einer ANDEREN Funktion: 0 · K15
Kontrolle: auskommentierte Kopie von buildHeader davor: 0 · M9 /kontakt/ noindex-Meta im
<body>: 1 · M10 Kontrolle: /kontakt/ auskommentiertes noindex-Meta: 0 · X1 Ausschlussliste
des Deploys nicht lesbar: 1 · X2 Ausschlussmuster mit Platzhalter: 1.

## Neu zur vierten Fassung (36 Proben, 10 grüne Kontrollen)

V1 Fuss: Ziel nur mit JS ein anderes: 2 · V2 Fuss: freier Text nur mit JS anders: 2 · V3
Fuss: zwei Verweise nur mit JS vertauscht: 2 · V4 Fuss: Cookie-Link fehlt: 1 · V4b Fuss:
Cookie-Link erst im Browser entfernt: 2 · V5b Kopf: Blog-Knopf fehlt: 1 · V5 Kopf:
Blog-Knopf zeigt auf eine Weiterleitung: 1 · V6 Fuss: umgeschrieben in setTimeout: 2 · V7
Fuss: umgeschrieben in requestAnimationFrame: 2 · V8 main.js mit Syntaxfehler: 1 · V9 Kopf:
etwas anderes als innerHTML: 2 · V10 Kopf: Verweis nur auf /controller/ ein anderer: 2 · V11
Fuss: Verweis nur auf /kontakt/ ein anderer: 2 · V12 Fuss: Gedankenstrich nur mit JS: 3 ·
V13 Fuss: Verweis nur mit JS, den der Parser nicht sieht: 2 · V14 Fuss: wird gar nicht
eingesetzt: 2 · V15 /blog/ auf noindex: Knopf und Fusszeile: 4 · V16 die Probe fehlt: 1 ·
V17 Kopf: nav im Aufruf veraendert: 1 · V18 Endlosschleife in main.js: 1 · V19 /suche/
(noindex) ohne Fusszeile: 2 · V20 /kontakt/ ohne Kopfzeile: 1 · V21 nav: Backslash im Text:
1 · V22 nav: Eintrag ohne label: 1 · V23 nav: Variable statt Text: 1 · V24 /kontakt/ laedt
sich neu (content="300") und hat keine Fusszeile: 1 · K1 neuer nav-Eintrag in ueblicher
Form: 0 · K2 derselbe mit doppelten Anfuehrungszeichen: 0 · K3 auskommentierter nav-Eintrag
(//): 0 · K4 auskommentierter nav-Eintrag (/* */): 0 · K5 neuer Fusszeilen-Verweis in
ueblicher Form: 0 · K6 fremde Adresse in der Fusszeile: 0 · K7 auskommentierte Kopie von
buildHeader() davor (// am Zeilenanfang): 0 · K8 Text mit Entity in der Fusszeile: 0 · K9
unbeteiligtes setTimeout in main.js: 0 · K10 Zeilenumbruch mitten im Verweis der Fusszeile:
0.

## Neu zur fünften Fassung (33 Proben, 4 grüne Kontrollen)

Bis zur sechsten Fassung hießen sie W1 bis W28 und K11 bis K15; K11 bis K15 gab es damit
doppelt. Jetzt Y1 bis Y28 und YK11 bis YK15.

Y1 then: 2 · Y2 await: 2 · Y3 window.onload: 2 · Y4 pageshow: 2 · Y5 load (Kontrolle): 2 ·
Y6 visibilitychange: 2 · Y7 'IntersectionObserver' in window: 2 · Y8
window.requestIdleCallback: 2 · Y9 typeof IntersectionObserver: 2 · Y10 new
IntersectionObserver in try/catch: 2 · Y11 globalThis.matchMedia: 2 · Y12 self.matchMedia: 2
· Y13 document.fonts: 2 · Y14 navigator.userAgentData: 2 · Y15 insertAdjacentHTML in
try/catch: 2 · Y16 classList in try/catch: 2 · Y17 new Function: 1 · Y18 fetch: 2 · Y19
fetch als Attrappe, await: 2 · Y20 fetch als Attrappe, then: 2 · Y21 verworfenes Promise: 1
· Y22 node endet mitten in der Ausgabe: 1 · Y23 deploy.yml schliesst /geschenke/ aus: 116 ·
Y24 Seite unter SPC-Gaming-Visuals verlinkt: 114 · Y25 einzige Linkquelle wird nicht
ausgeliefert: 2 · Y26 nav: ...EXTRA: 1 · Y27 leerer Kommentar <!-->: 3 · Y28 leerer
Kommentar <!--->: 3 · YK11 gewoehnlicher Kommentar in der Fusszeile: 0 · YK12 harmloses
then: 0 · YK13 Sprache selbst: Set, JSON, Math, RegExp, Date: 0 · YK14 Klick aendert die
Fusszeile: 1 · YK15 deploy.yml unveraendert, Datei im Visuals-Ordner: 0.

## Neu zur sechsten Fassung (18 Proben, 4 grün: zwei Kontrollen und zwei benannte Grenzen)

Z1 Kopf: documentElement.lang entscheidet: 1 · Z2 Kopf: 'animate' in documentElement: 1 · Z3
Kopf: 'animate' in document.body: 1 · Z4 Kopf: Object.hasOwn(window, …): 1 · Z5 Zuweisung
ohne Deklaration: 1 · Z6 setTimeout liefert eine Nummer: 1 · Z7 fuenfte Zeile: dataset am
Fuss: 2 · Z8 eine der vier Zeilen doppelt: 1 · Z9 eine der vier Zeilen anders: nur wenn
leer: 1 · Z10 Kommentar nennt footerEl (ueberstreng, benannt): 1 · Z11 deploy.yml:
--exclude-from: 1 · Z12 deploy.yml: --filter='- geschenke': 1 · Z13 deploy.yml: zweiter
rsync-Aufruf: 1 · Z14 deploy.yml fehlt: 1 · ZK1 nichts geaendert: 0 · ZK2 --exclude=name
statt --exclude name: 0 · ZG1 Grenze: Kopf fragt document.body.dataset: 0 · ZG2 Grenze:
querySelector('footer')?.remove(): 0.

## Neu zur siebten Fassung (19 Proben, 8 grün: Kontrollen und zwei benannte Grenzen)

X1 Kopf: ein zweites data-Attribut am html: 1 · X2 Kopf: console.table: 1 · X3 sicht = 1
ohne Deklaration: 1 · X4 deploy.yml: --exclude={geschenke,suche}: 1 · X5 deploy.yml:
--exclude={brain,geschenke} statt brain: 1 · X6 deploy.yml: --exclude $WEG: 1 · X7
deploy.yml: --exclude '- geschenke': 1 · X8 deploy.yml: Platzhalter ge*: 1 · X9 deploy.yml:
zweiter rsync in einem eigenen Schritt: 1 · X10 deploy.yml: --exclude=geschenke, ein Ziel
der Fusszeile: 116 · X11 Rechnen mit document.body (ueberstreng, benannt): 1 · XK1 nichts
geaendert: 0 · XK2 data-active-page neu auf einer Seite: 0 · XK3 console.info: 0 · XK4 name
an einem neuen Element: 0 · XK5 mousemove, der ein Ziel erwartet: 0 · XK6 rsync nur in einem
Kommentar: 0 · XG1 Grenze: this.matchMedia vor der Funktion: 0 · XG2 Grenze: import() mit
catch: 0.

## Neu zur achten Fassung (13 Proben, 7 grün: Kontrollen und drei benannte Grenzen)

Z1 Kopf: { saison, ...dataset }: 1 · Z2 Kopf: Object.assign({}, dataset): 1 · Z3 Kopf:
Object.hasOwn(dataset, saison): 1 · Z4 Kopf: Object.keys(dataset): 1 · Z5 Kopf: for (const k
in dataset): 1 · Z6 deploy.yml: Kommentar nennt --exclude 'suche', /suche/ ohne Kopfzeile: 1
· ZK1 nichts geaendert: 0 · ZK2 deploy.yml: Schrittname nennt rsync: 0 · ZK3 deploy.yml:
Kommentar am Zeilenende nennt rsync: 0 · ZK4 dataset setzen und lesen: 0 · ZG1 Grenze: this
in einer Funktion ohne strict mode: 0 · ZG2 Grenze: e.isTrusted am Ereignis: 0 · ZG3 Grenze:
deploy.yml entfernt danach eine Seite: 0.

## Formen des Prüfers aus dem fünften Lauf (49, mit seinen Skripten)

A01 bis A40 waren in der fünften Fassung grün, K01 bis K08 dort schon rot. „T" ist die
Zeile, die in der Fusszeile ein Ziel umschreibt. K09 ist die unveränderte Kontrolle.

A01 'replaceChildren' in footerEl -> T: 2 · A02 'replaceChildren' in footerEl -> leeren: 2 ·
A03 'insertAdjacentHTML' in footerEl -> anhaengen: 2 · A04 documentElement.animate: 2 · A05
documentElement.lang === 'de': 2 · A06 'animate' in documentElement: 2 · A07
documentElement.classList in try/catch: 2 · A08 typeof documentElement.requestFullscreen: 2
· A09 documentElement.classList?.contains: 2 · A10 'animate' in document.body: 2 · A11
document.body.scrollHeight > 100: 2 · A12 'loading' in createElement('img'): 2 · A13 await,
dann load anmelden: 1 · A14 then, dann pageshow anmelden: 1 · A15 setTimeout, dann load
anmelden: 1 · A16 then, dann window.onload setzen: 1 · A17 await, dann await load: 1 · A18
document.onreadystatechange: 1 · A19 document.onvisibilitychange: 1 · A20 window.onfocus: 1
· A21 load + readyState === 'complete': 1 · A22 readystatechange + complete: 1 · A23
import().then().catch(): 1 · A24 await import() in try/catch: 1 · A25 jahr = 2026; (nicht
deklariert): 1 · A26 Tippfehler nach Leeren: 2 · A27 Object.hasOwn(window, …): 2 · A28
hasOwnProperty.call(window, …): 2 · A29 Object.getOwnPropertyNames(window): 2 · A30 zwei
setTimeout, umgekehrte Fristen: 1 · A31 load + setTimeout 0 stellt zurueck: 1 · A32 falsch,
nach 60 s richtig: 1 · A33 nur setzen, wenn leer: 1 · A34 replace auf &amp; (Browser
serialisiert): 1 · A35 setTimeout(fn, 0, el): 2 · A36 requestAnimationFrame(ts): 2 · A37
e.type === 'load': 2 · A38 const t = setTimeout(); if (t): 2 · A39 sloppy this.matchMedia: 1
· A40 console.table: 2 · K01 T direkt: 2 · K02 queueMicrotask: 2 · K03 setInterval: 2 · K04
window.innerWidth: 2 · K05 await load synchron angemeldet: 2 · K06 document.fonts.ready: 2 ·
K07 footerEl.append: 2 · K08 localStorage.theme: 2 · K09 nichts geaendert: 0.

## Angriffe des Prüfers aus dem dritten Lauf (43, mit seinen Skripten)

Bei den Proben zum Waisen-Zähler steht dahinter, wie viele der Fehler Waisen-Fehler sind;
die übrigen entstehen, weil die Probe eine Karte aus dem Blog-Index entfernt.

N1 absolute Adresse http + www auf echte Seite: 1 · N2 absolute Adresse mit falschem Port
8443 auf echte Seite: 1 · N3 protokollrelativ, Benutzerteil, WWW gross, Punkt am Host, Query
und Anker: 1 · N4 Kopf: absolute Adresse mit www im nav-Array auf echte Seite: 1 · N5 Host
mit weichem Trennstrich (&shy;) auf den Stub: 1 · N6 Host mit ideografischem Punkt U+3002
auf den Stub: 1 · N7 Kopf: Host mit breitenlosem Leerzeichen U+200B auf den Stub: 1 · N8
Kopf: nav-Eintrag '\/marken/ipega/' (JS: /marken/ipega/): 1 · N8b Kopf: nav-Eintrag
"\/marken\/ipega\/" (JSON-Schreibweise): 1 · N8c Kopf: nav-Eintrag '/marken/ipega\u002F'
(JS: /marken/ipega/): 1 · N9c Kontrolle: nur der Blockkommentar mit der alten Kopie, sonst
nichts: 0 · N9a Blockkommentar mit alter Kopie davor + Blog-Knopf der ECHTEN Funktion auf
den Stub: 1 · N9b Blockkommentar mit alter Kopie davor + neuer nav-Eintrag der ECHTEN
Funktion auf den Stub: 1 · N10 Vorlage: ${a<GRENZE ? `<a href=Stub>` : ""} (nur mit JS): 1 ·
N11k Kontrolle: nur der Beispielsatz mit http-equiv="refresh" als Text auf controller/: 0 ·
N11 Beispielsatz + Kopf DIESER Seite von Hand um Stub-Link ergaenzt (kein Sync): 1 · N11b
Beispielsatz + Fuss DIESER Seite von Hand um Stub-Link ergaenzt (kein Sync): 1 · N14
Gedankenstrich im Blog-Knopf der Kopfzeile (nur mit JS): 2 · N15 Gedankenstrich in
"Cookie-Einstellungen" (nur mit JS): 2 · N16 Zielseite /kontakt/ (steht im Fuss) leitet per
JavaScript weiter: 0 · N17 Verweis in <template shadowrootmode="open"> (Browser rendert
ihn): 1 · N9g Kontrolle: nur der Blockkommentar mit der alten Kopie von buildFooter(): 0 ·
N9f Blockkommentar mit alter Kopie von buildFooter() davor + Stub-Link in der ECHTEN
Funktion: 1 · N9h Blockkommentar mit alter Kopie von buildFooter() davor + ECHTE Funktion
ohne Impressum-Link: 1 · N10k Kontrolle zu N10: ${a ? `<a href=Stub>` : ""} ohne
Kleiner-Zeichen: 1 · N12 geschachtelte Funktionsdeklaration hinter dem nav-Array: 0 · N20
Kopf: label mit Markup, darin ein Verweis auf den Stub: 1 · N21 Kopf: badge mit Markup,
darin ein Verweis auf den Stub: 1 · F3 Kontrolle: /kontakt/ mit index, follow,
max-image-preview:large: 0 · F1 /kontakt/ (steht im Fuss) mit index, follow,
max-image-preview:none: 0 · F2 Blogartikel mit index, follow, max-image-preview:none: 0 · Wo
einzige Quelle traegt rel="nofollow": 2 (Waisen: 0) · Wp KEIN Link im Browser: <a
xlink:href> in HTML, href fehlt: 3 (Waisen: 1) · Wq einzige Quelle ueber falschen Port 8443
der eigenen Domain: 3 (Waisen: 1) · F4k Kontrolle: einziger Verweis entfernt, Seite ohne
robots-Angabe: 3 (Waisen: 1) · F4l Kontrolle: einziger Verweis entfernt, Seite mit index,
follow, max-image-preview:large: 3 (Waisen: 1) · F4 einziger Verweis entfernt, Seite mit
index, follow, max-image-preview:none: 3 (Waisen: 1) · N8d Kopf: label mit maskiertem
Apostroph 'Yasin\'s Tipp': 1 · N8e Kopf: label mit Entity "Tipps &amp; Tricks": 1 · N23
Fuss: href mit Leerzeichen am Rand auf echte Seite: 1 · N11e Kontrolle: Fusszeile der Seite
entfernt, KEIN Beispielsatz: 2 · N11c Beispielsatz im Fliesstext + Fusszeile der Seite
entfernt: 1 · N11d Beispielsatz im Fliesstext + Kopfzeile der Seite entfernt: 1.

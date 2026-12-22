# 2026-12-22 · Design · Bausteine gewinnen: lesbare Knöpfe, große Überschriften, kräftige Farben

## Was

Beim Ansehen einer Artikelseite fiel ein blauer Kasten ohne Schrift auf. Es war der Hauptknopf:
blaue Schrift auf blauem Grund. Die Ursache war eine einzige Sorte Regel in `style.css`, und sie
hatte mehr Schaden angerichtet als diesen Knopf.

`main .container h2` und `main .container[style*="760px"] a` (dazu `p`, `h3`, `ul`, `li`) wogen mehr
als jede einzelne Klasse. Wo ein Baustein im Artikel oder in einem Container stand, verlor er:

| Baustein | vorgesehen | angezeigt | wo |
|---|---|---|---|
| Hauptknopf der Artikel (`.btn-primary`) | weiß auf Blau | blau auf Blau, 1,00:1 | 18 Artikel |
| Text im dunklen Schlusskasten | hellblau auf Navy | dunkel auf Navy, 1,07:1 | 18 Artikel |
| Große Überschriften der Emotions-Bänder | 32 bis 46 px | 23 px | Startseite (vier), `/controller/ios/`, `/controller/android/`, `/controller/beste/` |
| Produktnamen auf Karten | 16 px, direkt unter der Marke | 23 px mit 32 px Luft darüber | 205 Karten auf 20 Seiten |
| Titel in der Blog-Übersicht | 15 px | 23 px mit 32 px Luft darüber | `/blog/` |

Die Regeln stehen seit dem 09.07.2026 im Stylesheet (Commit `b85d996`). Das erste Emotions-Band der
Startseite gab es da schon (08.07.2026). Drei weitere kamen am 18.07.2026 dazu, die auf den drei
Unterseiten am 19.07.2026. Diese sechs waren von Anfang an betroffen.

**Behoben:**

1. **Die Artikel-Regeln stehen jetzt in `:where()`** und wiegen höchstens so viel wie ein nacktes Element.
   Jede Klasse gewinnt gegen sie. Dasselbe auf den 39 Produktseiten unter `/produkte/` mit `.review-body p`.
2. **Farben kräftiger.** Das blasse Grau (`--ink-dim`, Brotkrumen, Marken, Tabellenköpfe) lag bei 2,7
   bis 3,0:1, das Grün („Verfügbar", Vorteile) bei 3,0 bis 3,3:1, dazu Rot, helles Blau, die weiße
   Schrift auf dem orangen Schild und der Affiliate-Hinweis im Fuß. Alle liegen jetzt über 4,5:1.
3. **„UVP" ist weg.** Das Wort stand neben 39 Preisen auf neun Seiten und in der Vorlage der
   Bestenlisten. 38 davon sind Amazon-Preise. Der 39., das ROG Phone 9 Pro auf `/gaming-phones/`
   („ca. 1.199 €"), hat keine Quelle. Eine Preisempfehlung des Herstellers haben wir nie erhoben. Die
   Black-Friday-Seite sagt es selbst: „aus den regulären Amazon-Preisen".
4. **Kleinigkeiten, die dabei auffielen:** Produktname und Blog-Titel stehen auf 17 px. Das Zeichen in
   den Hinweis-Kästen schrumpfte auf dem Handy auf 3 bis 14 statt 18 px Breite. In den Duellen fehlte dem Gewinner in jeder
   zweiten Tabellenzeile der grüne Grund. Der Vorspann über der ersten großen Überschrift der
   Startseite hatte gar keine Gestaltung. Rückweg-Links und Kompatibilitäts-Hinweis stehen auf 14 px.
5. **Abstände.** An 51 Stellen auf 29 Seiten, darunter 16 Artikel, klaffte zwischen zwei Abschnitten bei
   1280 px eine Lücke von 148 bis 169 px, weil sich zwei Innenabstände und der Rand der Überschrift
   addierten. Jetzt sind es 60 bis 79 px. Auf den vier Bestenlisten klebte der Vorspann an der ersten
   Karte, jetzt liegen 22 px dazwischen.

Titel, Beschreibungen, Preise und Bewertungen sind unverändert.

**Wirkung in der Länge:** Bei 375 px Breite ist `/produkte/` 2.516 px kürzer (von 25.625 px),
`/controller/android/` 1.384 px und `/blog/` 1.369 px. Beim Scrollen ist mehr auf einmal zu sehen.

## Wie

`scripts/stil_pruefung.py` rechnet für jedes Element, welche Regel gewinnt, und stellt zwei Fragen:

1. Hat jeder Text 4,5:1 gegen seinen Grund, im Ruhezustand und mit der Maus darauf?
2. Verliert eine Klasse gegen eine Regel, die das Element nur über Tag, Attribut oder Ort kennt?

`verify.py` ruft beides für jede ausgelieferte Seite und die 404 auf und prüft dazu die Farbtabelle in `:root`,
weil JavaScript Karten und Finder aus denselben Farben baut. „UVP" ist auf den Seiten, in den
Generatoren (`gen_*.py`), im JavaScript und in den beiden Produktdateien gesperrt. Bricht das Werkzeug
ab, meldet `verify.py` das und läuft weiter.

## Warum so

**Ort in `:where()` statt einer Ausnahme für Knöpfe.** Der erste Entwurf nahm nur `.btn` aus. Danach
standen in den Abschnitten der Startseite immer noch 23-px-Überschriften. Die Ausnahme hätte einen
Fall geheilt und die Ursache stehen lassen.

**Gerechnet statt im Browser gemessen.** Der Browser ist genauer, aber `verify.py` läuft vor jedem
Commit und soll mit der Standardbibliothek auskommen (P-7). Bevor die Rechnung ins Gate kam, wurde sie
Text für Text gegen den Browser gehalten. Beim ersten Vergleich wichen 609 von 18.129 Texten ab, die
meisten, weil `:first-child` nicht gelesen wurde. Jetzt sind bei 1280 px rund 17.850 Texte gleich und
knapp 120 verschieden (von Lauf zu Lauf schwankt das um zwei). Die knapp 120 färbt oder baut
JavaScript: den aktuellen Menüpunkt und die Filter auf `/produkte/`. Weitere 116 Texte gibt es nur mit
JavaScript, fast alle heißen „Cookie-Einstellungen".

**4,5:1 auch für große Schrift.** Die Norm verlangt dort nur 3:1. Eine Grenze für alles ist einfacher,
und keine Stelle der Site braucht die Ausnahme.

## Verify

- `verify.py` grün. Auf dem Stand davor meldet es 94 Fehler: 54 Gruppen zu blasser Schrift, 16 überstimmte
  Klassen, 14 Farbpaare aus `:root` und 10 Dateien mit „UVP".
- Browser-Messung über 113 Seiten bei 375 und 1280 px: vorher 57 Gruppen von Texten unter der Grenze
  (4,5:1, bei großer Schrift 3:1), jetzt keine.
- Jede sichtbare Änderung einzeln gelistet: berechnete Stile aller Elemente, alter gegen neuen Stand, bei
  beiden Breiten.
- 42 Gegenproben (`rot_l3.py`, nicht im Repo): 33 bauen einen Fehler ein oder machen das Werkzeug
  kaputt und werden gemeldet. Sechs enthalten nichts Falsches und bleiben grün, eine mit krummem CSS bricht nichts ab. Zwei zeigen, was das
  Gate nicht sieht: eine Farbe, die nur in `@media` steht, und ein zusätzlicher Abstand, den die Klasse
  selbst nicht regelt. Die 56 Proben des Pakets davor laufen unverändert durch.
- 113 Seiten bei 320 und 360 px, keine zu breit. Alle Generatoren und Syncs ohne Folgeänderung.

## Gelernt

- **Ein Fehler, den jede einzelne Regel für sich nicht hat, sieht kein Gate, das Regeln einzeln liest.**
  Der Knopf war richtig gestaltet und die Link-Regel auch. Falsch war, wer gewinnt.
- **Hinsehen findet, was niemand prüft.** Der unlesbare Knopf stand in 17 Artikeln über fünf Monate,
  im 18. seit dem 07.08.2026. Zwei der 18 gehören zu den zehn Seiten mit den meisten Impressionen.
  Gefunden hat ihn ein Screenshot, kein Lauf.
- **Eine eigene Rechnung erst glauben, wenn sie gegen die Wirklichkeit gehalten wurde.** Siehe die 609 Texte.

## Was es nicht abdeckt

- Farben, die nur unter `@media` gelten, `:focus`, `opacity`, Schrift auf einem `<img>` und alles, was
  erst JavaScript baut. Die bekannten Grenzen stehen im Kopf von `stil_pruefung.py`.
- Einen Baustein, der seine Überschrift über den Ort gestaltet (`.emo-navy h2`). Die zweite Frage sieht nur
  Klassen am Element selbst. Die 23-px-Überschriften der Emotions-Bänder hätte das Gate nicht gemeldet.
- Einen Abstand, den eine Ortsregel hinzufügt, ohne dass die Klasse selbst einen setzt. Die 32 px über den
  Produktnamen hätte die zweite Frage allein nicht gefunden, die Schriftgröße daneben schon.
- Abstände. Zu große Lücken und klebende Karten hat eine Messung im Browser gefunden, dafür gibt es kein Gate.
- „UVP" in anderer Schreibweise, etwa „unverbindliche Preisempfehlung".
- Chrome und Edge vor Version 88 (Januar 2021), Firefox vor 78 und Safari vor 14 kennen `:where()` nicht.
  Dort fehlen dem Artikeltext die Abstände, und Links sehen aus wie normaler Text. Lesbar bleibt er.

## Prüfung

Ein Prüflauf in frischem Kontext, 22.12.2026. Ergebnis: blockiert, aber nur wegen des Wortlauts.
Darstellung, Kaskade, Farben und Technik hielten. Sieben Textstellen stimmten nicht: die Grenzen des
Gates, die Quelle hinter „UVP", die Messwerte der Lücken, die Daten der Bänder, die Dauer des
Knopf-Fehlers, das Gewicht der Regeln und die alten Browser. Seine Ersatztexte stehen wörtlich in
diesem Stand, damit gilt die Freigabe.

Selbst gemessen hat er unter anderem:

- berechnete Stile aller Elemente auf 113 Seiten bei 1280, 820 und 375 px: keine ungewollte Änderung
- den Kontrast mit eigener Methode, 18.739 Texte bei 1280 px und 18.598 bei 375 px: kein sichtbarer Text
  mit Buchstaben unter 4,5:1
- zwölf Zustände, die erst JavaScript baut: neu keiner, alt 3 bis 93 zu blasse Texte
- 1.366 Zufallsläufe mit kaputtem HTML oder CSS: kein Abbruch
- 22 Generatoren je dreimal: keine Folgeänderung

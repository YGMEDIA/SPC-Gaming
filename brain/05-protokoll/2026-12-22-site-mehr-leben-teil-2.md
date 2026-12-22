# 2026-12-22 · Site · Mehr Leben, Teil zwei: Fotos auf den Übersichtsseiten, Blog-Bilder ein Siebtel so schwer

## Was

Fortsetzung von `2026-12-22-site-mehr-leben.md`. Teil eins hat Startseite und Kopfzeile
erneuert, Teil zwei die Seiten dahinter.

* **13 Übersichtsseiten haben ein Foto im Kopf:** alle Controller, iPhone, Android,
  Universal, Tablet, Mini-Gamepad, Bestenliste, Zubehör, Finger Sleeves, Kühler, Trigger,
  Vergleiche, Geschenke. Rechts neben der Überschrift, auf dem Handy als flaches Band
  darunter.
* **Startseite: acht Kategorie-Karten mit Bild** statt sechs mit Emoji. Neu dabei sind
  Tablet, Handy-Kühler und Geschenke. Der Weg zu GameSir steht jetzt als Knopf unter den
  Top-Empfehlungen.
* **Zubehör-Übersicht: vier Karten mit Bild.** Die vierte hieß „Mini-Joysticks,
  Aufsatz-Joysticks" und führte auf den Mini-Gamepad-Hub, der keine führt. Sie heißt jetzt
  „Mini-Gamepads".
* **Blog-Bilder in kleinen Fassungen.** Die eine Karte ohne Bild („Was kostet ein guter
  Handy-Controller?") hat ihres bekommen, und unter dem Raster steht jetzt ein Hinweis auf
  die erzeugten Bilder.
* **FAQ-Karten aufgeräumt.** Ein alter Stilblock galt noch mit, in `style.css` und im
  `<style>` von 48 Seiten: 32 oder 36 px zu viel Luft je Karte, der letzten fehlte die
  Unterkante, und auf den Produktseiten klebte die Frage am Kartenrand.
* **Brotkrumenpfad** auf sechs Seiten (Tablet, Mini-Gamepad, Universal, Zubehör, Kühler,
  Gaming Phones) in den Seitenkopf geholt. Er stand darunter, auf allen anderen darin.
* **Fusszeile:** In „Amazon -PartnerNet" stand eine Lücke mitten im Wort (Fund des Prüfers
  der Fusszeile).

| Eigene Bilder je Seite (Handy) | vorher | jetzt |
|---|---|---|
| Blog-Übersicht | 18 Bilder, 2.811 KB | 19 Bilder, 376 KB |
| Startseite | 7 Bilder, 545 KB | 15 Bilder, 374 KB |
| Artikel „Controller für Tablet und iPad" | 119 KB | 8 KB |
| Zubehör-Übersicht | keine | 5 Bilder, 70 KB |

**Nebenbei gefunden:** `ratgeber/hall-effect.jpg` war kein JPEG, sondern ein AVIF mit
falscher Endung. Ältere Browser zeigen so etwas nicht an. Jetzt ist es ein JPEG, und ein
Gate vergleicht bei jedem Bild Endung und Inhalt.

## Wie

`scripts/sync_bilder.py` macht beides aus einer Quelle. In der Seite steht nur das `<img>`,
das Skript setzt die WebP-Fassungen (480, 800, 1.200 px) davor. Welche es gibt, liest es aus
dem Ordner. Für die Seitenköpfe steht in `KOPF`, welches Bild auf welche Seite gehört. Neues
Blog-Bild: JPEG in den Ordner legen, Fassungen mit `cwebp -q 78 -resize 480 0` (und 800,
1200) erzeugen, Skript laufen lassen.

Fünf Lebensfotos als Querformat aus `SPC-Gaming-Visuals/pins/`, die übrigen Motive aus dem
Blog-Bestand.

**Zwei Gates dazu:** `sync_bilder.py --check` (jedes eigene Bild außer SVG steht in einem
`<picture>` mit WebP-Fassung) und „`.faq-item` gestaltet nur `style.css`". Das Gate für die
Beschriftung erzeugter Fotos aus Teil eins kennt jetzt das Kartenraster.

## Warum so

**Keine neuen Bilder erzeugt.** Der Bestand reichte für jede Seite, jedes Bild passt zum
Thema seiner Seite.

**Auf dem Handy flach.** Ein volles 16:9-Bild hätte die Produkte 45 px weiter nach unten
geschoben. Seiten mit Foto haben dafür weniger Innenabstand.

**Ein Hinweis unter den Karten statt acht Beschriftungen.** Bei Karten von rund 160 px Breite
wäre in jedem Bild mehr Schild als Motiv zu sehen. §A7 erlaubt deshalb jetzt einen Hinweis
direkt darunter.

**Marken-, Produkt- und Testseiten bekommen kein Symbolbild.** Dort erwartet man das Gerät.

## Verify

* `verify.py` grün, dazu die sechs anderen CI-Gates, auch mit den Versionen der CI (Python
  3.12, node 22). 22 Generatoren und Syncs dreimal gelaufen, 0 Befunde.
* **38 Gegenproben, alle wie erwartet**, davon 6 grüne Kontrollen: fehlende, zu
  große und zu breite Fassung, Bild als `.jpeg`, `.JPG` oder `.png`, mit ausgeschriebener Adresse, großes
  WebP direkt im `src`, unbekannter Rahmen, entferntes Kopfbild, fehlende Beschriftung,
  fehlender Hinweis unter jedem der drei Raster, falsche Endung, fehlende Quelle, fehlendes
  Skript, `.faq-item` im `<style>`.
* Angesehen: alle 13 Seiten am Desktop und auf dem Handy, Startseite auch bei 820 px. Kein
  Sprung beim Laden. Zwischen 600 und 899 px Breite ist das Kopfbild etwas weich: Dort wird
  die 800er Fassung bis 859 px breit gezeigt.

**Was die Gates nicht können:** sagen, ob ein Bild zum Thema passt, und ein erzeugtes Bild
in `ratgeber/` erkennen (der Ordner ist gemischt).

## Prüfläufe

**Erster Lauf: BLOCKIERT, drei Gründe.** Zahlen und Messungen hat er bestätigt.

* Der alte FAQ-Block stand noch auf neun Seiten, in anderer Schreibweise (18 statt 16 px,
  oder mit `.hub-faq` davor). Weg, und ein Gate hält ihn draußen.
* Unter `/blog/` war ein erzeugtes Bild dazugekommen, ohne Hinweis. Das Gesetz aus Teil eins
  galt seit einem halben Tag. Jetzt steht der Hinweis unter dem Raster.
* Das Bild-Gate behauptete „jedes Bild" und las nur `.jpg` in doppelten Anführungszeichen.

**Zweiter Lauf: frei nach drei Berichtigungen.** Seiten und Code blieben, wie sie waren.
Falsch waren drei Angaben in diesem Protokoll und in Kommentaren: 18 statt 19 Vorschaubilder,
und nur 14 davon in 1.600 px. Die Größengrenze gilt nicht für `home/`, das stand nirgends.
Das Kopfbild wird bis 859 px breit gezeigt, nicht bis 899.

Offen und nicht blockierend: Steht im Alternativtext ein `>`, bricht `sync_bilder.py` das Tag
dort ab und übersieht das Bild. Heute gibt es keinen solchen Fall.

## Gelernt

* **Eine Regel aus dem Bestand entfernen heißt nach ihrer Wirkung suchen, nicht nach ihrem
  Wortlaut.** Der alte FAQ-Block stand in drei Schreibweisen da. Gesucht hatte ich eine.
* **Die Größe eines Bildes gehört zum Rahmen, nicht zur Datei.** 18 Vorschaubilder von
  150 px Höhe, 14 davon in 1.600 px Breite. Aufgefallen ist es erst beim Wiegen der ganzen Seite.
* **Ein Browser verzeiht eine falsche Endung, ein Werkzeug nicht.** Das AVIF im `.jpg`
  sah überall richtig aus und fiel erst auf, als `cwebp` es nicht lesen konnte.

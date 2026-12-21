# 2026-12-21 · Kanal · Pinnwand-Beschreibungen: nichts Falsches, aber nichts da

## Was

Letzte ungepruefte Textflaeche des Pinterest-Kanals. Befund: **beide Pinnwand-
Beschreibungen waren leer**, das Feld zeigte nur den Platzhalter „Worum geht es auf dieser
Pinnwand?".

Also kein Korrektur-, sondern ein Luecken-Befund. Beide gefuellt, jede Aussage vorher
gezaehlt:

**Handy Controller Test und Vergleich** (18 Pins)
> 28 Handy-Controller fuer Android und iPhone, von 23 bis 190 Euro. Jeder mit aktuellem
> Preis und Amazon-Bewertung. Elf haben Hall-Effect-Sticks, drei passen ans Tablet. Wir
> nennen die Schwaechen so deutlich wie die Staerken.

**Mobile Gaming Zubehoer** (5 Pins)
> 14 Zubehoerteile fuers Handy-Gaming: Trigger, Finger Sleeves und Kuehler, von 7 bis 70
> Euro. Jedes mit aktuellem Preis und Amazon-Bewertung. Beim Kuehler ist der teuerste der
> schlechteste, und das steht auch so da.

## Wo das Zaehlen einen Fehler abgefangen hat

Mein erster Entwurf fuer Pinnwand B lautete „Trigger, Finger Sleeves, Kuehler **und
Huellen**". Das Nachzaehlen in `products.json` ergab: die 14 Zubehoerteile sind **4 Finger
Sleeves, 3 Kuehler und 7 Trigger**. **Null Huellen.** Der Huellen-Artikel ist ein
Blogtext ueber Kompatibilitaet, kein Produkt im Sortiment. Haette ich den Satz
„plausibel" gelesen statt gezaehlt, waere der naechste falsche Kanaltext fertig gewesen.

Genau der Fehler, den Regel 2 der Vorschrift meint: Eine Aufzaehlung ist eine
„alle"-Aussage und wird gezaehlt, nicht gelesen.

## Der Pinnwand-Name bleibt

„Handy Controller **Test** und Vergleich" enthaelt dieselbe Wendung, die heute an
vierzehn Stellen falsch war. Hier bleibt sie, und zwar aus einem Grund, nicht aus
Bequemlichkeit: Ein Pinnwand-Name ist ein **Themen-Etikett ohne Mengenangabe**. Falsch
waren „42 Modelle im Test" und „14 Zubehoerteile im Test", weil sie **alle** Produkte als
getestet auswiesen; die Site hat 13 davon. „Test und Vergleich" sagt, worum es auf der
Pinnwand geht, und beides gibt es: 13 Produkte mit eigenem Test, dazu die Vergleichsseiten.

## Verify

* Jede Zahl beider Texte gegen **eine namentlich benannte Seite** geprueft, mit
  `steht_drin()` aus `gen_pins.py`: 8 Zahlen, **0 Befunde**. Gegenprobe, dass keine
  mehrstellige Zahl ohne Beleg durchrutscht: ebenfalls 0.
* Nicht-Zahlen gezaehlt statt gelesen: Preis 28/28 und 14/14, Bewertung 28/28 und 14/14,
  Tablet 3, Hall-Effect 11, Zubehoer-Gruppen 4+3+7=14.
* „Wir nennen die Schwaechen so deutlich wie die Staerken" ist woertlich aus `/ueber-uns/`.
* Beide Beschreibungen nach dem Speichern auf der Pinnwand-Seite sichtbar geprueft.

## Gelernt

1. **Eine leere Flaeche ist auch ein Befund.** Die Pruefung war auf „steht da etwas
   Falsches?" eingestellt. Die Antwort war „da steht gar nichts", und das ist bei einem
   Feld, das Pinterest fuer die thematische Zuordnung auswertet, kein neutraler Zustand.
2. **Zaehlen faengt den Fehler ab, den Plausibilitaet durchlaesst.** „Trigger, Sleeves,
   Kuehler und Huellen" klingt nach dem Sortiment. Es war falsch.
3. **Eine Regel braucht ihre Grenze, sonst wird sie mechanisch.** „im Test" ist nicht
   ueberall falsch, sondern dort, wo es eine Menge behauptet. Ohne diese Unterscheidung
   haette ich einen funktionierenden Suchbegriff aus dem Pinnwand-Namen geloescht.

## Offen

* Der sechste Satz-D-Pin fuer `/controller/beste/`, sobald das Bildkontingent zurueck ist.
* Enhanced Match, sobald Pinterest den Tag als installiert erkennt.
* Damit sind alle Textflaechen des Kanals geprueft: 23 Pin-Bilder, 23 Pin-Titel, 23
  Pin-Beschreibungen, 2 Pinnwand-Beschreibungen, 1 Profilbeschreibung.

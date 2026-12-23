# Stick-Drift, Hall-Effect und TMR: was belegt ist

> Gelesen am 23.12.2026, jede Seite am Original, sinngemäß zusammengefasst. Verwendet in `blog/hall-effect-erklaert`,
> `blog/hall-effect-vs-tmr` und auf allen Seiten, die Hall-Sticks erwähnen. `scripts/stickdrift.py` verbietet, was hier nicht
> belegt ist. **Reihenfolge bei Änderungen: erst die Fundstelle hier, dann Text und Skript.**

## Die Regel für unsere Texte

Belegt ist: Beim Stick mit Magnet fehlt der Kontakt, der sich abreibt. Er ist deshalb weit weniger anfällig für Drift.
**Nicht belegt** ist, dass er nie driftet. Deshalb heißt es bei uns „beugt vor", nie „driftfrei" oder „verhindert dauerhaft".

## iFixit

**1. News 48944, 17. Februar 2021** <https://www.ifixit.com/News/48944>

* Vier Gründe für Drift: Der Schleifer reibt die Kohlebahn ab, die Feder leiert aus und verschiebt die Mitte, der Kunststoff
  dehnt sich (eher Spiel als Drift), Staub, Schmutz und Feuchtigkeit.
* ALPS nennt für die Reihe RKJXV im Datenblatt 2.000.000 Zyklen. iFixit rechnet daraus mit 80 bis 120 Umdrehungen in der Minute
  (Call of Duty: Modern Warfare) und zwei Stunden am Tag 4 bis 7 Monate. Der Stick könne früher ausfallen oder länger halten.
* DualSense: ALPS mit Schleifkontakt. Dieselbe Hardware in DualShock 4, Xbox One, Switch Pro und Xbox One Elite.
* Reinigen half dem Autor teilweise.

**2. Wiki „Hall-Effect Joysticks", ohne Datum** <https://www.ifixit.com/Wiki/Hall-Effect_Joysticks>

* Magnet statt Schleifer, der Sensor berührt nichts. Weit weniger anfällig für Drift. Könnte theoretisch so lange halten wie der
  Controller.

**3. News 115707, 2. März 2026** <https://www.ifixit.com/News/115707/tmi-about-tmr>

* Hall: Der Sensor liefert eine Spannung im Bereich von Mikrovolt, die verstärkt werden muss. Das kostet Strom, bringt Rauschen und
  macht empfindlich für Temperatur. Magnete in der Nähe können stören, genannt wird die Magnetschiene der Switch 2.
* TMR: drei Schichten. Eine feste magnetische Schicht, eine 1 bis 2 Nanometer dünne Sperre, eine magnetische Schicht, die sich mit
  dem Magneten dreht. Gleiche Richtung: wenig Widerstand, die Elektronen kommen durch. Entgegengesetzt: viel Widerstand.
  Zwei Sensoren je Stick, einer für links/rechts, einer für oben/unten.
* TMR: stärkeres Signal, kommt mit fremden Magneten viel besser zurecht (mit Verweis auf Allegro MicroSystems).
* Strom **laut GuliKit**, nicht von iFixit gemessen: TMR 0,1 bis 0,3 mA, Hall 0,5 bis 2 mA. Gewinn beim Akku kabelloser Controller:
  echt, aber bescheiden.
* Genauer, weniger Zittern, kleinere Deadzone: behauptet, **ohne Messwert**.
* Keiner der drei großen Konsolenhersteller nutzt Hall oder TMR.
* **Vorsicht:** iFixit verkauft TMR-Sticks von GuliKit im eigenen Shop. Steht bei uns im Artikel dabei.

**4. Wiki „DualSense Controller Stick Drift", ohne lesbares Datum** <https://www.ifixit.com/WIKI/DualSense_Controller_Stick_Drift>

* Auch Software, falsche Einstellungen, Schmutz und eine defekte Platine können dahinterstecken. Reinigen hilft vielleicht nur eine
  Weile. Ist der Stick verschlissen, hilft nur ein neuer. Bei PlayStation und Xbox wird er gelötet (auch News 115707).

## Magazine

* **PC Games, 22. Juni 2024**, nur Seite 1 von 4 gelesen: Auch Hall-Bauteile nutzen sich ab, sie halten mehrere Jahre statt Monate.
  Adresse steht im Hall-Artikel.
* **Gameswelt, 25. Oktober 2025**, Teil 1:
  <https://www.gameswelt.de/gaming-controller/special/tmr-und-hall-effekt-als-heilsbringer-332046> Hall brauche minimal mehr
  Energie. Der Satz steht im Absatz zu Hall, gleich nach den normalen Sticks. Zum Strom von TMR steht dort nichts. Keine Messwerte.

## Gesucht und nicht gefunden (23.12.2026)

Ein Test, der die Genauigkeit von Hall und TMR im selben Controller misst. Zwei Suchen, deutsch und englisch. Gelesen und **nicht
verwendet**: hlplanet.com (14. März 2026) nennt 12 Minuten mehr Spielzeit auf 12 Stunden im DualSense, das stammt aus einem fremden
Video, das wir nicht gesehen haben. wooting.io (27. Mai 2026) misst Tastaturen und verkauft selbst Hall-Tastaturen. GamesRadar ließ
sich nicht laden.

## Eigene Rechnung: Akku am Handy

Vier Hall-Sensoren (zwei Sticks, je zwei) mit je 2 mA, dem höchsten Wert von GuliKit, brauchen in einer Stunde 8 mAh. Bei 5.000 mAh
sind das 0,16 Prozent. Mit der Spannung gerechnet (Sensoren an 5 V, Akku mit 3,85 V) sind es 0,21 Prozent. Im Artikel steht
„rund 0,2 %" mit dem Rechenweg.

## Amazon-Abzüge (Juli 2026)

* **Razer Kishi V3 und V3 Pro, S. 1:** Der Händlertext nennt Sticks ohne Drift, „jedem Hall-Effekt-Stick überlegen". Kein Messwert
  auf den Seiten. Beide haben zwei Hall-Trigger (Technische Daten, S. 4).
* **Backbone Pro, S. 1:** ALPS-Sticks mit Ringen gegen Reibung. Eine Rezension vom 7. Mai 2026 bemängelt, dass sie kein Hall haben.
* **Backbone One, 2. Generation:** nennt keine Stick-Technik.
* **8BitDo Ultimate Mobile (Hall-Sticks):** Eine Rezension vom März 2026 klagt über Stick-Drift.

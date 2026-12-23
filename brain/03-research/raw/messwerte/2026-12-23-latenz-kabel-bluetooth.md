# Verzögerung von Controllern: Kabel gegen Bluetooth

Gelesen am 23.12.2026. Alle Messwerte von **Gamepadla** (gamepadla.com), Methode „Prometheus 82" (P82): Ein Stößel drückt die
Taste, ein Kontakt gibt den Startzeitpunkt, gemessen wird, bis der PC die Eingabe erkennt. Alle Zeilen unter Windows 11.
**Nicht enthalten** sind laut Gamepadla die Rechenzeit des Spiels, der Bildaufbau und das Display. **Nicht am Handy gemessen.**

## Tasten, Mittelwert in Millisekunden (kleinster und größter Wert)

Je Verbindung die Zeile, die Gamepadla als „PRIMARY" führt.

| Controller | Kabel | Bluetooth | Tag | Seite |
|---|---|---|---|---|
| 8BitDo Ultimate 2C Wireless | 5,12 (2,16 bis 7,90) | 15,16 (10,33 bis 20,34), DInput, nicht PRIMARY, einzige Bluetooth-Zeile | 30.03.2026 | https://gamepadla.com/8bitdo-ultimate-2c-wireless.html |
| 8BitDo Ultimate 2 Wireless | 2,81 (2,09 bis 3,54) | 12,02 (6,62 bis 17,36) | 13.03.2025 | https://gamepadla.com/8bitdo-ultimate-2-wireless-controller.html |
| Xbox Series Controller | 6,50 (2,78 bis 10,03) | 12,23 (6,59 bis 20,36) | 19.05.2025 | https://gamepadla.com/xbox-core-controller.html |
| 8BitDo Pro 3 | 5,85 (3,29 bis 10,08) | 11,93 (4,44 bis 31,43), Switch-Modus | 13.08.2025 | https://gamepadla.com/8bitdo-pro-3.html |
| Mobapad Chitu 2 | 6,14 (3,03 bis 9,13) | 9,02 (4,93 bis 28,64) | 01.01.2026 und 29.12.2025 | https://gamepadla.com/mobapad-chitu-2.html |
| 8BitDo Ultimate Bluetooth | 10,11 (5,56 bis 14,58) | 11,54 (5,08 bis 28,37), Switch-Modus | 12.03.2025 | https://gamepadla.com/8bitdo-ultimate-bluetooth-controller.html |
| Sony DualSense | 11,27 (6,29 bis 17,09), 250 Hz | 5,96 (3,83 bis 17,11) | 06.06.2026 | https://gamepadla.com/sony-dualsense.html |

In sechs von sieben Fällen ist das Kabel schneller, um 1,4 bis 10,0 ms. Beim DualSense ist es umgekehrt, um 5,3 ms.

**Ausreißer:** 8BitDo Pro 3 per Bluetooth im Modus DInput: 53,51 ms (34,92 bis 91,89), 13.08.2025. Der Modus macht dort mehr
aus als Kabel oder Funk. DualSense am Kabel im Modus „OC" (1.000 Hz): 3,93 ms, 23.02.2026, was „OC" ist, erklärt die Seite nicht.

**Welcher Modus am Handy gilt:** 8BitDo stellt den Schalter des Pro 3 für iPhone und iPad per Bluetooth auf „D"
(<https://www.8bitdo.com/apple/>, gelesen am 23.12.2026). Die 11,93 ms aus der Tabelle stammen aus dem Switch-Modus „S". Zu Android
nennt die Produktseite keinen Schalter.

## Unsere Modelle, nur Kabel

| Controller | Tasten | Tag | Seite |
|---|---|---|---|
| GameSir G8 Galileo | 4,28 (2,09 bis 6,53) | 28.09.2025 | https://gamepadla.com/gamesir-g8-galileo.html |
| GameSir X5 Lite | 7,00 (4,91 bis 9,11), DInput, PRIMARY; Switch-Modus 6,86 | 28.09.2025 | https://gamepadla.com/gamesir-x5-lite.html |

Backbone One (2. Generation): nur Sticks, 8,79 ms, 06.07.2026, ältere Methode, https://gamepadla.com/backbone-one-v2.html

## Sticks

Fast alle Stick-Werte tragen den Hinweis, dass die Methode älter ist und die Abweichung über 1 ms liegen kann. Deshalb stehen
auf der Site nur Tasten.

## Vorsicht

* **Die Abfragerate ist nicht die Verzögerung.** 1.000 Abfragen in der Sekunde heißen „alle 1 ms wird gefragt", nicht „nach
  1 ms ist der Tastendruck da". Gamepadla schreibt das unter jede solche Zeile. Genau diese Verwechslung stand bei uns: „USB-C
  überträgt in rund einer Millisekunde".
* 8BitDo Ultimate 2C **Wired** (unser Modell, ASIN B0D72WYT8Z): dort gibt es nur die Abfragerate, keine Verzögerung.
* 8BitDo Ultimate 2C Bluetooth: eigene Seite mit älterer Software-Methode (GPDL), nicht mit P82 vergleichbar.

## Nicht gefunden

* Eine Messung am Handy, weder iPhone noch Android. Gesucht am 23.12.2026, auch auf Englisch.
* Werte zu Backbone Pro, GameSir X2s, G8 Plus, X3 Pro, Razer Kishi V3, V3 Pro und Ultra, 8BitDo Ultimate Mobile, EasySMX M15,
  abxylute S8 und M4, Turtle Beach Atom.
* gamepadla.com/prometheus und gamepadla.com/android/ waren nicht erreichbar (404).

## DualSense und Xbox-Controller koppeln (gelesen am 23.12.2026)

* **Sony** <https://www.playstation.com/en-us/support/hardware/pair-dualsense-controller-bluetooth/>: DualSense per Bluetooth **und**
  USB an iOS und iPadOS ab 14.5, Android ab 12. Am Handy ohne Haptik und ohne Kopfhörerbuchse, unter Android auch ohne adaptive
  Trigger. Vier Geräte: PS-Taste und eine Aktionstaste über 5 Sekunden halten legt den Platz an (Dreieck 1, Kreis 2, Kreuz 3,
  Quadrat 4), rund 3 Sekunden wechselt. Zurück zur PS5: USB-Kabel an die Konsole, PS-Taste drücken.
  Ob die Kopplung mit dem Handy die PS5 vom Platz verdrängt, sagt die Seite nicht. Sind alle vier belegt und man koppelt ohne
  Platzwahl, ersetzt der Controller das am längsten ungenutzte Gerät.
* **PlayStation Blog** <https://blog.playstation.com/2025/07/23/new-ps5-system-update-beta-previews-dualsense-wireless-controller-pairing-across-multiple-devices>, 23. Juli 2025,
  ergänzt am 16. September 2025: Die vier Plätze kommen mit dem Systemupdate der PS5, weltweit ab dem Tag darauf. Vor dem Anlegen müssen
  Lichtleiste und Spieleranzeige aus und das USB-Kabel ab sein. Zum Wechseln hält man die Taste des Geräts, zu dem man will.
* **Apple, PlayStation-Controller** <https://support.apple.com/en-us/111100>, 14. September 2026: DualSense, DualSense Edge und
  DualShock 4 verbinden sich auch direkt per USB, das Kabel muss Daten und Strom übertragen.
* **Apple, Xbox-Controller** <https://support.apple.com/en-us/111101>, 14. Januar 2026: nur der Weg über Bluetooth, USB kommt nicht vor.

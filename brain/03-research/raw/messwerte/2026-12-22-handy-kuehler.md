# Messwerte zu Handy-Kühlern, mit und ohne

> Gelesen am 22.12.2026, jede Seite am Original. Hier steht, was die Tests wirklich sagen, samt Lücken. Sinngemäß
> zusammengefasst, keine Textübernahmen. Verwendet in `blog/handy-kuehler-sinnvoll`, `/zubehoer/handy-kuehler/`,
> `controller/android/gamesir-x3-pro-review` und `produkte/gamesir-x3`.
>
> `scripts/messwerte.py` führt diese Zahlen in `CODM`, `STABIL` und `WERTE`. **Reihenfolge bei Änderungen: erst die
> Fundstelle hier, dann das Skript.**

## Die sechs Tests, auf die sich der Ratgeber stützt

### 1. Digital Trends, 9. August 2022

<https://digitaltrends.com/mobile/gamesir-x3-usb-type-c-controller-gamepad-review>

* **Gerät:** Realme GT 2 Pro (Snapdragon 8 Gen 1) im Controller GameSir X3. Peltier-Kühler mit Lüfter, eigener
  USB-C-Anschluss für den Kühler, ein zweiter zum Laden.
* **Call of Duty: Mobile**, Battle Royale, knapp 20 Minuten je Partie, höchste Grafik, Grenze 60 Bilder pro Sekunde.
  Temperatur des Prozessors mit der App CPU Monitor:

| Minute | 0 | 5 | 10 | 15 | 20 |
|---|---|---|---|---|---|
| ohne Kühler | 28 °C | 35 °C | 35 °C | 38 °C | 40 °C |
| mit Kühler | 33 °C | 33 °C | 31 °C | 31 °C | 30 °C |

* **Bildrate im Spiel:** wich beide Male kaum von 60 ab. Einzelwerte nennt der Test nicht, bei uns steht deshalb
  „fast 60".
* **GFXBench, Akkutest, 30 Minuten:** innere Temperatur ohne Kühler 29 auf 56 °C, mit Kühler 34 auf 43 °C. Im Mittel
  rund 63 gegen 71 Bilder pro Sekunde, vom Test aus der mittleren Bildzeit gerechnet. Drosseln begann ohne Kühler nach
  rund 5 Minuten, mit Kühler nach bis zu 8.
* **CPU Throttling Test, 30 Minuten:** Mittelwert mit Kühler 8,0 % höher.
* **Steht nicht da:** Raumtemperatur, Zahl der Durchläufe, Lautstärke, Kondenswasser.
* **Achtung:** Die Läufe begannen verschieden warm (28 und 33 °C). Der Vorsprung von 10 Grad gilt für Minute 20.

### 2. Notebookcheck, 12. Februar 2024

<https://www.notebookcheck.net/Asus-ROG-Phone-8-Pro-review-From-gaming-smartphone-to-premium-smartphone.801753.0.html>

* **Gerät:** Asus ROG Phone 8 Pro mit dem Aufsteck-Kühler AeroActive Cooler X von Asus. Testgerät von Asus gestellt.
* **3DMark, Stabilität im Dauertest:** Wild Life 77 % und 92,7 %, Wild Life Extreme 79,2 % und 90,8 %.
* **Welcher Wert mit Kühler ist,** steht in der Tabelle selbst nicht. Engadget (unten) schreibt es aus: 77 und 79,2
  ohne, 92,7 und 90,8 mit Kühler.
* Die höchste Stufe des Kühlers braucht ein eigenes Netzteil am Kühler. Ob er mit Peltier-Element arbeitet, steht
  dort nicht, bei uns deshalb „Aufsteck-Kühler".

### 3. The Gadgeteer, 30. Juni 2022

<https://the-gadgeteer.com/2022/06/30/gamesir-x3-type-c-mobile-gaming-controller-review/>

* **Gerät:** Samsung Galaxy S22 Ultra im GameSir X3. Muster vom Hersteller.
* **3DMark Wild Life Extreme, Dauertest mit 20 Durchgängen von je einer Minute:** Der niedrigste Wert stieg von 915
  auf 1.651. Das Handy blieb 4 Grad kälter.
* **Nur aus dem Zusammenhang:** dass 915 ohne und 1.651 mit Kühler gilt (Reihenfolge und Bildüberschriften). Wo die 4
  Grad gemessen sind, steht nicht da.
* Der Controller erkannte das Handy mit Hülle nicht, die Anleitung verlangt es ohne. Der Kühler braucht 5 Volt und 2
  Ampere von außen.

### 4. Smartzone, 3. Oktober 2025

<https://www.smartzone.de/redmagic-cooler-6-pro-test/>

* **Gerät:** RedMagic Cooler 6 Pro (Peltier) an Nubia Neo 3 GT 5G und Nubia Z60 Ultra. Jeder Test einmal ohne und nach
  einer Pause einmal mit Kühler.
* **Dauertest am Prozessor:** Neo 3 GT ohne Kühler 25 % Verlust, mit Kühler 2 %. Dass die 2 % mit Kühler gelten, ergibt
  sich aus dem Zusammenhang. Z60 Ultra: 6 % mehr Leistung.
* **Kurze Benchmarks:** nur minimal mehr Punkte, rund zwei bis drei Grad kühler.
* **Kühlfläche:** laut Sensor im Kühler rund minus 3 °C an der Luft, minus 8 °C direkt nach dem Abnehmen vom Holztisch. Kondenswasser zeigt
  ein Foto mit Bildunterschrift.
* **Strom:** Am Handy läuft er stark gedrosselt und belastet den Akku deutlich. Empfohlen sind mindestens 45 Watt.
* **Steht nicht da:** Lautstärke, Hüllen, Dauer der Tests.

### 5. Macwelt, 15. August 2024

<https://www.macwelt.de/article/2414210/black-shark-magcooler-3-pro-im-test-aktive-kuehlung-fuer-heisse-iphones.html>

* **Gerät:** Black Shark MagCooler 3 Pro an zwei iPhone 15, je drei Läufe mit und ohne, dazu ein Langzeittest über 20
  Minuten.
* Ohne Kühler sinkt die Leistung in den ersten Minuten, mit Kühler bleibt sie auf recht hohem Niveau. Zahlen dazu nur
  in Grafiken. Das Fazit spricht von ein paar Prozentpunkten Prozessorleistung, und nur am Netzteil.
* **Lautstärke** mit der Apple Watch: bis 60 Dezibel in rund 5 cm, 40 bis 45 in rund 20 cm. Der Hersteller nannte 6.
* **Strom vom iPhone:** Zehn Minuten Spielen kosteten rund ein Viertel der Ladung.
* **Steht nicht da:** Temperaturen, Hüllen, Kondenswasser.

### 6. Garumax, 30. April 2026 (japanisch)

<https://garumax.com/?p=260336>

* **Gerät:** Black Shark FunCooler 6, also der Kühler, den wir empfehlen, und der 6 Pro. Beide vom Hersteller gestellt,
  mit Werbelinks.
* **Wuthering Waves, höchste Einstellungen, 30 Minuten, Handy in einer Hülle:** ohne Kühler erst 60 Bilder pro Sekunde,
  dann ein scharfer Einbruch, sobald das Handy über 35 °C war. FunCooler 6: ab der Hälfte etwas weniger, immer mindestens 45, unter 40 °C.
  FunCooler 6 Pro: durchgehend nahe 60.
* Warnung: Kondenswasser kann das Handy beschädigen.
* Ein handelsüblicher Magnetaufkleber funktioniert, der 6 hat keine Metallplatte dabei.
* **Steht nicht da:** das Handymodell, die Raumtemperatur, wie gemessen wurde.

## Einordnung ohne eigene Messung

**Engadget, 5. Oktober 2026** <https://www.engadget.com/2275099/phone-coolers-worth-buying-explained/>: Die meisten
brauchen keinen Kühler. Sinnvoll, wenn ein Handy bei langer Last immer wieder drosselt und einfache Mittel nicht
helfen: dicke Hülle ab, nicht kabellos laden, nicht in die Sonne, keine schweren Aufgaben beim Laden. Nachteile:
Lüftergeräusch, noch ein Kabel, der Griff. Zählt bei uns nicht als Test.

## Zu den Controllern mit eingebautem Kühler

### GameSir X3 (Vorgänger)

* **9to5Google, 12. August 2022** <https://9to5google.com/2022/08/12/gamesir-x3-review/>: Pixel 6 Pro, Akku rund 37 °C
  mit Lüfter aus, rund 33 °C mit Kühlung. Spiele und Dauer nicht genannt. Handys bis 179 mm Länge (Herstellerangabe),
  der USB-C-Stecker ist für ein Handy mit Hülle nicht lang genug.
* **MBReviews, 2022, aktualisiert 2024** <https://www.mbreviews.com/gamesir-x3-mobile-gaming-controller-review/>:
  Werte nur für den Lauf ohne Lüfter. Deshalb nicht verwendet, auf der Seite steht „drei Tests".

### GameSir X3 Pro (B0DCVZWNMY)

**Keine Messreihe mit und ohne Kühler gefunden.**

* **Abzug vom 7. Juli 2026:** Plattform Android. Kühlplatte 900 mm², 12 Watt, verschiebbar (S. 2). Tasten, Steuerkreuz,
  Stickkappen und Griffe wechselbar (S. 3). Ein USB-C-Kabel versorgt Handy und Kühler (S. 1).
* **Titel einer Rezension mit Video (S. 4):** Die Hardware nennt sie hochwertig, die Nutzung erfordere aber eine App mit
  dubioser Datensicherheit. Mehr als der Titel ist im Abzug nicht zu lesen, eine Begründung fehlt also.
* **Rezensionen im Abzug (S. 5 und 6):**
  * 17.05.2025, Deutschland, drei Sterne, kostenlos überlassenes Produkt: Handys mit vorstehender Kamera wie das Galaxy
    S24 Ultra passen nicht richtig, das Pixel 6a passt. Bei dickeren Hüllen reicht der Stecker nicht. Die Betriebs-LED
    leuchtet dauernd.
  * 27.06.2025, Deutschland, vier Sterne: keine analogen Schultertasten, gute klickende Tasten. Selbst auf lautlos
    sei „es" noch ziemlich laut, was gemeint ist, steht nicht da.
  * 29.10.2025, Deutschland, fünf Sterne: Pixel 7a, Kühlplatte passend verschiebbar, ein lautes Klicken bestätigt die
    Rezension nicht. Ordentlich verarbeitet, aber nicht starr.
* **Pocket Gamer, 28. April 2025** <https://www.pocketgamer.com/hardware-reviews/gamesir-x3-pro-controller/>: Das Handy
  blieb auch bei grafisch aufwendigen Spielen auf ordentlicher Temperatur, keine Messwerte. Der Lüfter summt hörbar,
  stört aber nicht. Die App kann nötig sein, wenn die obere Anzeige beim Verbinden blinkt. Nennt auch das iPhone 15 und
  16.
* **Pocket Tactics, 14. Januar 2025** <https://www.pockettactics.com/gamesir-x3-pro-review>: Anzeige in der GameSir-App
  erst 36, dann 18 °C, dem Wert traut der Test selbst nicht ganz. Der Lüfter sei für die meisten übertrieben. Sehr
  wuchtig, der Kühler braucht dauernd ein Kabel. Die App stürzt auf Android meist ab. Nennt auch iOS.
* **Notebookcheck, 5. Dezember 2024 (Nachricht, kein Test)**
  <https://www.notebookcheck.com/GameSir-X3-Pro-Spannender-Smartphone-Controller-mit-aktiver-Kuehlung-ist-in-Deutschland-erhaeltlich.928239.0.html>:
  Zum Kühlen ist immer ein Kabel nötig.
* **iPhone:** Das Listing nennt als Plattform nur Android, Punkt 4 der Stichpunkte sagt aber „X3 Pro iPhone Controller"
  (S. 1). Zwei Tests zählen das iPhone auf, keiner schreibt, dass er es ausprobiert hat. Auf der Seite steht deshalb
  „verlass dich nicht darauf", und der Datenkern bleibt bei Android.

## Was damit von der Site verschwunden ist

| Stand da | Warum es weg ist |
|---|---|
| Günstige Lüfter-Kühler senken die Temperatur um 5 bis 10 °C | Dafür haben wir keine Quelle |
| Peltier-Kühler sind deutlich effektiver, kühlen deutlich stärker | Keinen Test gefunden, der beide vergleicht |
| Die ersten 20 bis 30 Minuten laufen butterweich | Digital Trends nennt rund 5 Minuten, Macwelt die ersten Minuten |
| Bei kurzen Runden drosselt das Handy meist nicht | Macwelt sieht den Abfall schon in den ersten Minuten |
| Weniger Hitze ist gut für Akku und Elektronik | Kondenswasser kann dem Handy schaden, das fehlte an der Stelle |
| X3 Pro: „Löst Überhitzungsprobleme", „hält das Handy bei langen Sessions kühl" | Zum X3 Pro haben wir keine Messreihe gefunden |
| X3: „wirkt dem Throttling entgegen" | Jetzt stehen dort die Messwerte |

## Nicht lesbar

Android Authority zum X3 und GameRevolution zum X3 Pro lehnen automatische Abrufe ab. Nicht noch einmal versuchen.

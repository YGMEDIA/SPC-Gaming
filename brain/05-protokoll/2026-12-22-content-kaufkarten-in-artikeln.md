# 2026-12-22 · Content · Kaufkarten in 17 weiteren Artikeln

## Was

Wer einen Ratgeber zu Ende las, fand bisher einen Link zur Bestenliste. Jetzt stehen die passenden Geräte im Artikel:
mit Foto, Bewertung, Preis und Kaufknopf, dazu ein Satz, an welche Handys sie passen und was sie nicht können.

| Artikel | Karten |
|---|---|
| Hall-Effect erklärt | drei Controller mit Hall-Sticks |
| Hall-Effect oder TMR | Kishi V3, G8 Galileo, X5 Lite |
| GameSir oder Backbone | zwei je Marke |
| Günstige Handy-Controller | fürs Sofa, für unterwegs, kabellos an Android |
| Controller für iPhone 15 und 16 | vier zum Einspannen am USB-C-Anschluss |
| Controller für das Tablet | zwei Klammern, ein Gamepad, je Weg eine Reihe |
| USB-C oder Bluetooth | zwei zum Stecken, zwei zum Koppeln |
| Was ist ein Smartphone-Controller | drei für den Anfang |
| Gaming-Setup | ein Teil je Schritt |
| Geschenke | vier Geschenke für vier Fälle |
| Was kostet ein Handy-Controller | drei Preislagen |
| Hüllen | vier Modelle, bei denen die Hülle dranbleiben kann |
| Konsolen-Controller verbinden | drei fürs Spielen unterwegs |
| Controller verbindet nicht | zwei mit Stecker |
| Finger Sleeves | drei Sets |
| Handy-Kühler | der eine, den wir empfehlen |
| Trigger bei PUBG | drei ohne Schnellfeuer |

Zusammen 54 Kaufkarten in 17 Artikeln. Kein Titel und keine Beschreibung geändert.

**Nebenbei berichtigt:**

* Der Artikel zum iPhone 15 nannte den Backbone One eigens fürs iPhone gemacht. Er passt auch an Android.
* Der Geschenke-Artikel versprach bei Controllern zwischen 20 und 50 € „ohne Fehlkauf-Risiko". Das erste Gerät dort
  läuft nicht am iPhone, das steht jetzt dabei.
* Die Produktseite des Trust GXT 735G sagte über L2 und R2 mehr, als die Rezension hergibt („ohne Weg", „stufenlos
  Gas geben geht damit nicht"). Dort steht, dass es ganz normale Tasten sind.
* Im Artikel zu USB-C und Bluetooth stand für Bluetooth nur der X2s mit 3,9 Sternen. Jetzt stehen dort zwei Modelle
  mit 4,3 Sternen.
* Zum Mars Gaming MGP-BT2 schrieben wir, die Bewertungen seien unauffällig. Die einzige deutsche Rezension in unserem
  Abzug vergibt einen Stern, drei Tasten gingen nicht. Das steht jetzt auf der Produktseite und auf der Karte.

## Vorher gemessen

* Von 20 Artikeln hatte einer Kaufkarten, der neue zu Call of Duty: Mobile.
* Jeden Satz an seiner Quelle nachgelesen. Drei Entwürfe gingen weiter als die Quelle und sind umgeschrieben: die
  Sticks des M4, die Schultertasten des Trust und das Netzteil des Black Shark.

## Wie

* `scripts/artikelkarten.py`: Der Satz „passt an, kann nicht" steht einmal je Produkt in `PASST` und hängt sich an
  jede Karte von allein. Davor steht, warum das Gerät in diesem Artikel ist.
* Drei Karten stehen am Rechner nebeneinander, eine einzelne liegt quer. Auf dem Handy steht das Foto neben dem Namen.
* Der Preis-Artikel wird erzeugt. `gen_preisfrage.py` setzt die Karten mit derselben Funktion ein.
* **Gate, neu:**
  * Jeder Artikel hat Kaufkarten, oder in `OHNE_KARTEN` steht, warum nicht. Offen sind Cloud-Gaming und die Spieleliste.
  * Fehlt auf der Karte eine Einschränkung, die `products.json` kennt (nicht am iPhone, nicht an Android, erst ab
    iPhone 15, nur bis iPhone 14), wird es rot. Eine falsche oder zu enge Angabe merkt es nicht.
  * Zu Bluetooth kennt es feste Wendungen. Steckt ein Gerät nur per USB-C, muss „Bluetooth hat er nicht" auf der Karte
    stehen, koppelt es nur per Bluetooth, das Wort Bluetooth. Steht „koppelt per Bluetooth" oder „Bluetooth hat er
    nicht" beim falschen Gerät, wird es rot. Dieselbe falsche Angabe in anderen Worten merkt es nicht.
  * Preis und Sterne stehen nie im Satz der Karte, sie würden dort altern.
  * Die Sätze und Überschriften in `UEBER_ALLE` hängen an den Karten darunter, zum Beispiel „Alle drei haben driftfreie
    Hall-Sticks". Überschriften wie „Vier Geschenke für vier Fälle" hängen nur an der Anzahl. Was dort nicht steht,
    prüft es nicht. Ein neuer Satz dieser Art muss von Hand hinein.
  * Endet das Schild eines Controllers auf „erste Wahl" oder nennt es ihn „Testsieger", muss `products.json` ihn als
    Testsieger führen. Sätze prüft es darauf nicht.
  * Unter jedem Block steht der Hinweis auf die Affiliate-Links, und kein Produkt steht zweimal darin.

## Warum so

**Warum der Satz „passt an" immer dabei steht:** Der teuerste Fehler ist ein Controller, der nicht ans Handy passt.
Wer auf der Karte kauft, liest die Produktseite nicht mehr.

**Warum höchstens vier Karten:** Mehr wäre wieder eine Liste, und die gibt es schon.

**Warum dieselben Geräte mehrmals vorkommen:** Ein Leser sieht einen Artikel, nicht alle. G8 Galileo und X5 Lite sind
auf den meisten Fragen die ehrliche Antwort.

**Warum kein Zeichen vor dem Schild:** Haken und Kreuz werten. „Für unterwegs" wertet nicht, es sortiert.

## Verify

* `verify.py` grün: 130 Seiten, 0 Fehler, 0 Warnungen. Alle sieben CI-Gates grün, auch mit den Versionen der CI.
* 476 Gegenproben, 47 davon zu diesem Paket. Eine aus dem Call-of-Duty-Paket schlug an: Sie nahm an, der Hall-Artikel habe
  keine eigenen Karten. Angepasst und einzeln wiederholt, seitdem 0 abweichend.
* 26 Generatoren ein zweites Mal gelaufen, kein Unterschied.
* 114 Seiten bei 320 und 360 Pixeln, keine zu breit. 39.286 Texte gemessen, keiner unter der Kontrastgrenze.

**Was das Gate nicht sieht:** ob ein Satz in `PASST` stimmt (dafür gibt es die Belegdatei), und ob ein anderes Gerät
besser in den Artikel passt.

## Prüfer

Ein Prüfer in frischem Kontext hat jede Karte neben Abzug, Datenkern und Produktseite gelegt und im ersten Durchgang
blockiert: sieben Funde zwingend, alle nur im Text. Die wichtigsten:

* Die Karte zum G8 Galileo verschwieg, dass er kein Bluetooth hat. Neben Karten, auf denen es steht, las sich das wie
  ein Ja.
* Der Kishi V3 braucht laut Listing Android 14, der abxylute M4 passt an keine faltbaren Handys, der Black Shark braucht
  Strom aus einem Netzteil oder einer Powerbank. Alle drei Hinweise fehlten.
* „Zusammen unter 25 Euro" im Trigger-Artikel widersprach den neuen Karten direkt darüber.
* Das Protokoll schrieb dem Gate mehr zu, als es prüft.

Alle Ersatztexte sind wörtlich übernommen. Im zweiten Durchgang war auf der Site nichts mehr offen. Vier Sätze in Protokoll
und Skripten versprachen noch zu viel, auch sie sind wörtlich übernommen. Danach **Freigabe**.

Nicht prüfbar waren die echten Produktfotos und der heutige Stand bei Amazon. Zwei Vorschläge des Prüfers sind bewusst
nicht drin, er hält sie nicht für nötig: ein Hinweis zur Klinke am G8 und einer zu den Sticks von Trust und Backbone
PlayStation Edition. Beides steht auf den verlinkten Produktseiten. Sein Vorschlag für ein schärferes Bluetooth-Gate kommt
mit dem nächsten Paket.

## Offen

* Cloud-Gaming und „Welche Spiele unterstützen Controller": erst die Angaben mit offiziellen Quellen prüfen, dann
  Karten.
* Zur PlayStation Edition des Backbone One gibt es keinen Abzug. Ihre Sätze stützen sich auf den Datenkern.
* Ob die Karten geklickt werden, zeigt Google Analytics. Bis Januar abwarten.

## Gelernt

* **Kürzen verschiebt Aussagen.** Zwei Sätze waren auf der Produktseite richtig und in der Kurzfassung für die Karte
  zu stark, beim Trust ging schon die Produktseite zu weit. Beides gehört noch einmal neben die Quelle.
* **Ein Satz, eine Stelle.** Was ein Gerät nicht kann, stand vorher in jedem Artikel anders.
* **Texterkennung liest keine Haken.** Ob ein Trigger Schnellfeuer hat, steht als Bild in der Tabelle des Händlers.

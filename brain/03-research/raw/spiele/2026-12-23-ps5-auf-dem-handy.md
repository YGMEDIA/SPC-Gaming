# PS5 auf dem Handy: Belege zu PS Remote Play, Controllern und Portal

Gelesen am 23.12.2026, wo nichts anderes steht. Was „gelesen 30.12.2026" trägt, kam mit den Tests zum GameSir G8 Galileo und abxylute S8 dazu. Grundlage für `/blog/ps5-auf-dem-handy-spielen/` und `scripts/remoteplay.py`.
Was schon in `2026-12-23-gta-6-cloud-und-spieleliste.md` steht (Einrichtung der PS5, Versionen, App Store), wird hier nicht wiederholt, nur ergänzt.

## Sony

| Quelle | Was dort steht |
|---|---|
| [Remote Play auf Mobilgeräten](https://www.playstation.com/de-de/support/games/playstation-remote-play-on-mobile-devices/) | **PS4:** Einstellungen, Remote-Play-Verbindungseinstellungen, „Remote Play aktivieren" (auf der Seite mit Tippfehler „aktiveren"). Einstellungen, Kontoverwaltung, „Als deine primäre PS4 aktivieren", dann „Aktivieren". Einstellungen, Energiespar-Einstellungen, „Im Ruhemodus verfügbare Funktionen einstellen", dort „Mit dem Internet verbunden bleiben" und „Einschalten der PS4 aus dem Netzwerk aktivieren". **Mobile Daten:** in der App Einstellungen, Mobile Datenverbindung, „Mobile Datenverbindung verwenden", OK. **Bedienfeld:** auf das Bild tippen, unten rechts „(...) Optionen". Darin bei der PS5: Einstellungen, Create-Taste, PS-Taste, Mikrofonstatus, Optionstaste, Schließen. Vom Touchpad steht dort nichts. **Controller:** DualSense, DualSense Edge und DualShock 4 an unterstützten Mobilgeräten. Erste Verbindung zu Hause in der Nähe der Konsole. Wie viele Geräte gleichzeitig gehen, steht dort nicht |
| [PS Remote Play](https://www.playstation.com/de-de/remote-play/) | Eine PS5 oder PS4 ist nötig. Man spielt „unabhängig vom Fernseher" und startet Konsole und Spiel über die App, ohne den Fernseher einzuschalten. Nicht möglich: Spiele mit VR-Headset oder anderem Zubehör außer den eigenen Controllern, und Spiele, die zum Streamen PS Plus Premium brauchen. Für mobile Daten lässt sich die Videoqualität wählen, Stufen stehen nicht dort. Keine Angabe zu Auflösung oder Bildrate am Handy |
| [Fehlerbehebung](https://www.playstation.com/de-de/support/games/ps4-remote-play-connection-troubleshooting/) | LAN-Kabel neu stecken, Speedtest, Downloads anhalten, andere Geräte vom WLAN nehmen, 5-GHz-WLAN. UDP-Port 8572 am Router. Bei NAT-Typ 3 geht es unter Umständen nicht, den Typ zeigt die App unter Einstellungen. Konsole muss im Ruhemodus online bleiben. App aktuell halten oder neu installieren. Nicht gleichzeitig: Share Play, Gameplay-Übertragung, Blu-ray und DVD, Musik- und Videodienste. Nicht: PS VR2, PS VR, PlayStation Camera |
| [Backbone One am iPhone](https://www.playstation.com/de-de/support/hardware/backbone-one-playstation-edition-iphone/) | Beschreibt nur den Anschluss Lightning, iPhone 6s bis 14 Pro Max, ab iOS 15. Create-Menü über die Options-Taste nur bei Remote Play |
| [Backbone One an Android](https://www.playstation.com/de-de/support/hardware/backbone-one-playstation-android/) | USB-C, ab Android 10 |
| [DualSense Edge an anderen Geräten](https://www.playstation.com/de-de/support/hardware/dualsense-edge-other-devices/) | Nennt Android- und iOS-Handys und die App PS Remote Play. Mindestversion nur für Apple: iOS und iPadOS 16.4. Trigger mit Widerstand gehen an Android nicht, feine Vibration an keinem Handy |
| [PlayStation Plus](https://www.playstation.com/de-de/ps-plus/) | Spiele aus der Cloud mit Premium auf der PS5 und dem PlayStation Portal, ab 5 Mbit/s, für 1080p 15. Handys kommen auf der Seite nicht vor |
| [PlayStation Portal](https://www.playstation.com/de-de/accessories/playstation-portal-remote-player/) | 8 Zoll, LCD, 1080p mit bis zu 60 Bildern je Sekunde, nur WLAN. Feine Vibration und Trigger mit Widerstand, wenn das Spiel sie unterstützt. FAQ: Jemand anders kann in der Zeit den Fernseher benutzen. PlayStation Plus braucht man für das Portal und für PS Remote Play nicht, für den Mehrspieler eines Spiels schon. Ohne PS5 geht am Portal nur die Cloud mit PS Plus Premium |

## Verzögerung

| Quelle | Datum | Angabe |
|---|---|---|
| [GIGA](https://www.giga.de/games/ps-portal-ohne-eine-ps5-lohnt-sich-das--01KFP19W049GFG25KR85SSVN77), Fabian Strackerjan, als Anzeige gekennzeichnet | 24.11.2026 | Vom Tastendruck bis zum Bild: Fernseher etwa 30 bis 40 ms, Portal per Remote Play im selben Netz etwa 70 bis 80 ms, Portal aus der Cloud 80 bis 90 ms, schlechteres Netz oder Handy-Hotspot mindestens 100 ms (Cloud) und 110 ms (Remote Play). Testspiel und Messweise nennt der Artikel nicht. Alles am Portal, nichts am Handy. Mobiles Internet in Deutschland hält der Autor für nicht beständig genug. Preise im Artikel: 244,99 € (Otto), 219,98 € (Amazon), 219,99 € (eBay) |

## Was Tester gespielt haben

| Quelle | Datum | Gerät | Aussage |
|---|---|---|---|
| [Engadget](https://www.engadget.com/2323793/how-to-stream-gta-6-iphone-ipad-mac/), Adnan Ahmed | 20.11.2026 | iPhone und Android-Handy, selbes Netz | GTA 6 lief sehr gut, eine Verzögerung war nicht zu spüren. Feine Vibration und Trigger-Widerstand des DualSense gingen am Handy nicht |
| [PlayStation LifeStyle](https://www.playstationlifestyle.net/?p=903678), Louis Edwards | 19.04.2024 | Handy im Razer Kishi Ultra, Muster von Razer | Diablo IV zuerst am Laptop, dann per Remote Play von der PS5: fast dasselbe Erlebnis, nur auf kleinerem Bild. Für Sonys App muss man beim Kishi Ultra einen virtuellen Controller für die Tasten auf dem Bild einrichten. Welche App und welches Handy bei diesem Spiel, steht nicht ausdrücklich da |
| [VideoGamer](https://www.videogamer.com/tech/we-made-our-own-playstation-portal), Amaar Chowdhury | 18.11.2023 | iPhone im Backbone One mit Sonys App, weiter unten nennt der Artikel ein iPhone 11 Pro | Metal Gear Solid Master Collection: Bild am Anfang sehr unscharf, manchmal ruckelig, winzige Verzögerung. Als Grund vermutet der Autor das volle Büro. Final Fantasy VIII Remastered und Marvel's Spider-Man 2 liefen überraschend gut |
| [PC Games](https://www.pcgames.de/PlayStation-Portal-Hardware-280051/Tests/playstation-ps5-handheld-playstation-portal-remote-play-sony-ps4-dualsense-1433944/), Tobias Meyer | 15.11.2023 | PlayStation Portal | Sackboy ohne Probleme. Cyberpunk 2077 etwas ruckelig, vor allem beim Schwenken. Call of Duty: Modern Warfare 3 matschig, Ton leicht verzögert. Keine Eingabeverzögerung festgestellt. EA Sports FC 24 brachte im selben Netz auf einem iPad Pro von 2018 bessere Ergebnisse als auf dem Portal. Was genau besser war, steht nicht da. Akku etwa vier bis fünf Stunden. Interessant für Familien, wenn andere vor dem Fernseher sitzen. Sonst: Smartphone und Tablet mit DualSense können dasselbe, das Portal nur, wem das zu umständlich ist |
| [CGMagazine](https://www.cgmagonline.com/review/hardware/gamesir-g8-galileo-review/), Zubi Khan, gelesen 30.12.2026 | 13.01.2024 | GameSir G8 Galileo im PS-Modus mit Sonys App. Das einzige Handy im Test ist ein Google Pixel 6, im Satz zur PS5 steht es nicht | The Last of Us Part 1, Spider-Man 2 und Lies of P spielten sich gut, fast wie mit dem DualSense, nur ohne feine Vibration |
| [Tom's Guide](https://www.tomsguide.com/gaming/gaming-peripherals/i-already-spend-way-too-much-time-playing-my-ps5-and-this-mobile-controller-just-made-things-a-whole-lot-worse), Nikita Achanta, gelesen 30.12.2026 | 02.08.2025 | iPhone 15 Pro im Backbone Pro, PS Remote Play | Clair Obscur, Need for Speed Heat und Baldur's Gate 3. Bei stabilem WLAN kam jeder Tastendruck sofort an. Clair Obscur: Parieren klappte. Need for Speed Heat: enge Kurven und Driften gingen leicht |
| [TechRadar](https://global.techradar.com/de-de/gaming/playstation/backbone-one-playstation-edition-im-test-guter-smartphone-controller-der-am-besten-fur-die-konkurrenz-performt), Christian Schmidt und Rhys Wood | 17.07.2023 | iPhone XR und Android-Geräte, mehrere Wochen, Backbone One – PlayStation Edition | Verzögerung bei schnellem Internet kaum zu spüren, schnelle Shooter und Prügelspiele leiden trotzdem. Das Touchpad ist umständlich gelöst, etwa für Karte und Pausenmenü |

## Controller an PS Remote Play

| Quelle | Datum | Aussage |
|---|---|---|
| [TechRadar](https://www.techradar.com/ps5/playstation-portal-vs-backbone-one), Dashiell Wood | 11.01.2024 | Unter Android geht mit PS Remote Play nur die PlayStation Edition des Backbone One, unter iOS gehen beide Fassungen. Eine Generation nennt der Artikel nicht |
| VideoGamer (oben) | 18.11.2023 | Den Razer Kishi V2 erkennt Sonys App am Razer Edge (Android) nicht. Der Autor nimmt dort PSPlay |
| [Razer-Forum](https://insider.razer.com/razer-support-45/razer-kishi-rz06-0290-and-ps-remote-play-on-android-47702) | 2023 | Mehrere Nutzer: PS Remote Play reagiert unter Android auf keine Taste des Kishi. Einer nennt PSPlay als Ausweg |
| [Gamereactor](https://www.gamereactor.eu/razer-kishi-ultra-1382623/), Magnus Groth-Andersen | 25.04.2024 | Razer Kishi Ultra am iPad mini, zu Hause von der PS5 gestreamt. Welche App, steht nicht da. Die Vibration ahmt den DualSense nach, weniger fein als am PlayStation Portal |
| [GamingBible](https://gamingbible.com/reviews/scuf-nomad-controller-review-420299-20240703), Dan Lipscombe | 04.07.2024 | Scuf Nomad am iPhone, das Handy per Remote Play mit der PS5 verbunden. Ein PS5-Spiel nennt der Test nicht: Im selben Satz geht es um Apple Arcade, danach folgen Rennspiele ohne Namen und Plattform. Muster vom Hersteller |
| [PXPlay](https://streamingdv.github.io/pxplay), Anleitung des Entwicklers, früher PSPlay | ohne | App eines anderen Entwicklers für Android ab 5, nimmt jeden Controller, den Android per Bluetooth oder USB kennt. Anmeldung über die offizielle Seite. Ob Sony das gutheißt, steht dort nicht |
| [Notebookcheck](https://www.notebookcheck.com/Neuer-PlayStation-Mobile-Controller-unterstuetzt-PlayStation-Link.1467430.0.html) | 04.12.2026 | Neu: Backbone Neo als PlayStation Edition, Listenpreis 120 €, USB-C zum Handy, Bluetooth für andere Geräte |
| [Gizmodo](https://gizmodo.com/backbone-neo-review-2000852930), Kyle Barr | 16.12.2026 | Backbone Neo am iPhone 18 Pro: Die PS-Taste geht in PS Remote Play. Kein Rütteln, keine Trigger mit Widerstand |
| [GamesRadar+](https://www.gamesradar.com/gamesir-g8-galileo-review/), Duncan Robertson, gelesen 30.12.2026 | 26.01.2024, geprüft 21.10.2025 | GameSir G8 Galileo, etwa einen Monat lang sein einziger Handy-Controller für Remote Play von der PS5 und Xbox Cloud Gaming, am Samsung Galaxy S22+ mit dünner Hülle. Drei Modi: PS, Android, G-Touch. Im PS-Modus liefen PS Remote Play und Xbox Game Pass ohne Mühe, ganz ohne Lizenz von Sony. Ein PS5-Spiel nennt er nicht. Kritik: Der Daumen verkrampft bei Shootern, die Hall-Sticks sind dort etwas empfindlich. Im Oktober 2025 empfiehlt er ihn weiter |
| CGMagazine (oben), gelesen 30.12.2026 | 13.01.2024 | GameSir G8 Galileo: Dank des eigenen PlayStation-Modus lief Sonys App ohne Probleme. Sonst nimmt der Autor dafür eine fremde App |
| [9to5Google](https://9to5google.com/2024/01/25/review-gamesir-g8-galileo-android-ios/), Kyle Bradshaw, gelesen 30.12.2026 | 25.01.2024 | GameSir G8 Galileo: Start und Select lange halten wechselt zwischen Android (ab Werk), PS und G-Touch. Der PS-Modus ist für Sonys Remote-Play-App. In diesem Modus fehlen die Tastenkürzel für Bildschirmfoto und Lautstärke. Dass er selbst damit an der PS5 gespielt hat, steht nicht da |
| [GGRecon](https://www.ggrecon.com/reviews/gamesir-g8-galileo-review/), Lloyd Coombes, gelesen 30.12.2026 | 04.12.2023, geändert 30.07.2024 (nur in den Daten der Seite, sichtbar steht keins) | GameSir G8 Galileo am iPhone 15 Pro Max: einige PS5-Spiele per Remote Play gestreamt, das machte Spaß, obwohl das eigene WLAN schwankte. Welche App und welcher Modus, steht nicht da. Start und View ein paar Sekunden halten wechselt zwischen G-Touch, Android und PlayStation. Muster vom Hersteller |
| [XiaomiToday](https://xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review-hall-effect-gaming-for-switch-android-and-iphone/), Jani Dushman, gelesen 30.12.2026 | 17.06.2026 | abxylute S8: Im Test lief er gut mit PS Remote Play, sobald der empfohlene Modus an war. Getestet mit Android-Handys, Tablets und in Emulatoren, ein Modell und ein PS5-Spiel stehen nicht da. In einer Tabelle und im Text steht PS Remote Play für Android und für iPhone und iPad, jeweils im PS-Modus. So geht er an: Controller aus, B halten, Home drücken. Am Handy heißt er dann „Wireless Controller". Die Screenshot-Taste ist im PS-Modus der Klick aufs Touchpad. Der Text gleicht dem von EnosTech in Teilen |
| Tom's Guide (oben), gelesen 30.12.2026 | 02.08.2025 | Backbone Pro am iPhone 15 Pro: PS Remote Play lief sehr gut. Die Autorin nennt es ausdrücklich für iOS und iPadOS, für Android sagt sie dazu nichts |
| [Tom's Guide](https://www.tomsguide.com/gaming/gaming-peripherals/i-took-my-remote-ps5-gaming-setup-to-the-next-level-with-this-phone-controller-and-i-wont-be-going-back), Nikita Achanta, gelesen 30.12.2026 | 13.09.2025 | GameSir G8 Plus mit Bluetooth, **nicht unsere Fassung** (unsere hat USB-C): PS Remote Play am Google Pixel 7 Pro |
| [PocketGamer](https://www.pocketgamer.com/hardware-reviews/gamesir-x5-lite-controller/), Jack Brassell, gelesen 30.12.2026 | 30.04.2025 | GameSir X5 Lite: mit PS Remote Play nicht verträglich, weil er am Kabel hängt und nicht per Bluetooth verbunden ist. Einen eigenen Versuch nennt der Autor nicht. Sein Galaxy S22 kommt nur bei anderen Spielen vor |
| [GadgetMatch](https://www.gadgetmatch.com/gamesir-x5-lite-review-mobile-controller-gamehub/), Rodneil Quiteles, gelesen 30.12.2026 | 30.04.2025 | GameSir X5 Lite unter Android: PS Remote Play geht nur über „PS Link" in GameHub, der App von GameSir. Die Android-Fassung von GameHub war damals noch nicht offiziell erschienen. Startet man Sonys App selbst, geht er nicht |
| [GamesRadar+](https://www.gamesradar.com/hardware/gaming-controllers/razer-kishi-v3-pro-review/), Duncan Robertson, gelesen 30.12.2026 | 12.06.2025 | Test des Razer Kishi V3 Pro: Der G8 Galileo gehe sogar mit Remote Play der PS5, mit denen von Razer habe er das nie hinbekommen. An welchem Handy, steht an dieser Stelle nicht |
| [Showmetech](https://www.showmetech.com.br/review-controle-portatil-razer-kishi-v3-pro-android-ios-windows/), Tiago Rodrigues, portugiesisch, gelesen 30.12.2026 | 25.04.2026 | Razer Kishi V3 Pro, benutzt an einem Galaxy A54 und einem JOVI V70: Beim Versuch mit PS Remote Play verlangte die App einen DualSense |

GameSir sagt auf seinen Produktseiten zu X5 Lite, G8 Plus und G8 Galileo nichts über PS Remote Play. Sätze aus Suchmaschinen, nach denen GameSir es
für Android ausschließt, standen auf keiner der Seiten und sind nicht verwendet.

Die [Anleitung zum G8 Galileo](https://gamesir.com/de/support/manuals/gamesir-g8-galileo) (gelesen 30.12.2026) beschreibt den Wechsel des Modus: View und
Menu zwei Sekunden halten. Grün ist Android, Blau ist G-Touch, Weiß heißt dort „Andere Geräte". Das Wort PlayStation fällt nicht. Dass Weiß der PS-Modus
der Tester ist, liegt nahe, steht aber nirgends. Deshalb nennt die Site keine Farbe. Auf manchen Handys muss OTG eingeschaltet sein.

## Unser Sortiment

Eine Zeile je Controller. `scripts/remoteplay.py` liest die Spalten iPhone und Android und vergleicht sie mit `WISSEN`. Seitenzahlen gehören zu den
Abzügen der Amazon-Seiten vom Juli 2026. „passt nicht" heißt, der Controller passt an dieses Handy gar nicht.
Nach Belegen gesucht haben wir zuletzt am Tag oben, wo in der Zeile kein anderer steht.

| slug | iPhone | Android | Beleg |
|---|---|---|---|
| backbone-one-ps | geht | passt nicht | Sony nennt ihn, mit Lightning bis iPhone 14. TechRadar hat die PlayStation Edition mit einem iPhone XR benutzt |
| backbone-one-2 | geht | geht nicht | TechRadar, Januar 2024: unter iOS beide Fassungen, unter Android nur die PlayStation Edition. Die Generation steht nicht dabei |
| scuf-nomad | geht | passt nicht | GamingBible, Juli 2024: iPhone per Remote Play mit der PS5 verbunden, kein PS5-Spiel genannt |
| razer-kishi-ultra | offen | umweg | PlayStation LifeStyle, April 2024: Für Sonys App muss man die Tasten auf dem Bild erst zuweisen. Der Autor nennt ein Samsung Note 10+ als sein Handy. Gamereactor, April 2024: am iPad mini zu Hause von der PS5 gestreamt, die App steht nicht da. Dass ein iPhone passt, schreiben beide. Dass PS Remote Play damit lief, schreibt keiner |
| abxylute-s8 | geht | geht | XiaomiToday, Juni 2026: lief im Test gut, dort mit Android-Handys, ohne Modell. Für iPhone und iPad steht es in der Tabelle und im Text, von einem iPhone im Test steht dort nichts. Beide im PS-Modus. Im Angebot S. 1 eigener PS-Modus (B und Home), S. 4 im Bild das Logo von PS Remote Play. S. 9 Rezension zur blauen Fassung, USA, 19.03.2026: spielt PS5-Spiele damit auf dem Handy, welches, steht nicht da. Zuletzt gesucht 30.12.2026 |
| gamesir-x2s | händler | händler | S. 1 PS Remote Play in den Stichpunkten |
| shanwan-bt-white | händler | händler | S. 1 PS Remote Play im Titel |
| shanwan-teleskop-black | händler | händler | S. 1 PS Remote Play im Titel |
| shanwan-metallic | händler | händler | S. 1 PS Remote Play im Titel |
| marsgaming-mgpx | händler | händler | S. 1 Remote-Play-Apps der Konsole, PS4 und PS5 |
| marsgaming-mgpxpro | händler | händler | S. 1 Remote-Play-Apps der Konsole |
| trust-gxt-rgb | händler | geht nicht | S. 1 Remote Play von PlayStation. S. 7 Rezension: soll angeblich nur unter iOS gehen, nicht mit Android |
| gamesir-g8-plus | offen | umweg | S. 5 Rezension aus Deutschland, 11.04.2026, Android-Tablet: geht nicht von sich aus, der Controller hat keinen PlayStation-Modus. Mit einem Umweg blitzen bei jedem Tastendruck die Tasten auf dem Bild auf. Keine Erfahrung mit iOS. Zuletzt gesucht 30.12.2026 |
| hellcool-controller | händler | händler | S. 4 Tabelle: PS Remote Play nur in der Fassung mit PlayStation-Tasten, bei Xbox und Switch „Not Supported". Unter unserer ASIN ist im Abzug die mit Xbox-Tasten ausgewählt (`2026-12-22-juli-abzuege-teil-2.md`) |
| backbone-pro | geht | händler | Tom's Guide, August 2025: iPhone 15 Pro. Im Angebot S. 1 Remote Play von der Konsole. S. 3 Rezension aus den USA, 30.07.2025: läuft mit PlayStation Remote Play, das Handy steht nicht da. Zuletzt gesucht 30.12.2026 |
| gamesir-g8-galileo | geht | geht | Android im PS-Modus (View und Menu): GamesRadar+, Januar 2024, geprüft Oktober 2025, Galaxy S22+. CGMagazine, Januar 2024, einziges Handy im Test ein Pixel 6. iPhone: GGRecon, iPhone 15 Pro Max, App und Modus stehen dort nicht. Im Angebot S. 1 „Remote Play" und Apple MFi, PlayStation steht nicht dabei. Zuletzt gesucht 30.12.2026 |
| gamesir-x5-lite | offen | umweg | GadgetMatch, April 2025: unter Android nur über die App GameHub. PocketGamer, April 2025: mit Sonys App nicht verträglich, ohne eigenen Versuch. Im Angebot S. 1 „Remote Play" und Apple MFi, PlayStation steht nicht dabei. Zuletzt gesucht 30.12.2026 |
| razer-kishi-v3 | offen | offen | S. 1 und 3 nur „PC Remote Play", das ist eine Funktion von Razer für PC-Spiele |
| razer-kishi-v3-pro | offen | geht nicht | Showmetech, April 2026, Galaxy A54 und JOVI V70: Sonys App verlangte einen DualSense. GamesRadar+, Juni 2025: mit Controllern von Razer nie hinbekommen, das Handy steht nicht da. Im Angebot S. 1 und 3 nur „PC Remote Play". Zuletzt gesucht 30.12.2026 |
| easysmx-m15 | offen | offen | nichts gefunden |
| 8bitdo-ultimate-2c | passt nicht | offen | nichts gefunden |
| abxylute-m4-snapon | offen | offen | nichts gefunden |
| 8bitdo-ultimate-mobile | passt nicht | offen | nichts gefunden |
| viture-8bitdo | passt nicht | offen | S. 4 und 5 in einer Tabelle zu XR-Brillen, nicht zum Controller |
| asus-rog-tessen | passt nicht | offen | nichts gefunden |
| gamesir-x3-pro | passt nicht | offen | nichts gefunden |
| marsgaming-mgp-bt2 | offen | offen | nichts gefunden |
| turtle-beach-atom | passt nicht | offen | nichts gefunden |

## Nicht verwendet, nicht gefunden

* Eine Messung der Verzögerung am Handy. Die Werte von GIGA stammen alle vom Portal.
* Welche Videoqualität PS Remote Play am Handy liefert. Sony nennt dazu keine Zahl.
* Die Behauptung eines Nutzers im App Store (16.08.2025, bei PXPlay), Sony habe Xbox-Controller in seiner App gesperrt. Kein zweiter Beleg.
* Preise und Tests, die nur in einer Suchmaschine standen.
* Razer zeigt auf seinen Seiten zu Kishi V3 und V3 Pro ein Logo von PS Remote Play (gelesen 30.12.2026). Das widerspricht Showmetech und GamesRadar+. In den Abzügen
  der Angebote steht nur „PC Remote Play". Die Site folgt den Testern und nennt das Logo nicht (§A5: Was nur der Hersteller sagt, kommt nicht auf die Site).
* Zum Razer Kishi V3 ohne Pro gibt es keinen eigenen Test. Der Satz von GamesRadar+ meint die von Razer allgemein. Er bleibt „offen".
* Dexerto (20.02.2024) hat den G8 Galileo mit der App für PlayStation-Streaming ausprobiert, sagt aber nicht, wie es lief.
* Ein Gegenbeleg zum G8 Galileo. Gesucht am 30.12.2026, gefunden nur der Titel eines Videos („not working with Remote Play"), der Inhalt war nicht lesbar.
* Nicht lesbar am 30.12.2026 und deshalb nicht verwendet: tech.yahoo.com, inkl.com, slickdeals.net, pocketables.com, trustedreviews.com, stuff.tv, newegg.com, manuals.plus.

# 2026-12-20 · Tracking · Pinterest-Tag hinter die Einwilligung

## Was
Das Pinterest-Tag (ID 2613130703481, Anzeigenkonto 549771126677) laedt jetzt nach aktiver
Zustimmung, zusammen mit GTM. Dazu zwei Folgeaenderungen, die keine Kuer sind, sondern
Voraussetzung: Der Banner-Text deckt die neue Kategorie ab, und die Datenschutzerklaerung
beschreibt sie.

## Wie
`assets/js/main.js`: Konstante `PINTEREST_TAG_ID`, Funktion `loadPinterest()`, und eine neue
Funktion `loadTracking()`, die GTM und Pinterest gemeinsam startet. Die beiden Stellen, die
vorher `loadGTM()` direkt aufriefen, rufen jetzt `loadTracking()`.
`datenschutz/index.html`: Abschnitt 7 um einen Pinterest-Absatz ergaenzt, und der veraltete
Klammerzusatz zu Google Analytics korrigiert.
`scripts/bump_asset_version.py`: Cache-Bust nachgezogen. Keine Hashes in diesem Text, sie
wechseln bei jeder Aenderung an main.js; der gueltige Stand steht im Repo.

## Warum so

**Drei Dinge aus Pinterests Baustein wurden bewusst nicht uebernommen.**
Pinterest liefert den Code mit `{em: '<user_email_address>'}` aus. Das ist "Enhanced Match"
und uebertraegt die E-Mail-Adresse des Besuchers. Wir erheben gar keine, und selbst mit
einer waere das eine eigene Einwilligung, nicht die hier erteilte. Zweitens liegt ein
`<noscript>`-Zaehlpixel bei. Der feuert OHNE JavaScript und damit ohne jede Moeglichkeit,
vorher die Zustimmung zu pruefen. Ein Zaehlpixel am Consent vorbei ist genau der Fehler,
den dieses ganze Konstrukt verhindern soll. Drittens ist im Konto **"Automatisches Enhanced
Match" standardmaessig eingeschaltet**, samt E-Mail, Telefonnummer, externer ID, Name,
Anschrift, Geschlecht und Geburtsdatum. Zweimal abgeschaltet, beide Male stand es beim
naechsten Oeffnen wieder an (siehe Gelernt 4). Deshalb steht dazu in der
Datenschutzerklaerung NICHTS; dort steht nur, was unser eigener Code tut.

**Der Banner-Text musste mit, sonst traegt die Einwilligung das Pixel nicht.**
Er lautete woertlich "anonyme Statistik-Cookies (Google Analytics)". Ein Werbepixel ist
rechtlich eine andere Kategorie; eine Zustimmung zu Statistik deckt Marketing nicht. Jetzt
nennt der Text beide Kategorien und beide Dienste. Die zwei gleichwertigen Schaltflaechen
(Ablehnen und Annehmen) bleiben unveraendert, das Modell ist weiterhin "alles oder nur
notwendig".

**Eine Ladestelle statt zweier Aufrufe.**
Vorher riefen zwei Stellen `loadGTM()` direkt auf. Ein dritter Dienst waere frueher oder
spaeter nur an einer der beiden gelandet und haette fuer einen Teil der Besucher gefehlt,
ohne dass es auffaellt. Dieses Repo hat dieselbe Drift schon bei Header, Footer und der
Bildmarke gehabt. Deshalb `loadTracking()` als einzige Stelle.

**Die Consent-Mode-Signale fuer Werbung bleiben auf `denied`.**
`ad_storage`, `ad_user_data` und `ad_personalization` werden bei Zustimmung NICHT auf
`granted` gesetzt. Diese Signale steuern Google-Tags, und wir schalten keine Google-Anzeigen.
Sie zu setzen waere eine Freigabe ohne Zweck.

**Der Widerruf war ueberfaellig und kam aus dem Pruefbericht.**
Banner und Datenschutzerklaerung versprachen an drei Stellen "jederzeit widerrufen". Die
Entscheidung lag aber in `localStorage` unter `spc_cookie_consent`, und es gab keine
Oberflaeche, sie zu aendern: `initConsent` zeigte das Banner nur, wenn noch keine
Entscheidung vorlag. Widerruf hiess also Browserdaten loeschen. Art. 7 Abs. 3 DSGVO will
ihn so einfach wie die Erteilung. Das Versprechen stand wortgleich schon vorher da, aber
mit dem Pixel wird es ein zweites Mal gegeben, und zwar fuer Werbung. Jetzt gibt es den
Fusszeilen-Link "Cookie-Einstellungen". Ein Link allein waere Kosmetik gewesen, deshalb
zwei weitere Schritte: Bei Ablehnung werden die gesetzten `_ga`- und `_pin`-Cookies
entfernt, und wenn in dieser Sitzung schon etwas geladen war, wird die Seite neu geladen.
Sonst liefen die bereits geladenen Skripte bis zum naechsten Seitenwechsel weiter.
Im statischen No-JS-Fuss fehlt der Link bewusst: ohne JavaScript laedt gar kein Tracking.

## Verify
`python3 scripts/verify.py` gruen, 0 Fehler, 0 Warnungen (129 Seiten, 265 JSON-LD, 42 Produkte),
auch gegen die am selben Tag nachgeschaerften Favicon-Gates.
`node --check assets/js/main.js` sauber.
Gemessen am lokalen Server, drei Zustaende, jeweils DOM und Netzwerk geprueft:
  - keine Entscheidung: kein Pinterest-Script, `pintrk` undefiniert, kein GTM
  - "Nur notwendige":   dasselbe, nichts laedt
  - "Alle akzeptieren": `pintrk` ist Funktion, Version 3.0, `core.js` plus nachgeladene
                        Nutzlast im DOM, GTM laedt ebenfalls
Gegenprobe im Repo: kein `user_email_address` und kein `<noscript>`-Pixel im ausgelieferten
Code (einziger Treffer ist der erklaerende Kommentar in main.js).

Widerruf end-to-end gemessen, drei Schritte:
  1. nach Zustimmung: `pintrk` Funktion, Cookies `_pin_unauth`, `_ga`, `_ga_Q1EK5X7PTC` gesetzt,
     Fusszeilen-Link vorhanden
  2. Klick auf "Cookie-Einstellungen": Banner zurueck, beide Knoepfe da, Entscheidung noch
     unveraendert
  3. Klick auf "Nur notwendige": `declined` gespeichert, Seite neu geladen, `pintrk`
     undefiniert, beide Ladeflaggen falsch, keine Tracking-Cookies mehr, null Fremdskripte
Zweimal gemessen, beide Male ohne Rueckstand. Ein Pruefer hat in seiner Umgebung dagegen
dreimal gesehen, dass `_ga_<ID>` den Widerruf ueberlebt: GA4 schreibt die Sitzungskennung
beim Entladen, das der Widerruf selbst ausloest, also NACH dem Raeumen. Nicht nachstellbar
heisst nicht widerlegt, deshalb raeumt `initConsent()` jetzt bei jedem Seitenaufruf mit
`declined` erneut. Danach ist der Wettlauf gleichgueltig, wer ihn gewinnt.

Nachtrag, Positivliste statt Namensliste: `_gcl_au` kuenstlich gepflanzt, dazu ein frei
erfundenes `irgendwas_neues`, beide mit 400 Tagen, dann `/produkte/` aufgerufen. Beide weg,
Seite laeuft (42 Karten gerendert). Gegenprobe: Nach Zustimmung laufen `pintrk` 3.0 und GTM,
die Cookies bleiben ueber einen Seitenwechsel erhalten. Die Raeumung greift nur bei
`declined`.

## Gelernt
1. **Ein Werbepixel erbt die Einwilligung fuer Analytics nicht.** Wer ein Pixel hinter einen
   bestehenden Consent haengt, ohne den Text zu aendern, hat technisch ein Gate und rechtlich
   keines. Der Code war der kleinere Teil der Arbeit.
2. **Voreinstellungen von Anbietern sind nicht neutral.** Pinterest liefert Enhanced Match
   aktiviert aus und schreibt die E-Mail-Uebertragung in den Beispielcode. Bei jedem fremden
   Baustein zuerst fragen, was er ueber den genannten Zweck hinaus tut.
3. **Ein `<noscript>`-Fallback kann ein Consent-Gate aushebeln**, weil er genau dann feuert,
   wenn der pruefende Code nicht laeuft. Bei jedem Drittanbieter-Snippet gezielt danach suchen.
4. **Zweimal abgeschaltet, zweimal wieder an: Kontoeinstellungen ohne Beleg gehoeren nicht
   auf eine Rechtsseite.** Der erste Entwurf behauptete, Enhanced Match sei "in unserem
   Pinterest-Konto deaktiviert". Die Nachpruefung zeigte: Der Einrichtungsdialog setzt die
   Einstellung bei jedem Oeffnen auf den Standard (alles an) zurueck, solange Pinterest das
   Tag nicht als installiert fuehrt. Die Behauptung waere also falsch gewesen. Jetzt steht
   dort nur noch die beweisbare Haelfte: unser Code uebertraegt keine Nutzerfelder.
   Das ist §A5 auf Rechtstexte angewandt, nicht nur auf Preise.
5. **Einen Fehler, den man nicht nachstellen kann, widerlegt man damit nicht.** Zwei eigene
   Messungen zeigten nach dem Widerruf keinen Rueckstand, der Pruefer sah dreimal einen.
   Statt auf der eigenen Messung zu beharren, kostete die robuste Loesung eine Zeile: bei
   jedem Aufruf mit `declined` erneut raeumen. Sie macht den Wettlauf bedeutungslos, statt
   ihn zu gewinnen, und faengt nebenbei alles ab, was auf anderem Weg liegen bleibt.
6. **Ein Widerrufsversprechen ohne Widerrufsweg ist ein Mangel, auch wenn er alt ist.**
   Der Satz stand seit dem Consent-Banner da. Erst das Pixel hat ihn teuer gemacht. Wer
   eine bestehende Zusage ein zweites Mal gibt, muss sie beim zweiten Mal einloesen.
7. **Eine Namensliste zu loeschender Cookies veraltet an einem Ort, den dieses Repo nicht
   sieht.** Ein Pruefer zeigte, dass `_gcl_au` von keiner der Regeln erfasst war. Heute
   folgenlos, aber der Mechanismus ist unangenehm: WELCHE Cookies entstehen, entscheidet
   der GTM-Container, und der wird in einer Weboberflaeche bearbeitet, ohne eine Zeile hier.
   Ein Google-Ads-Tag im Container haette die Zusage in der Datenschutzerklaerung lautlos
   unwahr gemacht. Deshalb jetzt die Umkehrung: beim Widerruf faellt ALLES, ausser was in
   `CONSENT_KEEP_COOKIES` steht (heute leer, denn die Seite setzt selbst keine Cookies).
   Die Regel muss nicht mehr wissen, wie der naechste Cookie heisst.
   Allgemeiner: Wo eine Zusage von einer Liste abhaengt, die anderswo gepflegt wird, ist die
   Liste der Fehler, nicht ihr Inhalt.
8. **Eine Rechtsseite, die nicht beschreibt was laeuft, ist das groessere Risiko als das Tag.**
   In Abschnitt 7 stand noch, GA4 sei "vorbereitet, aber noch nicht aktiv eingebunden", obwohl
   GTM laengst lief. Solche Saetze veralten still. Beim naechsten Tracking-Eingriff gehoert die
   Datenschutzseite zur Pruefliste, nicht zur Nacharbeit.

# 2026-12-21 · Kanal · Pinterest, Satz D: Lebensfotos, Vorlage D, und ein Pruefbefund

## Was

Yasins Auftrag: „mit mehr visuals".

Die Pinterest-Recherche vom 20.12. hatte sechs Merkmale reichweitenstarker Pins genannt.
Vorlage C bediente fuenf davon. Punkt 6, **Menschen und echte Raeume statt freigestelltem
Produkt im Nichts**, blieb offen. Er ist jetzt bedient.

* **Fuenf Lebensfotos** in `SPC-Gaming-Visuals/pins/`, 1000x1500, hell und warm, mit
  Haenden, Tageslicht, Holz und Pflanzen.
* **Vorlage D** (`VORLAGE_LEBEN`) in `scripts/gen_pins.py`: Foto randfuellend, Text auf
  einer eigenen hellen Flaeche am unteren Rand.
* **Satz D**, fuenf Pins fuer fuenf Seiten ohne bisherigen Pin. Damit 23 Pin-Vorlagen.
* **Zwei alte Pins korrigiert** (`de-android`, `de3-sortiment`), die seit Wochen etwas
  behaupteten, was auf ihrer Zielseite nicht steht.

| Pin | Titel | Ziel |
|---|---|---|
| de4-cloud | Dein Handy wird zur Konsole | /blog/cloud-gaming-smartphone/ |
| de4-trigger | Sind Trigger bei PUBG Mobile erlaubt? | /blog/trigger-erlaubt-pubg/ |
| de4-usbc | USB-C oder Bluetooth? | /blog/usb-c-vs-bluetooth/ |
| de4-mini | Wenn der Controller in die Tasche passen muss | /controller/mini-gamepad/ |
| de4-universal | Ein Controller fuer iPhone, Android, PC und Switch | /controller/universal/ |

## Wie

**Zuerst der Bestand, und der sagte nein.** Bevor ich einen Generator angefasst habe, alle
14 Keyvisuals aus `assets/img/blog/` auf einen Kontaktbogen gerendert und angesehen.
Durchweg dunkle Studio-Renderings, kein Mensch. Das einzige Bild mit menschlichem Anteil
ist `finger-sleeves-sinnvoll.jpg`, und dort stecken die Finger in Sleeves. Punkt 6 war
aus dem Bestand nicht zu bedienen, und das war erst nach dem Hinsehen sicher.

**Drei Generatoren, zwei Sackgassen.**

* *Canva.* Kontingent zurueck, Generierung lief, Motiv gut. Der Connector gibt aber nur
  ein **133x200-Vorschaubild** zurueck, nicht die Datei. Der Weg zur vollen Aufloesung
  fuehrt ueber ein Design und `export-design`, und `create-design` scheiterte an
  `quota_exceeded`: Die eine Generierung hatte die restlichen AI-Credits aufgebraucht.
* *Figma.* `generate_image` dokumentiert eine `image.url` in voller Aufloesung, also der
  technisch sauberste Weg. `whoami` ergab Tarif **starter** mit Sitz **View**: kein
  Schreibzugriff. Abgebrochen, bevor etwas angelegt wurde.
* *ChatGPT* in Yasins Chrome, von ihm am 20.12. dafuer freigegeben. Liefert 1024x1536,
  also schon im Pin-Verhaeltnis. Download sitzt in der Grossansicht oben rechts; der
  Knopf am Pin im Chat ist Teilen, der Pfeil daneben der Blaettern-Knopf des Chats.
  Umgewandelt mit `sips` (macOS-Bordmittel; kein ImageMagick, kein PIL auf dem Rechner).

**Die Vorlage, zweimal gebaut.** Erste Fassung: warm-weisser Verlauf ueber die unteren 66
Prozent, Text direkt auf dem Foto. Bei drei von sechs Pins schoen, bei den anderen drei
unbrauchbar, weil der Verlauf genau das Motiv wegwusch, wenn es in der unteren Bildhaelfte
lag. Ersetzt durch eine eigene Textflaeche mit 150px-Verlauf darueber.

**Dann der Pruefbefund, und der war der eigentliche Ertrag des Tages.** Siehe unten.

## Warum so

**Warum die Fotos nicht in `assets/` liegen.** Reproduzierbarkeit verlangt einen
**versionierten** Pfad, nicht einen **ausgelieferten**. Das sind zwei Dinge, und die
erste Fassung hat sie vermischt. `assets/img/pins/` waere mit deployt worden: 1,4 MB
Bilder, die auf keiner Seite vorkommen, offen abrufbar und bildindexierbar unter der
eigenen Domain, ohne Seite drumherum und ohne die KI-Kennzeichnung, die nur auf Pinterest
mitreist. `SPC-Gaming-Visuals/` ist git-versioniert und steht bereits auf der
Ausschlussliste in `.github/workflows/deploy.yml`. Genau dafuer. Kein Eingriff in den
Workflow noetig, also kein Stopp-Punkt beruehrt.

**Warum `de4-verbinden` zu `de4-universal` wurde.** Die urspruengliche Zielseite heisst in
ihrer H1 „**PS5- & Xbox-Controller** mit dem Handy verbinden" und handelt vom Koppeln
eines Konsolenpads per Bluetooth. Das Foto zeigt, wie ein Handy in einen ausziehbaren
Controller geschoben wird. Bild und Schlagzeile versprachen zusammen etwas anderes als die
Seite. `/controller/universal/` ist genau das, was das Bild zeigt, und hatte keinen Pin.

**Warum ein Pin fehlt.** Ein sechster fuer `/controller/beste/` war fertig und wurde
herausgenommen. Sein Motiv hatte drei Maengel auf einmal: eine Hand mit drei Fingern,
Geraete genau auf der Kante der Textflaeche, und eines davon ein Konsolen-Pad statt eines
Handy-Controllers. Ein Bild mit drei Maengeln wird nicht gerettet, es wird ersetzt. Das
ChatGPT-Kontingent war zum Zeitpunkt der Korrektur bis 14:20 erschoepft, also kommt der
Pin nach.

## Verify

* `python3 scripts/gen_pins.py --check` → 18 Werte, 0 Befunde
* `python3 scripts/verify.py` → GRUEN, 0 Fehler, 0 Warnungen
* `python3 scripts/idempotenzprobe.py` → 21 Skripte, 0 Befunde
* Alle fuenf Ziel-URLs live einzeln geprueft, HTTP 200
* Alle 23 Pins gerendert und die fuenf neuen angesehen, vor und nach jedem Umbau
* **Jede Aussage gegen den sichtbaren Seitentext geprueft, nicht gegen die
  Meta-Beschreibung.** Das ist die Lehre aus dem Pruefbefund.

## Der Pruefbefund

Der Pruefer blockierte mit sieben Befunden. **Vier von sechs Pin-Texten versprachen etwas,
das auf der Zielseite nicht steht.** Alle vier selbst nachgeprueft und bestaetigt:

1. **„Aus 28 getesteten Modellen sortiert"** auf dem Bestenlisten-Pin war doppelt falsch.
   Die Seite sagt sichtbar „Von den **27** Modellen, aus denen diese Liste gewaehlt ist";
   die 28 war in `gen_bestenliste.py` schon einmal zu 27 korrigiert worden, weil
   turtle-beach-atom mit 3,5 Sternen unter der A6-Schwelle liegt und nie gewaehlt werden
   kann. Mein Pin haette die wegkorrigierte Zahl wieder nach draussen getragen. Und
   „getestet" ist durch nichts gedeckt: Die Seite sagt „42 Modelle im Sortiment, **13**
   davon ausfuehrlich getestet".
2. **„und was ein Bann kostet"** beim PUBG-Pin. Die Seite beantwortet „Kann ich fuer
   Trigger in PUBG Mobile gebannt werden?" mit **„Nein."** Mein Untertitel haette das
   Gegenteil der Seite versprochen.
3. **„Snap-On, MagSafe und Retro-Pads im Vergleich"** beim Mini-Pin. Die Seite fuehrt
   **zwei** Produkte; „MagSafe" und „Retro-Pads" stehen dort ausschliesslich in der
   `<meta name="description">`, in keinem sichtbaren Satz.
4. **„mindestens zwei echte Schwaechen"**. Auf `/controller/beste/` nennen 6 von 10 Karten
   gar keine Schwaeche und keine einzige zwei. Dieselbe Formulierung stand schon im alten
   Pin `de-android`, dessen Seite ebenfalls keine Schwaechen zeigt, und sinngemaess in
   `de3-sortiment` fuer `/produkte/`. Beide mitkorrigiert.

Dazu drei handwerkliche: die Hochlade-Anweisung im Dateikopf erfasste `assets/img/blog/`
und liess die Unter-Checkbox „KI-generierte Person oder Stimme" aus, obwohl auf jedem
Lebensfoto ein Mensch zu sehen ist; `n_beste` wurde per `.count('data-asin=')` ermittelt,
also per Teilstring statt ueber ein deklariertes Feld; und das Gewicht der Bilder im
Deploy.

## Gelernt

1. **Eine Meta-Beschreibung ist keine Deckung.** Sie ist selbst eine Behauptungsflaeche,
   kein geprueftes Seitenversprechen. Ich hatte die Pin-Texte gegen die Meta-Beschreibungen
   abgeglichen und das im Protokoll sogar als Pruefweg dokumentiert. Genau daher kamen
   zwei der vier Befunde. §A4 verlangt fuer Schema-Werte „steht sichtbar im Seitentext".
   Fuer ein Pin-Versprechen gilt derselbe Massstab, nur haerter: Der Pin ist die Tuer.
   **Vorschrift, erste Haelfte: Jede Aussage auf einem Pin muss im sichtbaren Text der
   Zielseite stehen. Meta-Beschreibung, og:description und Titel zaehlen nicht.**
2. **Und sie braucht eine zweite Haelfte, die mich der zweite Prueflauf gelehrt hat.**
   Ich habe die Vorschrift befolgt und dieselbe Fehlerklasse neu erzeugt. Der reparierte
   `de3-sortiment` sagte „jedes mit Preis und Amazon-Bewertung", der neue `de4-universal`
   „mit Preis, Stick-Technik und Amazon-Bewertung". Beides steht sichtbar auf den Seiten.
   Es steht nur nicht bei jeder Karte: `/produkte/` zeigt bei **27 von 42** eine Bewertung,
   `/controller/universal/` bei **19 von 26**, die Stick-Technik bei **12 von 26**.
   Selbst nachgezaehlt, beide Male bestaetigt. Was bei allen steht, ist der Preis und die
   eigene Detailseite, und genau darauf sind die Texte jetzt gezogen.
   **Vorschrift, zweite Haelfte: Eine Aussage ueber „jedes" oder „alle" wird ausgezaehlt,
   nicht gelesen.** Beide Haelften stehen jetzt in der Docstring von `pins4`, nicht nur
   hier. Das war Befund 1 des zweiten Laufs: Die alte Methode stand noch im Code, waehrend
   das Protokoll sie schon widerrufen hatte. Wer als Naechstes `pins4` anfasst, liest die
   Docstring, nicht das Protokoll.
3. **Die Methode war der Fehler, nicht die Sorgfalt.** Ich hatte jeden Untertitel geprueft,
   nur gegen die falsche Quelle. Deshalb waren es vier von sechs und nicht einer. Wenn
   eine Fehlerquote so hoch ist, liegt es nie an der Aufmerksamkeit.
4. **Eine grosse Zahl auf einem Pin ist ein Versprechen an der Tuer.** Ich habe diesen Satz
   selbst aufgeschrieben, die 10 danach gebaut, und die 28 im selben Untertitel daneben
   gestellt, ohne sie derselben Regel zu unterwerfen. Eine Regel, die man nur auf die
   Stelle anwendet, an die man gerade denkt, ist keine.
5. **Der Bestand beantwortet eine Frage nicht, nur weil er gross ist.** Vierzehn
   Keyvisuals, saubere Qualitaet, und kein einziges mit einem Menschen. Nachgesehen in
   zwei Minuten ueber einen Kontaktbogen; geraten haette ich falsch.
6. **Reproduzierbar heisst versioniert, nicht ausgeliefert.** Zwei Eigenschaften, die
   leicht zusammenfallen, wenn man nur „ins Repo damit" denkt.
7. **Eine Vorlage, deren Ergebnis davon abhaengt, wo im Foto zufaellig das Motiv liegt,
   ist keine Vorlage.** Drei von sechs sahen gut aus, und das ist die gefaehrliche Quote:
   genug, um sich bestaetigt zu fuehlen.
8. **Die Frage vor der ersten Generierung ist nicht „kann das Werkzeug Bilder?", sondern
   „komme ich an die Datei?".** Canva kann hervorragende Bilder und gibt sie nicht heraus;
   Figma gibt sie heraus und darf nicht generieren.
9. **Transliteration gehoert in Kommentare, nicht in Copy.** „fuer", „Schwaechen",
   „Groesse" waeren auf Pinterest sichtbar gewesen.

## Offen

* **Der sechste Pin** fuer `/controller/beste/`, sobald das Bildkontingent zurueck ist.
  Neues Motiv: Aufsicht, drei ausziehbare Controller mit eingesetzten Handys im oberen
  Bilddrittel, untere Haelfte leere Tischflaeche, **keine Haende**. Dann wieder mit den
  Zahlen 10 (deklariertes `numberOfItems` der Seite) und 27 (Controller ab `A6_SCHWELLE`).
* **Die uebrigen 18 Pins sind nicht gegen ihre Zielseiten geprueft.** Zwei davon fielen
  heute zufaellig auf, weil Satz D ihre Formulierung geerbt hatte. Bei einer Trefferquote
  von vier aus sechs im neuen Satz ist anzunehmen, dass unter den alten weitere stecken.
  Eigener Arbeitspunkt, am besten mit demselben Massstab: sichtbarer Seitentext.
* **Die Meta-Beschreibung von `/controller/mini-gamepad/`** behauptet „MagSafe-Modelle und
  Retro-Pads", wofuer die Seite keine Produkte hat. Vorbestehend, eigener Arbeitspunkt.

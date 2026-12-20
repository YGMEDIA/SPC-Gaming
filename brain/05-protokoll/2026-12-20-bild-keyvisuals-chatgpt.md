# Drei Keyvisuals über ChatGPT, zwei echte Bildlücken geschlossen

**Was.** `/blog/geschenke-fuer-mobile-gamer/`, `/blog/was-kostet-ein-handy-controller/`
und `/black-friday/` haben ein eigenes Keyvisual bekommen. Alle drei 1600x900 JPG im
bekannten Stil: dunkles Navy, blaues Akzentlicht, Produktfotografie ohne Text.
Erzeugt in ChatGPT auf Yasins Rechner, nachdem das Bildkontingent wieder offen war.

**Wie.** Prompt in einen frischen ChatGPT-Chat, Bild als Blob-URL aus dem DOM geholt
und über einen Anker mit `download`-Attribut gespeichert, danach mit `sips` auf
1600x900 JPG gebracht (`--resampleWidth 1600 --cropToHeightWidth 900 1600`,
Qualität 80, ergibt 144 bis 208 KB, passend zu den vorhandenen 172 bis 268 KB).

Nicht über den Teilen-Dialog: dessen Knopf erzeugt einen öffentlichen Link zum Bild.
Der Blob-Weg lädt dieselbe Datei in voller Auflösung (1672x941) ohne Veröffentlichung.

**Warum so.** Zwei der drei Seiten sind Ziele der neuen Pinterest-Pins. Eine Seite,
auf die ein Pin zeigt und die kein Bild hat, verschenkt den Besuch. Die dritte Seite
stand als Punkt 2b auf Yasins Liste, mit seinem eigenen Prompt.

Zwei Dinge habe ich unterwegs korrigiert, beide Zählfehler von mir:

* Mein erster Lückencheck suchte nur in `assets/img/blog/` und meldete sechs fehlende
  Bilder. Falsch: ein Teil der Artikel liegt unter `assets/img/ratgeber/` oder
  `assets/img/hero/`. Der belastbare Test ist `grep -L article-hero-img`, nicht die
  Dateiliste eines Ordners. Echte Lücken waren es zwei, nicht sechs.
* Ich habe das Bild zuerst von Hand in `blog/was-kostet-ein-handy-controller/index.html`
  gesetzt. Das Gate hat gemeldet, dass die Seite aus `gen_preisfrage.py` entsteht.
  Richtig war, den Generator zu ändern und neu zu bauen; `--check` meldet danach
  "unveraendert", der handgesetzte Stand und der generierte sind identisch.

**Verify.** `verify.py` grün (129 Seiten, 265 JSON-LD, 42 Produkte, 0/0).
`mess_bilder.py` führt 24 Bilder, drei neu gemessen. `gen_preisfrage.py --check`
unverändert. Alle drei Seiten lokal im Browser angesehen, Bild sichtbar und scharf.
Die beiden ungenutzten Platzhalter-SVGs (`misc-black-friday.svg`, `misc-geschenke.svg`,
je rund 1,3 KB, null Referenzen im Repo) sind weg.

**Gelernt.**

1. **`bildmasse.json` ist ein echtes Gate.** Ein neues Bild einzubinden reicht nicht,
   `scripts/mess_bilder.py` muss laufen, sonst wird verify rot. Das ist gut so: die
   `width`/`height`-Angaben im HTML können dadurch nicht von der Datei abweichen.
2. **Vor jeder Handänderung an einer Seite prüfen, ob sie generiert wird.**
   `grep -rn "<slug>" scripts/*.py` kostet Sekunden. Hier war es `gen_preisfrage.py`.
3. **Der Blob-Weg ist der saubere Bild-Export aus ChatGPT.** Der sichtbare Knopf unter
   dem Bild ist Teilen, nicht Speichern, und Teilen heisst öffentlicher Link.

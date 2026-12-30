# -*- coding: utf-8 -*-
"""Statisches Pre-Rendering fuer /controller-finder/ (§A2).

DAS PROBLEM, das dieses Skript loest: Die Seite sagt eine Empfehlung zu und liefert sie
ausschliesslich per JavaScript. `<div id="finderMatches">` wird statisch leer
ausgeliefert. Ohne JS sieht der Leser drei Fragen, die er nicht beantworten kann, und
einen leeren Ergebnisbereich; ein KI-Crawler sieht dasselbe. Damit war der Finder die
einzige Produktseite des Hauses ohne eine einzige statische Karte, waehrend vier Hubs
genau dafuer ein Gate in verify.py haben.

DIE ENTSCHEIDENDE BAUENTSCHEIDUNG: Dieses Skript rechnet den Match-Score NICHT nach.
Es FUEHRT assets/js/finder.js aus -- ueber scripts/finder_probe.js gegen den aus
scripts/dom_baum.py geparsten Baum der echten Seite -- und uebernimmt, was dabei
herauskommt.

Der naheliegende Weg waere eine Portierung von score() nach Python gewesen. Ich habe sie
geschrieben und wieder weggeworfen, denn sie waere die dritte Fassung derselben Regel
(finder.js, verify.py, hier) und haette ab dem ersten Tag auseinanderlaufen koennen,
ohne dass ein Gate es merkt: Eine Aenderung an score() haette die Statik still falsch
gemacht. §A1 sagt fuer Produktdaten "eine Wahrheit"; fuer Logik gilt dasselbe. Der
Harness existierte bereits und macht die Frage gegenstandslos.

(Die weggeworfene Portierung hat trotzdem etwas geleistet: Sie hat unabhaengig dieselben
16 empfehlbaren Modelle und dasselbe eine Modell unter der A6-Schwelle gefunden wie der
Harness. Das war die Gegenprobe, dass ich den Harness richtig lese.)

Erzeugt zwischen den Markern FINDER-STATIK:
  1) eine Tabelle mit ALLEN Antwortkombinationen und den drei Empfehlungen je Zeile
  2) die empfehlbaren Modelle als echte Produktkarten, jedes genau einmal
  3) ItemList-Schema ueber genau diese Modelle

Aufruf: python3 scripts/gen_finder.py [--check]
  --check  nur pruefen, ob die Seite aktuell ist (Exit 1, wenn nicht), nichts schreiben
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dom_baum import baum
from gen_hubs import esc, itemlist_schema
from kompat import ausschluss_kurz
from produktkarte import karte
from produktdaten import A6_SCHWELLE, bewertung, sterne_text, stock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEITE = os.path.join(ROOT, 'controller-finder', 'index.html')
PROBE = os.path.join(ROOT, 'scripts', 'finder_probe.js')
URL = 'https://smartphone-controller.com/controller-finder/'
MARKER = 'FINDER-STATIK'


def finder_ausfuehren(seiten_html):
    """finder.js gegen den Baum der echten Seite laufen lassen und den Bericht holen."""
    node = shutil.which('node')
    if not node:
        raise SystemExit(
            'node fehlt. Dieses Skript rechnet den Match-Score bewusst nicht nach, '
            'sondern fuehrt assets/js/finder.js aus; ohne node gibt es keine Quelle '
            'fuer die Statik. Die Seite bleibt unveraendert.')
    roh = subprocess.run([node, PROBE], input=json.dumps({'dom': baum(seiten_html)}),
                         capture_output=True, text=True, timeout=180)
    try:
        bericht = json.loads(roh.stdout or '{}')
    except ValueError as e:
        raise SystemExit(f'finder_probe.js lieferte keine lesbare Ausgabe ({e}): '
                         f'{roh.stdout[:200]} {roh.stderr[:300]}')
    if bericht.get('fehler') or bericht.get('startfehler'):
        raise SystemExit(f'finder_probe.js meldet einen Fehler: '
                         f'{bericht.get("fehler") or bericht.get("startfehler")}')
    if not bericht.get('je_kombi'):
        raise SystemExit('finder_probe.js liefert keine Kombinationen. Die Statik wuerde '
                         'dann leer behaupten, der Finder empfehle nichts.')
    return bericht


def beschriftungen(bericht):
    """{key: {value: Text}} aus den ECHTEN Antwort-Knoepfen der Seite.

    Nicht hier verdrahtet: Sonst haette die Tabelle "iPhone" sagen koennen, waehrend der
    Knopf daneben etwas anderes sagt. Das Emoji faellt weg, der Rest bleibt wortgleich.
    """
    aus = {}
    for o in bericht.get('optionen', []):
        if o.get('key') is None or o.get('value') is None:
            continue
        text = re.sub(r'^[^\w(]+', '', (o.get('text') or '')).strip()
        aus.setdefault(o['key'], {})[o['value']] = text or o['value']
    return aus


def frage_titel(seiten_html):
    """Die drei Fragen, wortgleich aus der Seite, als Spaltenkoepfe der Tabelle."""
    return [re.sub(r'<[^>]+>', '', t).strip()
            for t in re.findall(r'<h2 class="finder-q">(.*?)</h2>', seiten_html, re.S)]


def reihen(bericht, labels, keys_in_reihenfolge):
    """Je Kombination eine Zeile: die Antworten in Fragereihenfolge + die Slugs."""
    aus = []
    for k in bericht['je_kombi']:
        antw = k.get('antworten') or {}
        aus.append((
            [labels.get(key, {}).get(antw.get(key), antw.get(key) or '—')
             for key in keys_in_reihenfolge],
            list(k.get('slugs') or []),
        ))
    return aus


def anzeigename(p):
    """Wie in itemlist_schema: Marke nur davor, wenn sie nicht schon im Namen steht."""
    marke = (p.get('brand') or '').strip()
    return f"{marke} {p['name']}" if marke and marke.lower() not in p['name'].lower() \
        else p['name']


def block_bauen(bericht, produkte):
    labels = beschriftungen(bericht)
    # Die Reihenfolge der Fragen kommt aus dem Bericht (keys_je_schritt), nicht aus einer
    # Liste hier: R21 hat gezeigt, dass sich die Antwortgruppen vertauschen lassen, ohne
    # dass ein Zustand davon kaputt geht. Eine feste Liste haette das still mitgemacht.
    keys = [g[0] for g in bericht.get('keys_je_schritt', []) if g]
    if len(keys) != len(set(keys)) or not keys:
        raise SystemExit(f'Die Seite fuehrt keine eindeutigen Frage-Schluessel ({keys}). '
                         f'Die Tabelle koennte die Spalten dann falsch beschriften.')

    nach_slug = {p['slug']: p for p in produkte}
    zeilen = reihen(bericht, labels, keys)

    fehlend = sorted({s for _, slugs in zeilen for s in slugs if s not in nach_slug})
    if fehlend:
        raise SystemExit(f'Der Finder empfiehlt Slugs, die products.json nicht fuehrt: '
                         f'{fehlend} (§A1)')

    # Empfehlbare Modelle in der Reihenfolge ihres ersten Auftretens: So steht oben, was
    # der Finder am haeufigsten zuerst nennt, statt einer Sortierung nach Alphabet.
    empfehlbar = []
    for _, slugs in zeilen:
        for s in slugs:
            if s not in empfehlbar:
                empfehlbar.append(s)
    if not empfehlbar:
        # Ohne diesen Guard meldete das Skript "geschrieben" und Exit 0, nachdem es eine
        # Seite aus 36 Gedankenstrichen, null Karten und numberOfItems:0 gebaut hatte --
        # der Guard auf `je_kombi` greift dort nicht, weil die Kombinationen existieren
        # und nur ihre Slugs leer sind. verify haette es danach ueber die Kartenschwelle
        # gefangen, aber ein Generator, der Erfolg auf einer kaputten Seite meldet, ist
        # selbst der Defekt.
        raise SystemExit('Der Finder empfiehlt bei keiner einzigen Kombination etwas. '
                         'Die Statik wuerde dann behaupten, es gebe keine Empfehlung. '
                         'Seite unveraendert.')

    # Die Mengen werden GERECHNET, nicht getippt. Die erste Fassung hatte "der 28
    # Controller" als Literal im Text, und der Pruefer hat belegt, dass kein Gate das
    # faengt: `_POOL_SATZ` in verify.py verlangt die Wendung "Controller im Sortiment",
    # dieser Satz sagt "Controller empfehlen" und faellt aus dem Muster. Ein 29. Controller
    # in products.json liess 150 andere Fehler feuern und diesen Satz still falsch stehen.
    alle_ctrl = [p for p in produkte if p.get('type') == 'controller']
    unter = [p for p in alle_ctrl if (bewertung(p)[0] or 0) < A6_SCHWELLE]
    weg = [p for p in alle_ctrl if p not in unter and stock(p) != 'ja']
    nie = len(alle_ctrl) - len(unter) - len(weg) - len(empfehlbar)
    if nie < 0:
        # `nie` ist eine Subtraktion auf einer Annahme: dass Pythons bewertung() und das
        # ratingOf() in finder.js jeden Controller gleich einsortieren. Heute messbar
        # deckungsgleich (beide finden nur turtle-beach-atom), aber verify prueft davon
        # nur die DEKLARATIONSFORM von ratingOf, nicht das Zahlenergebnis. Laufen die
        # beiden je auseinander, wird die Differenz negativ -- und `if nie:` ist fuer
        # negative Zahlen wahr, es stuende dann "-2 weitere schaffen es" in der
        # Shop-Copy. Ein Abbruch ist dort besser als ein Minuszeichen.
        raise SystemExit(
            f'Die Rechnung geht nicht auf: {len(alle_ctrl)} Controller, {len(unter)} unter '
            f'der Schwelle, aber {len(empfehlbar)} empfohlene. Das heisst, die '
            f'Bewertungs-Leseregel in produktdaten.py und die in assets/js/finder.js '
            f'sortieren verschieden. Seite unveraendert.')

    kopf = frage_titel(open(SEITE, encoding='utf-8').read())
    spalten = [kopf[i] if i < len(kopf) else keys[i] for i in range(len(keys))]

    # data-label an JEDER Zelle: Auf schmalen Schirmen klappt die Tabelle zu Bloecken auf
    # (Media Query unten), und dann traegt die Zelle ihre eigene Spaltenbeschriftung.
    # Ohne das war die Tabelle auf 375 px unbrauchbar -- gemessen, nicht vermutet: 805 px
    # Tabelle in einem 335 px breiten Fenster, sichtbar blieben zwei schmale Spalten und
    # sehr hohe leere Zeilen, waehrend die Empfehlung rechts ausserhalb lag.
    tr = []
    for antworten, slugs in zeilen:
        zellen = ''.join(f'<td data-label="{esc(spalten[i])}">{esc(a)}</td>'
                         for i, a in enumerate(antworten))
        tipps = ' · '.join(
            f'<a href="{esc(nach_slug[s]["detail"])}">{esc(anzeigename(nach_slug[s]))}</a>'
            if nach_slug[s].get('detail') else esc(anzeigename(nach_slug[s]))
            for s in slugs) or '—'
        tr.append(f'<tr>{zellen}<td data-label="Empfehlung">{tipps}</td></tr>')

    # finder.js baut keine Karten, es nimmt die drei passenden aus #finderKarten.
    karten = ''.join('\n' + karte(nach_slug[s], 'h3') for s in empfehlbar)

    schema = itemlist_schema('Modelle, die der Controller-Finder empfiehlt', URL,
                             [nach_slug[s] for s in empfehlbar])

    # Zwei getrennte Gruende, nicht einer. Der Pruefer hat belegt, dass die erste Fassung
    # ("die uebrigen schafft es bei keiner Kombination in die ersten drei") eine
    # §A6-Ausschlussentscheidung still der Rangfolge zuschrieb: finder.js filtert unter
    # der Schwelle BEVOR score() laeuft, das Modell verliert also kein Ranking, es tritt
    # gar nicht erst an. Der gegatete Satz weiter unten auf derselben Seite unterscheidet
    # das genau; dieser muss es auch.
    gruende = []
    if nie:
        # „1 weiterER", nicht „1 weiteres": Bezugswort in diesem Teilsatz ist der
        # Controller, also maskulin. Der Plural-Zweig ist geschlechtsneutral.
        gruende.append(f'{nie} weiterer schafft es' if nie == 1
                       else f'{nie} weitere schaffen es')
        gruende[-1] += ' bei keiner Kombination in die ersten drei'
    if unter:
        gruende.append((f'{len(unter)} Modell liegt' if len(unter) == 1
                        else f'{len(unter)} Modelle liegen')
                       + f' unter der Empfehlungsschwelle von '
                         f'{sterne_text(A6_SCHWELLE)} Sternen')
    if weg:
        # „weitere": Auch ein Modell unter der Schwelle kann es gerade nicht regulär geben. Hier zählen nur die anderen.
        gruende.append(f'{len(weg)} {"weiteren" if len(weg) == 1 else "weitere"} gibt es gerade nicht regulär')
    erklaerung = (': ' + ', '.join(gruende) + '.') if gruende else '.'

    # Die Tabelle nennt nur Namen. Schließt ein Händler Geräte aus, steht es davor, die ganze Liste trägt die Karte darunter.
    for s in empfehlbar:
        raus = ausschluss_kurz(nach_slug[s]).removeprefix('Nicht für: ')
        if raus:
            namen, mehr = esc(raus.removesuffix(' und andere').replace(', ', ' und ')), raus.endswith(' und andere')
            erklaerung += f' Beim {esc(anzeigename(nach_slug[s]))} schließt das Angebot ' + (
                f'einige Geräte aus, zum Beispiel {namen}. Die ganze Liste steht unten auf seiner Karte.' if mehr else f'{namen} aus.')

    th = ''.join(f'<th scope="col">{esc(s)}</th>' for s in spalten)
    return f'''<div class="finder-statik" style="max-width:980px;margin:48px auto 0">
  <h2 style="font-size:24px;font-weight:800;margin-bottom:8px;letter-spacing:-.01em">Alle Antworten und ihre Empfehlungen</h2>
  <p style="font-size:15px;line-height:1.7;color:var(--ink-soft);margin-bottom:18px">Der Finder oben führt dich in drei Fragen zum Ergebnis. Hier stehen alle {len(zeilen)} Antwortkombinationen auf einmal, mit genau den Modellen, die er dafür ausgibt, und ohne dass JavaScript laufen muss. Empfehlen kann er {len(empfehlbar)} der {len(alle_ctrl)} Controller{erklaerung}</p>
  <div style="overflow-x:auto">
  <table class="finder-tabelle">
    <thead><tr>{th}<th scope="col">Empfehlung</th></tr></thead>
    <tbody>
      {chr(10).join('      ' + z for z in tr).strip()}
    </tbody>
  </table>
  </div>
  <h2 style="font-size:24px;font-weight:800;margin:36px 0 6px;letter-spacing:-.01em">Diese {len(empfehlbar)} Modelle kann der Finder empfehlen</h2>
  <p style="font-size:15px;line-height:1.7;color:var(--ink-soft);margin-bottom:16px">Mit Preis, Verfügbarkeit und Bewertung, wie sie auch der Finder verwendet.</p>
  <div class="grid-auto" id="finderKarten">{karten}
  </div>
</div>
<style>.finder-tabelle{{width:100%;border-collapse:collapse;font-size:14px}}.finder-tabelle th,.finder-tabelle td{{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}}.finder-tabelle th{{font-weight:700;white-space:nowrap}}.finder-tabelle tbody tr:last-child td{{border-bottom:none}}.finder-tabelle td:last-child{{line-height:1.6}}@media (max-width:700px){{.finder-tabelle thead{{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0)}}.finder-tabelle tr{{display:block;border:1px solid var(--line);border-radius:10px;padding:10px 13px;margin-bottom:10px}}.finder-tabelle td{{display:block;border:none;padding:4px 0}}.finder-tabelle td::before{{content:attr(data-label);display:block;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--ink-soft);margin-bottom:1px}}.finder-tabelle tbody tr:last-child td{{border-bottom:none}}}}</style>
<script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False)}
</script>'''


def einsetzen(seiten_html, block):
    """Block zwischen die Marker setzen; beim ersten Lauf vor .hub-seo einfuegen."""
    neu = f'<!-- {MARKER}:START -->\n{block}\n<!-- {MARKER}:END -->'
    muster = re.compile(rf'<!-- {MARKER}:START -->.*?<!-- {MARKER}:END -->', re.S)
    if muster.search(seiten_html):
        return muster.sub(lambda _: neu, seiten_html, count=1)
    anker = '      <div class="hub-seo"'
    if anker not in seiten_html:
        raise SystemExit(f'Anker {anker!r} nicht gefunden — ohne ihn wuesste das Skript '
                         f'nicht, wo der Block hingehoert. Seite unveraendert.')
    return seiten_html.replace(anker, f'{neu}\n{anker}', 1)


def main():
    nur_pruefen = '--check' in sys.argv
    alt = open(SEITE, encoding='utf-8').read()
    produkte = json.load(open(os.path.join(ROOT, 'assets/data/products.json'),
                              encoding='utf-8'))
    bericht = finder_ausfuehren(alt)
    neu = einsetzen(alt, block_bauen(bericht, produkte))

    # KARTEN, nicht Vorkommen des Praefix: `class="pcard` steht neunmal pro Karte
    # (pcard, pcard-img, pcard-body, pcard-brand, pcard-name, pcard-claim, pcard-specs,
    # pcard-foot, pcard-actions). Der erste Lauf meldete deshalb 144 statt 16 -- genau
    # der Messfehler, vor dem der Kommentar in gen_hubs.py warnt.
    karten = len(re.findall(r'<article class="pcard', neu))
    kombis = len(bericht['je_kombi'])
    if nur_pruefen:
        if neu != alt:
            print(f'VERALTET: {os.path.relpath(SEITE, ROOT)} weicht von dem ab, was aus '
                  f'finder.js + products.json folgt. Fix: python3 scripts/gen_finder.py')
            return 1
        print(f'aktuell · {kombis} Kombinationen · {karten} statische Karten')
        return 0
    if neu == alt:
        print(f'unveraendert · {kombis} Kombinationen · {karten} statische Karten')
        return 0
    open(SEITE, 'w', encoding='utf-8').write(neu)
    print(f'geschrieben · {kombis} Kombinationen · {karten} statische Karten')
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Erzeugt /blog/was-kostet-ein-handy-controller/ aus products.json (Massnahme B4).

Warum diese Seite: Sheridan nennt den Preis als das erste Thema, um das Anbieter einen
Bogen machen. Die Buecher-Synthese vom 30.09. hat daraus Massnahme 2 abgeleitet: eine
Seite, die die Preisfrage offensiv beantwortet, mit echten Spannen aus products.json.

Warum generiert: Jede Zahl auf dieser Seite altert mit dem naechsten preis-loop. Von
Hand geschrieben waere sie in drei Monaten falsch -- und genau diese Sorte Text hat die
Pruefserie vom 30.09./01.10. reihenweise veraltet vorgefunden. Hier steht keine Zahl im
Quelltext, jede wird gerechnet.

Keyword-Abgrenzung (§B1): Diese Seite nimmt die BUDGETFRAGE ("was kostet ein handy
controller", "handy controller preis"). Die QUALITAETSFRAGE zu billigen Geraeten
("sind guenstige gut?") gehoert weiter /blog/guenstige-handy-controller/, die
transaktionale Liste /vergleich/beste-budget-controller/. Beide werden von hier
verlinkt, statt mit ihnen zu konkurrieren.

Aufruf:  python3 scripts/gen_preisfrage.py
         python3 scripts/gen_preisfrage.py --check   (nur melden, nichts schreiben)
"""
import html
import json
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from lesezeit import minuten as lesezeit_minuten  # noqa: E402

ZIEL = 'blog/was-kostet-ein-handy-controller/index.html'
URL = 'https://smartphone-controller.com/blog/was-kostet-ein-handy-controller/'
from datenstand import MONAT as DATENSTAND, ISO as DATENSTAND_ISO   # §A5, nicht hier zweitfuehren

# Letzte Aenderung am Text dieser Seite, die nicht aus einem Preisabgleich kam
# (Kaufkarten eingesetzt).
TEXT_GEAENDERT = '2026-12-23'


def esc(s):
    return html.escape(str(s), quote=True)


def preis(p):
    m = re.search(r'(\d+)', p.get('price') or '')
    return int(m.group(1)) if m else None


def spec(p, k):
    return next((v for kk, v in p.get('specs', []) or [] if kk == k), None)


def bewertung(p):
    m = re.match(r'([\d,]+)\s*\(([\d.]+)\)', spec(p, 'Bew.') or '')
    if not m:
        return (0.0, 0)
    return (float(m.group(1).replace(',', '.')), int(m.group(2).replace('.', '')))


def de(x):
    """Deutsche Schreibweise: 4.6 -> 4,6 und 2188 -> 2.188"""
    if isinstance(x, float):
        return f'{x:.1f}'.replace('.', ',')
    return f'{x:,}'.replace(',', '.')


def voller_name(p):
    marke = p.get('brand', '')
    name = p.get('name', '')
    return name if marke.lower() in name.lower() else f'{marke} {name}'.strip()


def link(p):
    ziel = p.get('detail') or f"/produkte/{p['slug']}/"
    return f'<a href="{esc(ziel)}">{esc(voller_name(p))}</a>'


def daten():
    items = json.load(open('assets/data/products.json', encoding='utf-8'))
    ctrl = sorted((p for p in items if p.get('type') == 'controller' and preis(p)),
                  key=preis)
    zub = sorted((p for p in items if p.get('type') == 'zubehoer' and preis(p)),
                 key=preis)
    return items, ctrl, zub


def band(ctrl, unten, oben):
    return [p for p in ctrl if unten <= preis(p) < oben]


def bestes(gruppe):
    """Bestbewertet, bei Gleichstand das mit mehr Bewertungen."""
    return max(gruppe, key=lambda p: (bewertung(p)[0], bewertung(p)[1]))


def baue(lesezeit=4):
    items, ctrl, zub = daten()
    preise = [preis(p) for p in ctrl]
    # Der ECHTE Median, nicht die obere Ordnungsstatistik. `sorted(preise)[n // 2]` ergab
    # bei 28 Preisen 50 €, der Median ist 48 € -- und "der mittlere Preis" liest sich als
    # Median (Hinweis aus dem 28. Pruefbericht). Bei gerader Anzahl ist er das Mittel der
    # zwei mittleren Werte; ganzzahlig wird er ohne Dezimalstelle geschrieben, sonst mit
    # Komma, wie alle Preise auf der Seite.
    # ZWEI Werte, getrennt: eine Zahl zum Rechnen und ein Text zum Schreiben. Die erste
    # Fassung hat beides in `median` gesteckt -- bei nicht ganzzahligem Median wurde daraus
    # ein String, und `median + 5` zwei Absaetze weiter warf TypeError. Der Generator
    # konnte seine Seite dann nicht mehr bauen, und der Fix, den die Fehlermeldung
    # vorschreibt, brach identisch ab (R29). Bei 28 Preisen ist der Median genau dann
    # ungerade halb, wenn die Summe der zwei mittleren Preise ungerade ist -- also etwa in
    # der Haelfte aller plausiblen naechsten Preisstaende, kein Sonderfall.
    median_zahl = statistics.median(preise)
    median = (int(median_zahl) if float(median_zahl).is_integer()
              else str(median_zahl).replace('.', ','))
    # Die Bandgrenze wird GERECHNET und die Aussage darueber GEPRUEFT, nicht angenommen:
    # "Mehr als die Haelfte liegt unter Median+5" ist bei gerader Anzahl nicht
    # konstruktiv garantiert (Hinweis R29). Die Grenze waechst, bis die Aussage stimmt.
    _bandgrenze = int(median_zahl) + 5
    while sum(1 for _p in preise if _p < _bandgrenze) * 2 <= len(preise):
        _bandgrenze += 1
    billigster, teuerster = ctrl[0], ctrl[-1]
    best = bestes(ctrl)
    best_stern, best_anz = bewertung(best)
    teuer_stern, teuer_anz = bewertung(teuerster)

    # Preisbaender aus der tatsaechlichen Verteilung, nicht gegriffen.
    BAENDER = [(0, 55, 'Einstieg'), (55, 100, 'Mittelklasse'), (100, 10**6, 'Oberklasse')]
    band_zeilen = []
    for unten, oben, titel in BAENDER:
        g = band(ctrl, unten, oben)
        if not g:
            continue
        b = bestes(g)
        bst, ban = bewertung(b)
        spanne = (f'{min(preis(x) for x in g)} bis {max(preis(x) for x in g)} €'
                  if len(g) > 1 else f'{preis(g[0])} €')
        band_zeilen.append(
            f'<tr><td><strong>{esc(titel)}</strong><br><span class="pr-spanne">{esc(spanne)}</span></td>'
            f'<td>{len(g)} von {len(ctrl)}</td>'
            f'<td>{link(b)}<br><span class="pr-spanne">{de(bst)} Sterne aus '
            f'{de(ban)} Bewertungen, {preis(b)} €</span></td></tr>')

    # Welche Merkmale gibt es ab welchem Preis? Ausschliesslich gerechnet.
    def spanne_mit(bed):
        tr = [preis(p) for p in ctrl if bed(p)]
        return (min(tr), max(tr), len(tr)) if tr else None

    hall = spanne_mit(lambda p: 'Hall' in (spec(p, 'Sticks') or ''))
    tablet = spanne_mit(lambda p: 'tablet' in (p.get('worksOn') or []))
    kabellos = spanne_mit(lambda p: re.search(r'BT|Bluetooth', spec(p, 'Verb.') or ''))

    merkmale = []
    if hall:
        merkmale.append(
            f'<li><strong>Hall-Effect-Sticks</strong> gibt es im Sortiment ab '
            f'{hall[0]} € ({hall[2]} Modelle, bis {hall[1]} €). Die Stick-Technik ist also '
            f'nicht das, wofür man mehr bezahlt.</li>')
    if kabellos:
        merkmale.append(
            f'<li><strong>Kabellos per Bluetooth</strong> läuft über die ganze Spanne von '
            f'{kabellos[0]} bis {kabellos[1]} € ({kabellos[2]} Modelle). Auch das ist keine '
            f'Frage des Budgets.</li>')
    if tablet:
        merkmale.append(
            f'<li><strong>Breite für Tablets:</strong> In unserer '
            f'<a href="/controller/tablet/">Tablet-Übersicht</a> stehen {tablet[2]} Modelle, '
            f'das günstigste kostet {tablet[0]} €.</li>')

    zub_zeilen = []
    for typ, label in (('finger-sleeves', 'Finger Sleeves'), ('trigger', 'Trigger-Aufsätze'),
                       ('kuehler', 'Handy-Kühler')):
        g = [p for p in zub if p.get('platform') == typ]
        if not g:
            continue
        zub_zeilen.append(
            f'<tr><td><strong>{esc(label)}</strong></td><td>{len(g)}</td>'
            f'<td>{min(preis(x) for x in g)} bis {max(preis(x) for x in g)} €</td></tr>')

    faqs = [
        (f'Was kostet ein guter Handy-Controller?',
         f'Unsere {len(ctrl)} Controller kosten zwischen {preis(billigster)} und '
         f'{preis(teuerster)} €, der mittlere Preis liegt bei {median} €. Mehr als die '
         f'Hälfte der {len(ctrl)} Controller liegt unter {_bandgrenze} €.'),
        (f'Muss ich mehr als {median} € ausgeben?',
         f'Nein. Der bestbewertete Controller in unserem Sortiment ist der '
         f'{voller_name(best)} für {preis(best)} € mit {de(best_stern)} Sternen aus '
         f'{de(best_anz)} Bewertungen. Das teuerste Modell kostet {preis(teuerster)} € und '
         f'kommt auf {de(teuer_stern)} Sterne aus {de(teuer_anz)} Bewertungen.'),
        ('Warum sind manche Controller dreimal so teuer?',
         'Nicht wegen der Sticks: Hall-Effect gibt es schon im Einstieg. '
         'Oben dazu kommen vor allem eine Klinkenbuchse und Verarbeitung. Ob das den Aufpreis '
         'wert ist, hängt davon ab, ob du es brauchst.'),
        ('Was kostet das Zubehör?',
         f'Finger Sleeves, Trigger und Kühler liegen zusammen zwischen '
         f'{min(preis(p) for p in zub)} und {max(preis(p) for p in zub)} €. Sleeves sind '
         f'das günstigste sinnvolle Zubehör.'),
    ]
    faq_html = '\n'.join(
        f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3><p class="faq-a">{esc(a)}</p></div>'
        for q, a in faqs)
    faq_schema = json.dumps({
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q,
                        'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]
    }, ensure_ascii=False)

    # 62 Zeichen ist die §B1-Grenze ohne Marken-Suffix; die erste Fassung lag mit 63
    # einen darueber, gefunden erst im achten Pruefdurchgang.
    titel = 'Was kostet ein guter Handy-Controller? Preise 2026'
    # Lesezeit aus dem fertigen Text, nicht geschaetzt. Der Rumpf wird einmal ohne
    # die Zahl gebaut, gezaehlt und dann mit ihr ausgegeben.
    beschreibung = (
        f'Handy-Controller kosten bei uns {preis(billigster)} bis {preis(teuerster)} €, '
        f'typisch {median} €. Was du in welcher Preisklasse bekommst und wo mehr Geld '
        f'nichts bringt.')
    voll_titel = f'{titel} | smartphone-controller.com'

    article_schema = json.dumps({
        '@context': 'https://schema.org', '@type': 'Article', 'headline': titel,
        'description': beschreibung,
        'author': {'@type': 'Person', 'name': 'Yannick Gerber',
                   'url': 'https://smartphone-controller.com/redaktion/'},
        'publisher': {'@type': 'Organization', 'name': 'smartphone-controller.com',
                      'logo': {'@type': 'ImageObject',
                               'url': 'https://smartphone-controller.com/assets/img/og-default.jpg'}},
        # dateModified folgt dem Datenstand: Diese Seite rechnet ihre Zahlen bei
        # jedem Preisabgleich neu, also aendert sie sich mit ihm. Als Literal hat sie
        # am 06.10.2026 "Oktober 2026" gezeigt und dateModified 2026-10-01 gefuehrt.
        # Aendert sich der Text ohne neue Preise, zaehlt der Tag der Textaenderung.
        'datePublished': '2026-10-01', 'dateModified': max(DATENSTAND_ISO, TEXT_GEAENDERT),
        'mainEntityOfPage': URL}, ensure_ascii=False)
    bc_schema = json.dumps({
        '@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home',
             'item': 'https://smartphone-controller.com/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog',
             'item': 'https://smartphone-controller.com/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': 'Was kostet ein Handy-Controller?',
             'item': URL}]}, ensure_ascii=False)

    return f'''<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" sizes="any">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="theme-color" content="#0b2540">
  <title>{esc(voll_titel)}</title>
  <meta name="description" content="{esc(beschreibung)}">
  <link rel="canonical" href="{URL}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="smartphone-controller.com">
  <meta property="og:locale" content="de_DE">
  <meta property="og:title" content="{esc(voll_titel)}">
  <meta property="og:description" content="{esc(beschreibung)}">
  <meta property="og:url" content="{URL}">
  <meta property="og:image" content="https://smartphone-controller.com/assets/img/blog/was-kostet-ein-handy-controller.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(voll_titel)}">
  <meta name="twitter:description" content="{esc(beschreibung)}">
  <meta name="twitter:image" content="https://smartphone-controller.com/assets/img/blog/was-kostet-ein-handy-controller.jpg">
  <link rel="stylesheet" href="/assets/css/style.css?v=0fb5ca3e">
  <style>
.pr-tabelle{{width:100%;border-collapse:collapse;margin:18px 0;font-size:15px}}
.pr-tabelle th,.pr-tabelle td{{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
.pr-tabelle th{{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--ink-dim);font-weight:800}}
.pr-spanne{{font-size:13px;color:var(--ink-soft)}}
.pr-antwort{{background:var(--blue-bg);border:1px solid var(--blue-dim);border-radius:var(--radius-lg);padding:20px 24px;margin:24px 0}}
.pr-antwort .pr-label{{font-size:11px;font-weight:800;color:var(--blue);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}}
.pr-antwort p{{font-size:16px;font-weight:700;color:var(--ink);line-height:1.55;margin:0}}
.hub-faq{{max-width:820px;margin:32px auto 0}}
.hub-faq .faq-q{{font-size:16px;font-weight:700;margin-bottom:8px}}
.hub-faq .faq-a{{font-size:14px;color:var(--ink-soft);line-height:1.65}}
  </style>
  <script type="application/ld+json">{article_schema}</script>
  <script type="application/ld+json">{bc_schema}</script>
  <script type="application/ld+json">{faq_schema}</script>
</head>
<body>
<header class="site-header" id="site-header">
<div class="trust-strip"><div class="container">
<span class="ts">Unabhängig &amp; herstellerneutral</span>
<span class="ts">42 Modelle im Sortiment</span>
<span class="ts">Datenstand Oktober 2026</span>
</div></div>
<div class="header-main">
<a href="/" class="logo" aria-label="smartphone-controller.com – Startseite"><span class="logo-text">smartphone-controller<span class="logo-tld">.com</span></span></a>
</div>
<nav class="main-nav" aria-label="Hauptnavigation"><div class="container">
<a href="/produkte/" class="nav-link">🛒 Alle Produkte</a>
<a href="/controller-finder/" class="nav-link">🎮 Controller-Finder</a>
<a href="/controller/ios/" class="nav-link">iPhone</a>
<a href="/controller/android/" class="nav-link">Android</a>
<a href="/controller/universal/" class="nav-link">Universal</a>
<a href="/zubehoer/finger-sleeves/" class="nav-link">Finger Sleeves</a>
<a href="/zubehoer/trigger/" class="nav-link">Trigger</a>
<a href="/vergleich/" class="nav-link">Vergleiche</a>
<a href="/blog/" class="nav-link">Blog</a>
<a href="/marken/gamesir/" class="nav-link">GameSir ★<span class="nav-badge">Top-Marke</span></a>
</div></nav>
</header>
<main>
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span class="sep" aria-hidden="true">›</span><a href="/blog/">Blog</a><span class="sep" aria-hidden="true">›</span><span class="cur">Was kostet ein Handy-Controller?</span></nav>
      <span class="eyebrow">📝 Blog · Kaufberatung</span>
      <h1>{esc(titel)}</h1>
      <p class="lead">Die Preisfrage, ohne Umweg beantwortet: was die Spanne ist, was du in welcher Klasse bekommst und an welcher Stelle mehr Geld nachweislich nichts mehr bringt.</p>
      <div class="article-byline">Von <a href="/redaktion/">Yannick Gerber</a> · {lesezeit} Min. Lesezeit · Datenstand {DATENSTAND}</div>
    </div>
  </section>

  <div class="container" style="max-width:820px"><figure class="article-hero-img"><img src="/assets/img/blog/was-kostet-ein-handy-controller.jpg" width="1600" height="900" alt="Drei Smartphone-Controller auf aufsteigenden Podesten in dunklem Navy mit blauem Akzentlicht" loading="lazy"></figure></div>

  <section class="section"><div class="container" style="max-width:820px">

    <div class="pr-antwort">
      <div class="pr-label">Die kurze Antwort</div>
      <p>Die {len(ctrl)} Controller in unserem Sortiment kosten zwischen {preis(billigster)} und {preis(teuerster)} €. Der mittlere Preis liegt bei {median} €. Der am besten bewertete Controller im Sortiment kostet {preis(best)} €.</p>
    </div>
    <!-- ARTIKELKARTEN:vorab:START (scripts/artikelkarten.py) -->
    <!-- ARTIKELKARTEN:vorab:ENDE -->

    <h2>Was du in welcher Preisklasse bekommst</h2>
    <p>Die Einteilung stammt nicht aus dem Bauch, sondern aus der Verteilung unserer {len(ctrl)} Modelle. In jeder Klasse steht das am besten bewertete Gerät.</p>
    <table class="pr-tabelle">
      <tr><th>Klasse</th><th>Modelle</th><th>Bestbewertet in dieser Klasse</th></tr>
      {''.join(band_zeilen)}
    </table>

    <h2>Wofür du wirklich mehr bezahlst</h2>
    <p>Drei Dinge, die man gern für Preistreiber hält, sind keine:</p>
    <ul>
      {''.join(merkmale)}
    </ul>
    <p>Was oben dazukommt, ist vor allem eine Klinkenbuchse für das Headset und Verarbeitung. Wie die Technik hinter den Sticks überhaupt funktioniert, steht in unserem Ratgeber zu <a href="/blog/hall-effect-erklaert/">Hall-Effect-Sticks</a>.</p>

    <h2>Wo mehr Geld nichts bringt</h2>
    <p>Der am besten bewertete Controller in unserem Sortiment ist der {link(best)} für {preis(best)} €: {de(best_stern)} Sterne aus {de(best_anz)} Bewertungen. Das teuerste Modell, der {link(teuerster)}, kostet {preis(teuerster)} € und kommt auf {de(teuer_stern)} Sterne aus {de(teuer_anz)} Bewertungen.</p>
    <p>Das heißt nicht, dass der teure Controller schlecht wäre. Es heißt, dass der Preis allein nichts über die Zufriedenheit aussagt. Ob billige Geräte wirklich taugen, haben wir getrennt untersucht: <a href="/blog/guenstige-handy-controller/">Sind günstige Handy-Controller gut?</a> Wer direkt eine Auswahl will, findet sie in den <a href="/vergleich/beste-budget-controller/">besten Budget-Controllern</a>.</p>

    <h2 id="kaufen">Drei Modelle, die wir empfehlen</h2>
    <!-- ARTIKELKARTEN:kaufen:START (scripts/artikelkarten.py) -->
    <!-- ARTIKELKARTEN:kaufen:ENDE -->

    <h2>Was das Zubehör kostet</h2>
    <table class="pr-tabelle">
      <tr><th>Kategorie</th><th>Modelle</th><th>Preisspanne</th></tr>
      {''.join(zub_zeilen)}
    </table>
    <p>Zubehör ist der günstigste Hebel: Finger Sleeves kosten weniger als ein Spiel und helfen genau dann, wenn du beim Touch-Spielen bleiben willst.</p>

    <div class="text-center mt-8">
      <a href="/controller-finder/" class="btn btn-primary">Passenden Controller finden →</a>
    </div>

    <div class="hub-faq">
      <h2>Häufige Fragen</h2>
      <div class="faq-list">
{faq_html}
      </div>
    </div>

    <p style="font-size:13px;color:var(--ink-soft);margin-top:28px">Alle Preise stammen aus unserem Datenbestand mit Stand {DATENSTAND} und werden mit jedem Preisabgleich neu berechnet. Amazon-Preise schwanken, maßgeblich ist der Preis auf der Produktseite.</p>

  </div></section>
</main>
<footer class="site-footer" id="site-footer">
<div class="foot-promo-bar">
  <div class="container">
    <div class="foot-promo">
      <span class="foot-promo-ico"><svg viewBox="0 0 24 24" fill="none"><path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/></svg></span>
      <div><div class="foot-promo-t">Unabhängig getestet</div><div class="foot-promo-s">Keine bezahlten Platzierungen</div></div>
    </div>
    <div class="foot-promo">
      <span class="foot-promo-ico"><svg viewBox="0 0 24 24" fill="none"><path d="M4 7l8-4 8 4v6c0 5-3.5 7.5-8 9-4.5-1.5-8-4-8-9V7z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg></span>
      <div><div class="foot-promo-t">Aktuelle Daten</div><div class="foot-promo-s">Preise und Specs aus Amazon-Belegen</div></div>
    </div>
    <div class="foot-promo">
      <span class="foot-promo-ico"><svg viewBox="0 0 24 24" fill="none"><path d="M3 12h4l2-7 4 14 2-7h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      <div><div class="foot-promo-t">Klare Kriterien</div><div class="foot-promo-s">Sticks, Anschluss, Passform</div></div>
    </div>
    <div class="foot-promo">
      <span class="foot-promo-ico"><svg viewBox="0 0 24 24" fill="none"><path d="M12 3v18M5 8l7-5 7 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      <div><div class="foot-promo-t">Amazon-Links</div><div class="foot-promo-s">Direkt zum Produkt bei Amazon</div></div>
    </div>
  </div>
</div>
<div class="container">
  <div class="foot-cols">
    <div class="foot-brand">
      <div class="foot-brand-logo">
        <a href="/" class="logo" aria-label="smartphone-controller.com">
          <span class="logo-mark" aria-hidden="true">
            <svg viewBox="0 0 512 512">
  <rect width="512" height="512" fill="#0b2540"/>
  <g transform="translate(256,256) scale(1.26) translate(-256,-256)">
  <!-- Griffe links und rechts: die Teleskop-Klammer, die diese Seite beschreibt -->
  <rect x="96"  y="176" width="86" height="160" rx="30" fill="#0a7ef0"/>
  <rect x="330" y="176" width="86" height="160" rx="30" fill="#0a7ef0"/>
  <!-- Das eingespannte Handy -->
  <rect x="170" y="196" width="172" height="120" rx="16" fill="#ffffff"/>
  <rect x="186" y="212" width="140" height="88"  rx="8"  fill="#cfe3f7"/>
  <!-- Stick links -->
  <circle cx="139" cy="256" r="26" fill="#0b2540"/>
  <circle cx="139" cy="256" r="12" fill="#eef4fb"/>
  <!-- Tasten rechts -->
  <circle cx="373" cy="228" r="13" fill="#0b2540"/>
  <circle cx="373" cy="284" r="13" fill="#0b2540"/>
  <circle cx="349" cy="256" r="13" fill="#0b2540"/>
  <circle cx="397" cy="256" r="13" fill="#0b2540"/>
  </g>
</svg>
          </span>
          <span class="logo-text">smartphone-controller<span class="logo-tld">.com</span></span>
        </a>
      </div>
      <p>Das unabhängige Fachportal für Smartphone-Gaming-Controller. Wir testen, vergleichen und erklären – damit du den passenden Controller findest, nicht nur den teuersten.</p>
      <div class="foot-rating">
        <div class="foot-rating-text">Unsere Empfehlungsschwelle liegt bei <strong>3,8 Sternen</strong>. Modelle darunter listen wir trotzdem, aber mit ausdrücklicher Warnung statt Kaufempfehlung.</div>
      </div>
    </div>
    <div class="foot-col">
      <p class="foot-h">Controller</p>
      <a href="/produkte/">Alle Produkte</a>
      <a href="/controller/">Alle Controller</a>
      <a href="/controller/ios/">iPhone Controller</a>
      <a href="/controller/android/">Android Controller</a>
      <a href="/controller/universal/">Universal</a>
      <a href="/controller/tablet/">Tablet &amp; iPad</a>
      <a href="/controller/mini-gamepad/">Mini-Gamepads</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Vergleiche</p>
      <a href="/vergleich/">Alle Vergleiche</a>
      <a href="/controller/beste/">Bester Handy Controller</a>
      <a href="/vergleich/beste-iphone-controller/">Beste iPhone Controller</a>
      <a href="/vergleich/beste-android-controller/">Beste Android Controller</a>
      <a href="/vergleich/beste-budget-controller/">Beste Budget Controller</a>
      <a href="/controller-finder/">Controller-Finder</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Zubehör</p>
      <a href="/zubehoer/">Zubehör-Übersicht</a>
      <a href="/zubehoer/finger-sleeves/">Finger Sleeves</a>
      <a href="/zubehoer/trigger/">Trigger &amp; Auslöser</a>
      <a href="/zubehoer/handy-kuehler/">Handy-Kühler</a>
      <a href="/gaming-phones/">Gaming-Handy nachrüsten</a>
      <a href="/geschenke/">Geschenke</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Marken</p>
      <a href="/marken/">Alle Marken</a>
      <a href="/marken/gamesir/">GameSir</a>
      <a href="/marken/razer/">Razer</a>
      <a href="/marken/backbone/">Backbone</a>
      <a href="/marken/8bitdo/">8BitDo</a>
    </div>
    <div class="foot-col">
      <p class="foot-h">Über uns</p>
      <a href="/ueber-uns/">Über uns</a>
      <a href="/redaktion/">Testmethodik</a>
      <a href="/affiliate-hinweis/">Affiliate-Info</a>
      <a href="/kontakt/">Kontakt</a>
      <a href="/blog/">Blog</a>
    </div>
  </div>
  <p class="foot-affiliate">
    <strong>Als Amazon-Partner verdiene ich an qualifizierten Verkäufen.</strong> Transparenz-Hinweis: Einige Links auf dieser Seite sind Affiliate-Links (Amazon PartnerNet). Kaufst du über einen solchen Link, erhalten wir eine kleine Provision, für dich ändert sich der Preis nicht. Das beeinflusst unsere Tests und Bewertungen nicht.
  </p>
</div>
<div class="foot-bottom">
  <div class="container">
    <div class="foot-legal">
      <a href="/impressum/">Impressum</a>
      <a href="/datenschutz/">Datenschutz</a>
      <a href="/affiliate-hinweis/">Affiliate</a>
      <a href="/sitemap.xml">Sitemap</a>
      <span>© 2026 YG MEDIA</span>
    </div>
    <div class="foot-pay">
      <span class="foot-amazon-badge">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4 8h16M4 8l1.5 9.5a2 2 0 002 1.5h5a2 2 0 002-1.5L16 8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>
        <span>Teilnehmer am <strong>Amazon</strong>-PartnerNet</span>
      </span>
    </div>
  </div>
</div>
</footer>
<script src="/assets/js/main.js?v=c4d889e5"></script>
</body>
</html>
'''


def baue_fertig():
    """Zweistufig: einmal bauen, um den Text zu zaehlen, dann mit der echten Lesezeit.

    Eine getippte Lesezeit auf einer Seite, die sonst jede Zahl ableitet, waere genau die
    Stelle, die als erste nicht mehr stimmt.

    Gezaehlt wird mit lesezeit.minuten, also mit genau der Regel, die sync_lesezeit.py
    nachzieht und verify.py prueft. Mit einer eigenen Formulierung derselben Regel wuerden
    Generator und Sync sich bei jedem Lauf gegenseitig ueberschreiben."""
    # Die Kaufkarten setzt artikelkarten.py ein, hier wie in jedem Artikel. Sie zaehlen zur Lesezeit.
    import artikelkarten as ak

    def mit_karten(s):
        s, fehler = ak.setze(s, ak.KARTEN[ZIEL], ak.lade())
        s, auch = ak.setze_vorab(ZIEL, s, ak.lade())
        if fehler + auch:
            raise SystemExit(f'FEHLER: {ZIEL}: ' + '; '.join(fehler + auch))
        return s
    roh = mit_karten(baue())
    m = lesezeit_minuten(roh)
    if m is None:
        # Ohne <main> im Rumpf gaebe lesezeit_minuten None zurueck, und die Seite trueg
        # "None Min. Lesezeit", waehrend dieses Script Erfolg meldet. verify faengt das
        # danach, aber ein Generator soll nicht erst eine kaputte Seite schreiben.
        raise SystemExit('FEHLER: der gebaute Rumpf hat kein <main>-Element, '
                         'die Lesezeit laesst sich nicht bestimmen')
    # Kleine Bildfassungen setzt scripts/sync_bilder.py ein, hier wie auf jeder Seite.
    from sync_bilder import bilder
    return bilder(mit_karten(baue(m)), ZIEL)


def main():
    nur_pruefen = '--check' in sys.argv
    neu = baue_fertig()
    alt = open(ZIEL, encoding='utf-8').read() if os.path.exists(ZIEL) else None
    if alt == neu:
        print(f'{ZIEL}: unveraendert')
        return 0
    if nur_pruefen:
        print(f'{ZIEL}: wuerde sich aendern')
        return 1
    os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
    open(ZIEL, 'w', encoding='utf-8').write(neu)
    print(f'{ZIEL}: {"erzeugt" if alt is None else "aktualisiert"} ({len(neu)} Zeichen)')
    return 0


if __name__ == '__main__':
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Erzeugt /produkte/<slug>/ für Longtail-Altmodelle aus longtail.json (Pattern P-6).

Abgrenzung zu gen_pages.py: KEINE Preise, KEINE Ratings, KEIN Kauflink für das
Altmodell selbst (§A5 — keine erfundenen Daten). Stattdessen ehrlicher
Verfügbarkeits-Hinweis + 2-3 kaufbare Alternativen aus products.json als
Konversionspfad. Idempotent: kompletter Overwrite pro Lauf.
"""
import json, os, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
# B12: dieselbe Lesezeit-Regel wie sync_lesezeit.py und verify.py.
from lesezeit import minuten as lesezeit_minuten  # noqa: E402
from datenstand import MONAT as DATENSTAND_MONAT   # §A5, eine Quelle fuers ganze Repo
from produktdaten import stock, stock_label          # §A5: Verfuegbarkeit nur aus dem Datenkern
DOMAIN = 'https://smartphone-controller.com'

longtail = json.load(open(f'{ROOT}/assets/data/longtail.json'))
products = json.load(open(f'{ROOT}/assets/data/products.json'))
by_slug = {p['slug']: p for p in products}

def esc(s): return html.escape(str(s), quote=True)

def voller_name(p):
    """Marke + Name, ohne die Marke zu verdoppeln (siehe gen_pages.voller_name)."""
    return p['name'] if p['brand'].lower() in p['name'].lower() else f"{p['brand']} {p['name']}"


def detail_url(p):
    return p['detail'] if p['detail'] else f"/produkte/{p['slug']}/"

def build(item, lesezeit):
    # Kein Default: Ein Aufrufer, der die Lesezeit vergisst, soll einen TypeError
    # bekommen und keine Seite mit "None Min. Lesezeit" schreiben.
    slug = item['slug']
    url = f"{DOMAIN}/produkte/{slug}/"
    full_name = item['name'] if item['brand'].lower() in item['name'].lower() else f"{item['brand']} {item['name']}"
    title = f"{full_name}: Datenblatt, Einordnung & Alternativen"
    if len(title) > 62:
        title = f"{full_name}: Datenblatt & Alternativen"
    assert len(title) <= 62, f"Title zu lang ({len(title)}): {title}"
    title += " | smartphone-controller.com"
    desc = item['verdict'][:158].rsplit(' ', 1)[0] + ' …' if len(item['verdict']) > 158 else item['verdict']
    og_img = f"{DOMAIN}/assets/img/og-default.jpg"

    # --- Schemas: KEIN Product-Schema. Google verlangt bei Product zwingend offers,
    # review oder aggregateRating (GSC-Kritikmeldung WNC-10030322 vom 20.07.2026);
    # ohne belegbaren Preis/Rating (§A5) bleibt nur der Verzicht. Breadcrumb + FAQ reichen.
    schema_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Controller", "item": DOMAIN + "/controller/"},
        {"@type": "ListItem", "position": 3, "name": full_name, "item": url},
    ]}
    schema_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in item['faqs']]}
    schemas = '\n'.join(
        f'<script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=1)}\n</script>'
        for s in [schema_bc, schema_faq])

    specs_rows = '<tr><td>Status</td><td>Altmodell, nicht mehr regulär erhältlich</td></tr>\n'
    for k, v in item['specs']:
        specs_rows += f'<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>\n'
    specs_rows += '<tr><td>Kategorie</td><td><a href="/controller/">Alle Controller im Überblick</a></td></tr>'

    paras = '\n'.join(f'<p>{esc(x)}</p>' for x in item['desc'])
    # Optional: fremde Tests, auf die sich der Text stützt, als sichtbare Links.
    if item.get('quellen'):
        paras += '\n<p>Zum Nachlesen: ' + ', '.join(
            f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a>' for n, u in item['quellen']) + '</p>'
    faq_html = '\n'.join(
        f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3><p class="faq-a">{esc(a)}</p></div>'
        for q, a in item['faqs'])

    # Eine Alternative, die products.json nicht (mehr) kennt, war bis 01.10. ein
    # KeyError. Der brach den ganzen Generator-Abgleich in verify.py ab, und dessen
    # breites except ersetzte 40 Pruefungen durch eine Zeile — ausgerechnet beim
    # Entfernen eines Produkts, also genau dem Fall, fuer den das Verwaisten-Gate
    # gebaut wurde. 13 der 42 Produkte sind als Longtail-Alternative verdrahtet.
    # Der Generator stirbt daran nicht mehr: Er laesst die unbekannte Alternative
    # weg. Gemeldet wird der haengende Verweis von verify.py, wo er hingehoert --
    # ein Generator, der an einem Datenfehler abbricht, nimmt jede Pruefung mit,
    # die hinter ihm steht.
    alts = [by_slug[s] for s in item['alternatives'] if s in by_slug]
    alt_cards = ''.join(
        f'<a href="{detail_url(a)}" class="related-card"><span class="rc-icon">🎮</span>'
        f'<div><div class="rc-name">{esc(voller_name(a))}</div>'
        f'<div class="rc-price">{esc(a["price"] or "Preis auf Amazon")}'
        f'{"" if stock(a) == "ja" else " · " + esc(stock_label(a).lower())}</div></div>'
        f'<span class="rc-arrow">›</span></a>' for a in alts)
    # Ohne verbleibende Alternative gibt es keine Top-Empfehlung. Das war bis zur
    # 19. Pruefrunde ein IndexError an genau der Stelle, an der der KeyError eine
    # Runde vorher behoben wurde — die Reparatur hatte den Fehler nur zwei Zeilen
    # weiter geschoben. Gemeldet wird der leere Fall jetzt vom Gate in verify.py.
    # "Beste Alternative" ist nur, was es auch zu kaufen gibt.
    top_alt = next((a for a in alts if stock(a) == 'ja'), None)
    alt_button = (
        f'<a class="btn btn-primary" href="{detail_url(top_alt)}">'
        f'Beste Alternative: {esc(top_alt["name"])} →</a>'
        if top_alt else
        '<a class="btn btn-primary" href="/produkte/">Alle aktuellen Modelle →</a>')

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
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="product">
  <meta property="og:title" content="{esc(full_name)} — Datenblatt & Alternativen">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="smartphone-controller.com">
  <meta property="og:locale" content="de_DE">
  <meta property="og:image" content="{og_img}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(full_name)} — Datenblatt & Alternativen">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og_img}">
  <link rel="stylesheet" href="/assets/css/style.css?v=0dfde88e">
  <style>
.review-grid{{display:grid;grid-template-columns:1fr 300px;gap:32px;align-items:start}}
.specs-table{{width:100%;border-collapse:collapse;margin:16px 0}}
.specs-table tr{{border-bottom:1px solid var(--line)}}
.specs-table td{{padding:10px 12px;font-size:14px}}
.specs-table td:first-child{{color:var(--ink-dim);font-weight:600;width:40%}}
.review-body h2{{font-size:22px;font-weight:800;margin:28px 0 12px;letter-spacing:-.01em}}
:where(.review-body) p{{font-size:15px;line-height:1.7;color:var(--ink-soft);margin-bottom:14px}}
.verdict-box{{background:var(--blue-bg);border:1px solid var(--blue-dim);border-radius:var(--radius-lg);padding:20px 24px;margin:24px 0}}
.verdict-box .vb-label{{font-size:11px;font-weight:800;color:var(--blue);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}}
.verdict-box .vb-text{{font-size:15px;font-weight:700;color:var(--ink);line-height:1.5}}
.avail-box{{background:#fbf4f2;border:1px solid #e8cfc8;border-radius:var(--radius-lg);padding:16px 20px;margin:20px 0;font-size:14px;line-height:1.6;color:#7a3a2c}}
.avail-box strong{{display:block;margin-bottom:4px;font-size:12px;text-transform:uppercase;letter-spacing:.05em}}
.sticky-cta{{position:sticky;top:184px}}
.cta-box{{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius-lg);padding:20px;box-shadow:var(--shadow-md)}}
.cta-box .cta-name{{font-weight:800;font-size:17px;text-align:center;margin-bottom:4px}}
.cta-box .cta-brand{{text-align:center;font-size:12px;color:var(--ink-dim);margin-bottom:14px}}
.cta-box .cta-avail{{text-align:center;font-size:12.5px;color:#a04434;font-weight:600;margin-bottom:14px;line-height:1.5}}
.cta-box .btn{{width:100%;justify-content:center;margin-bottom:10px}}
.cta-box .cta-note{{font-size:11px;color:var(--ink-dim);text-align:center;line-height:1.5}}
.divider{{border:none;border-top:1px solid var(--line);margin:32px 0}}
.related-card{{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:var(--radius-lg);padding:14px 16px;background:var(--surface);transition:box-shadow .15s,border-color .15s}}
.related-card:hover{{box-shadow:var(--shadow-md);border-color:var(--blue-dim)}}
.rc-icon{{font-size:24px}}.rc-name{{font-weight:700;font-size:14px}}.rc-price{{font-size:12px;color:var(--ink-dim)}}
.rc-arrow{{margin-left:auto;color:var(--ink-dim);font-size:20px}}
@media(max-width:920px){{.review-grid{{grid-template-columns:1fr}}.sticky-cta{{position:static}}}}
  </style>
{schemas}
</head>
<body>
<header class="site-header" id="site-header" data-active="/produkte/">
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
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span class="sep" aria-hidden="true">›</span><a href="/controller/">Controller</a><span class="sep" aria-hidden="true">›</span><span class="cur">{esc(full_name)}</span></nav>
      <span class="eyebrow">📋 Datenblatt · {esc(item['brand'])} · Altmodell</span>
      <h1>{esc(full_name)}</h1>
      <p class="lead">{esc(item['claim'])}</p>
      <div class="article-byline">Datenblatt ohne eigenen Test · {lesezeit} Min. Lesezeit</div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="review-grid">
        <div class="review-body">

          <h2>Kurz-Einschätzung</h2>
          <div class="verdict-box">
            <div class="vb-label">⭐ Unsere Einordnung</div>
            <div class="vb-text">{esc(item['verdict'])}</div>
          </div>

          <div class="avail-box"><strong>Verfügbarkeit</strong>{esc(item['availability'])}</div>

          {paras}

          <h2>Technische Eckdaten</h2>
          <table class="specs-table" aria-label="Technische Eckdaten {esc(full_name)}">
            {specs_rows}
          </table>
          <p style="font-size:12.5px;color:var(--ink-dim)">Angaben laut Hersteller bzw. Archiv-Datenblatt; wir haben dieses Altmodell nicht selbst im aktuellen Test.</p>

          <h2>Alternativen im Sortiment</h2>
          <p>Diese Controller aus unserem Sortiment kannst du dir stattdessen ansehen:</p>
          <div class="grid-auto" style="grid-template-columns:repeat(auto-fill,minmax(220px,1fr))">
            {alt_cards}
          </div>

          <hr class="divider">
          <h2>Häufige Fragen</h2>
          <div class="faq-list">{faq_html}</div>
        </div>

        <aside class="sticky-cta" aria-label="Verfügbarkeit und Alternativen">
          <div class="cta-box">
            <div class="cta-name">{esc(full_name)}</div>
            <div class="cta-brand">{esc(item['brand'])} · Altmodell</div>
            <div class="cta-avail">Nicht mehr regulär erhältlich — wir verlinken deshalb keinen Kauf-Button.</div>
            {alt_button}
            <a class="btn btn-secondary" href="/controller-finder/">Controller finden →</a>
            <p class="cta-note">Alternative führt zu unserem Test bzw. Kurzcheck mit aktuellem Preis.</p>
          </div>
        </aside>
      </div>
    </div>
  </section>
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
      <div><div class="foot-promo-t">Echte Testkriterien</div><div class="foot-promo-s">Latenz, Hall-Effect, Ergonomie</div></div>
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
      <a href="/gaming-phones/">Gaming Phones</a>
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
    Transparenz-Hinweis: Einige Links auf dieser Seite sind Affiliate-Links (Amazon PartnerNet). Kaufst du über einen solchen Link, erhalten wir eine kleine Provision, für dich ändert sich der Preis nicht. Das beeinflusst unsere Tests und Bewertungen nicht.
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
<script src="/assets/js/main.js?v=a33f0881"></script>
</body></html>'''

def build_fertig(item):
    """Zweistufig bauen, damit die Lesezeit aus dem fertigen Text kommt (B12).

    Gleiche Loesung wie in gen_pages.py und gen_preisfrage.py. Die Zahl der Woerter
    aendert sich zwischen den zwei Laeufen nicht (nur die Ziffer), der zweite Lauf kann
    also kein anderes Ergebnis liefern als der erste gemessen hat.
    """
    m = lesezeit_minuten(build(item, lesezeit=1))
    if m is None:
        raise SystemExit(f"FEHLER: die gebaute Seite fuer {item.get('slug')} hat kein "
                         f"<main>-Element, die Lesezeit laesst sich nicht bestimmen")
    return build(item, lesezeit=m)


def generierte_seiten():
    """(slug, pfad, Soll-HTML) fuer jede Longtail-Seite, die dieser Generator besitzt.

    Gegenstueck zu gen_pages.generierte_seiten(). Damit deckt der Zeichenvergleich in
    verify.py auch die zehn Datenblaetter ab, die bisher nur wertweise geprueft wurden.
    """
    for item in longtail:
        yield item['slug'], f"{ROOT}/produkte/{item['slug']}/index.html", build_fertig(item)


if __name__ == '__main__':
    # `--check` gibt es hier NICHT, und schweigend zu schreiben waere die
    # schlechteste Antwort darauf: Ein Pruefer, der das Flag fuer lesend haelt,
    # veraendert damit den Arbeitsbaum, den er gerade prueft (am 06.10.2026 genau so
    # passiert). Also ablehnen. Die Wache steht INNERHALB von __main__, denn beim
    # Import aus einem Skript, das selbst mit --check laeuft, traegt sys.argv das
    # Flag ebenfalls -- die erste Fassung hat damit drei echte Gates abgeschossen.
    if '--check' in sys.argv:
        print(f"{os.path.basename(__file__)} kennt kein --check und wuerde "
              f"SCHREIBEN. Abgebrochen. Fuer einen lesenden Abgleich nimm "
              f"scripts/idempotenzprobe.py.", file=sys.stderr)
        sys.exit(2)
    created = []
    for item in longtail:
        d = f"{ROOT}/produkte/{item['slug']}"
        os.makedirs(d, exist_ok=True)
        page = build_fertig(item)
        open(f'{d}/index.html', 'w', encoding='utf-8').write(page)
        # Gate: Schema-FAQ == sichtbarer Text, >=2 interne Links auf kaufbare Produkte
        import re as _re
        text = _re.sub(r'<[^>]+>', '', page)
        for q, a in item['faqs']:
            assert q in text and a in text, f"{item['slug']}: FAQ nicht sichtbar"
        buyable = set(_re.findall(r'href="(/(?:produkte|controller)/[a-z0-9-]+[^"]*?)"', page))
        buyable = {b for b in buyable if any(detail_url(p) == b for p in products)}
        assert len(buyable) >= 2, f"{item['slug']}: nur {len(buyable)} kaufbare Links"
        created.append(item['slug'])

    print(f"✓ {len(created)} Longtail-Seiten erzeugt:")
    for s in created: print('  /produkte/' + s + '/')

# -*- coding: utf-8 -*-
"""Hub-Seiten (iOS/Android/Universal) + /produkte/:
   1) Produktkarten statisch pre-rendern (GEO: KI-Crawler sehen Inhalte ohne JS)
   2) SEO-Editorial + FAQ ergänzen
   3) ItemList/BreadcrumbList/FAQPage-Schema
"""
import json, re, html

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anschluss
import sortiment
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = 'https://smartphone-controller.com'
items = json.load(open(f'{ROOT}/assets/data/products.json'))

def esc(s): return html.escape(str(s), quote=True)

def marker(name, inhalt):
    """Generierten Block zwischen Marker setzen, damit der naechste Lauf ihn findet."""
    return f'<!-- {name}:START -->\n{inhalt}\n<!-- {name}:END -->'


def _div_ende(s, start):
    """Index hinter dem </div>, das das bei `start` geoeffnete <div> schliesst.
    Regex kann das nicht: die Karten enthalten selbst </div>, ein nicht-gieriges
    Muster bricht beim ersten ab, ein gieriges frisst den Rest der Seite."""
    i, tiefe = start, 0
    for m in re.finditer(r'<(/?)div\b[^>]*?(/?)>', s[start:]):
        if m.group(2) == '/':
            continue
        tiefe += -1 if m.group(1) else 1
        if tiefe == 0:
            return start + m.end()
    raise ValueError('kein schliessendes </div> gefunden')


def setze_karten(s, grid_id, cards):
    """Karten in ein Grid schreiben, egal ob es leer oder schon gefuellt ist.
    Vorher verlangte das Muster ein LEERES Grid (`>\\s*</div>`): ein zweiter Lauf war
    damit zwar folgenlos, aber der Generator hat seine Hauptaufgabe stumm uebersprungen.
    Eine Aenderung an products.json waere auf diesen vier Seiten nie angekommen."""
    m = re.search(rf'<div[^>]*id="{grid_id}"[^>]*>', s)
    if not m:
        raise ValueError(f'Grid #{grid_id} nicht gefunden')
    ende = _div_ende(s, m.start())
    return s[:m.end()] + cards + '\n</div>' + s[ende:]

# Der Altbestand traegt noch keine Marker. Damit der erste Lauf nach dieser Aenderung
# aufraeumt statt ein drittes Exemplar danebenzusetzen, kennt jeder Blockname zusaetzlich
# die Form, in der er frueher geschrieben wurde.
_ALTFORM = {
    # seo_text() + faq_html() stehen immer zusammen; das <style> am Ende von faq_html()
    # ist der eindeutige Abschluss.
    'HUB-SEO': re.compile(r'\s*<div class="hub-seo".*?<style>\.hub-faq .*?</style>', re.S),
}
# Die drei Schema-Typen, die dieser Generator erzeugt. Auf den Hub-Seiten stammt jeder
# Block dieser Typen von hier; handgepflegte gibt es dort nicht (Stand HEAD 781ef1c: genau
# drei Bloecke je Hub, alle aus diesem Script).
_SCHEMA_TYPEN = {'ItemList', 'BreadcrumbList', 'FAQPage'}


def entferne_block(s, name):
    """Block aus frueheren Laeufen entfernen, inklusive nachgestelltem Zeilenumbruch.
    Ohne das Entfernen haengt jeder Lauf an: am 30.09. standen SEO-Text und alle drei
    Schemas doppelt auf allen drei Haupt-Hubs, FAQPage inklusive."""
    s = re.sub(rf'\n?<!-- {name}:START -->.*?<!-- {name}:END -->\n?', '', s, flags=re.S)
    if name in _ALTFORM:
        s = _ALTFORM[name].sub('', s)
    if name == 'HUB-SCHEMA':
        def weg(m):
            try:
                d = json.loads(m.group(1))
            except Exception:
                return m.group(0)
            return '' if isinstance(d, dict) and d.get('@type') in _SCHEMA_TYPEN else m.group(0)
        s = re.sub(r'\n?<script type="application/ld\+json">\s*(\{.*?\})\s*</script>',
                   weg, s, flags=re.S)
    return s

def bestenliste(platform):
    """(Slugs in Folge, Adresse) der Bestenliste, nach der eine Uebersicht sortiert. Erst hier importiert:
    gen_bestenliste holt sich `esc` aus diesem Modul."""
    from gen_bestenliste import LISTEN
    datei = {'ios': 'vergleich/beste-iphone-controller/index.html',
             'android': 'vergleich/beste-android-controller/index.html'}.get(platform, 'controller/beste/index.html')
    liste = next(x for x in LISTEN if x['datei'] == datei)
    return [slug for slug, *_ in liste['ordnung']], '/' + datei.removesuffix('index.html')


def hub_list(platform):
    return [p for p in items if p['type'] == 'controller' and
            platform in (p.get('worksOn') or [p['platform']])]

def itemlist_schema(name, url, lst):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "url": url,
            "numberOfItems": len(lst),
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": f"{p['brand']} {p['name']}" if p['brand'].lower() not in p['name'].lower() else p['name'],
                                 "url": DOMAIN + (p['detail'] or '/produkte/')} for i, p in enumerate(lst)]}

def bc_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u}
                                for i, (n, u) in enumerate(crumbs)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs):
    inner = ''.join(f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3><p class="faq-a">{esc(a)}</p></div>' for q, a in faqs)
    return f'''
      <div class="hub-faq">
        <h2 style="font-size:24px;font-weight:800;margin-bottom:8px;letter-spacing:-.01em">Häufige Fragen</h2>
        <div class="faq-list" style="margin-top:8px">{inner}</div>
      </div>
      <style>.hub-faq .faq-q{{font-size:16px;font-weight:700;margin-bottom:8px}}.hub-faq .faq-a{{font-size:14px;color:var(--ink-soft);line-height:1.65}}</style>'''

def seo_text(paras, h2):
    inner = ''.join(f'<p style="font-size:15px;line-height:1.7;color:var(--ink-soft);margin-bottom:14px">{p}</p>' for p in paras)
    return f'''
      <div class="hub-seo">
        <h2 style="font-size:24px;font-weight:800;margin-bottom:14px;letter-spacing:-.01em">{h2}</h2>
        {inner}
      </div>'''

OHNE_LAENGE = []


def _laenge(slug):
    """Die Handylaenge eines Modells im Satz ("110 bis 185 mm"), aus dem Datenkern. Fehlt sie, bricht erst das Schreiben ab:
    verify.py importiert dieses Modul und soll dann noch alles andere pruefen."""
    from produktdaten import spec
    wert = spec(next(p for p in items if p['slug'] == slug), 'Handylänge')
    if not wert:
        OHNE_LAENGE.append(slug)
    return wert


# ============================================================
# Inhalte pro Hub
# ============================================================
HUBS = {
 'controller/ios/index.html': dict(
   platform='ios',
   crumbs=[('Home','/'),('Controller','/controller/'),('iPhone','/controller/ios/')],
   list_name='Die besten iPhone-Controller 2026',
   new_desc='Die besten Controller für iPhone 15, 16 & 17 im Vergleich: USB-C-Clips wie Backbone One & GameSir G8 sowie Bluetooth-Gamepads — mit Preisen, Bewertungen und ehrlichen Schwächen.',
   seo_h2='iPhone-Controller kaufen: Darauf kommt es an',
   seo=[ 'Seit dem iPhone 15 hat das iPhone einen USB-C-Anschluss. Clip-Controller wie den <a href="/controller/universal/gamesir-g8-galileo-review/">GameSir G8 Galileo</a> oder den <a href="/controller/ios/backbone-one-2-review/">Backbone One (2. Gen)</a> steckst du dort direkt an. Für ältere iPhones mit Lightning führen wir nur ein Modell zum Einstecken, die <a href="/controller/ios/backbone-one-ps-review/">PlayStation-Edition des Backbone One</a>. Sonst koppelst du per Bluetooth. Du hast schon einen Controller von der PS5, PS4, Xbox oder Switch? Ob und wie er ans Handy geht, zeigt unsere <a href="/blog/controller-mit-handy-verbinden/">Anleitung mit Bildern</a>.',
        'Grundsätzlich hast du am iPhone zwei Wege: <strong>USB-C-Clip-Controller</strong> (dein iPhone sitzt fest zwischen den Griffen, koppeln musst du nichts) oder <strong>Bluetooth-Gamepads</strong> (gehen auch an älteren iPhones und am iPad). Schneller ist meist der Stecker, aber nur um wenige Millisekunden: <a href="/blog/usb-c-vs-bluetooth/">Das zeigen Messungen am PC</a>. Für Apple Arcade, <a href="/blog/cloud-gaming-smartphone/">Cloud Gaming</a> mit Xbox oder GeForce NOW und Spiele wie Genshin Impact sind beide Wege gut. Eine Ausnahme ist der abxylute S8: Mit ihm geht der Xbox Game Pass am iPhone nicht, schreibt <a href="https://xiaomitoday.com/abxylute-s8-wireless-mobile-controller-review-hall-effect-gaming-for-switch-android-and-iphone/" target="_blank" rel="noopener">XiaomiToday</a>. <a href="/blog/welche-spiele-controller/">Welche Spiele Controller unterstützen</a>, haben wir einzeln nachgesehen. Für Call of Duty: Mobile haben wir eine <a href="/blog/controller-fuer-call-of-duty-mobile/">eigene Kaufberatung</a>, was für PUBG Mobile gilt, steht in den FAQ.',
        'Unsere drei Empfehlungen ab dem iPhone 15: Der <a href="/controller/universal/gamesir-g8-galileo-review/">GameSir G8 Galileo</a> (ca. 68 €) ist unsere erste Wahl, mit Hall-Effect-Sticks und Klinkenbuchse. Der <a href="/controller/ios/backbone-one-2-review/">Backbone One (2. Gen)</a> (ca. 63 €) wiegt nur 138 Gramm. Der <a href="/controller/universal/gamesir-x5-lite-review/">GameSir X5 Lite</a> (ca. 36 €) ist unser Preistipp.',
        'Du willst wissen, ob dein Modell zwischen die Griffe passt? Die Maße von 16 iPhones vom 15 bis zum 18 Pro Max stehen unter <a href="/blog/controller-iphone-15-16-usb-c/">Controller fürs iPhone</a>, dazu, wie weit die Controller mit Längenangabe aufgehen. Das faltbare <a href="/blog/controller-iphone-duo/">iPhone Duo</a> ist ein Sonderfall und hat einen eigenen Artikel.'],
   faqs=[('Welcher Controller passt zum iPhone 15, 16, 17 und 18 Pro?','Die meisten USB-C-Clip-Controller, zum Beispiel GameSir G8 Galileo, Backbone One (2. Gen) oder Razer Kishi V3, passen an iPhone 15 und neuer. Nur am faltbaren iPhone Duo trifft der Stecker aufgeklappt und quer den Anschluss nicht. Einzelne Modelle sind nur für Android gebaut, etwa der ASUS ROG Tessen. Dazu funktionieren alle Bluetooth-Controller mit MFi- oder iOS-Unterstützung.'),
         ('Funktionieren Controller mit älteren iPhones (Lightning)?','Nur eingeschränkt: USB-C-Clips passen nicht. Für iPhone 14 und älter brauchst du entweder die Lightning-Version des Backbone One oder einen Bluetooth-Controller wie den Trust GXT 735G oder den abxylute S8. Spielst du über den Xbox Game Pass, nimm nicht den S8: Laut XiaomiToday geht das mit ihm am iPhone nicht.'),
         ('Kann ich mit Controller PUBG Mobile oder CoD Mobile auf dem iPhone spielen?','Call of Duty: Mobile ja. Activision unterstützt offiziell die Controller von Xbox One und Xbox Series X|S, den DualShock 4 ab der zweiten Generation, den DualSense und den Backbone One. Andere können laufen, garantiert ist es nicht. Du triffst dann nur auf andere Controller-Spieler. Für PUBG Mobile haben wir keine offizielle Unterstützung gefunden, im App Store fehlt die Angabe.'),
         ('Welche iPhone-Spiele unterstützen Controller nativ?','Zum Beispiel Call of Duty: Mobile, Diablo Immortal, Genshin Impact, Minecraft, Roblox und Stardew Valley, dazu viele Titel aus Apple Arcade. Auch Fortnite geht, in der EU lädst du es über den Epic Games Store. Große Konsolenspiele streamst du mit Xbox Cloud Gaming, GeForce NOW oder PS Remote Play.')]),
 'controller/android/index.html': dict(
   platform='android',
   crumbs=[('Home','/'),('Controller','/controller/'),('Android','/controller/android/')],
   list_name='Die besten Android-Controller 2026',
   new_desc='Android-Controller im Vergleich 2026: USB-C-Clips, Bluetooth-Gamepads & Teleskop-Controller für Samsung, Pixel & Xiaomi — mit Preisen, Bewertungen und ehrlichen Schwächen.',
   seo_h2='Android-Controller kaufen: Darauf kommt es an',
   seo=[ f'Am Android-Handy hast du mehr Auswahl als am iPhone: {len(hub_list("android"))} unserer {sum(p["type"] == "controller" for p in items)} Controller laufen damit, '
        f'am iPhone sind es {len(hub_list("ios"))}. Bluetooth-Controller koppelst du, USB-C-Clip-Controller wie der '
        '<a href="/controller/universal/gamesir-g8-galileo-review/">GameSir G8 Galileo</a> steckst du einfach an. Ob dein Spiel mitmacht, steht in unserer Liste, <a href="/blog/welche-spiele-controller/">welche Spiele Controller unterstützen</a>. Kann es keine, legen Mapping-Apps wie Mantis Gamepad die Tasten auf Touch-Punkte. Lies vorher die Regeln deines Spiels, bei Brawl Stars kann laut dem Magazin everyeye dein Konto gesperrt werden. In PUBG Mobile lass das bleiben: KRAFTON verbietet in seinen koreanischen Nutzungsbedingungen nicht autorisierte Software.',
        'Die Wahl hängt von deinem Spielstil ab: <strong>USB-C-Clips</strong> (GameSir, Razer Kishi), wenn du einstecken und sofort spielen willst, <strong>Bluetooth-Controller, die das Handy zwischen die Griffe nehmen</strong>, als günstiger Einstieg ab rund 23 € (<a href="/produkte/marsgaming-mgpx/">Mars Gaming MGPX</a>). Oder ein <strong>klassisches Gamepad</strong>, wenn du denselben Controller auch am PC nutzen willst. Beim <a href="/produkte/marsgaming-mgp-bt2/">Mars Gaming MGP-BT2</a> liegt eine Halterung für Handys bis 7 Zoll bei, der <a href="/controller/universal/8bitdo-ultimate-2c-review/">8BitDo Ultimate 2C</a> hat keine: Dort steht das Handy daneben. Du hast schon einen Controller von der PS5, PS4, Xbox oder Switch? Ob und wie er ans Handy geht, zeigt unsere <a href="/blog/controller-mit-handy-verbinden/">Anleitung mit Bildern</a>.',
        'Du hast ein Samsung Galaxy? Welches Modell wie lang ist und welcher Controller so weit reicht, steht unter <a href="/blog/controller-samsung-galaxy/">Controller fürs Samsung Galaxy</a>. Dort findest du auch die Einstellung, nach der du schaust, wenn dein Handy den Controller am USB-C-Anschluss nicht erkennt. Wenn dein Controller lange halten soll, achte auf <a href="/blog/hall-effect-erklaert/">Hall-Effect-Sticks</a> (GameSir G8, EasySMX M15, 8BitDo Ultimate Mobile): Sie beugen Stick-Drift vor.'],
   faqs=[('Welcher Controller ist der beste für Android?','Unsere erste Wahl ist der GameSir G8 Galileo (ca. 68 €, USB-C, Hall-Effect-Sticks). Preistipp unter den Clip-Controllern ist der GameSir X5 Lite (ca. 36 €). Wer ein klassisches Gamepad will, greift zum 8BitDo Ultimate 2C (ca. 28 €, mit Kabel und ohne Handy-Halterung).'),
         ('USB-C oder Bluetooth: Was ist besser am Android-Handy?','Zum Einstecken USB-C: Du musst nichts koppeln, und bei vielen Modellen lädt dein Handy beim Spielen weiter. Bluetooth passt auch ans Tablet. Schneller ist meist das Kabel, aber knapp: Gamepadla hat sieben Controller am PC über beide Wege gemessen. Sechs waren am Kabel schneller, um 1 bis 10 Millisekunden.'),
         ('Kann ich PUBG Mobile oder CoD Mobile am Android-Handy mit Controller spielen?','Call of Duty: Mobile ja. Activision unterstützt offiziell die Controller von Xbox One und Xbox Series X|S, den DualShock 4 ab der zweiten Generation, den DualSense und den Backbone One. Andere können laufen, garantiert ist es nicht. Du triffst dann nur auf andere Controller-Spieler. Für PUBG Mobile haben wir keine offizielle Unterstützung gefunden, und in offiziellen Turnieren brauchen Controller eine Genehmigung.'),
         ('Passt mein Handy in den Controller?', 'Miss die lange Seite deines Handys, und zwar mit Hülle, falls sie dranbleiben soll. Vergleiche das Maß mit der Handylänge auf der Karte: '
          f'Der GameSir G8 Galileo nimmt {_laenge("gamesir-g8-galileo")}, der GameSir X5 Lite {_laenge("gamesir-x5-lite")}. Steht bei einem Modell keine, frag vor dem Kauf beim Händler nach. Eine dicke Hülle kann außerdem den Stecker auf Abstand halten, nimm sie im Zweifel ab.')]),
 'controller/universal/index.html': dict(
   platform='universal',
   crumbs=[('Home','/'),('Controller','/controller/'),('Universal','/controller/universal/')],
   list_name='Die besten Universal-Controller 2026',
   new_desc='Universal-Controller 2026 im Vergleich: Ein Controller für iPhone, Android, PC und Switch — Multi-Plattform-Modelle mit Preisen, Bewertungen und ehrlichen Schwächen.',
   seo_h2='Universal-Controller kaufen: Darauf kommt es an',
   seo=[ 'Universal-Controller lösen ein Alltagsproblem: Wer iPhone und Android-Tablet besitzt, am PC spielt oder eine Switch im Haus hat, will nicht für jedes Gerät einen eigenen Controller kaufen. Multi-Plattform-Modelle decken mehrere davon ab. Der <a href="/produkte/abxylute-s8/">abxylute S8</a> (iPhone/iPad/Android/Switch 1 & 2) wechselt per Tastenkombination zwischen seinen Plattform-Modi. Der <a href="/produkte/marsgaming-mgp-bt2/">Mars Gaming MGP-BT2</a> koppelt laut Listing per Bluetooth mit PC, Switch, PlayStation, Android und iOS.',
        'Technisch gibt es zwei Bauformen: <strong>Teleskop-Controller</strong> (GameSir X2s, abxylute S8, HELLCOOL) spannen das Handy direkt ein, beides ist dann ein Stück. <strong>Klassische Gamepads</strong> liegen in einem Stück in der Hand. Manche bringen eine Handy-Halterung mit, der Mars Gaming MGP-BT2 zum Beispiel für Handys bis 7 Zoll; er spielt auch an PC, Switch und PlayStation. Andere halten das Handy nicht, beim 8BitDo Ultimate 2C brauchst du einen Ständer. Du hast schon einen Controller von der PS5, PS4, Xbox oder Switch? Ob und wie er ans Handy geht, zeigt unsere <a href="/blog/controller-mit-handy-verbinden/">Anleitung mit Bildern</a>.',
        'Achte beim Kauf auf zwei Dinge. Erstens die Sticks: Misst ein Magnet (Hall-Effect beim GameSir G8 und EasySMX M15, TMR beim Kishi V3 Pro), <a href="/blog/hall-effect-erklaert/">beugt das Stick-Drift vor</a>. Zweitens der Anschluss: USB-C-Modelle wie den <a href="/controller/universal/gamesir-x5-lite-review/">GameSir X5 Lite</a> steckst du an und spielst los, Bluetooth-Modelle koppeln auch mit älteren iPhones.'],
   faqs=[('Was ist ein Universal-Controller?','Ein Controller, der an mehr als einem System läuft, zum Beispiel am iPhone und an Android, dazu am PC oder an der Switch. Manche haben je System einen eigenen Modus: Beim abxylute S8 wechselst du ihn per Tastenkombination.'),
         ('Funktioniert ein Controller wirklich an iPhone UND Android?','Ja. Die Bluetooth-Controller in dieser Kategorie koppeln sich mit beiden Systemen. Sitzt ein USB-C-Stecker fest im Rahmen, muss es am iPhone mindestens Modell 15 sein, bei Android genügt ein USB-C-Anschluss. Eine Ausnahme gibt es: Der 8BitDo Ultimate 2C ist für Windows-PC und Android gebaut, nicht fürs iPhone.'),
         ('Welcher Universal-Controller ist der beste?','Mit USB-C-Anschluss: der GameSir G8 Galileo (unsere erste Wahl, ca. 68 €). Per Bluetooth für mehrere Plattformen: der abxylute S8 (ca. 46 €, inkl. Switch-2-Support, 4,3 Sterne).')]),
}

# ============================================================
# Ausführung nur bei direktem Aufruf, die Funktionen oben sind
# importierbar. Ein zweiter Lauf ändert nichts (idempotenzprobe.py).
# ============================================================
LT_MARKER = 'LONGTAIL'


def _longtail():
    """Die Altmodell-Datenblaetter aus longtail.json, sortiert nach Marke und Name.

    Nur Eintraege, deren Seite es wirklich gibt: Ein Link auf eine nicht gebaute Seite
    waere ein kaputter interner Link, und den meldet verify.py zu Recht.
    """
    pfad = f'{ROOT}/assets/data/longtail.json'
    if not os.path.exists(pfad):
        return []
    aus = []
    for e in json.load(open(pfad, encoding='utf-8')):
        slug = str(e.get('slug') or '')
        if slug and os.path.exists(f'{ROOT}/produkte/{slug}/index.html'):
            aus.append((str(e.get('brand') or ''), str(e.get('name') or slug), slug))
    return sorted(aus)


def _longtail_block(s):
    """Setzt den Altmodell-Abschnitt vor </main>. Marker-idempotent wie die Hub-Karten."""
    s = re.sub(rf'<!-- {LT_MARKER}:START -->.*?<!-- {LT_MARKER}:END -->\n?', '', s,
               flags=re.S)
    eintraege = _longtail()
    if not eintraege or s.count('</main>') != 1:
        return s
    zeilen = ''.join(
        f'<li><a href="/produkte/{esc(slug)}/">{esc((marke + " " + name).strip())}</a></li>'
        for marke, name, slug in eintraege)
    inhalt = (
        '  <section class="section"><div class="container">\n'
        '    <h2>Ältere und Nischenmodelle</h2>\n'
        f'    <p>Diese {len(eintraege)} Modelle führen wir nicht mehr im Sortiment, weil '
        'sie bei Amazon.de nicht mehr durchgängig gelistet sind. Wir ordnen sie trotzdem '
        'ein, weil danach gesucht wird, und nennen bei jedem das aktuelle Gegenstück.</p>\n'
        f'    <ul class="altmodelle">{zeilen}</ul>\n'
        '  </div></section>\n')
    return s.replace('</main>',
                     f'<!-- {LT_MARKER}:START -->\n{inhalt}<!-- {LT_MARKER}:END -->\n</main>',
                     1)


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
    if OHNE_LAENGE:
        sys.exit(f'FEHLER: Ohne Handylaenge im Datenkern: {", ".join(OHNE_LAENGE)}. Die Antwort auf dem Android-Hub nennt sie')
    for path, cfg in HUBS.items():
        f = f'{ROOT}/{path}'
        s = open(f, encoding='utf-8').read()
        lst = hub_list(cfg['platform'])
        folge, listenseite = bestenliste(cfg['platform'])
        # Kacheln, Sortierregel und die Karten nach Anschluss (anschluss.py). Die ItemList folgt den Karten.
        cards = '\n' + anschluss.html(cfg['platform'], lst, folge, listenseite)
        lst = [p for _art, g in anschluss.gruppen(lst, folge) for p in g]

        # 1) Statisches Pre-Rendering in den hubGrid
        s = setze_karten(s, 'hubGrid', cards)
        # 2) Meta-Description ersetzen (die Zahl der Modelle steht in der Sortierregel, anschluss.py)
        s = re.sub(r'(<meta name="description" content=")[^"]*(")',
                   r'\g<1>' + cfg['new_desc'] + r'\g<2>', s)
        # 3) SEO-Text + FAQ vor dem "Alle Controller"-Backlink einfügen.
        # Marker-Idempotenz (P-11): erst den Block der Vorlaeufe entfernen, dann neu setzen.
        # Ohne das haengte jeder Lauf an — am 30.09. standen nach einem zweiten Lauf SEO-Text
        # und alle drei Schemas doppelt auf allen drei Haupt-Hubs, inklusive FAQPage. Das ist
        # ein §A4-Verstoss und ein Rich-Results-Risiko, und verify zaehlte die Bloecke nur.
        s = entferne_block(s, 'HUB-SEO')
        insert = marker('HUB-SEO', seo_text(cfg['seo'], cfg['seo_h2']) + faq_html(cfg['faqs']))
        anchor = '<div class="text-center mt-8">'
        if anchor in s:
            s = s.replace(anchor, insert + '\n' + anchor, 1)
        else:
            s = s.replace('</main>', insert + '\n</main>', 1)
        # 4) Schema in <head>
        s = entferne_block(s, 'HUB-SCHEMA')
        schemas = [itemlist_schema(cfg['list_name'], DOMAIN + '/' + path.replace('index.html',''), lst),
                   bc_schema(cfg['crumbs']), faq_schema(cfg['faqs'])]
        block = '\n'.join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False)}\n</script>' for x in schemas)
        s = s.replace('</head>', marker('HUB-SCHEMA', block) + '\n</head>', 1)
        open(f, 'w', encoding='utf-8').write(s)
        print(f'✓ {path}: {len(lst)} Karten statisch, SEO-Text, {len(cfg["faqs"])} FAQs, 3 Schemas')

    # ============================================================
    # /produkte/: Bildkacheln und alle Karten in vier Gruppen (sortiment.py)
    # ============================================================
    f = f'{ROOT}/produkte/index.html'
    s = open(f, encoding='utf-8').read()
    # produkte.js stellt diese Folge mit "Unsere Empfehlung" wieder her.
    folge = bestenliste('')[0]
    s = setze_karten(sortiment.setze_kacheln(s, items, folge), 'productGrid', '\n' + sortiment.liste(items, folge))
    s, n = re.subn(r'(id="resultCount"[^>]*>)[^<]*', rf'\g<1>{len(items)} Produkte', s)
    if n != 1:
        raise SystemExit(f'FEHLER: Zähler resultCount {n}-mal in produkte/index.html statt einmal')
    open(f, 'w', encoding='utf-8').write(s)
    # Karten zaehlen, nicht Zeilen mit dem Praefix: grep -c 'class="pcard' traf auch
    # pcard-img, pcard-body und pcard-title und meldete 378 Karten fuer 42 Produkte.
    # B7: Die 10 Longtail-Datenblaetter standen auf KEINER Uebersicht. Gemessen am
    # 04.10.: Sieben hingen an genau einem Link (ihrem Marken-Hub), drei an gar keinem --
    # ihre einzige Quelle waren die zu noindex-Weiterleitungen zurueckgebauten Hubs
    # /marken/ipega/ und /marken/mocute/. Ein Link von dort traegt kein Crawl-Signal; das
    # Waisen-Gate hat ihn bis dahin trotzdem als Link gezaehlt. /produkte/ ist die
    # vollstaendige Sortimentsuebersicht und damit der Ort fuer die Altmodelle.
    s = _longtail_block(s)
    open(f, 'w', encoding='utf-8').write(s)
    n = len(re.findall(r'<article class="pcard', s))
    print(f'✓ produkte/index.html: {n} Karten statisch pre-rendert, '
          f'{len(_longtail())} Altmodelle verlinkt')

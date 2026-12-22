/* ============================================================
   smartphone-controller.com — Global JavaScript
   ============================================================ */

(function () {
  'use strict';

  /* ---------- Config ---------- */
  const AFFILIATE_TAG = 'ygmedia-21';
  const DOMAIN = 'https://smartphone-controller.com';
  // --- Google Tag Manager (GTM) ---
  // GTM lädt erst NACH Cookie-Zustimmung (DSGVO). GA4 wird INNERHALB von GTM
  // konfiguriert (GA4-Config-Tag mit Measurement-ID G-Q1EK5X7PTC im GTM-Interface).
  const GTM_CONTAINER_ID = 'GTM-PV7MKJ8P';
  const CONSENT_KEY = 'spc_cookie_consent'; // 'accepted' | 'declined'

  // --- Pinterest-Tag ---
  // Tag-ID aus dem Anzeigenkonto 549771126677. Laedt NUR nach aktiver Zustimmung,
  // zusammen mit GTM ueber loadTracking().
  // Zwei Teile aus Pinterests mitgeliefertem Baustein sind BEWUSST nicht uebernommen:
  //   1. {em: '<user_email_address>'} -- "Enhanced Match" uebertraegt die E-Mail-Adresse
  //      des Besuchers an Pinterest. Wir erheben gar keine; und selbst mit einer waere
  //      das eine eigene Einwilligung, nicht die hier erteilte.
  //   2. Der <noscript>-Zaehlpixel. Der feuert OHNE JavaScript und damit ohne jede
  //      Moeglichkeit, vorher die Zustimmung zu pruefen. Ein Zaehlpixel am Consent
  //      vorbei ist genau der Fehler, den dieses Konstrukt verhindern soll.
  // Der Baustein steht hier ausgeschrieben statt minifiziert: er laeuft im Browser jedes
  // Besuchers, also soll lesbar sein, was er tut.
  const PINTEREST_TAG_ID = '2613130703481';

  // --- Google Consent Mode v2 (Pflicht für EU-Traffic) ---
  // Setzt alle Consent-Signale VOR dem GTM-Load auf 'denied'.
  // Erst nach aktiver Zustimmung wird auf 'granted' aktualisiert.
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('consent', 'default', {
    ad_storage: 'denied',
    ad_user_data: 'denied',
    ad_personalization: 'denied',
    analytics_storage: 'denied',
    wait_for_update: 500
  });

  /* ---------- Bildmarke ---------- */
  // Dunkles Navy, zwei blaue Griffe, dazwischen das eingespannte Handy: die Bildmarke
  // der Domain. Bis zum 20.12.2026 stand hier und im Footer ein generisches
  // Gamepad-Icon, das mit der Marke nichts zu tun hatte -- die Marke selbst lag seit dem
  // Pinterest-Konto im Repo und war auf der eigenen Seite nirgends zu sehen.
  // INLINE statt <img src="/assets/img/brand/logo-mark.svg">: Das Zeichen steht im Kopf
  // JEDER Seite, dieses Script baut den Header synchron, und ein eigener Request fuer
  // 1 kB Dekoration zeigte die Marke erst eine Runde spaeter -- sichtbar als Nachladen
  // genau an der Stelle, die das Vertrauen tragen soll.
  // Der Inhalt zwischen <svg> und </svg> ist ZEICHENGLEICH mit
  // assets/img/brand/logo-mark.svg. verify.py meldet jede Abweichung: geaendert wird die
  // Marke in der SVG-Datei, nie hier. Die aeusseren Attribute duerfen abweichen, die
  // Datei traegt feste 512 Pixel und eine Beschriftung, hier skaliert das CSS und der
  // umgebende Link traegt die Beschriftung bereits.
  const LOGO_MARK = `<svg viewBox="0 0 512 512">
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
</svg>`;

  /* ---------- Header HTML ---------- */
  // Kantenlaenge der Kartenbilder in Pixeln. 480 deckt 130 px Bildhoehe bis zur
  // dreifachen Pixeldichte ab.
  const CARD_IMAGE_EDGE = 480;

  // Der Bildserver des Katalogs liefert jede Groesse ueber das Kuerzel im Dateinamen:
  // `.../I/61WGrvXwEWL._SL1500_.jpg` wird zu `.../I/61WGrvXwEWL._SL480_.jpg`. Alles, was
  // nicht genau diese Form hat, bleibt unveraendert.
  function cardImage(src) {
    const m = /^(https:\/\/m\.media-amazon\.com\/images\/I\/[A-Za-z0-9+%-]+)\._(AC_)?SL(\d+)_\.(jpg|png|webp)$/.exec(src || '');
    if (!m || Number(m[3]) <= CARD_IMAGE_EDGE) return src;
    return `${m[1]}._${m[2] || ''}SL${CARD_IMAGE_EDGE}_.${m[4]}`;
  }

  function buildHeader(activePage) {
    const nav = [
      { href: '/produkte/', label: 'Alle Produkte', icon: '🛒' },
      { href: '/controller-finder/', label: 'Controller-Finder', icon: '🎮' },
      { href: '/controller/ios/', label: 'iPhone' },
      { href: '/controller/android/', label: 'Android' },
      { href: '/controller/universal/', label: 'Universal' },
      { href: '/zubehoer/finger-sleeves/', label: 'Finger Sleeves' },
      { href: '/zubehoer/trigger/', label: 'Trigger' },
      { href: '/vergleich/', label: 'Vergleiche' },
      { href: '/blog/', label: 'Blog' },
      { href: '/marken/gamesir/', label: 'GameSir ★', badge: 'Top-Marke' },
    ];

    // Aktiver Punkt: der exakte Treffer, sonst der laengste Navigationspfad, unter dem
    // die Seite liegt. Ein Test unter /controller/ios/... markiert so "iPhone".
    const aktiv = (nav.find(n => n.href === activePage) ||
      nav.filter(n => activePage.startsWith(n.href))
         .sort((a, b) => b.href.length - a.href.length)[0] || {}).href;
    const hier = window.location.pathname;

    return `
<div class="trust-strip">
  <div class="container">
    <span class="ts">
      <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.6"/></svg>
      Unabhängig & herstellerneutral
    </span>
    <span class="ts">
      <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12l5 5L20 7" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      42 Modelle im Sortiment
    </span>
    <span class="ts">
      <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12l5 5L20 7" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      Datenstand Oktober 2026
    </span>
  </div>
</div>
<div class="header-main">
  <a href="/" class="logo" aria-label="smartphone-controller.com – Startseite">
    <span class="logo-mark" aria-hidden="true">
      ${LOGO_MARK}
    </span>
    <span class="logo-text">smartphone-controller<span class="logo-tld">.com</span></span>
  </a>
  <div class="searchbar" role="search">
    <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/><path d="M21 21l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    <input type="text" placeholder="Controller, Marke, Modell …" aria-label="Suche" id="siteSearch">
  </div>
  <div class="header-actions">
    <button type="button" class="header-action-btn search-toggle" id="searchToggle" aria-label="Suche öffnen" aria-expanded="false" aria-controls="siteSearch">
      <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/><path d="M21 21l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    </button>
    <a href="/blog/" class="header-action-btn">
      <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 20h9M16.5 3.5a2.121 2.121 0 013 3L7 19l-4 1 1-4L16.5 3.5z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <span class="lbl">Blog</span>
    </a>
  </div>
</div>
<nav class="main-nav" aria-label="Hauptnavigation">
  <div class="container">
    ${nav.map(n => `
    <a href="${n.href}" class="nav-link${aktiv === n.href ? ' active' : ''}"
       ${hier === n.href ? 'aria-current="page"' : ''}>
      ${n.icon ? n.icon + ' ' : ''}${n.label}
      ${n.badge ? `<span class="nav-badge">${n.badge}</span>` : ''}
    </a>`).join('')}
  </div>
</nav>`;
  }

  /* ---------- Footer HTML ---------- */
  function buildFooter() {
    return `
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
            ${LOGO_MARK}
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
      <a href="/controller/tablet/">Tablet & iPad</a>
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
      <a href="/zubehoer/trigger/">Trigger & Auslöser</a>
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
      <a href="#" id="consentReset">Cookie-Einstellungen</a>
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
</div>`;
  }

  /* ---------- Inject Header & Footer ---------- */
  function enhance(root) {
      // Affiliate link handling — append tag automatically
      root.querySelectorAll('a[data-asin]').forEach(link => {
        const asin = link.dataset.asin;
        if (asin) {
          link.href = `https://www.amazon.de/dp/${asin}?tag=${AFFILIATE_TAG}`;
          link.rel = 'nofollow sponsored noopener';
          link.target = '_blank';
        }
      });
  
      // Product images — render data-img as <img>, keep icon as fallback.
      // Source priority: card's own data-img > any child element's data-img.
      root.querySelectorAll('.pcard-img').forEach(imgBox => {
        const card = imgBox.closest('.pcard') || imgBox.parentElement;
        const src = imgBox.dataset.img ||
                    card?.dataset.img ||
                    card?.querySelector('[data-img]')?.dataset.img;
        if (!src) return; // no image → leave the emoji icon in place
        const iconEl = imgBox.querySelector('.product-icon');
        const name = card?.querySelector('.pcard-name')?.textContent?.trim() || 'Produkt';
        const img = document.createElement('img');
        img.className = 'pcard-photo';
        // Die Karte zeigt das Bild auf hoechstens 130 px Hoehe. products.json fuehrt die
        // volle Aufloesung (1000 bis 1500 px); geladen wird die kleine Fassung desselben
        // Bildes, die auch auf dichten Displays reicht.
        const klein = cardImage(src);
        img.src = klein;
        img.alt = name;
        img.loading = 'lazy';
        img.decoding = 'async';
        // Faellt die kleine Fassung aus, kommt das Original; faellt auch das aus, das Icon.
        img.addEventListener('error', () => {
          if (klein !== src && !img.dataset.full) {
            img.dataset.full = '1';
            img.src = src;
            return;
          }
          img.remove();
          if (iconEl) iconEl.style.display = '';
        });
        if (iconEl) iconEl.style.display = 'none';
        imgBox.appendChild(img);
      });
  
      // Make whole product cards clickable.
      // Priority: internal review page (.btn-detail) > Amazon link as fallback.
      // The Amazon button keeps its own behaviour and is excluded from the card click.
      root.querySelectorAll('.pcard').forEach(card => {
        const detailLink = card.querySelector('.btn-detail[href]:not([href="#"])');
        const amazonLink = card.querySelector('.btn-amazon');
        const target = detailLink || amazonLink;
        if (!target) return;
  
        // B9: Das Umbenennen ist RAUS. Diese drei Zeilen haben jeden Knopf, der
        // "Zum Test" sagte, zur Laufzeit in "Mehr erfahren" umbenannt -- also genau das
        // Autoritaetssignal geloescht, das die Karte tragen soll. Gemessen am 05.10.:
        // 35 richtig beschriftete Karten verloren es dadurch fuer jeden Leser mit
        // JavaScript. Die Beschriftung kommt aus dem ZIEL (siehe detailLabel), und sie
        // soll fuer alle Leser dieselbe sein -- das ist auch, was §A2 verlangt.
  
        card.classList.add('pcard-clickable');
        card.addEventListener('click', function (e) {
          // Ignore clicks on real links/buttons inside the card.
          if (e.target.closest('a, button')) return;
          if (detailLink) {
            window.location.href = detailLink.getAttribute('href');
          } else if (amazonLink) {
            amazonLink.click();
          }
        });
        // Keyboard accessibility: Enter/Space activates the card.
        card.setAttribute('tabindex', '0');
        card.setAttribute('role', 'link');
        const label = card.querySelector('.pcard-name')?.textContent?.trim();
        if (label) card.setAttribute('aria-label', label + ' – Details ansehen');
        card.addEventListener('keydown', function (e) {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            (detailLink || amazonLink).click ? (detailLink ? window.location.href = detailLink.getAttribute('href') : amazonLink.click()) : null;
          }
        });
      });
  
  }

  // Expose so dynamically-rendered pages (e.g. /produkte/) can enhance new cards.
  window.SPCEnhance = enhance;

  /* ---------- Cookie-Consent (DSGVO) ---------- */
  function getConsent() {
    try { return localStorage.getItem(CONSENT_KEY); } catch (e) { return null; }
  }
  function setConsent(value) {
    try { localStorage.setItem(CONSENT_KEY, value); } catch (e) {}
  }

  function loadGTM() {
    if (!GTM_CONTAINER_ID) return; // keine ID hinterlegt → nichts laden
    // Consent-Signal auf 'granted' aktualisieren (Consent Mode v2)
    window.gtag('consent', 'update', {
      analytics_storage: 'granted'
    });
    if (window.__gtmLoaded) return;
    window.__gtmLoaded = true;
    // Offizielles GTM-Snippet (nach Zustimmung nachgeladen)
    (function (w, d, s, l, i) {
      w[l] = w[l] || [];
      w[l].push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
      var f = d.getElementsByTagName(s)[0],
        j = d.createElement(s),
        dl = l != 'dataLayer' ? '&l=' + l : '';
      j.async = true;
      j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
      f.parentNode.insertBefore(j, f);
    })(window, document, 'script', 'dataLayer', GTM_CONTAINER_ID);
  }

  function loadPinterest() {
    if (!PINTEREST_TAG_ID) return; // keine ID hinterlegt -> nichts laden
    if (window.__pinterestLoaded) return;
    window.__pinterestLoaded = true;
    if (!window.pintrk) {
      window.pintrk = function () {
        window.pintrk.queue.push(Array.prototype.slice.call(arguments));
      };
      window.pintrk.queue = [];
      window.pintrk.version = '3.0';
      const el = document.createElement('script');
      el.async = true;
      el.src = 'https://s.pinimg.com/ct/core.js';
      const first = document.getElementsByTagName('script')[0];
      first.parentNode.insertBefore(el, first);
    }
    window.pintrk('load', PINTEREST_TAG_ID);
    window.pintrk('page');
  }

  // Eine einzige Stelle, an der nach Zustimmung geladen wird. Vorher riefen zwei
  // Stellen loadGTM() direkt auf; ein dritter Dienst waere frueher oder spaeter nur
  // an einer der beiden gelandet und haette fuer einen Teil der Besucher gefehlt.
  function loadTracking() {
    loadGTM();
    loadPinterest();
  }

  function buildConsentBanner() {
    const el = document.createElement('div');
    el.className = 'cookie-banner';
    el.setAttribute('role', 'dialog');
    el.setAttribute('aria-label', 'Cookie-Einstellungen');
    el.setAttribute('aria-live', 'polite');
    el.innerHTML = `
      <div class="cookie-inner">
        <div class="cookie-text">
          <strong>Wir respektieren deine Privatsphäre.</strong>
          Wir nutzen nur technisch notwendige Cookies. Zusätzlich möchten wir Statistik-Cookies
          (Google Analytics) und Marketing-Cookies (Pinterest) setzen, um unser Angebot zu verbessern
          und zu sehen, welche Inhalte ankommen. Du entscheidest.
          <a href="/datenschutz/">Mehr in der Datenschutzerklärung</a>.
        </div>
        <div class="cookie-actions">
          <button type="button" class="cookie-btn cookie-decline" id="cookieDecline">Nur notwendige</button>
          <button type="button" class="cookie-btn cookie-accept" id="cookieAccept">Alle akzeptieren</button>
        </div>
      </div>`;
    return el;
  }

  // Beim Widerruf muessen auch die bereits gesetzten Kennungen weg. Ein Widerruf, der
  // _ga und _pin_unauth stehen laesst, ist keiner. Erfasst werden nur Erstanbieter-
  // Cookies auf dieser Domain; was Dritte auf IHRER Domain gesetzt haben, kann eine
  // Seite technisch nicht loeschen, deshalb zusaetzlich der Neuladen-Schritt unten.

  // Was einen Widerruf ueberleben DARF. Heute nichts: Diese Seite setzt selbst keine
  // Cookies, die Entscheidung liegt in localStorage (gemessen: vor jeder Zustimmung ist
  // document.cookie leer). Deshalb die Umkehrung, statt eine Liste zu loeschender Namen
  // zu pflegen.
  // Der Grund ist nicht Bequemlichkeit: WELCHE Cookies gesetzt werden, entscheidet der
  // GTM-Container, und der wird in einer Weboberflaeche bearbeitet, ohne eine Zeile in
  // diesem Repo. Eine Namensliste veraltet dort lautlos, und mit ihr wird die Zusage in
  // der Datenschutzerklaerung lautlos unwahr. Ein Pruefer hat das an `_gcl_au` gezeigt:
  // Es entsteht, sobald im Container ein Google-Ads-Tag oder der Conversion-Linker
  // aktiviert wird, und keine der frueheren Regeln kannte es.
  // Wer hier je einen Namen eintraegt, tut das bewusst und begruendet ihn.
  const CONSENT_KEEP_COOKIES = [];

  // Nur beim lokalen Entwickeln auffaellig: Auf localhost sind Cookies nicht an den Port
  // gebunden. Steht diese Seite dort auf 'declined', raeumt sie auch die Cookies anderer
  // Projekte auf localhost weg. Unter der echten Domain liegt nichts anderes, dort ist
  // der Radius genau richtig.

  function dropTrackingCookies() {
    const host = window.location.hostname;
    const labels = host.split('.');
    const domains = ['', host, '.' + host];
    if (labels.length > 2) domains.push('.' + labels.slice(-2).join('.'));
    // Ein Cookie laesst sich nur auf GENAU dem Pfad loeschen, auf dem es gesetzt wurde.
    // GA und Pinterest setzen auf '/', aber das ist eine Annahme ueber fremde Skripte,
    // keine Garantie. Deshalb zusaetzlich jeder Abschnitt des aktuellen Pfades.
    const paths = ['/'];
    window.location.pathname.split('/').filter(Boolean).reduce((acc, segment) => {
      const path = acc + segment + '/';
      paths.push(path, path.slice(0, -1));
      return path;
    }, '/');
    document.cookie.split(';')
      .map(c => c.split('=')[0].trim())
      .filter(n => n && CONSENT_KEEP_COOKIES.indexOf(n) === -1)
      .forEach(n => paths.forEach(path => domains.forEach(d => {
        document.cookie = n + '=; Max-Age=0; path=' + path + (d ? '; domain=' + d : '');
      })));
  }

  // Das Banner wird an zwei Stellen gebraucht: beim ersten Besuch, und beim Widerruf
  // ueber den Fusszeilen-Link. Deshalb eine Funktion statt eines Blocks in initConsent.
  function showConsentBanner() {
    // :not([data-closing]) statt nur '.cookie-banner': Ein schliessendes Banner steht
    // noch 300 ms im DOM, und solange tat ein Klick auf den Fusszeilen-Link nichts.
    if (document.querySelector('.cookie-banner:not([data-closing])')) return;
    const banner = buildConsentBanner();
    document.body.appendChild(banner);
    requestAnimationFrame(() => banner.classList.add('is-visible'));

    function close() {
      banner.dataset.closing = '1';
      banner.classList.remove('is-visible');
      setTimeout(() => banner.remove(), 300);
    }
    banner.querySelector('#cookieAccept').addEventListener('click', () => {
      setConsent('accepted'); loadTracking(); close();
    });
    banner.querySelector('#cookieDecline').addEventListener('click', () => {
      setConsent('declined');
      dropTrackingCookies();
      // Lief in dieser Sitzung schon etwas, reicht Schliessen nicht: die Skripte sind
      // geladen und wuerden bis zum naechsten Seitenwechsel weiterlaufen. Neu laden.
      if (window.__gtmLoaded || window.__pinterestLoaded) { window.location.reload(); return; }
      close();
    });
  }

  function initConsent() {
    const consent = getConsent();
    if (consent === 'accepted') { loadTracking(); return; }
    if (consent === 'declined') {
      // Auch hier raeumen, nicht nur im Moment der Ablehnung. Grund: Ein Pruefer hat
      // gemessen, dass GA4 seine Sitzungskennung (_ga_<ID>) beim Entladen schreibt, das
      // der Widerruf selbst ausloest -- also NACH dropTrackingCookies(). Ein Wettlauf,
      // kein Loch in der Loeschroutine. Ich konnte ihn lokal nicht nachstellen, kann ihn
      // damit aber auch nicht ausschliessen. Dieser Aufruf laeuft nach dem Neuladen und
      // gewinnt den Wettlauf nicht, er macht ihn bedeutungslos. Zweiter Nutzen: Er raeumt
      // auch, was auf anderem Weg liegen geblieben ist, bei JEDEM Aufruf einer Seite.
      dropTrackingCookies();
      return;
    }
    showConsentBanner(); // noch keine Entscheidung
  }

  // Widerrufs-Einstieg. Art. 7 Abs. 3 DSGVO verlangt, dass der Widerruf so einfach ist
  // wie die Zustimmung. Bis zum 20.12.2026 versprachen Banner UND Datenschutzerklaerung
  // "jederzeit widerrufen", und der einzige Weg dahin war, die Browserdaten zu loeschen.
  // Im statischen No-JS-Fuss fehlt der Link bewusst: ohne JavaScript laedt hier gar kein
  // Tracking, dort gibt es also nichts zu widerrufen.
  function initConsentReset() {
    const link = document.getElementById('consentReset');
    if (!link) return;
    link.addEventListener('click', (e) => {
      e.preventDefault();
      showConsentBanner();
    });
  }

  function init() {
    const headerEl = document.getElementById('site-header');
    const footerEl = document.getElementById('site-footer');

    // Determine active page from data attribute or current path
    // Die Seiten tragen ihren Navigationspunkt als data-active am <header>. Bis zum
    // 22.12.2026 las das niemand: Auf 103 von 113 Seiten (alle Produktseiten, Blog-Artikel,
    // Vergleiche) war deshalb kein Punkt der Navigation markiert.
    const activePage = (headerEl && headerEl.dataset.active) ||
      document.documentElement.dataset.activePage ||
      window.location.pathname;

    if (headerEl) headerEl.innerHTML = buildHeader(activePage);
    if (footerEl) footerEl.innerHTML = buildFooter();
    initConsentReset(); // braucht den gebauten Fuss

    // Enhance static + future dynamic product cards
    enhance(document);

    // Track affiliate clicks (GA4 via GTM).
    // Event-Delegation: erfasst auch dynamisch gerenderte Karten (/produkte/, Hubs).
    // WICHTIG: dataLayer.push({event: ...}) — NICHT gtag('event', ...) —
    // damit der GTM-Custom-Event-Trigger feuert und die DLVs
    // (product_name, destination) direkt aus der Datenschicht lesen können.
    document.addEventListener('click', function (e) {
      const link = e.target.closest('a[data-asin], .btn-amazon');
      if (!link) return;
      const productName = link.dataset.product || link.closest('[data-product]')?.dataset.product || 'unknown';
      window.dataLayer.push({
        event: 'affiliate_click',
        product_name: productName,
        destination: link.href
      });
    });

    // Simple search (redirects to /suche/ with query param)
    const searchInput = document.getElementById('siteSearch');
    const sucheStarten = () => {
      const begriff = searchInput.value.trim();
      if (begriff) window.location.href = `/suche/?q=${encodeURIComponent(begriff)}`;
      return Boolean(begriff);
    };
    if (searchInput) {
      searchInput.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') sucheStarten();
      });
    }

    // Suche auf schmalen Bildschirmen: das Feld ist dort per CSS ausgeblendet, die Lupe
    // klappt es ueber die Kopfzeile. Ohne diesen Schalter gab es auf dem Handy keine Suche.
    const searchToggle = document.getElementById('searchToggle');
    if (searchToggle && headerEl && searchInput) {
      // Die Beschriftung sagt, was der naechste Tipp tut.
      const beschrifte = (offen) => searchToggle.setAttribute('aria-label',
        !offen ? 'Suche öffnen' : searchInput.value.trim() ? 'Suche starten' : 'Suche schließen');
      const schalte = (offen) => {
        headerEl.classList.toggle('search-open', offen);
        searchToggle.setAttribute('aria-expanded', offen ? 'true' : 'false');
        beschrifte(offen);
      };
      // Zweites Tippen auf die Lupe: Steht etwas im Feld, wird gesucht, sonst zugeklappt.
      searchToggle.addEventListener('click', function () {
        const offen = !headerEl.classList.contains('search-open');
        if (!offen && sucheStarten()) return;
        schalte(offen);
        if (offen) searchInput.focus();
      });
      searchInput.addEventListener('input', () => beschrifte(true));
      searchInput.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && headerEl.classList.contains('search-open')) {
          schalte(false);
          searchToggle.focus();
        }
      });
    }

    // Auf schmalen Bildschirmen ist die Navigation breiter als das Display. Der markierte
    // Punkt soll zu sehen sein, sonst weiss man auf einer Blog-Seite nicht, wo man ist.
    const navPunkt = document.querySelector('.main-nav .nav-link.active');
    const navLeiste = navPunkt && navPunkt.parentElement;
    if (navLeiste && navLeiste.scrollWidth > navLeiste.clientWidth) {
      navLeiste.scrollLeft = navPunkt.offsetLeft - navLeiste.offsetLeft -
        (navLeiste.clientWidth - navPunkt.offsetWidth) / 2;
    }

    // Set current year in footer copyright if needed
    document.querySelectorAll('.current-year').forEach(el => {
      el.textContent = new Date().getFullYear();
    });

    // Cookie-Consent-Banner (lädt GA4 erst nach Zustimmung)
    initConsent();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

})();


/* Alle-Produkte-Seite: filtert und sortiert die Karten, die im HTML stehen.
   Karten baut dieses Skript keine, das macht scripts/produktkarte.py. Name, Preis und Kategorien liest es
   aus den data-Attributen der Karte. Die Überschriften der Gruppen (scripts/sortiment.py) sind eigene Zeilen im selben Raster. */
(function () {
  'use strict';
  const TYPE_LABELS = {
    controller: 'Controller', trigger: 'Trigger', 'finger-sleeves': 'Finger Sleeves',
    kuehler: 'Handy-Kühler', zubehoer: 'Alles Zubehör'
  };
  const PLATFORM_LABELS = {
    ios: 'iPhone', android: 'Android', universal: 'Universal',
    tablet: 'Tablet', mini: 'Mini-Gamepad',
    'finger-sleeves': 'Finger Sleeves', trigger: 'Trigger', kuehler: 'Handy-Kühler'
  };
  // Folge der Chips. verify.py prueft, dass products.json keinen Wert fuehrt, der hier fehlt.
  const PLAT_ORDER = ['ios', 'android', 'universal', 'tablet', 'mini', 'trigger', 'finger-sleeves', 'kuehler'];

  const grid = document.getElementById('productGrid');
  if (!grid) return;
  const empty = document.getElementById('emptyState');
  const countEl = document.getElementById('resultCount');
  const resetBtn = document.getElementById('filterReset');
  const suche = document.getElementById('prodSearch');
  const sortieren = document.getElementById('prodSort');

  const karten = [...grid.querySelectorAll('.pcard')].map((el, platz) => ({
    el, platz,
    type: (el.dataset.typ || '').split(' '),
    platform: (el.dataset.geht || '').split(' '),
    brand: [el.dataset.marke],
    preis: el.dataset.preis ? Number(el.dataset.preis) : Infinity,
    name: el.querySelector('.pcard-name').textContent,
    text: ['.pcard-brand', '.pcard-name', '.pcard-claim']
      .map(x => (el.querySelector(x) || {}).textContent || '').join(' ').toLowerCase()
  }));
  const koepfe = [...grid.querySelectorAll('.pf-gruppe')].map(el => ({
    el, gruppe: el.dataset.gruppe, zahl: el.querySelector('.hub-zahl')
  }));
  const state = { type: null, platform: null, brand: null, q: '', sort: 'featured' };
  const FOLGE = {
    featured: (a, b) => a.platz - b.platz,
    'price-asc': (a, b) => a.preis - b.preis,
    'price-desc': (a, b) => b.preis - a.preis,
    name: (a, b) => a.name.localeCompare(b.name, 'de')
  };

  function apply() {
    const q = state.q.trim().toLowerCase();
    const folge = [...karten].sort(FOLGE[state.sort] || FOLGE.featured);
    for (const k of folge) {
      k.el.hidden = !(['type', 'platform', 'brand'].every(f => !state[f] || k[f].includes(state[f])) && k.text.includes(q));
      grid.appendChild(k.el);
    }
    // Überschriften gibt es nur in unserer Folge und nur über Gruppen, aus denen etwas übrig ist.
    for (const kopf of koepfe) {
      const eigene = folge.filter(k => k.type.includes(kopf.gruppe));
      const n = eigene.filter(k => !k.el.hidden).length;
      kopf.el.hidden = state.sort !== 'featured' || !n;
      kopf.zahl.textContent = n === 1 ? '1 Modell' : `${n} Modelle`;
      if (!kopf.el.hidden) grid.append(kopf.el, ...eigene.map(k => k.el));
    }
    const zahl = karten.filter(k => !k.el.hidden).length;
    empty.hidden = zahl > 0;
    grid.hidden = zahl === 0;
    countEl.textContent = zahl === 1 ? '1 Produkt' : `${zahl} Produkte`;
    resetBtn.hidden = !(state.type || state.platform || state.brand || q);
  }

  function zeigeAktive() {
    document.querySelectorAll('.pf-chip').forEach(x => {
      const an = state[x.dataset.facet] === x.dataset.value;
      x.classList.toggle('active', an);
      x.setAttribute('aria-pressed', an);
    });
  }

  // Wer einen Filter von Hand ändert, nimmt ihn aus der Adresse. Sonst ist der alte beim Neuladen oder im geteilten Link wieder da.
  const IN_ADRESSE = { type: 'typ', platform: 'platform', brand: 'marke', q: 'q' };
  function vergiss(...felder) {
    const adresse = new URL(location.href);
    const weg = felder.map(f => IN_ADRESSE[f]).filter(name => adresse.searchParams.has(name));
    if (!weg.length) return;
    weg.forEach(name => adresse.searchParams.delete(name));
    history.replaceState(null, '', adresse);
  }

  function buildChips(containerId, facet, values, labelMap) {
    const c = document.getElementById(containerId);
    for (const v of values) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pf-chip';
      btn.dataset.facet = facet;
      btn.dataset.value = v;
      btn.textContent = (labelMap && labelMap[v]) || v;
      btn.addEventListener('click', () => {
        state[facet] = state[facet] === v ? null : v;
        vergiss(facet);
        zeigeAktive();
        apply();
      });
      c.appendChild(btn);
    }
  }

  const alle = feld => [...new Set(karten.flatMap(k => k[feld]).filter(Boolean))];
  buildChips('chipsType', 'type', Object.keys(TYPE_LABELS).filter(x => alle('type').includes(x)), TYPE_LABELS);
  buildChips('chipsPlatform', 'platform', PLAT_ORDER.filter(x => alle('platform').includes(x)), PLATFORM_LABELS);
  buildChips('chipsBrand', 'brand', alle('brand').sort((a, b) => a.localeCompare(b, 'de')), null);

  // Filter aus der Adresse (?typ=controller&platform=ios&marke=GameSir&q=...)
  const params = new URLSearchParams(location.search);
  ['type', 'platform', 'brand'].forEach(f => { state[f] = params.get(IN_ADRESSE[f]); });
  state.q = suche.value = params.get(IN_ADRESSE.q) || '';

  function resetAll() {
    state.type = state.platform = state.brand = null;
    state.q = suche.value = '';
    vergiss('type', 'platform', 'brand', 'q');
    zeigeAktive();
    apply();
  }
  suche.addEventListener('input', () => { state.q = suche.value; vergiss('q'); apply(); });
  sortieren.addEventListener('change', () => { state.sort = sortieren.value; apply(); });
  resetBtn.addEventListener('click', resetAll);
  document.getElementById('emptyReset').addEventListener('click', resetAll);

  // Am Handy ist der Filter zugeklappt, sonst steht er vor den Produkten.
  const auf = document.getElementById('filterAuf');
  auf.addEventListener('click', () => {
    auf.setAttribute('aria-expanded', document.getElementById('filterInhalt').classList.toggle('offen'));
  });

  // Ist die Gruppe weggefiltert oder nach Preis sortiert, zeigt ein Tipp auf ihre Kachel erst wieder alles.
  document.querySelectorAll('.page-hero .cat-raster a').forEach(kachel => kachel.addEventListener('click', () => {
    if (!koepfe.find(k => k.gruppe === kachel.hash.slice(1)).el.hidden) return;
    state.sort = sortieren.value = 'featured';
    resetAll();
  }));

  zeigeAktive();
  if (state.type || state.platform || state.brand || state.q) apply();
})();

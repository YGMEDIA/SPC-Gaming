
/* Alle-Produkte-Seite: filtert und sortiert die Karten, die im HTML stehen.
   Karten baut dieses Skript keine, das macht scripts/produktkarte.py. Name, Preis und Kategorien liest es
   aus den data-Attributen der Karte. */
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
  const state = { type: null, platform: null, brand: null, q: '', sort: 'featured' };
  const FOLGE = {
    featured: (a, b) => a.platz - b.platz,
    'price-asc': (a, b) => a.preis - b.preis,
    'price-desc': (a, b) => b.preis - a.preis,
    name: (a, b) => a.name.localeCompare(b.name, 'de')
  };

  function apply() {
    const q = state.q.trim().toLowerCase();
    let zahl = 0;
    for (const k of [...karten].sort(FOLGE[state.sort] || FOLGE.featured)) {
      const passt = ['type', 'platform', 'brand'].every(f => !state[f] || k[f].includes(state[f])) && k.text.includes(q);
      k.el.hidden = !passt;
      if (passt) zahl++;
      grid.appendChild(k.el);
    }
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
  state.type = params.get('typ');
  state.platform = params.get('platform');
  state.brand = params.get('marke');
  state.q = suche.value = params.get('q') || '';

  function resetAll() {
    state.type = state.platform = state.brand = null;
    state.q = suche.value = '';
    zeigeAktive();
    apply();
  }
  suche.addEventListener('input', () => { state.q = suche.value; apply(); });
  document.getElementById('prodSort').addEventListener('change', e => { state.sort = e.target.value; apply(); });
  resetBtn.addEventListener('click', resetAll);
  document.getElementById('emptyReset').addEventListener('click', resetAll);

  zeigeAktive();
  if (state.type || state.platform || state.brand || state.q) apply();
})();

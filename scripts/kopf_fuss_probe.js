/* Fuehrt assets/js/main.js aus und berichtet, was dabei in Kopf- und Fusszeile steht.
 *
 * Vorgeschichte, weil sie die Bauform erklaert: Kopf und Fuss gibt es zweimal, statisch im
 * HTML (sync_header.py, sync_footer.py) und aus main.js. Ob beide dasselbe sagen, wollte
 * verify.py drei Fassungen lang am QUELLTEXT von main.js beweisen, mit immer mehr Regeln.
 * Der dritte Prueflauf fand trotzdem Faelle, in denen alle Gates gruen waren und der
 * Browser etwas anderes zeigte: eine auskommentierte Kopie der Funktion vor der echten,
 * Markup in einem label, \/ in einem href, ein Vergleich mit < in der Vorlage. Dieselbe
 * Lehre steht im Kopf von finder_probe.js: Ein Vertrag zwischen zwei Dateien laesst sich
 * nicht durch Suchen nach Schreibweisen pruefen. Also wird ausgefuehrt und verglichen.
 *
 * Eingabe (stdin, JSON): { seiten: [{ pfad, aktiv, kopfDaten }] }
 *   aktiv: der Wert von data-active-page am <html> der Seite, sonst leer.
 *   kopfDaten: die data-Merkmale am <header id="site-header"> der Seite, so wie der
 *   Browser sie als dataset ausgibt (data-active="/blog/" wird zu { active: '/blog/' }).
 * Ausgabe (stdout, JSON): { laeufe: [{ pfad, kopf, fuss }] } oder { fehler }
 *   kopf, fuss: das HTML, das main.js in #site-header und #site-footer schreibt.
 *
 * WAS DIESE PROBE NICHT IST: ein Browser. Sie fuehrt main.js in EINEM Zustand aus: keine
 * gespeicherte Einwilligung, das Dokument laedt noch, niemand klickt. Fragt main.js dabei
 * nach etwas, das unten in `umgebung` nicht steht, soll der Lauf mit einem Fehler enden
 * (bekannte Ausnahmen in der Liste). Dann gehoert die Antwort dorthin, und zwar eine echte:
 * Eine Attrappe an der Stelle von fetch wuerde einen anderen Text ergeben als der Browser.
 *
 * WAS SIE NICHT SIEHT:
 *   - Eine Suche im Dokument (querySelector, eine andere id) findet hier nichts.
 *   - document.body, document.head und neu erzeugte Elemente sind Attrappen. Eine
 *     Eigenschaft davon ist hier immer vorhanden, auch wenn der Browser sie nicht kennt.
 *   - `this` ausserhalb von strict mode ist hier nicht window, auch nicht in einer Funktion:
 *     Eine Frage daran bekommt still undefined. Ebenso eine Frage an das Ereignis, das ein
 *     Horcher bekommt: Es hat hier nur `type`. import() scheitert immer; faengt main.js das
 *     ab, faellt es nicht auf.
 *   - Zeit: Nach dem Laden laufen die Horcher an document und window (ohne BEDIENUNG) und
 *     alles Verschobene einmal, in der Reihenfolge der Anmeldung statt nach Fristen. Ein
 *     Horcher, der erst in then, await oder setTimeout angemeldet wird, laeuft nicht mehr.
 *     Handler als Eigenschaft laufen nur bei window.onload und window.onpageshow.
 *   - Vor dem ersten Schreiben ist innerHTML hier leer. Im Browser steht dort die statische
 *     Fassung.
 * Ueberstreng, in die sichere Richtung: Rechnen mit einem Wert von document.body oder einem
 * neuen Element (scrollHeight - 100) ist hier ein Fehler, im Browser nicht.
 *
 * Wegen dieser Liste gibt es in verify.py die Regel _ANFASSER: main.js fasst die zwei
 * Elemente nur an den Zeilen an, die dort stehen, jede weitere ist ein Fehler. Vorher wurde
 * die Probe zwei Fassungen lang browseraehnlicher, und jeder Prueflauf fand einen neuen Weg
 * daran vorbei.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.dirname(path.dirname(path.resolve(__filename)));

// Ereignisse, die ein Mensch ausloest: Sie passieren hier nicht. Jeder andere Horcher, der
// beim Laden angemeldet wird, laeuft danach einmal.
const BEDIENUNG = new Set(['click', 'keydown', 'keyup', 'input', 'change', 'submit', 'scroll',
                           'resize', 'pointerdown', 'pointermove', 'pointerup', 'touchstart',
                           'touchmove', 'touchend', 'mousedown', 'mousemove', 'mouseup',
                           'mouseover', 'wheel', 'focusin']);

// Antwortet auf alles mit sich selbst: fuer die Teile von main.js, die Kopf und Fuss
// nichts angehen (Einwilligungsbanner, angehaengte Skripte). Kein `then`, sonst kehrte ein
// await darauf nie zurueck, und alles dahinter bliebe ungesehen.
const baueAttrappe = nein => {
  const attrappe = new Proxy(function () {}, {
    has: (ziel, name) => nein(`main.js fragt eine Attrappe nach ${String(name)}`),
    set: () => true,
    get: (ziel, name) => (name === Symbol.toPrimitive ? () => nein('main.js rechnet mit einer Attrappe')
                          : name === 'then' ? undefined : attrappe),
    apply: () => attrappe,
    construct: () => attrappe,
  });
  return attrappe;
};

let verworfen = '';                          // ein Promise, dessen Fehler niemand faengt
process.on('unhandledRejection', e => { verworfen = verworfen || String(e); });

async function lauf(quelle, { pfad, aktiv, kopfDaten }) {
  const geschrieben = {};
  // Gemerkt UND geworfen: Ein try/catch in main.js wuerde den Fehler sonst verschlucken.
  let verstoss = '';
  const nein = text => { verstoss = verstoss || text; throw new Error(text); };
  const attrappe = baueAttrappe(nein);
  const eigen = (o, name) => Object.prototype.hasOwnProperty.call(o, name);
  // Ein Objekt, das nur beantwortet, was darin steht.
  const streng = (wo, objekt) => new Proxy(objekt, {
    has: (ziel, name) => eigen(ziel, name) || nein(`main.js fragt nach ${wo}.${String(name)}`),
    get: (ziel, name) => (eigen(ziel, name) || typeof name === 'symbol' ? ziel[name]
                          : nein(`main.js fragt nach ${wo}.${String(name)}`)),
    // Auch Aufzaehlen und hasOwn sind Fragen: { ...dataset }, Object.keys(dataset).
    set: (ziel, name, wert) => { ziel[name] = wert; return true; },
    getOwnPropertyDescriptor: (ziel, name) => (eigen(ziel, name) ? Reflect.getOwnPropertyDescriptor(ziel, name)
                                               : nein(`main.js fragt nach ${wo}.${String(name)}`)),
    ownKeys: () => nein(`main.js zaehlt ${wo} auf`),
  });
  // Kann nur innerHTML. Alles andere an diesen zwei Elementen ist ein Fehler: Was dort noch
  // geschieht, saehe der Vergleich nicht.
  const element = (id, daten) => new Proxy({}, {
    has: (ziel, name) => nein(`main.js fragt nach #${id}.${String(name)}`),
    get(ziel, name) {
      if (name === 'dataset' && daten) return daten;
      return name === 'innerHTML' ? geschrieben[id] || '' : nein(`main.js liest #${id}.${String(name)}`);
    },
    set(ziel, name, wert) {
      if (name !== 'innerHTML') nein(`main.js setzt #${id}.${String(name)}`);
      geschrieben[id] = String(wert);
      return true;
    },
  });
  const elemente = { 'site-header': element('site-header', Object.freeze({ ...kopfDaten })),
                     'site-footer': element('site-footer') };
  const fertig = [], spaeter = [];
  const horcher = (name, fn) => { if (!BEDIENUNG.has(name)) fertig.push(() => fn({ type: name })); };
  // Beide geben wie im Browser eine Nummer zurueck.
  const setTimeout = (fn, frist, ...werte) => spaeter.push(() => fn(...werte));
  const requestAnimationFrame = fn => spaeter.push(() => fn(1));
  const document = streng('document', {
    readyState: 'loading',
    documentElement: streng('document.documentElement', {
      dataset: streng('document.documentElement.dataset', { activePage: aktiv || undefined }) }),
    head: attrappe,
    body: attrappe,
    getElementById: id => elemente[id] || null,
    querySelector: () => null,
    querySelectorAll: () => [],
    createElement: () => attrappe,
    addEventListener: horcher,
  });
  const umgebung = {
    document,
    location: streng('location', { pathname: pfad, hostname: 'smartphone-controller.com',
                                   href: 'https://smartphone-controller.com' + pfad, search: '', hash: '' }),
    localStorage: streng('localStorage', { getItem: () => null, setItem() {}, removeItem() {} }),
    navigator: streng('navigator', { userAgent: 'kopf_fuss_probe' }),
    console: streng('console', { log() {}, info() {}, warn() {}, error() {} }),
    dataLayer: [], gtag: undefined,
    addEventListener: horcher, clearTimeout() {},
    setTimeout, requestAnimationFrame,
  };
  // Was zur Sprache gehoert (Object, Promise, JSON …), kommt aus dem Kontext selbst. eval und
  // Function nicht: Ihr Code liefe an `sicht` vorbei. `sicht` selbst kennt der Browser nicht.
  const kontext = vm.createContext({});
  const sprache = vm.runInContext('globalThis', kontext);
  const spricht = name => eigen(sprache, name)
    && !['eval', 'Function', 'globalThis', 'WebAssembly', 'sicht'].includes(name);
  // `with` leitet JEDEN freien Namen in main.js hierher, auch hinter typeof.
  const sicht = new Proxy(umgebung, {
    has: (ziel, name) => typeof name !== 'symbol',
    get: (ziel, name) => (typeof name === 'symbol' ? undefined : eigen(ziel, name) ? ziel[name]
                          : spricht(name) ? sprache[name] : nein(`main.js benutzt ${name}`)),
    // Ohne diese Falle legte jede Zuweisung den Namen still an; im Browser ist sie in strict
    // mode ein ReferenceError, und der Rest von init() laeuft nicht mehr.
    set: (ziel, name, wert) => {
      const wo = eigen(ziel, name) ? ziel : spricht(name) ? sprache
                 : nein(`main.js setzt ${name}, ohne es zu deklarieren`);
      wo[name] = wert;
      return true;
    },
  });
  umgebung.window = new Proxy(umgebung, {
    set: (ziel, name, wert) => { ziel[name] = wert; return true; },
    getOwnPropertyDescriptor: (ziel, name) => (eigen(ziel, name) ? Reflect.getOwnPropertyDescriptor(ziel, name)
                                               : nein(`main.js fragt nach window.${String(name)}`)),
    ownKeys: () => nein('main.js zaehlt window auf'),
    has: (ziel, name) => eigen(ziel, name) || nein(`main.js fragt nach window.${String(name)}`),
    get: (ziel, name) => (eigen(ziel, name) || typeof name === 'symbol' ? ziel[name]
                          : spricht(name) ? sprache[name] : nein(`main.js fragt nach window.${String(name)}`)),
  });
  sprache.sicht = sicht;
  try {
    new vm.Script(`with (sicht) { ${quelle}\n}`, { filename: 'assets/js/main.js' })
      .runInContext(kontext, { timeout: 5000 });
    for (const fn of fertig) fn();
    for (const name of ['onload', 'onpageshow']) if (umgebung[name]) umgebung[name]({ type: name.slice(2) });
    // Verschobenes wird nachgeholt (setTimeout, requestAnimationFrame, then, await), sonst
    // bliebe ein spaeteres Umschreiben ungesehen. Die Grenze haelt eine Funktion auf, die
    // sich selbst immer wieder verschiebt.
    for (let i = 0; i < 1000; i++) {
      await new Promise(weiter => setImmediate(weiter));
      if (i >= spaeter.length) break;
      spaeter[i]();
    }
  } catch (e) {
    return { pfad, fehler: (verstoss || String(e)).slice(0, 200) };
  }
  // Jeder Fehler zaehlt, auch einer nach dem Einsetzen und auch ein gefangener.
  if (verstoss || verworfen) return { pfad, fehler: (verstoss || verworfen).slice(0, 200) };
  if (!('site-header' in geschrieben) || !('site-footer' in geschrieben)) {
    return { pfad, fehler: 'main.js schreibt #site-header oder #site-footer nicht' };
  }
  return { pfad, kopf: geschrieben['site-header'], fuss: geschrieben['site-footer'] };
}

(async () => {
  let bericht;
  try {
    const { seiten } = JSON.parse(fs.readFileSync(0, 'utf8'));
    const quelle = fs.readFileSync(path.join(ROOT, 'assets/js/main.js'), 'utf8');
    const laeufe = [];
    bericht = { laeufe };
    for (const seite of seiten) {
      const l = await lauf(quelle, seite);
      if (l.fehler) {               // Der erste Fehler genuegt, alle Seiten laden dasselbe Skript.
        bericht = { fehler: `${l.pfad}: ${l.fehler}` };
        break;
      }
      laeufe.push(l);
    }
  } catch (e) {
    bericht = { fehler: String(e).slice(0, 300) };
  }
  process.stdout.write(JSON.stringify(bericht));
})();

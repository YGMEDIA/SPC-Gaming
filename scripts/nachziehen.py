#!/usr/bin/env python3
"""Zieht alles nach, was an products.json hängt: die Generatoren in der Reihenfolge, in der sie aufeinander aufbauen (23.12.2026).

  python3 scripts/nachziehen.py           lässt alle laufen und nennt am Ende, was ein Skript gemeldet hat
  python3 scripts/nachziehen.py --zeige   nennt nur die Reihenfolge

Nach einer Änderung an Preis, Bewertung oder Bestand müssen über 20 Skripte laufen. Die Reihenfolge stand an fünf Stellen, in der Verfassung (§D), im
preis-loop, in P-17, in besten_batterie.py und in links_batterie.py, und jeder Liste fehlten welche. Jetzt steht sie nur hier.

WARUM DIESE REIHENFOLGE: sync_header.py kommt zuerst, denn es schreibt den Datenstand aus main.js auch in die Generatoren. Danach kommen die Übersichten. Aus ihren
Karten lesen gen_pages.py, sync_guenstiger.py und sync_duelle.py, welches Gerät wo steht. Liefen die drei vorher, fehlte einem neuen Gerät nach dem ersten Lauf der
Link dorthin. sync_lastmod.py kommt zuletzt, es liest den fertigen Text jeder Seite.

WARUM ES BEI EINEM FEHLER WEITERLÄUFT: Einige Skripte schreiben ihre Seiten und melden zugleich eine Stelle, die ein Mensch entscheiden muss. Bräche der Lauf dort
ab, blieben alle Seiten danach auf dem alten Preis.

DANACH (P-17)
  1. python3 scripts/preiswelle.py zieht den Fließtext nach, auch den in gen_content.py
  2. dieses Skript noch einmal, weil aus gen_content.py Seiten entstehen
  3. python3 scripts/verify.py nennt, was von Hand zu tun bleibt: Differenzen, Spannen, Überschriften mit Preis

EIN NEUES SKRIPT gen_…, sync_… oder bump_… gehört in KETTE oder mit Grund in NICHT. verify.py meldet jedes, das in keinem von beiden steht.

WAS DAS NICHT SIEHT: ob ein Skript etwas liest, das erst ein späteres schreibt. Das zeigt ein zweiter Lauf, er darf nichts mehr ändern. Auch nicht: ob die
Argumente stimmen (gen_pages.py ohne --regen baut nur neue Seiten), und Skripte, die anders heißen oder in einem Unterordner liegen."""
import glob
import os
import subprocess
import sys

KETTE = ('sync_header.py', 'gen_longtail.py', 'gen_hubs.py', 'gen_brand_sections.py', 'gen_tablet_hub.py', 'gen_mini_hub.py',
         'gen_zubehoer_sections.py', 'gen_pages.py --regen', 'gen_preisfrage.py', 'gen_vergleich.py', 'sync_aehnliche.py',
         'sync_guenstiger.py', 'sync_kaufbox.py', 'sync_duelle.py', 'gen_bestenliste.py', 'sync_deals.py', 'gen_finder.py', 'sync_product_values.py',
         'sync_testschema.py', 'sync_artikelkarten.py', 'sync_remoteplay.py', 'sync_hall_liste.py', 'sync_galaxy.py', 'sync_iphone.py', 'sync_kompat.py', 'sync_hublinks.py',
         'sync_lesezeit.py', 'sync_positionierung.py', 'bump_asset_version.py', 'sync_lastmod.py')
NICHT = {
    'gen_content.py': 'hält nur Texte, gen_pages.py liest sie',
    'gen_favicon.py': 'hängt an der Bildmarke',
    'gen_pins.py': 'baut Pins für Pinterest, die hochgeladenen ändern sich dadurch nicht',
    'sync_bilder.py': 'hängt an den Bilddateien',
    'sync_favicon.py': 'hängt an der Bildmarke',
    'sync_footer.py': 'hängt an main.js, die Fußzeile nennt keinen Datenstand',
    'sync_spiele.py': 'hängt an spiele.py',
    'sync_zeitversprechen.py': 'hängt an zeitversprechen.py',
}


def befunde(wurzel='.'):
    """Jeder Generator steht genau einmal in KETTE oder NICHT, und beide nennen keinen, den es nicht gibt."""
    da = {os.path.basename(p) for p in glob.glob(os.path.join(wurzel, 'scripts', '*.py'))}
    generatoren = {n for n in da if n.startswith(('gen_', 'sync_', 'bump_'))}
    kette = [schritt.split()[0] for schritt in KETTE]
    aus = [f'scripts/{n} steht in nachziehen.py weder in KETTE noch in NICHT. Nach einer Preisänderung läuft es nicht mit' for n in sorted(generatoren - set(kette) - set(NICHT))]
    aus += [f'scripts/{n} steht in nachziehen.py, die Datei gibt es nicht' for n in sorted((set(kette) | set(NICHT)) - da)]
    aus += [f'scripts/{n} steht in nachziehen.py doppelt' for n in sorted({n for n in kette if kette.count(n) > 1} | set(kette) & set(NICHT))]
    return aus + [f'scripts/{n} steht in nachziehen.NICHT ohne Grund' for n in sorted(NICHT) if not NICHT[n].strip()]


def main():
    if sys.argv[1:] not in ([], ['--zeige']):
        sys.exit('Aufruf: nachziehen.py [--zeige]')
    fehler = befunde()
    if fehler:
        sys.exit('FEHLER: ' + '\n        '.join(fehler))
    if sys.argv[1:]:
        print('\n'.join(KETTE))
        return 0
    offen = []
    for schritt in KETTE:
        name, *mehr = schritt.split()
        lauf = subprocess.run([sys.executable, os.path.join('scripts', name), *mehr], capture_output=True, text=True)
        zeilen = [z for z in (lauf.stdout + '\n' + lauf.stderr).splitlines() if z.strip()]
        print(f'{"FEHLER" if lauf.returncode else "ok":<7}{name:<28}{(zeilen or ["ohne Ausgabe"])[-1].strip()[:110]}', flush=True)
        if lauf.returncode:
            offen.append((schritt, zeilen))
    for schritt, zeilen in offen:
        print(f'\nscripts/{schritt} meldet:')
        if len(zeilen) > 12:
            print(f'  … davor {len(zeilen) - 12} weitere Zeilen, alle zeigt: python3 scripts/{schritt}')
        print('\n'.join('  ' + z.strip()[:300] for z in zeilen[-12:]))
    print('\nWeiter mit: python3 scripts/preiswelle.py, dann noch einmal dieses Skript, dann python3 scripts/verify.py')
    return 1 if offen else 0


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.exit(main())

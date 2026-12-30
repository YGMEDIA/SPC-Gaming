#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Produktkarten mitten im Artikel: Foto, Bewertung, Preis und Kaufknopf.

WAS GEMESSEN WURDE (22.12.2026)
  19 Artikel, kein einziger Kaufknopf. Wer von Google auf einem Ratgeber landete und ein
  Geraet daraus kaufen wollte, musste erst auf die Produktseite und von dort zu Amazon. Ein
  Foto aus einem Angebot zeigte nur einer der 19.

DREI ARTEN VON BLOECKEN
  Kaufkarten Was wir empfehlen, mit Kaufknopf. Nur ab 3,8 Sternen und nur, was regulaer
             lieferbar ist (§A6). Jeder Block, der nicht "stimmen" heisst.
  "stimmen"  Was einzelne Kaeufer mit einem Geraet erleben, ohne Kaufknopf. Hier duerfen
             auch Geraete stehen, von denen wir abraten. Unter 3,8 Sternen steht das dann
             dabei, von allein.

  "vorab"    Ein bis drei Geraete aus den Kaufkarten desselben Artikels, schmal unter der
             Direkt-Antwort (P-28). Welche, steht in VORAB. Eine Seite ohne steht mit Grund in
             OHNE_VORAB.

ZWEI SAETZE AUF JEDER KAUFKARTE
  1. Warum das Geraet in diesem Artikel steht. Steht in KARTEN und darf leer sein.
  2. An welche Handys es passt und was es nicht kann. Steht in PASST, einmal je Produkt, und
     haengt sich an jede Karte von allein. Ein Produkt ohne Eintrag bekommt keine Kaufkarte.

WOHER WAS KOMMT
  Foto, Name, Preis, Bewertung und Lieferstatus kommen aus products.json (fotokarte.py).
  Welche Produkte wo stehen, das Schild und der erste Satz stehen in KARTEN. Im Artikel selbst
  stehen nur zwei Kommentare als Platzhalter, alles dazwischen setzt sync_artikelkarten.py.

WAS DAS NICHT KANN
  · Ob ein Satz stimmt, prueft hier fast niemand. Der Beleg gehoert nach brain/03-research/raw/.
    Nur fehlende Einschraenkungen zum Handy (worksOn, Verb. und iPhone in products.json) fallen auf. Bei einem
    Geraet ohne Bluetooth faellt das Wort auf, sobald es anders als in "Bluetooth hat er nicht" vorkommt. Bei einem mit
    Bluetooth fallen nur "Bluetooth hat er nicht", "kein Bluetooth" und "ohne Bluetooth" auf.
  · Ob ein besseres Geraet in den Artikel gehoert, merkt es nicht. Es meldet nur, wenn ein
    gezeigtes nicht mehr lieferbar ist oder unter 3,8 Sterne faellt.
  · Ob das Schild in der schmalen Zeile auch ohne den Satz der Karte verstanden wird, und ob ein
    Geraet in diesem Artikel an weniger Handys laeuft, als der Datenkern nennt. Das zweite gehoert
    als Text in den Eintrag unter VORAB. Dasselbe gilt fuer Tablets: Nennt eine Zeile eins, prueft es niemand.
"""
import glob
import html
import json
import os
import re

from fotokarte import esc, foto, preis, satz, sterne, voller_name, ziel
from kompat import ausschluss_kurz, laeuft_mit
from produktdaten import A6_SCHWELLE, bewertung, liste, spec_paare, stock, stock_label, text

# Schild -> Zeichen davor. Die Farbe allein traegt die Aussage nie. "wahl" wertet nicht, es sagt
# nur, fuer wen die Karte ist, und braucht deshalb kein Zeichen.
ZEICHEN = {'gut': '✓', 'offen': '?', 'geteilt': '±', 'schlecht': '✗', 'wahl': ''}
NOTIZ = 'Affiliate-Links · keine Zusatzkosten für dich'

# Produkt -> an welche Handys es passt und was es nicht kann. Haengt an jeder Kaufkarte.
PASST = {
    'scuf-nomad': 'Nur fürs iPhone. Er koppelt per Bluetooth, und viele Hüllen dürfen dranbleiben. '
                  'An Android passt er nicht.',
    'gamesir-g8-galileo': 'Passt an iPhone ab 15 und Android mit USB-C. Bluetooth hat er nicht, und eine dicke Hülle '
                          'muss ab.',
    'gamesir-x5-lite': 'Passt an iPhone ab 15 und Android mit USB-C. Bluetooth hat er nicht, Vibration laut einer '
                       'Rezension auch nicht.',
    'gamesir-g8-plus': 'Passt an iPhone ab 15 und Android mit USB-C. Bluetooth hat er nicht, und ein Leichtgewicht ist er auch nicht.',
    'backbone-one-2': 'Passt an iPhone ab 15 und an Android mit USB-C. Bluetooth hat er nicht, und Hall-Sticks nennt '
                      'das Angebot nicht.',
    'backbone-one-ps': 'Für ältere iPhones mit Lightning, bis zum iPhone 14. An Android und an neuere iPhones passt '
                       'er nicht.',
    'razer-kishi-v3': 'Passt an iPhone ab 15 und an Handys mit USB-C ab Android 14. Bluetooth hat er nicht.',
    'easysmx-m15': 'Passt an iPhone ab 15 und Android mit USB-C. Der Hersteller rät, die Hülle vorher abzunehmen.',
    'abxylute-s8': 'Koppelt per Bluetooth mit Android und iPhone, auch mit älteren iPhones (Lightning). Laut Angebot nicht fürs '
                   'Galaxy S25 Ultra, Galaxy Z Fold7, einige Xiaomi Ultra und Android 9 oder älter. Dein Handy lädt er beim Spielen nicht.',
    '8bitdo-ultimate-2c': 'Läuft am Kabel mit Android und Windows, nicht am iPhone. Eine Halterung fürs Handy hat er '
                          'nicht.',
    # „Nur für Android gebaut" stimmt nicht mehr: 8BitDo nennt inzwischen auch das iPhone, das Angebot bei Amazon nicht (kompat.IPHONE_OFFEN)
    '8bitdo-ultimate-mobile': 'Für Android-Handys von 100 bis 170 mm Länge, ein iPhone nennt das Angebot nicht. Koppelt per '
                              'Bluetooth. Eine Rezension klagt über verzögerte Tasten und driftende Sticks.',
    'marsgaming-mgp-bt2': 'Koppelt per Bluetooth mit iPhone und Android. Hall-Sticks nennt das Angebot nicht, und in '
                          'einer Rezension aus Deutschland gingen drei Tasten nicht.',
    'trust-gxt-rgb': 'Koppelt per Bluetooth mit iPhone und Android. L2 und R2 sind laut einer Rezension einfache '
                     'Tasten, das stört in Rennspielen.',
    # Der Rat zur Hülle steht nur in einem Galeriebild: „Verwenden Sie das Gerät nicht ohne Hülle, um Herunterfallen zu vermeiden" (gelesen am 30.12.2026)
    'abxylute-m4-snapon': 'Koppelt per Bluetooth mit iPhone und Android. Laut Angebot nicht für faltbare Handys. Hält nur per Magnet, der Hersteller '
                          'rät zu einer Hülle. Gebaut für Retro-Spiele, in 3D-Spielen fehlt den Sticks laut einer Rezension die Genauigkeit.',
    'risoka-finger-sleeves': 'Zehn Stück in einer Größe. Am Anfang sitzen sie laut einer Rezension sehr eng.',
    'wllhyf-sleeves': 'Zehn Stück in einer Größe. In einer Rezension aus den USA waren sie nach mehreren Einsätzen '
                      'verschlissen.',
    'ouligay-sleeves': '30 Stück in einer Größe. Einer Rezension sind sie zu klein, laut einer anderen passen sie an '
                       'alle Finger.',
    'ozkak-trigger-l1r1': 'Passt an Handys von 5 bis 13 mm Dicke, die Hülle zählt mit. Fürs iPad ist er nicht '
                          'gedacht.',
    'ozkak-trigger-set': 'Passt an Handys von 69 bis 90 mm Breite, die samt Hülle unter 12 mm dick sind. Er wiegt '
                         '350 g.',
    'ozkak-mini-portable': 'Passt nur an Handys ohne Hülle, 5 bis 9 mm dick.',
    'black-shark-funcooler': 'Hält nur per Magnet: Dein Handy braucht MagSafe, einen Magnetring oder einen '
                             'Magnetaufkleber. Er braucht Strom aus einem Netzteil oder einer Powerbank, und das '
                             'USB-C-Kabel dafür liegt nicht bei.',
}

# Seite -> Block -> [(slug, Art des Schilds, Schild, warum in diesem Artikel)]
KARTEN = {
    # Belege: brain/03-research/raw/messwerte/2026-12-29-gaming-handys.md
    'gaming-phones/index.html': {
        'kaufen': [
            ('ozkak-trigger-set', 'wahl', 'Lüfter, Auslöser und Akku in einem',
             'Griff, Lüfter und ein 4.000-mAh-Akku, der dein Handy beim Spielen lädt. Die vier Auslöser klappst du hoch, wenn du sie nicht brauchst.'),
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl als Controller',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset. Dein Handy kann beim Spielen laden.'),
            ('black-shark-funcooler', 'wahl', 'Nur kühlen', 'Wird mit einem Peltier-Element richtig kalt, statt nur zu pusten.'),
        ],
    },
    # Produktseiten, gebaut von gen_pages.py mit testlage.py
    'produkte/razer-kishi-ultra/index.html': {
        'kaufen': [
            ('razer-kishi-v3', 'wahl', 'Leichter, nur fürs Handy', 'In den Sticks stecken TMR-Sensoren, und das Handy lädt auch hier beim Spielen.'),
            ('gamesir-g8-plus', 'wahl', 'Hall auch in den Sticks', 'Er nimmt ebenfalls ein iPad mini auf und hat eine Kopfhörerbuchse.'),
            ('gamesir-x5-lite', 'wahl', 'Klein und günstig', 'Auch er hat Hall-Sticks, und sein Angebot nennt das iPad mini 6 und 7.'),
        ],
    },
    'produkte/scuf-nomad/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'Lädt das Handy beim Spielen',
             'Auch er hat Rücktasten, dazu eine Kopfhörerbuchse. Cult of Mac fand ihn in langen Runden bequemer als den Nomad, dafür ist er größer.'),
            ('abxylute-s8', 'wahl', 'Kabellos für weniger Geld', 'Auch er hat Hall-Sticks.'),
            ('gamesir-x5-lite', 'wahl', 'Klein und günstig', 'Auch er hat Hall-Sticks und steckt direkt am Handy.'),
        ],
    },
    'produkte/8bitdo-ultimate-mobile/index.html': {
        'kaufen': [
            ('abxylute-s8', 'wahl', 'Kabellos, auch fürs iPhone', 'Er nimmt Geräte bis 216 mm. Auch er hat Hall-Sticks und zwei Rücktasten, dazu ein Steuerkreuz zum Tauschen.'),
            ('gamesir-g8-galileo', 'wahl', 'Lädt das Handy beim Spielen', 'GameStar nennt ihn als Alternative mit Stecker. Er hat Rücktasten und eine Kopfhörerbuchse.'),
            ('gamesir-x5-lite', 'wahl', 'Klein und günstig', 'Auch er hat Hall-Sticks. Er steckt direkt am Handy, das beim Spielen laden kann.'),
        ],
    },
    'produkte/abxylute-s8/index.html': {
        'kaufen': [
            ('8bitdo-ultimate-mobile', 'wahl', 'Kabellos am Galaxy S25 Ultra', 'Bei Pocket Tactics saß das S25 Ultra samt fester Hülle darin. Auch er hat Hall-Sticks und zwei Rücktasten.'),
            ('gamesir-g8-galileo', 'wahl', 'Lädt das Handy beim Spielen',
             'Er steckt per USB-C am Handy und hat Rücktasten und eine Kopfhörerbuchse. Bei einem Käufer läuft damit am iPhone 15 Pro Max auch Xbox Cloud Gaming.'),
            ('gamesir-x5-lite', 'wahl', 'Auch fürs iPad mini', 'Auch er hat Hall-Sticks. Er steckt direkt am Gerät, das beim Spielen laden kann. Das Angebot nennt auch das iPad mini 6 und 7.'),
        ],
    },
    'blog/controller-fuer-call-of-duty-mobile/index.html': {
        'kaufen': [
            ('backbone-one-2', 'gut', 'Auf der offiziellen Liste',
             'Unsere erste Wahl für Call of Duty: Mobile.'),
            ('backbone-one-ps', 'gut', 'Auf der offiziellen Liste', ''),
            ('gamesir-g8-galileo', 'offen', 'Händler nennt CoD Mobile',
             'Wenn dir Hall-Sticks und belegbare Rücktasten wichtiger sind als die Liste.'),
            ('abxylute-s8', 'offen', 'Händler nennt CoD Mobile', ''),
        ],
        'stimmen': [
            ('razer-kishi-v3', 'gut', 'Läuft bei einem Käufer',
             'Am Galaxy S25 Ultra, gespielt wird darauf unter anderem Call of Duty.'),
            ('backbone-pro', 'gut', 'Läuft bei zwei Käufern',
             'Einer spielt damit am iPhone 17 Pro Max vor allem CoD Mobile.'),
            ('shanwan-bt-white', 'geteilt', 'Mal ja, mal nein',
             'Ein Käufer spielt mit dem weißen CoD, ein anderer mit dem schwarzen CoD Mobile. Bei einem dritten lief '
             'der weiße weder in CoD noch in PUBG.'),
            ('asus-rog-tessen', 'schlecht', 'Lief bei einem Käufer nicht',
             'In einer Rezension aus Spanien lief gar kein Spiel, auch Call of Duty nicht. Laut einer zweiten musst du '
             'manche Android-Spiele erst in den Einstellungen auf Controller umstellen.'),
            ('turtle-beach-atom', 'schlecht', 'Lief bei einem Käufer kaum',
             'CoD Mobile und PUBG Mobile gingen gar nicht oder sehr schlecht, Minecraft dagegen gut.'),
        ],
    },
    'blog/hall-effect-erklaert/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
            ('gamesir-x5-lite', 'wahl', 'Zum kleinen Preis',
             'Hall-Sticks im Teleskop-Format, und dein Handy lädt beim Spielen weiter.'),
            ('8bitdo-ultimate-2c', 'wahl', 'Fürs Sofa und den PC',
             'Ein klassisches Gamepad mit Hall-Sticks.'),
        ],
    },
    'blog/hall-effect-vs-tmr/index.html': {
        'kaufen': [
            ('razer-kishi-v3', 'wahl', 'Mit TMR-Sticks',
             'Dazu Hall-Effect in den Triggern und zwei belegbare Rücktasten.'),
            ('gamesir-g8-galileo', 'wahl', 'Mit Hall-Sticks',
             'Unsere erste Wahl, mit belegbaren Rücktasten und Klinke fürs Headset.'),
            ('gamesir-x5-lite', 'wahl', 'Hall-Sticks, kleiner Preis',
             'Klemmt ums Handy, und es lädt beim Spielen weiter.'),
        ],
    },
    'blog/gamesir-oder-backbone/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'Mehr Technik fürs Geld',
             'Unsere erste Wahl: Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
            ('gamesir-x5-lite', 'wahl', 'Zum kleinen Preis',
             'Der kleine GameSir, ebenfalls mit Hall-Sticks.'),
            ('backbone-one-2', 'wahl', 'Für App und Design',
             'Aus der kostenlosen Backbone-App startest du Spiele und Streaming-Dienste an einem Ort.'),
            ('backbone-one-ps', 'wahl', 'Für PS5 Remote Play, laut Sony',
             'Mit den Tasten der PlayStation.'),
        ],
    },
    'blog/guenstige-handy-controller/index.html': {
        'kaufen': [
            ('8bitdo-ultimate-2c', 'wahl', 'Fürs Sofa und den PC',
             'Ein klassisches Gamepad mit Hall-Sticks.'),
            ('gamesir-x5-lite', 'wahl', 'Für unterwegs',
             'Klemmt ums Handy, ohne Funkverzögerung und mit Hall-Sticks.'),
            ('8bitdo-ultimate-mobile', 'wahl', 'Kabellos an Android',
             'Hall-Sticks und Hall-Trigger, zwei Rücktasten, Turbo und Makros.'),
        ],
    },
    'blog/controller-iphone-15-16-usb-c/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset. In einer Rezension läuft er am 15 Pro Max mit '
             'Xbox Cloud Gaming, GeForce NOW und Fortnite.'),
            ('razer-kishi-v3', 'wahl', 'Wenn die Hülle dranbleibt',
             'Läuft laut Angebot mit den meisten gängigen Hüllen. In einer Rezension steckt ein 17 Pro Max samt Apples eigener '
             'Hülle darin, der Halt dürfte dort etwas straffer sein.'),
            ('backbone-one-2', 'wahl', 'Bis 18 Pro Max auf Apples Liste',
             'Aus der kostenlosen App startest du Spiele und Streaming-Dienste an einem Ort. Zusatzfunktionen kosten '
             'ein Abo.'),
            ('gamesir-x5-lite', 'wahl', 'Zum kleinen Preis',
             'Hall-Sticks im Teleskop-Format, und dein iPhone lädt beim Spielen weiter.'),
        ],
    },
    'blog/controller-iphone-duo/index.html': {
        'kaufen': [
            ('marsgaming-mgp-bt2', 'wahl', 'Fürs Duo auf dem Tisch',
             'Ein klassisches Gamepad für beide Hände. Die Halterung nimmst du ab, das Duo steht daneben oder davor.'),
            ('abxylute-s8', 'offen', 'Weit genug, ungetestet',
             'Geht bis 216 mm auf, das offene Duo braucht 165. Eine Rezension zum großen Bildschirm des Galaxy Z Fold7 ist '
             'begeistert, den Controller gab es dafür allerdings kostenlos.'),
            ('trust-gxt-rgb', 'offen', 'Laut Händler jede Größe',
             'Eine Rezension zur schwarzen Fassung nennt ihn perfekt für ein faltbares Handy, welches, steht nicht dabei.'),
        ],
    },
    'blog/controller-fuer-tablet/index.html': {
        'klammer': [
            ('gamesir-x5-lite', 'wahl', 'Kleine Tablets am USB-C',
             'Hält Geräte bis 213 mm, das Angebot nennt auch das iPad mini 6 und 7.'),
            ('abxylute-s8', 'wahl', 'Bis 8,8 Zoll, kabellos',
             'Hält Geräte bis 216 mm und hat Hall-Sticks. Am iPad läuft der Xbox Game Pass damit laut XiaomiToday nicht.'),
        ],
        'gamepad': [
            ('marsgaming-mgp-bt2', 'wahl', 'Für große Tablets',
             'Ein klassisches Gamepad. Den Ständer fürs Tablet brauchst du selbst, und Tablets nennt das Angebot '
             'nicht.'),
        ],
    },
    'blog/usb-c-vs-bluetooth/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'USB-C: erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
            ('gamesir-x5-lite', 'wahl', 'USB-C: kleiner Preis',
             'Hall-Sticks im Teleskop-Format, und dein Handy lädt beim Spielen weiter.'),
            ('abxylute-s8', 'wahl', 'Bluetooth: iPhone und Android',
             'Mit Hall-Sticks, auch für kleine Tablets bis 8,8 Zoll.'),
            ('8bitdo-ultimate-mobile', 'wahl', 'Bluetooth: für Android',
             'Hall-Sticks und Hall-Trigger, dazu zwei Rücktasten.'),
        ],
    },
    'blog/was-ist-ein-smartphone-controller/index.html': {
        'kaufen': [
            ('gamesir-x5-lite', 'wahl', 'Zum kleinen Preis',
             'Anstecken und losspielen, mit Hall-Sticks.'),
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
            ('abxylute-s8', 'wahl', 'Kabellos',
             'Nimmt dein Handy zwischen die Griffe und hat Hall-Sticks.'),
        ],
    },
    'blog/mobile-gaming-setup/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'wahl', 'Schritt 1: Controller',
             'Unsere erste Wahl, mit Hall-Sticks und belegbaren Rücktasten.'),
            ('wllhyf-sleeves', 'wahl', 'Schritt 2: Finger Sleeves',
             'Für alles, was du weiter auf dem Touchscreen spielst.'),
            ('ozkak-trigger-l1r1', 'wahl', 'Schritt 3: Trigger',
             'Vier Auslöser zum Aufstecken, für Shooter auf dem Touchscreen.'),
            ('black-shark-funcooler', 'wahl', 'Schritt 4: Kühler',
             'Nur wenn dein Handy beim Spielen heiß wird und ruckelt.'),
        ],
    },
    'blog/geschenke-fuer-mobile-gamer/index.html': {
        'kaufen': [
            ('risoka-finger-sleeves', 'wahl', 'Zum Wichteln',
             'Gegen schwitzige Daumen beim Spielen auf dem Touchscreen.'),
            ('gamesir-x5-lite', 'wahl', 'Handy mit USB-C',
             'Hall-Sticks im Teleskop-Format.'),
            ('abxylute-s8', 'wahl', 'Handy unbekannt', ''),
            ('gamesir-g8-galileo', 'wahl', 'Das große Geschenk',
             'Unsere erste Wahl, mit Hall-Sticks und belegbaren Rücktasten.'),
        ],
    },
    'blog/was-kostet-ein-handy-controller/index.html': {
        'kaufen': [
            ('8bitdo-ultimate-2c', 'wahl', 'Fürs Sofa und den PC',
             'Ein klassisches Gamepad mit Hall-Sticks.'),
            ('gamesir-x5-lite', 'wahl', 'Für unterwegs',
             'Klemmt ums Handy, mit Hall-Sticks.'),
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
        ],
    },
    'blog/huellen-kompatibilitaet/index.html': {
        'kaufen': [
            ('razer-kishi-v3', 'wahl', 'Für gängige Hüllen',
             'Laut Razer gehen die meisten. In einer Rezension passte eine Hülle aber gar nicht.'),
            ('trust-gxt-rgb', 'wahl', 'Auch mit dicker Hülle',
             'In einer Rezension passte ein Galaxy S25 Ultra samt Rugged Case.'),
            ('abxylute-m4-snapon', 'wahl', 'Mit MagSafe-Hülle',
             'Hat deine Hülle kein MagSafe, klebst du den beiliegenden Ring darauf.'),
            ('marsgaming-mgp-bt2', 'wahl', 'Handy in der Halterung',
             'Kein Stecker muss durch die Hülle. Die Halterung fasst Handys bis 7 Zoll.'),
        ],
    },
    'blog/controller-mit-handy-verbinden/index.html': {
        'kaufen': [
            ('gamesir-x5-lite', 'wahl', 'Stecken statt koppeln',
             'Zum kleinen Preis, mit Hall-Sticks.'),
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
            ('abxylute-s8', 'wahl', 'Auch fürs ältere iPhone', ''),
        ],
    },
    'blog/controller-verbindet-nicht/index.html': {
        'kaufen': [
            ('gamesir-x5-lite', 'wahl', 'Zum kleinen Preis',
             'Hall-Sticks im Teleskop-Format, und dein Handy lädt beim Spielen weiter.'),
            ('gamesir-g8-galileo', 'wahl', 'Unsere erste Wahl',
             'Hall-Sticks, belegbare Rücktasten und eine Klinke fürs Headset.'),
        ],
    },
    'blog/finger-sleeves-sinnvoll/index.html': {
        'kaufen': [
            ('risoka-finger-sleeves', 'wahl', 'Unsere erste Wahl',
             'Am besten bewertet unter unseren Sets.'),
            ('wllhyf-sleeves', 'wahl', 'Zum Ausprobieren',
             'Eine Rezension lobt, dass sie fest sitzen und die Form behalten.'),
            ('ouligay-sleeves', 'wahl', 'Viele zum Wechseln',
             'Zwei Rezensionen loben, wie lange sie halten.'),
        ],
    },
    'blog/handy-kuehler-sinnvoll/index.html': {
        'kaufen': [
            ('black-shark-funcooler', 'wahl', 'Der einzige, den wir empfehlen',
             'Kühlt mit einem Peltier-Element.'),
        ],
    },
    'blog/trigger-erlaubt-pubg/index.html': {
        'kaufen': [
            ('ozkak-trigger-l1r1', 'wahl', 'Bis 13 mm samt Hülle',
             'Vier Auslöser an zwei Klemmen.'),
            ('ozkak-trigger-set', 'wahl', 'Mit Lüfter und Powerbank',
             'Ein Griff mit vier Auslösern, der dein Handy beim Spielen lädt.'),
            ('ozkak-mini-portable', 'wahl', 'Kleiner Einstieg',
             'Zwei Auslöser, ohne Kopplung und ohne Akku.'),
        ],
    },
    'blog/gta-6-auf-dem-handy/index.html': {
        'ps5': [
            ('gamesir-g8-galileo', 'gut', 'Android, laut GamesRadar+',
             'Unter Android schaltest du ihn vorher in den PS-Modus. GamesRadar+ nutzte ihn rund einen Monat lang am Galaxy S22+ für die PS5. Laut GGRecon lief er auch am '
             'iPhone 15 Pro Max.'),
            ('abxylute-s8', 'gut', 'Android und iPhone, laut XiaomiToday',
             'Schalte ihn vorher in den PS-Modus. XiaomiToday hat mit Android-Handys getestet, nennt aber kein Modell. Von einem iPhone im Test '
             'steht dort nichts.'),
            ('backbone-one-ps', 'gut', 'iPhone bis 14, steht auf Sonys Liste',
             'Mit den Tasten der PlayStation.'),
        ],
        'xbox': [
            ('trust-gxt-rgb', 'offen', 'Händler nennt Remote Play der Xbox',
             'Ein Käufer der schwarzen Fassung nutzt ihn am iPhone 16 für Xbox Cloud Gaming. Das ist ein anderer Weg als Remote Play. Bei einem anderen '
             'Käufer ging er in manchen Android-Spielen nicht.'),
            ('gamesir-g8-galileo', 'offen', 'Händler nennt Remote Play',
             'Ein Käufer nutzt ihn am iPhone 15 Pro Max für Xbox Cloud Gaming. Auch das ist ein anderer Weg.'),
        ],
    },
    # Auf dem Schild steht, fuer welches Handy, und wer sagt, dass es mit PS Remote Play geht. scripts/remoteplay.py prueft es gegen WISSEN,
    # auch im Block 'ps5' des GTA-6-Artikels
    'blog/ps5-auf-dem-handy-spielen/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'gut', 'Android, laut GamesRadar+',
             'Unter Android schaltest du ihn vorher in den PS-Modus. GamesRadar+ nutzte ihn rund einen Monat lang am Galaxy S22+ für die PS5. Laut GGRecon lief er auch am '
             'iPhone 15 Pro Max.'),
            ('abxylute-s8', 'gut', 'Android und iPhone, laut XiaomiToday',
             'Schalte ihn vorher in den PS-Modus. XiaomiToday hat mit Android-Handys getestet, nennt aber kein Modell. Von einem iPhone im Test '
             'steht dort nichts.'),
            ('backbone-one-2', 'gut', 'iPhone, laut TechRadar',
             'Unter Android nimm ihn dafür nicht: Dort geht laut TechRadar nur die PlayStation Edition. Ob TechRadar die 2. Generation meint, steht dort nicht.'),
            ('backbone-one-ps', 'gut', 'iPhone bis 14, steht auf Sonys Liste',
             'Mit den Tasten der PlayStation.'),
            ('scuf-nomad', 'gut', 'iPhone, laut GamingBible',
             'Im Test war das iPhone per Remote Play mit der PS5 verbunden. Ein PS5-Spiel nennt der Test nicht.'),
        ],
    },
    'blog/cloud-gaming-smartphone/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'gut', 'Läuft mit Xbox und GeForce NOW',
             'So berichtet es ein Käufer mit iPhone 15 Pro Max. GamesRadar+ nutzte ihn am Galaxy S22+ rund einen Monat lang für Xbox Cloud Gaming und im PS-Modus für die PS5.'),
            ('gamesir-x5-lite', 'gut', 'Vom Game Pass sofort erkannt',
             'So berichtet es ein Käufer, auch über Amazon Luna. Sein Handy kennen wir nicht. Bei einem anderen gingen am iPhone '
             'die meisten Spiele nicht.'),
            ('backbone-one-2', 'gut', 'NVIDIA nennt Backbone One',
             'Der Name steht in der Liste für Android, die Generation nicht. Auch Xbox nennt Backbone.'),
            ('trust-gxt-rgb', 'wahl', 'Für iPhones ohne USB-C',
             'Ein Käufer der schwarzen Fassung spielt damit am iPhone 16 über Xbox Cloud Gaming. PS Remote Play soll unter Android nicht gehen, schreibt ein anderer.'),
            # XiaomiToday, Tabelle „Gaming Scenario": Xbox Game Pass am Android-Handy ja, an iPhone und iPad nein. GeForce NOW an beiden (gelesen am 30.12.2026)
            ('abxylute-s8', 'geteilt', 'An iPhone und iPad ohne Game Pass',
             'Laut XiaomiToday geht der Xbox Game Pass damit nur mit Android, GeForce NOW auch an iPhone und iPad. Ein kleines Tablet bis 8,8 Zoll passt hinein.'),
        ],
    },
    # Was Kaeufer mit dem Controller spielen, gelesen an den Abzuegen vom Juli 2026
    'blog/welche-spiele-controller/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'gut', 'Fortnite',
             'Ein Käufer spielt es direkt auf dem iPhone 15 Pro Max und lädt das Handy dabei.'),
            ('razer-kishi-v3', 'gut', 'Fortnite und Call of Duty',
             'Ein Käufer spielt beides am Galaxy S25 Ultra, dazu Where Winds Meet. Ein anderer spielt damit Roblox.'),
            ('abxylute-s8', 'gut', 'Minecraft und Diablo Immortal',
             'Minecraft läuft bei einem Käufer unter Android, Diablo Immortal bei einem anderen am iPhone 17. Beide haben die blaue Fassung.'),
            ('easysmx-m15', 'gut', 'Genshin Impact und Wuthering Waves',
             'Bei einem Käufer laufen beide im Xbox-Modus: zwei Sekunden Fn und X drücken. Welches Handy er nutzt, wissen wir nicht.'),
            ('abxylute-m4-snapon', 'gut', 'Rainbow Six Mobile und Asphalt',
             'Ein Käufer spielt beide am Google Pixel, er musste sich aber erst an die Tasten gewöhnen.'),
            ('gamesir-x5-lite', 'geteilt', 'Mal gut, mal nicht',
             'Bei einem Käufer wurde er in den installierten Apps sofort erkannt. Ein anderer schreibt, am iPhone '
             'gingen die meisten Spiele nicht.'),
        ],
    },
    # Auf dem Schild steht das Handy aus der Rezension, gelesen an den Abzuegen vom Juli 2026
    'blog/controller-samsung-galaxy/index.html': {
        'kaufen': [
            ('gamesir-g8-galileo', 'gut', 'Läuft am Galaxy A55',
             'Unsere erste Wahl zum Einstecken. Laut der Rezension ließe er sich sogar noch weiter ausziehen.'),
            ('gamesir-x5-lite', 'gut', 'Läuft am Galaxy S25',
             'Einstecken und losspielen, heißt es in einer Rezension aus den USA. Auch mit großen Händen sei er bequem.'),
            ('razer-kishi-v3', 'gut', 'Läuft am Galaxy S25 Ultra',
             'Gespielt werden dort Fortnite, Call of Duty und Where Winds Meet.'),
            ('trust-gxt-rgb', 'gut', 'S25 Ultra samt dicker Hülle',
             'Mit Rugged Case bleibt sogar etwas Platz. In einer anderen Rezension passt ein S26 Ultra mit ESR-Hülle genau hinein.'),
            ('8bitdo-ultimate-mobile', 'gut', 'Läuft am Galaxy S24 Ultra',
             'Dort verbindet er sich schnell und ohne Aussetzer. Am Z Fold7 lobt ein anderer Käufer den festen Halt, ob auf- '
             'oder zugeklappt, steht nicht dabei.'),
            ('abxylute-s8', 'geteilt', 'Z Fold7: Angebot sagt nein',
             'Eine Rezension zum Z Fold7 ist begeistert, der Controller war dafür kostenlos. Als passend nennt das Angebot die '
             'Reihen S22, S23 und S24.'),
        ],
    },
}


def _spez(p, anfang):
    return ' '.join(v for k, v in spec_paare(p) if k.startswith(anfang))


def _hall(p):
    return 'Hall' in _spez(p, 'Stick')


def _nur_kabel(p):
    return 'USB-C' in _spez(p, 'Verb') and not re.search(r'BT|Bluetooth', _spez(p, 'Verb'))


# Jeder Artikel fuehrt zu Geraeten, die wir empfehlen. Wo das (noch) nicht geht, steht hier der Grund.
OHNE_KARTEN = {
}

# Seite -> [(Satz, Block, gilt er fuer die Produkte dieses Blocks?)]. Steht der Satz nicht mehr im
# Artikel, muss auch die Zeile hier weg.
UEBER_ALLE = {
    'blog/guenstige-handy-controller/index.html': [
        ('Alle drei haben Hall-Sticks', 'kaufen', lambda k: len(k) == 3 and all(map(_hall, k)))],
    'blog/usb-c-vs-bluetooth/index.html': [
        ('Zwei stecken am USB-C-Anschluss, zwei koppeln per Bluetooth', 'kaufen',
         lambda k: [_nur_kabel(p) for p in k] == [True, True, False, False]
         and all('Bluetooth' in _spez(p, 'Verb') for p in k[2:])),
        ('Alle vier haben Hall-Sticks', 'kaufen', lambda k: len(k) == 4 and all(map(_hall, k)))],
    'blog/controller-iphone-15-16-usb-c/index.html': [
        ('Alle vier nehmen dein iPhone zwischen die Griffe und stecken direkt am USB-C-Anschluss', 'kaufen',
         lambda k: len(k) == 4 and all(_nur_kabel(p) and 'ios' in liste(p, 'worksOn') for p in k)),
        ('Bluetooth hat keiner von ihnen', 'kaufen', lambda k: all(map(_nur_kabel, k)))],
    'blog/hall-effect-erklaert/index.html': [
        ('Drei der Hall-Modelle stehen hier', 'kaufen', lambda k: len(k) == 3 and all(map(_hall, k)))],
    'blog/controller-verbindet-nicht/index.html': [
        ('Nie wieder koppeln: Controller mit Stecker', 'kaufen', lambda k: all(map(_nur_kabel, k)))],
    'blog/geschenke-fuer-mobile-gamer/index.html': [
        ('Vier Geschenke für vier Fälle', 'kaufen', lambda k: len(k) == 4)],
    'blog/huellen-kompatibilitaet/index.html': [
        ('Vier Modelle, wenn die Hülle dranbleiben soll', 'kaufen', lambda k: len(k) == 4)],
    'blog/mobile-gaming-setup/index.html': [
        ('Alle vier Teile auf einen Blick', 'kaufen', lambda k: len(k) == 4)],
    'blog/was-ist-ein-smartphone-controller/index.html': [
        ('Drei Modelle für den Anfang', 'kaufen', lambda k: len(k) == 3)],
    'blog/was-kostet-ein-handy-controller/index.html': [
        ('Drei Modelle, die wir empfehlen', 'kaufen', lambda k: len(k) == 3)],
    'blog/finger-sleeves-sinnvoll/index.html': [
        ('Unsere drei Empfehlungen', 'kaufen', lambda k: len(k) == 3)],
    'blog/handy-kuehler-sinnvoll/index.html': [
        ('Wir empfehlen nur einen', 'kaufen', lambda k: len(k) == 1)],
    'blog/welche-spiele-controller/index.html': [
        ('was Käufer mit diesen sechs Controllern spielen', 'kaufen', lambda k: len(k) == 6)],
    'blog/ps5-auf-dem-handy-spielen/index.html': [
        ('Diese fünf würden wir ausprobieren', 'kaufen', lambda k: len(k) == 5)],
    'blog/controller-iphone-duo/index.html': [
        ('Drei Controller, die infrage kommen', 'kaufen', lambda k: len(k) == 3),
        ('Drei mit Bluetooth kommen fürs Duo infrage', 'kaufen', lambda k: len(k) == 3),
        ('Zu den drei Controllern', 'kaufen', lambda k: len(k) == 3),
        ('Bei den beiden Klemmen kann der rechte Griff', 'kaufen',
         lambda k: sum(bool(_spez(p, 'Handylänge')) or 'Teleskop' in _spez(p, 'Bauform') for p in k) == 2),
        ('Alle drei koppeln per Bluetooth', 'kaufen', lambda k: len(k) == 3 and all(
            'ios' in liste(p, 'worksOn') and 'Bluetooth' in (_spez(p, 'Am Handy') or _spez(p, 'Verb')) for p in k))],
    'blog/controller-samsung-galaxy/index.html': [
        ('Sechs Controller, die laut Rezensionen an einem Galaxy laufen', 'kaufen',
         lambda k: len(k) == 6 and all('android' in liste(p, 'worksOn') for p in k))],
    # Gelesen an den Vergleichstabellen in den Juli-Abzuegen, nur fuer diese drei: Ozkak AK28, AK77 und AK13
    'blog/trigger-erlaubt-pubg/index.html': [
        ('Die folgenden drei haben laut den Vergleichstabellen des Händlers kein Schnellfeuer', 'kaufen',
         lambda k: sorted(text(p, 'asin') for p in k) == ['B07ZQ9G7ZX', 'B086JPTLDD', 'B0BGR4DGSQ'])],
}


def marken(name):
    return (f'<!-- ARTIKELKARTEN:{name}:START (scripts/artikelkarten.py) -->',
            f'<!-- ARTIKELKARTEN:{name}:ENDE -->')


def _schild(art, wort):
    return f'<span class="karten-schild {art}">{(ZEICHEN[art] + " " + esc(wort)).strip()}</span>'


def kaufsatz(slug, warum):
    """Der Satz auf der Kaufkarte: warum hier, dann woran es passt und was es nicht kann."""
    return f'{warum} {PASST[slug]}'.strip()


def karte_kaufen(p, art, wort, warum):
    """Eine Empfehlung: Schild, Foto, Name, Bewertung, Satz, Preis, Kaufknopf."""
    return (f'<div class="kauf-karte">{_schild(art, wort)}\n'
            f'<a class="kauf-geraet" href="{esc(ziel(p))}">'
            f'<span class="duell-bild" aria-hidden="true">{foto(p)}</span>'
            f'<span class="kauf-name">{esc(voller_name(p))}</span></a>\n'
            f'<span class="kauf-wertung">{esc(sterne(p))}</span>\n'
            f'<p class="kauf-satz">{satz(kaufsatz(text(p, "slug"), warum))}</p>\n'
            f'<div class="kauf-fuss"><b>{satz(text(p, "price"))}</b>'
            f'<a class="btn btn-primary" data-asin="{esc(text(p, "asin"))}" '
            f'data-product="{esc(text(p, "slug"))}" href="#">Kaufen →</a><small>Affiliate-Link</small></div></div>')


def karte_stimme(p, art, wort, was):
    """Eine Kaeuferstimme: ohne Kaufknopf, der Name fuehrt auf unsere Seite."""
    werte = [w for w in (preis(p), sterne(p, kurz=True)) if w]
    wert, _ = bewertung(p)
    if wert is not None and wert < A6_SCHWELLE:
        werte.append('keine Empfehlung von uns')
    return (f'<li class="stimme"><span class="duell-bild" aria-hidden="true">{foto(p)}</span>\n'
            f'<div><div class="stimme-kopf"><a href="{esc(ziel(p))}">{esc(voller_name(p))}</a>{_schild(art, wort)}</div>\n'
            f'<p class="stimme-satz">{satz(was)}</p>\n<small>{satz(" · ".join(werte))}</small></div></li>')


def inhalt(name, karten, by):
    """Das HTML eines Blocks. KeyError, wenn ein Slug nicht (mehr) existiert."""
    if name == 'stimmen':
        return ('<ul class="stimmen-liste">\n'
                + '\n'.join(karte_stimme(by[slug], *rest) for slug, *rest in karten) + '\n</ul>')
    klasse = {1: 'kauf-liste eine', 3: 'kauf-liste drei'}.get(len(karten), 'kauf-liste')
    return (f'<div class="{klasse}">\n'
            + '\n'.join(karte_kaufen(by[slug], *rest) for slug, *rest in karten)
            + f'\n</div>\n<p class="kauf-notiz">{NOTIZ}</p>')


# ---------- Empfehlung vorab (P-28, seit 23.12.2026) ----------
# Bis zum ersten Kaufknopf eines Artikels las man im Median 677 Woerter, am Handy waren das in den 17 Artikeln unten gut 5.400 Pixel. Deshalb stehen ein bis drei Geraete aus den
# Kaufkarten desselben Artikels schmal unter der Direkt-Antwort. Schild, Preis und Handys kommen von dort und aus dem Datenkern, hier steht nur,
# welche es sind und was darueber steht. Warum gerade die, sagt die Karte weiter unten, dorthin fuehrt „Mehr dazu".
# Ein Eintrag ist ein Slug oder (Slug, {'passt': …, 'schild': …}), wenn die Zeile hier etwas anderes sagen muss: `passt`, weil das Geraet in diesem
# Artikel an weniger Handys laeuft, als der Datenkern nennt, `schild`, weil das Schild ohne die Ueberschrift seiner Karte in der Luft haengt.
VORAB = {
    'gaming-phones/index.html': ('Zum Nachrüsten', ['ozkak-trigger-set', 'gamesir-g8-galileo', 'black-shark-funcooler']),
    'blog/cloud-gaming-smartphone/index.html': ('Passende Controller', ['gamesir-g8-galileo', 'gamesir-x5-lite', 'trust-gxt-rgb']),
    'blog/controller-fuer-call-of-duty-mobile/index.html': ('Passende Controller', ['backbone-one-2', 'backbone-one-ps']),
    'blog/controller-fuer-tablet/index.html': ('Passende Controller', [
        'gamesir-x5-lite', 'abxylute-s8', ('marsgaming-mgp-bt2', {'passt': 'iPhone, Android. Tablets nennt das Angebot nicht, ein Ständer fehlt'})]),
    'blog/controller-mit-handy-verbinden/index.html': ('Noch keinen Controller?', ['gamesir-x5-lite']),
    'blog/controller-iphone-15-16-usb-c/index.html': ('Steckt direkt am iPhone', ['gamesir-g8-galileo', 'gamesir-x5-lite', 'razer-kishi-v3']),
    'blog/controller-iphone-duo/index.html': ('Mit Bluetooth, also ohne Stecker', [
        'marsgaming-mgp-bt2', ('abxylute-s8', {'schild': 'Griffe: weit genug, nicht getestet'})]),
    'blog/controller-samsung-galaxy/index.html': ('Am Galaxy erprobt, laut Rezensionen', ['gamesir-g8-galileo', 'gamesir-x5-lite', 'razer-kishi-v3']),
    'blog/finger-sleeves-sinnvoll/index.html': ('Zwei Sets, die wir empfehlen', ['risoka-finger-sleeves', 'wllhyf-sleeves']),
    'blog/gamesir-oder-backbone/index.html': ('Unsere Empfehlung', ['gamesir-g8-galileo', 'backbone-one-2']),
    'blog/gta-6-auf-dem-handy/index.html': ('Zum Streamen von der Konsole', [
        ('gamesir-g8-galileo', {'schild': 'PS5: im PS-Modus, laut GamesRadar+'}), ('backbone-one-ps', {'schild': 'PS5: steht auf Sonys Liste'}),
        ('trust-gxt-rgb', {'schild': 'Xbox: Händler nennt Remote Play'})]),
    'blog/hall-effect-erklaert/index.html': ('Controller mit Hall-Sticks', ['gamesir-g8-galileo', 'gamesir-x5-lite']),
    'blog/hall-effect-vs-tmr/index.html': ('Von jeder Technik einer', ['razer-kishi-v3', 'gamesir-g8-galileo']),
    'blog/handy-kuehler-sinnvoll/index.html': ('Wenn du kühlen willst', ['black-shark-funcooler']),
    'blog/huellen-kompatibilitaet/index.html': ('Wenn die Hülle dranbleibt', ['razer-kishi-v3', 'trust-gxt-rgb', 'abxylute-m4-snapon']),
    'blog/ps5-auf-dem-handy-spielen/index.html': ('Passende Controller', [
        ('gamesir-g8-galileo', {'schild': 'Im PS-Modus, laut GamesRadar+'}), ('abxylute-s8', {'schild': 'Im PS-Modus, laut XiaomiToday'}),
        ('backbone-one-ps', {'schild': 'Steht auf Sonys Liste'})]),
    'blog/usb-c-vs-bluetooth/index.html': ('Von jeder Sorte einer', ['gamesir-g8-galileo', 'abxylute-s8']),
    'blog/was-ist-ein-smartphone-controller/index.html': ('Drei für den Anfang', ['gamesir-x5-lite', 'gamesir-g8-galileo', 'abxylute-s8']),
    'blog/was-kostet-ein-handy-controller/index.html': ('Unsere Empfehlungen', ['8bitdo-ultimate-2c', 'gamesir-x5-lite', 'gamesir-g8-galileo']),
    'blog/welche-spiele-controller/index.html': ('Damit spielen Käufer', ['gamesir-g8-galileo', 'abxylute-s8', 'easysmx-m15']),
}
# Slug -> was statt der Handys aus dem Datenkern in der Zeile steht, auf jeder Seite.
KURZ = {
    '8bitdo-ultimate-2c': 'Android am Kabel, ohne Halterung fürs Handy',
    'black-shark-funcooler': 'Hält nur per Magnet: MagSafe oder Magnetring',
    'ozkak-trigger-set': 'Handys von 69 bis 90 mm Breite, samt Hülle unter 12 mm dick',
    'risoka-finger-sleeves': 'Zehn Stück in einer Größe',
    'wllhyf-sleeves': 'Zehn Stück in einer Größe',
}
# Seite -> Grund. Der erste Kaufknopf kommt hier ohne schmale Zeile frueh genug, oder ein Link fuehrt zu den Karten.
OHNE_VORAB = {
    'blog/geschenke-fuer-mobile-gamer/index.html': 'Die Kaufkarten kommen nach 290 Woertern.',
    'blog/guenstige-handy-controller/index.html': 'Die Kaufkarten kommen nach 270 Woertern.',
    'blog/mobile-gaming-setup/index.html': 'Die Kaufkarten kommen nach 230 Woertern.',
    'blog/controller-verbindet-nicht/index.html': 'Wer hier landet, will erst Hilfe. Unter den Kacheln fuehrt ein Link zu den Modellen mit Stecker.',
    'blog/trigger-erlaubt-pubg/index.html': 'Erst das Risiko einer Sperre, dann der Kauf. Unter der Direkt-Antwort fuehrt ein Link zu den drei Triggern.',
}
HOECHSTENS = 320    # Woerter vor dem ersten Kaufknopf oder vor dem Link zu den Kaufkarten


def _vorab_karte(seite, slug):
    """(art, Schild) der Kaufkarte dieses Geraets im selben Artikel, oder None."""
    return next(((art, wort) for name, karten in KARTEN.get(seite, {}).items() if name != 'stimmen'
                 for s, art, wort, *_ in karten if s == slug), None)


def vorab_ziel(seite, s):
    """Die id der Ueberschrift ueber der ersten Kaufkarte, oder ''."""
    stellen = [s.index(marken(name)[0]) for name in KARTEN.get(seite, {}) if name != 'stimmen' and marken(name)[0] in s]
    koepfe = re.findall(r'<h2\b([^>]*)>', s[:min(stellen)]) if stellen else []
    m = re.search(r'\bid="([^"]+)"', koepfe[-1]) if koepfe else None
    return m.group(1) if m else ''


def zeile_vorab(p, art, wort, *passt, name=''):
    """Eine Zeile: Schild, Foto, Name, an welche Handys, Bewertung, Preis, Kaufknopf. `name` ersetzt den vollen Namen."""
    return (f'<li>{_schild(art, wort)}\n'
            f'<a class="vorab-bild" href="{esc(ziel(p))}" tabindex="-1" aria-hidden="true"><span class="duell-bild">{foto(p)}</span></a>\n'
            f'<a class="vorab-name" href="{esc(ziel(p))}">{esc(name or voller_name(p))}</a>\n'
            f'<small>{"".join(f"<span>{satz(x)}</span> " for x in passt)}<span>{esc(sterne(p, kurz=True))}</span></small>\n'
            f'<div class="vorab-kauf"><b>{satz(text(p, "price"))}</b><a class="btn btn-primary vorab-knopf" data-asin="{esc(text(p, "asin"))}" '
            f'data-product="{esc(text(p, "slug"))}" href="#">Kaufen →</a><span class="vorab-affi">Affiliate-Link</span></div></li>')


def vorab(seite, s, by):
    """(HTML des Blocks, [Befunde])."""
    titel, eintraege = VORAB[seite]
    fehler, zeilen, ziel_id = [], [], vorab_ziel(seite, s)
    if not ziel_id:
        fehler.append('die Ueberschrift ueber der ersten Kaufkarte braucht eine id, „Mehr dazu" fuehrt dorthin')
    for eintrag in eintraege:
        slug, anders = (eintrag, {}) if isinstance(eintrag, str) else eintrag
        karte = _vorab_karte(seite, slug)
        if slug not in by or not karte:
            fehler.append(f'"{slug}" steht in VORAB, hat in diesem Artikel aber keine Kaufkarte, die sagt, warum')
            continue
        passt = anders.get('passt') or KURZ.get(slug) or laeuft_mit(by[slug])
        if not passt:
            fehler.append(f'"{slug}" ist Zubehoer und braucht einen Eintrag in KURZ')
        zeilen.append(zeile_vorab(by[slug], karte[0], anders.get('schild') or karte[1], *(x for x in (passt, ausschluss_kurz(by[slug])) if x)))
    if fehler:
        return '', fehler
    return (f'<aside class="vorab" aria-label="{esc(titel)}">\n<div class="vorab-kopf"><strong>{esc(titel)}</strong> '
            f'<a href="#{esc(ziel_id)}">Mehr dazu ↓</a></div>\n<ul>\n' + '\n'.join(zeilen) + f'\n</ul>\n<p class="kauf-notiz">{NOTIZ}</p>\n</aside>'), []


def setze_vorab(seite, s, by):
    """(neuer Text, [Befunde]) fuer den Block unter der Direkt-Antwort."""
    if seite not in VORAB:
        return s, []
    start, ende = marken('vorab')
    if s.count(start) != 1 or s.count(ende) != 1 or s.index(start) > s.index(ende):
        return s, ['die Platzhalter fuer "vorab" stehen nicht genau einmal und in der richtigen Reihenfolge im Artikel']
    block, fehler = vorab(seite, s, by)
    if fehler:
        return s, fehler
    return s[:s.index(start) + len(start)] + '\n' + block + '\n' + s[s.index(ende):], []


def setze(s, bloecke, by):
    """(neuer Text, [Befunde]) fuer eine Seite."""
    befunde = []
    for name, karten in bloecke.items():
        start, ende = marken(name)
        if s.count(start) != 1 or s.count(ende) != 1 or s.index(start) > s.index(ende):
            befunde.append(f'die Platzhalter fuer "{name}" stehen nicht genau einmal und in der '
                           f'richtigen Reihenfolge im Artikel')
            continue
        fehlend = [slug for slug, *_ in karten if slug not in by]
        if fehlend:
            befunde.append(f'"{name}" nennt {", ".join(fehlend)}, das Produkt gibt es nicht')
            continue
        ohne = [slug for slug, *_ in karten if name != 'stimmen' and slug not in PASST]
        if ohne:
            befunde.append(f'{", ".join(ohne)} steht mit Kaufknopf im Artikel, in artikelkarten.PASST fehlt '
                           f'aber, an welche Handys es passt und was es nicht kann')
            continue
        if any(art not in ZEICHEN for _, art, *_ in karten):       # regelbruch() nennt, welche
            continue
        i, j = s.index(start) + len(start), s.index(ende)
        s = s[:i] + '\n' + inhalt(name, karten, by) + '\n' + s[j:]
    return s, befunde


# Preis und Sterne stehen schon auf der Karte, aus dem Datenkern. Im Satz wuerden sie altern.
ZAHL_IM_SATZ = re.compile(r'\d\s*(?:€|Euro|Stern(?:en?)?\b)|\d,\d von 5')


def regelbruch(name, karten, by):
    """§A6: Was wir zum Kauf empfehlen, hat 3,8 Sterne, ist lieferbar und sagt, woran es passt."""
    aus = []
    slugs = [slug for slug, *_ in karten]
    aus += [f'{slug} steht zweimal im Block "{name}"' for slug in sorted(set(slugs)) if slugs.count(slug) > 1]
    for slug, art, *rest in karten:
        if art not in ZEICHEN:
            aus.append(f'{slug}: die Schildart "{art}" gibt es nicht')
        p = by.get(slug)
        if p is None or name == 'stimmen':
            continue
        if ZAHL_IM_SATZ.search(' '.join([*rest, PASST.get(slug, '')])):
            aus.append(f'{slug}: Preis oder Sterne stehen im Schild oder Satz der Kaufkarte. Sie kommen aus '
                       f'products.json und stehen schon darunter')
        wert, _ = bewertung(p)
        if wert is None or wert < A6_SCHWELLE:
            aus.append(f'{slug} hat {wert} Sterne und steht mit Kaufknopf im Artikel. Unter '
                       f'{A6_SCHWELLE} empfehlen wir nichts')
        if stock(p) != 'ja':
            aus.append(f'{slug} ist nicht regulaer lieferbar und steht mit Kaufknopf im Artikel. '
                       f'Ein anderes Geraet eintragen')
    return aus


def ueber_alle(seite, s, by):
    """Stimmt, was der Artikel ueber alle Karten eines Blocks sagt? Und wer ist "Unsere erste Wahl"?"""
    aus = []
    lesbar = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s)))
    for behauptung, name, gilt in UEBER_ALLE.get(seite, []):
        karten = [by[slug] for slug, *_ in KARTEN.get(seite, {}).get(name, []) if slug in by]
        if behauptung not in lesbar:
            aus.append(f'„{behauptung}" steht nicht mehr im Artikel, die Zeile in artikelkarten.UEBER_ALLE auch entfernen')
        elif not gilt(karten):
            aus.append(f'„{behauptung}" stimmt laut products.json nicht fuer die Karten im Block "{name}"')
    for name, karten in KARTEN.get(seite, {}).items():
        for slug, _, schild, *_ in karten:
            p = by.get(slug)
            if (p is not None and text(p, 'type') == 'controller' and re.search(r'(?i)\berste Wahl$|testsieger', schild)
                    and not text(p, 'claim').startswith('Unser Testsieger')):
                aus.append(f'{slug} heisst im Artikel „{schild}", unser Testsieger laut products.json ist ein anderer')
    return aus


def lade():
    with open('assets/data/products.json', encoding='utf-8') as f:
        return {text(p, 'slug'): p for p in json.load(f) if isinstance(p, dict)}


def ohne_bloecke(s):
    return re.sub(r'<!-- ARTIKELKARTEN:\w+:START.*?<!-- ARTIKELKARTEN:\w+:ENDE -->', ' ', s, flags=re.S)


def handys(p, lesbar):
    """Sagt die Kaufkarte ueber die Handys dasselbe wie der Datenkern? Nur Controller."""
    if text(p, 'type') != 'controller':
        return []
    lesbar = lesbar.replace(voller_name(p), ' ')      # „abxylute S8 Bluetooth Controller" ist noch keine Aussage
    kann = liste(p, 'worksOn')
    verb = _spez(p, 'Verb')
    aus = []
    if 'ios' not in kann and not re.search(r'nicht (?:am|fürs|ans) iPhone|ein iPhone nennt das Angebot nicht', lesbar):
        aus.append('passt laut products.json nicht ans iPhone, die Kaufkarte sagt es nicht')
    if 'android' not in kann and not re.search(r'An Android[^.]*passt er nicht', lesbar):
        aus.append('passt laut products.json nicht an Android, die Kaufkarte sagt es nicht')
    if 'ios' in kann and (_nur_kabel(p) or _spez(p, 'iPhone') == '15+') and 'iPhone ab 15' not in lesbar:
        aus.append('steckt per USB-C, die Kaufkarte sagt nicht, dass er erst ans iPhone ab 15 passt')
    if 'Lightning' in verb and not re.search(r'Lightning[^.]*iPhone 14', lesbar):
        aus.append('steckt per Lightning, die Kaufkarte sagt nicht, dass er nur bis zum iPhone 14 passt')
    funk = re.search(r'BT|Bluetooth', verb)
    if funk and 'USB-C' not in verb and 'Bluetooth' not in lesbar:
        aus.append('koppelt per Bluetooth, die Kaufkarte sagt es nicht')
    if _nur_kabel(p) and 'Bluetooth hat er nicht' not in lesbar:
        aus.append('hat laut products.json kein Bluetooth, die Kaufkarte sagt es nicht')
    if not funk and re.search(r'Bluetooth(?! hat er nicht)', lesbar) \
            or funk and re.search(r'(?i)Bluetooth hat er nicht|(?:kein|ohne) Bluetooth', lesbar):
        aus.append(f'sagt auf der Kaufkarte zu Bluetooth das Gegenteil von products.json („{verb}")')
    # Was der Haendler ausschliesst: Die ersten zwei Geraete muessen auf der Karte stehen (abxylute S8, 30.12.2026)
    raus = [x.strip() for x in _spez(p, 'Nicht für').split(',') if x.strip()][:2]
    if raus and not re.search(r'[Ll]aut Angebot nicht[^.]*' + r'[^.]*'.join(map(re.escape, raus)), lesbar):
        aus.append(f'passt laut Angebot nicht an {" und ".join(raus)}, die Kaufkarte sagt es nicht')
    return aus


KAUFKARTE = re.compile(r'<div class="kauf-karte">.*?</div></div>', re.S)
STIMME = re.compile(r'<li class="stimme">.*?</li>', re.S)
KARTE_VON_HAND = re.compile(r'''class\s*=\s*(["'])(?:(?!\1).)*(?<![\w-])(?:kauf-karte|stimme)(?![\w-])''', re.S)


def eigenschaften(seite, s, by):
    """Die fertige Seite, gelesen ohne die Funktionen oben: Zeigt der Generator selbst das
    Falsche, stimmt die Seite mit ihm ueberein und waere trotzdem falsch."""
    aus = []
    nach_ziel = {ziel(p): p for p in by.values()}
    for art, muster in (('Kaufkarte', KAUFKARTE), ('Kaeuferstimme', STIMME)):
        for m in muster.finditer(s):
            k = html.unescape(m.group(0))
            wohin = re.search(r'<a\b[^>]*href="(/[^"]*)"', k)
            p = nach_ziel.get(wohin.group(1)) if wohin else None
            if p is None:
                aus.append(f'eine {art} fuehrt nach {wohin.group(1) if wohin else "nirgendwo"}, dort steht '
                           f'kein Produkt')
                continue
            slug, lesbar = text(p, 'slug'), re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', k)).replace('\xa0', ' ')
            datei = re.search(r'/images/I/([^./]+)\.', text(p, 'img'))
            if not datei or not re.search(r'<img [^>]*src="[^"]*/images/I/' + re.escape(datei.group(1)) + r'\.', k):
                aus.append(f'die {art} zu {slug} zeigt nicht dessen Produktfoto')
            wert, anzahl = bewertung(p)
            soll = [voller_name(p), text(p, 'price')]
            if wert is not None:
                soll += [f'{wert:.1f}'.replace('.', ','), f'{anzahl:,}'.replace(',', '.')]
            for teil in soll:
                if not re.search(r'(?<![\d.,])' + re.escape(teil) + r'(?!\d)', lesbar):
                    aus.append(f'auf der {art} zu {slug} fehlt „{teil}"')
            knoepfe = re.findall(r'<a\b[^>]*data-asin="([^"]*)"', k)
            if art == 'Kaufkarte':
                if knoepfe != [text(p, 'asin')]:
                    aus.append(f'der Kaufknopf auf der Karte zu {slug} fuehrt zu {knoepfe or "nichts"}, das Produkt '
                               f'hat die ASIN {text(p, "asin")}')
                if stock(p) != 'ja' or wert is None or wert < A6_SCHWELLE:
                    aus.append(f'{slug} steht mit Kaufknopf im Artikel (Bestand „{stock(p)}", {wert} Sterne)')
                aus += [f'{slug} {x}' for x in handys(p, lesbar)]
                continue
            if knoepfe:
                aus.append(f'die Kaeuferstimme zu {slug} traegt einen Kaufknopf')
            if wert is not None and wert < A6_SCHWELLE and 'keine Empfehlung' not in lesbar:
                aus.append(f'{slug} hat {wert} Sterne, die Kaeuferstimme sagt nicht, dass wir es nicht empfehlen')
            if stock(p) != 'ja' and stock_label(p).lower() not in lesbar.lower():
                aus.append(f'{slug} ist nicht regulaer lieferbar, die Kaeuferstimme sagt es nicht')
    for block in re.split(r'<!-- ARTIKELKARTEN:(?=\w+:START)', s)[1:]:
        name, block = block.split(':', 1)[0], block.split(':ENDE -->')[0]
        if KAUFKARTE.search(block) and not re.search(r'<p class="kauf-notiz">[^<]*Affiliate', block):
            aus.append(f'unter den Kaufkarten im Block "{name}" fehlt der Hinweis auf die Affiliate-Links (§C2)')
    return aus


VORAB_ZEILE = re.compile(r'<li>(.*?)</li>', re.S)


def woerter_davor(sichtbar, stelle):
    """Wie viele Woerter liest man ab <main>, bis diese Stelle kommt?"""
    anfang = max(sichtbar.find('<main'), 0)
    davor = re.sub(r'<(style|script|svg)\b.*?</\1>', ' ', sichtbar[anfang:stelle], flags=re.S)
    return len(re.findall(r'\w+', html.unescape(re.sub(r'<[^>]*>', ' ', davor))))


def vorab_befunde(seite, s, by):
    """Kommt im Artikel frueh ein Weg zum Kauf, und stimmt, was in den schmalen Zeilen steht? Gelesen wird die fertige Seite, gerechnet aus
    products.json, ohne die Funktionen oben."""
    aus = []
    sichtbar = re.sub(r'<!--(?! ARTIKELKARTEN:).*?-->', ' ', s, flags=re.S)
    knopf = re.search(r'<a\b[^>]*\bdata-asin=', sichtbar)
    if (seite in VORAB) == (seite in OHNE_VORAB):
        return ['gehoert in artikelkarten.VORAB (welche Geraete stehen unter der Direkt-Antwort?) oder mit Grund in OHNE_VORAB, und nur in eins von beiden']
    if seite in OHNE_VORAB:
        ziel_id = vorab_ziel(seite, s)
        sprung = sichtbar.find(f'<a href="#{ziel_id}"') if ziel_id else -1
        wege = [woerter_davor(sichtbar, x) for x in ([knopf.start()] if knopf else []) + ([sprung] if sprung >= 0 else [])]
        if not wege or min(wege) > HOECHSTENS:
            aus.append(f'bis zum ersten Kaufknopf oder zum Link dorthin liest man {min(wege, default="alle")} Woerter, hoechstens {HOECHSTENS} sind erlaubt. '
                       f'Einen Eintrag in artikelkarten.VORAB anlegen')
        return aus + ([] if str(OHNE_VORAB[seite]).strip() else ['steht ohne Grund in artikelkarten.OHNE_VORAB'])
    start, ende = marken('vorab')
    erste = sichtbar.find('<h2')
    if sichtbar.count(start) != 1 or sichtbar.count(ende) != 1 or not sichtbar.index(start) < sichtbar.index(ende) < erste:
        return ['die Empfehlung vorab steht nicht genau einmal vor der ersten Ueberschrift']
    i, j = sichtbar.index(start), sichtbar.index(ende)
    if not re.search(r'class="(?:verdict-box|pr-antwort)"', sichtbar[:i]):
        aus.append('die Empfehlung steht vor der Direkt-Antwort. Erst die Antwort, dann das Geraet')
    if knopf and woerter_davor(sichtbar, knopf.start()) > HOECHSTENS:
        aus.append(f'vor dem ersten Kaufknopf stehen {woerter_davor(sichtbar, knopf.start())} Woerter, hoechstens {HOECHSTENS} sind erlaubt')
    block = html.unescape(sichtbar[i:j])
    sprung, karte = re.findall(r'<a\b[^>]*href="#([^"]+)"', block), KAUFKARTE.search(sichtbar, j)
    kopf = re.findall(r'<h2\b[^>]*>', sichtbar[j:karte.start()])[-1:] if karte else []
    if len(sprung) != 1 or not kopf or f' id="{sprung[0]}"' not in kopf[0]:
        aus.append(f'„Mehr dazu" fuehrt zu {sprung}, die Kaufkarten stehen unter {kopf}')
    zeilen = VORAB_ZEILE.findall(block)
    if not 1 <= len(zeilen) <= 3 or len(zeilen) != len(VORAB[seite][1]):
        aus.append(f'die Empfehlung vorab hat {len(zeilen)} Zeilen, in der Tabelle stehen {len(VORAB[seite][1])}, erlaubt sind eine bis drei')
    nach_asin = {text(p, 'asin'): p for p in by.values()}
    asins = re.findall(r'data-asin="([^"]*)"', block)
    if len(set(asins)) != len(asins):
        aus.append('dasselbe Geraet steht zweimal in der Empfehlung vorab')
    unten = {}   # ASIN: [(Farbe des Schilds, Ueberschrift darueber)]
    for m in KAUFKARTE.finditer(sichtbar, j):
        asin, farbe = re.search(r'data-asin="([^"]+)"', m.group(0)), re.search(r'karten-schild (\w+)', m.group(0))
        darueber = re.findall(r'<h[23]\b[^>]*>(.*?)</h[23]>', sichtbar[j:m.start()], re.S)[-1:]
        unten.setdefault(asin.group(1) if asin else '', []).append((farbe.group(1) if farbe else '', html.unescape(re.sub(r'<[^>]+>', '', ''.join(darueber)))))
    for z in zeilen:
        knoepfe = re.findall(r'<a\b[^>]*data-asin="([^"]*)"', z)
        p = nach_asin.get(knoepfe[0]) if len(knoepfe) == 1 else None
        if p is None:
            aus.append(f'eine Zeile vorab hat {len(knoepfe)} Kaufknoepfe oder eine unbekannte ASIN')
            continue
        slug, lesbar = text(p, 'slug'), re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', z)).replace('\xa0', ' ')
        wert, anzahl = bewertung(p)
        soll = [voller_name(p), text(p, 'price')]
        if wert is not None:
            soll += [f'★ {wert:.1f}'.replace('.', ','), f'({anzahl:,})'.replace(',', '.')]
        aus += [f'in der Zeile vorab zu {slug} fehlt „{t}"' for t in soll if not re.search(r'(?<![\d.,])' + re.escape(t) + r'(?!\d)', lesbar)]
        if stock(p) != 'ja' or wert is None or wert < A6_SCHWELLE:
            aus.append(f'{slug} steht vorab mit Kaufknopf (Bestand „{stock(p)}", {wert} Sterne)')
        datei = re.search(r'/images/I/([^./]+)\.', text(p, 'img'))
        if not datei or not re.search(r'<img [^>]*src="[^"]*/images/I/' + re.escape(datei.group(1)) + r'\.', z):
            aus.append(f'die Zeile vorab zu {slug} zeigt nicht dessen Produktfoto')
        if {ziel(p)} != set(re.findall(r'<a\b[^>]*href="(/[^"]*)"', z)):
            aus.append(f'die Zeile vorab zu {slug} fuehrt nicht auf dessen Seite')
        oben, gleiche = re.search(r'karten-schild (\w+)"[^>]*>\W*([^<]*)', z), unten.get(text(p, 'asin'), [])
        if len({farbe for farbe, _ in gleiche}) > 1:   # Zwei Karten, zwei Farben: Das Schild vorab nennt zuerst das Wort aus der Ueberschrift („PS5: …")
            wofuer = oben.group(2).split(':')[0] if oben and ':' in oben.group(2) else ''
            gleiche = [x for x in gleiche if wofuer and re.search(rf'(?<!\w){re.escape(wofuer)}(?!\w)', x[1])]
        if not oben or {farbe for farbe, _ in gleiche} != {oben.group(1)}:
            aus.append(f'das Schild vorab zu {slug} hat eine andere Farbe als das auf der Kaufkarte weiter unten, oder dort fehlt die Karte')
        if text(p, 'type') == 'controller':
            aus += [f'die Zeile vorab zu {slug} {x}' for x in _handys_vorab(p, z)]
    if not re.search(r'<p class="kauf-notiz">[^<]*Affiliate', block):
        aus.append('unter der Empfehlung vorab fehlt der Hinweis auf die Affiliate-Links (§C2)')
    return aus


def _handys_vorab(p, zeile):
    """Sagt die schmale Zeile, an welche Handys der Controller passt, und verspricht sie keins zu viel?"""
    klein = re.search(r'<small>(.*?)</small>', zeile, re.S)
    sagt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', klein.group(1))) if klein else ''
    ja = re.sub(r'(?i)\b(?:an|am|fürs|für) (?:Android|iPhone|Tablets?) nicht\b[^.★]*|\bnicht (?:an|am|fürs|für) (?:Android|iPhone|Tablets?)\b|\bkeine? Tablets?\b'
                r'|\bTablets nennt das Angebot nicht\b', ' ', sagt)
    kann, verb = liste(p, 'worksOn'), _spez(p, 'Verb')
    aus = [f'nennt {wort}, laut products.json passt er dort nicht' for wort, plattform in (('iPhone', 'ios'), ('Android', 'android'), ('Tablet', 'tablet'))
           if wort in ja and plattform not in kann]
    if 'iPhone' not in ja and 'Android' not in ja:
        aus.append('sagt nicht, an welche Handys er passt')
    if 'iPhone' in ja and 'Lightning' in verb and 'iPhone bis 14' not in ja:
        aus.append('sagt nicht, dass er nur bis zum iPhone 14 passt')
    if 'iPhone' in ja and 'Lightning' not in verb and (_nur_kabel(p) or _spez(p, 'iPhone') == '15+') and 'iPhone ab 15' not in ja:
        aus.append('sagt nicht, dass er erst ans iPhone ab 15 passt')
    raus = [x.strip() for x in _spez(p, 'Nicht für').split(',') if x.strip()][:2]
    if raus and not re.search(r'Nicht für: ' + ', '.join(map(re.escape, raus)), sagt):
        aus.append(f'verschweigt, dass das Angebot {" und ".join(raus)} ausschließt')
    return aus


def befunde(by=None):
    """Alles, was verify.py melden soll. Leer heisst: Artikel, Tabelle und Datenkern passen."""
    by = by if by is not None else lade()
    aus = []
    for seite, bloecke in KARTEN.items():
        if not os.path.exists(seite):
            aus.append(f'{seite} steht in artikelkarten.KARTEN, die Seite gibt es nicht')
            continue
        with open(seite, encoding='utf-8') as f:
            s = f.read()
        neu, fehler = setze(s, bloecke, by)
        neu, auch = setze_vorab(seite, neu, by)
        aus += [f'{seite}: {x}' for x in fehler + auch]
        if neu != s:
            aus.append(f'{seite}: Die Produktkarten passen nicht zu products.json oder zu KARTEN. '
                       f'Fix: python3 scripts/sync_artikelkarten.py')
        for name, karten in bloecke.items():
            aus += [f'{seite}: {x}' for x in regelbruch(name, karten, by)]
        aus += [f'{seite}: {x}' for x in eigenschaften(seite, s, by) + ueber_alle(seite, s, by)]
    for seite in sorted(set(UEBER_ALLE) - set(KARTEN)):
        aus.append(f'{seite} steht in artikelkarten.UEBER_ALLE, hat aber keine Karten')
    aus += [f'{seite} steht in artikelkarten.{wo}, die Seite gibt es nicht'
            for wo, tabelle in (('VORAB', VORAB), ('OHNE_VORAB', OHNE_VORAB)) for seite in sorted(tabelle) if not os.path.exists(seite)]
    for seite in sorted(OHNE_KARTEN):
        if seite in KARTEN:
            aus.append(f'{seite} hat Kaufkarten, die Zeile in artikelkarten.OHNE_KARTEN muss weg')
        if not str(OHNE_KARTEN[seite]).strip():
            aus.append(f'{seite} steht ohne Grund in artikelkarten.OHNE_KARTEN')
        if not os.path.exists(seite):
            aus.append(f'{seite} steht in artikelkarten.OHNE_KARTEN, die Seite gibt es nicht')
    for seite in sorted(glob.glob('blog/**/index.html', recursive=True)):
        seite = seite.replace(os.sep, '/')
        if seite != 'blog/index.html' and seite not in OHNE_KARTEN and not any(
                name != 'stimmen' and karten for name, karten in KARTEN.get(seite, {}).items()):
            aus.append(f'{seite}: Der Artikel fuehrt zu keinem Geraet. Kaufkarten in artikelkarten.KARTEN eintragen, '
                       f'oder den Grund in OHNE_KARTEN')
        with open(seite, encoding='utf-8') as f:
            s = f.read()
        for name in sorted(set(re.findall(r'<!-- ARTIKELKARTEN:(\w+):', s))):
            if name not in KARTEN.get(seite, {}) and not (name == 'vorab' and seite in VORAB):
                aus.append(f'{seite}: Der Kartenblock "{name}" steht nicht in artikelkarten.KARTEN, '
                           f'seine Preise altern also')
        if seite != 'blog/index.html':
            aus += [f'{seite}: {x}' for x in vorab_befunde(seite, s, by)]
        if KARTE_VON_HAND.search(ohne_bloecke(s)):
            aus.append(f'{seite}: Eine Produktkarte steht von Hand im Artikel. Sie gehoert in artikelkarten.KARTEN')
        if re.search(r'<a\b[^>]*\bdata-asin=', ohne_bloecke(s)):
            aus.append(f'{seite}: Ein Kaufknopf steht von Hand im Artikel. Er gehoert in '
                       f'artikelkarten.KARTEN, sonst bemerkt niemand, wenn das Geraet weg ist')
    return aus

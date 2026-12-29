# DEPLOY-LOOP (pro Release)

**Zweck:** Kein kaputter oder unvollständiger Stand geht live (§B2, Governance 5).
**Ablauf (Claude Code führt vollständig selbst aus — Vollautonomie seit 18.07.2026):**
1. `python3 scripts/verify.py` → MUSS grün sein (hartes Maschinen-Gate). Ein roter Stand wird niemals committet oder gepusht.
2. STATUS.md aktuell? Protokoll-Eintrag geschrieben? Befunde eingetragen?
3. Commit + Push durch Claude Code: eine aussagekräftige Commit-Message pro abgeschlossenem Arbeitspaket, dann `git push` auf main. Der Push löst den Live-Deploy automatisch aus (GitHub Actions, .github/workflows/deploy.yml): veröffentlicht ALLES AUSSER brain/, scripts/, CLAUDE.md, .github, README.md. Dadurch: Gelöschtes verschwindet wirklich (Ratgeber-Lehre!), Brain bleibt privat. NIE per GitHub-Web-Upload deployen (hat /ratgeber/ dreimal wiederbelebt und verwirft Dotfiles).
4. **Einmalig beim ersten Actions-Deploy:** GitHub → Settings → Pages → Source = "GitHub Actions" (statt "Deploy from branch"). Ohne diese Umstellung würde der Branch-Deploy brain/ VERÖFFENTLICHEN. (Handgriff Yasin, einmalig.)
5. Nach Push: Claude Code kann Actions-Status prüfen (gh run list); Stichprobe live wo möglich (Startseite, 1 neue Seite, smartphone-controller.com/brain/ → muss 404 sein) · bei neuen Seiten Sitemap in GSC neu einreichen (Yasin) · llms.txt erreichbar.
   **Scheitert „Deploy to GitHub Pages" mit „No artifacts named github-pages":** nicht den Schritt neu starten, das lädt das Paket ein zweites Mal hoch, und danach scheitert jeder
   Versuch an zwei gleichen Namen. Stattdessen ein frischer Lauf: `gh workflow run deploy.yml --ref main` (so geschehen am 23.12.2026).
   **Warum es passiert:** GitHub sucht das Paket 0,4 bis 0,8 Sekunden nach dem Hochladen und findet es manchmal noch nicht. In 14 gelungenen Läufen war der Abstand genauso kurz, es ist
   Glückssache. Der frische Lauf kann also auch scheitern, dann noch einer. Bei „Deployment failed, try again later" hat GitHub selbst abgebrochen, dort hilft dasselbe.
   **Erst wenn `git add` ohne Fehler durch ist, kommt der Commit.** Entfernte Dateien stehen nach `git rm` schon im Index. In der Liste für
   `--pathspec-from-file` lassen sie `git add` scheitern, und der Commit enthält dann nur sie (844baa2, am 23.12.2026).
6. **IndexNow nach inhaltlichen Deploys:** `python3 scripts/indexnow_ping.py --all` (oder gezielt geänderte URLs) — meldet Bing & Co. die Änderungen sofort. Key-Datei liegt im Root, deployt automatisch mit.
7. **Festplatte nachziehen:** `python3 scripts/platte.py` zeigt, was sich ändert, `--los` kopiert. Das Skript verweigert die Arbeit, solange hier etwas offen oder nicht hochgeladen
   ist oder wenn auf der Platte jemand eine der Dateien geändert hat. Meldet es „nur auf der Platte", hat Yasin dort etwas Neues abgelegt, zum Beispiel einen Abzug: ansehen und
   übernehmen. Warum nie mit Git auf der Platte: Protokoll `2026-12-29-system-arbeitsordner.md`.
**Yasins Rolle:** Gelegentliche Live-Stichproben nach eigenem Ermessen + jederzeitiges Rollback-Recht via `git revert <sha>` und Push.
**Fertig-Kriterium:** Actions-Run grün + /brain/ liefert 404 + Stichproben-Seite zeigt neuen Stand (Cmd+Shift+R).
**Läufe:** —

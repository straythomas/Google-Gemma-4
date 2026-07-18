# ROTASJON_SJEKKLISTE — credential-rotasjon (punkt 13)

> **SCAFFOLD.** Ordinær off-boarding-hygiene etter at Labib er ute, og teknisk
> påkrevd fordi flere nøkler har sirkulert i klartekst (WhatsApp + kode).
> Ingen faktiske hemmeligheter skrives noensinne inn i dette dokumentet — kun
> avkryssing og tidsstempler.

## Absolutt regel

> **Ingen hemmeligheter committes noensinne i repo.** Nye nøkler/passord lagres
> som miljøvariabler eller i sikker secret-store — aldri i kode, aldri i CSV,
> aldri i denne malen. Se `GITIGNORE.mal`.

## Rotasjonsliste

- [ ] **VPS-innlogging (bruker «trader»)** — passord delt i klartekst i WhatsApp
  21. juni. Byttet: `<PLACEHOLDER: dato/tid>`
- [ ] **MT5-konto 24775387** — nytt passord. Byttet: `<PLACEHOLDER>`
- [ ] **MT5-konto 25205110** — nytt passord. Byttet: `<PLACEHOLDER>`
- [ ] **Flytt MT5-passord ut av kode** — `trigger_watchdog.py` linje 73 (klartekst)
  → miljøvariabel. Gjort: `<PLACEHOLDER>`
- [ ] **GitHub** — tokens/deploy-nøkler brukt av auto-push-scriptene regenerert.
  Gjort: `<PLACEHOLDER>`
- [ ] **Telegram** — bot-tokens/API-nøkler rotert eller deaktivert (kopisporet
  legges uansett ned, spm. 10). Gjort: `<PLACEHOLDER>`
- [ ] **Alle øvrige API-nøkler på serveren**, inkludert den eierløse agentens
  nøkkel (spm. 8). Gjort: `<PLACEHOLDER>`
- [ ] **Logg ut Claude-sesjonen på Windows-brukeren** og slett lokale cacher og
  lagrede credentials:
  - [ ] Credential Manager
  - [ ] Nettleser-lagring
  - [ ] `.ssh` (om relevant)
  - Gjort: `<PLACEHOLDER>`

### Tilganger bare Thomas kan rotere (roteres av Thomas selv)

- [ ] GitHub-admin på repoet
- [ ] Meglerkontoenes master-tilganger
- [ ] Betalinger

## Funksjonstester ETTER rotasjon

> Rotasjon uten funksjonstest er en klassisk måte å skape nedetid på.

- [ ] **watchdog-push OK** — `trigger_watchdog.py` pusher ALERT-commits med nye
  credentials. Verifisert: `<PLACEHOLDER>`
- [ ] **journal-push OK** — `hourly_journal.py` pusher forensisk journal.
  Verifisert: `<PLACEHOLDER>`
- [ ] **MT5-tilkobling OK** — begge kontoer kobler til med nye passord.
  Verifisert: `<PLACEHOLDER>`

## Skal IKKE «ryddes» bort (bevares, jf. spm. 10)

- `trigger_watchdog.py` (watchdog v2, ALERT-push) — BEHOLDES
- `hourly_journal.py` — BEHOLDES
- `autotrading_recovery.py` (Ctrl+E-autofix) — BEHOLDES
- `common.ini`-fiksen 15. mai (`Account=0`, `Profile=0`) — BEHOLDES + dokumenteres

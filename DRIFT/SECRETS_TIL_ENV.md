# Flytt MT5-passord fra kode til miljøvariabel

> **SCAFFOLD.** Prosedyre for å flytte MT5-passordet fra
> `trigger_watchdog.py` **linje 73** (klartekst) til miljøvariabel. Ingen ekte
> passord i dette dokumentet eller i repo. Koordineres med
> `../G0/ROTASJON_SJEKKLISTE.md` slik at watchdog ikke får nedtid.

## Mål

- Ingen hemmelighet i kildekode eller repo — noensinne.
- Watchdog leser passordet fra miljøet, **fail-fast** hvis det mangler.
- Rotasjon skjer i en rekkefølge som ikke gir watchdog nedtid.

## Steg 1 — kodeendring (fail-fast)

Erstatt klartekst-tilordningen på linje 73 med lesing fra miljø som **feiler
høylytt** hvis variabelen ikke er satt (ingen tom-streng-fallback, ingen default):

```python
import os

MT5_PASSWORD = os.environ.get("MT5_PASSWORD")
if not MT5_PASSWORD:
    raise SystemExit(
        "FATAL: miljøvariabelen MT5_PASSWORD er ikke satt. "
        "Sett den i system-ENV og NSSM AppEnvironmentExtra før oppstart. "
        "Passordet skal ALDRI ligge i koden (jf. G0 rotasjon)."
    )
```

- [ ] Linje 73 (og enhver annen klartekst-forekomst) fjernet. Verifiser:
  ```powershell
  Select-String -Path .\scripts_v2\trigger_watchdog.py -Pattern "password|passwd|MT5_PASSWORD ="
  ```
  Treff som avslører hemmelighet: `<PLACEHOLDER: skal være 0>`

## Steg 2 — hvor ENV settes

Passordet settes **to steder**, begge utenfor repo:

1. **System-ENV** (for interaktiv/manuell kjøring):
   ```powershell
   [Environment]::SetEnvironmentVariable("MT5_PASSWORD", "<PLACEHOLDER>", "Machine")
   ```
2. **NSSM AppEnvironmentExtra** (for service-kjøring — se `NSSM_DEPLOY.md`):
   ```bat
   nssm set AurumWatchdog AppEnvironmentExtra "MT5_PASSWORD=<PLACEHOLDER>"
   ```

- [ ] `.gitignore` dekker `.env`/nøkler (se `../G0/GITIGNORE.mal`). Ingen ENV-fil committes.

## Steg 3 — rotasjonsrekkefølge uten nedtid

Koordinert med `../G0/ROTASJON_SJEKKLISTE.md` (MT5-konto 24775387 / 25205110):

1. Sett **ny** ENV-verdi i system-ENV og NSSM AppEnvironmentExtra (gammelt passord
   fortsatt gyldig hos megler).
2. Bytt passordet hos megler til det nye.
3. Restart watchdog-servicen slik at den plukker opp ny ENV.
4. **Funksjonstest** (samme som rotasjonssjekklisten):
   - [ ] MT5-tilkobling OK med nytt passord: `<PLACEHOLDER>`
   - [ ] watchdog-push (ALERT-commits) OK: `<PLACEHOLDER>`
   - [ ] journal-push OK: `<PLACEHOLDER>`
5. Først når funksjonstest er grønn: bekreft at gammelt passord er dødt.

> Rekkefølgen (ENV først, megler-bytte, så restart) er det som hindrer at
> watchdog kobler med feil credential i vinduet mellom bytte og restart.

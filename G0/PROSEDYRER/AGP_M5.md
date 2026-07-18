# PROSEDYRE — AGP_M5 (stopp + arkiver)

> **SCAFFOLD.** AGP_M5 er samme motorfamilie som AGP_TAGIN (M5-varianten) og
> behandles som del av **samme arkiv, samme prosedyre, samme manifest**
> (`ARCHIVE_AGP_TAGIN_2026-07-18`).
> **Sjekk `../GATE_MAGIC.md` FØR du stopper noe.**

## Kritisk kontroll før stopp

- [ ] **Magic-sjekk på det som faktisk kjører.** Alt med **magic 7000002 på konto
  24775387** er V7-parallellen og skal stå **urørt**. Alt `AGP_` går i arkiv.
  Se `../GATE_MAGIC.md`. Bekreftet magic på kjørende AGP_M5-prosess: `<PLACEHOLDER>`

## Sjekkliste

- [ ] **Dokumentér nå-tilstand**
  - [ ] Skjermbilde av åpne posisjoner
  - [ ] Eksport av deals, ordrer og kontohistorikk fra MT5
  - [ ] Systemets egne logger sikret
- [ ] **Lukk åpne posisjoner kontrollert** (markedsordre). Antall lukket: `<PLACEHOLDER>`
- [ ] **Identifisér prosesser:** `tasklist` → PID(er): `<PLACEHOLDER>`
- [ ] **Drep prosesser:** `taskkill /PID <pid> /F`
- [ ] **Deaktiver respawn:** Task Scheduler / Startup / NSSM
- [ ] **Reboot-test.** Resultat: `<PLACEHOLDER>`
- [ ] **Arkiver** inn under `ARCHIVE_AGP_TAGIN_2026-07-18` (samme manifest som AGP_TAGIN)
- [ ] **Meld skriftlig tilbake** med tidsstempler

## Kommandoreferanse

```powershell
tasklist
taskkill /PID <pid> /F
schtasks /query /fo LIST /v
```

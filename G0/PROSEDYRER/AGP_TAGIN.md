# PROSEDYRE — AGP_TAGIN (stopp + arkiver)

> **SCAFFOLD.** Alle tidsstempler, PID-er og stier fylles inn på Server 2.
> **Sjekk `../GATE_MAGIC.md` FØR du stopper noe** — magic 7000002 på konto
> 24775387 er V7-parallellen og skal stå urørt.

AGP_TAGIN legger ekte ordrer på demokontoen og vedlikeholdes av en automatisk
agent (gjenopptok handel 3. juli). Rekkefølgen under er bevisst: beviskjeden skal
være komplett før prosessdrap.

## Sjekkliste

- [ ] **Gate sjekket** — `GATE_MAGIC.md`: dette er `AGP_`-familien, ikke magic 7000002. Bekreftet: `<PLACEHOLDER>`
- [ ] **Dokumentér nå-tilstand**
  - [ ] Skjermbilde av åpne posisjoner
  - [ ] Eksport av kontohistorikk fra MT5 (Account History → hele perioden → rapport)
  - [ ] Systemets egne logger sikret
- [ ] **Lukk åpne posisjoner kontrollert** (markedsordre — ikke la dem ligge eierløse). Antall lukket: `<PLACEHOLDER>`
- [ ] **Identifisér prosesser:** `tasklist` → PID(er): `<PLACEHOLDER>`
- [ ] **Drep prosesser:** `taskkill /PID <pid> /F`
- [ ] **Fjern/deaktiver respawn-mekanismer**
  - [ ] Task Scheduler: `schtasks /query /fo LIST /v` → deaktiver relevante oppgaver
  - [ ] Startup-innslag
  - [ ] NSSM-tjenester
- [ ] **Reboot-test:** bekreft at ingenting av AGP_TAGIN starter igjen etter omstart. Resultat: `<PLACEHOLDER>`
- [ ] **Arkiver** per standardprosedyre → `ARCHIVE_AGP_TAGIN_2026-07-18` (manifest, låst mappe, read-only)
- [ ] **Meld skriftlig tilbake** med tidsstempler

## Kommandoreferanse

```powershell
tasklist
taskkill /PID <pid> /F
schtasks /query /fo LIST /v
```

> Fra og med i dag skal ingen ukoordinert handel kjøre på noen maskin.

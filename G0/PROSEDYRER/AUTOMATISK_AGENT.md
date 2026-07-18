# PROSEDYRE — Den automatiske agenten (eierløs) — stopp + nøkkelrotasjon

> **SCAFFOLD.** Agenten er en rest fra vårens oppsett, styres lokalt fra serveren
> med en lagret API-nøkkel, og har ingen aktiv eier i dag. Skrus av som del av G0.
> Arkiveres sammen med AGP_TAGIN-arkivet (samme manifest).

## Sjekkliste

- [ ] **Lokalisér kjøremekanismen**
  - [ ] Prosessliste: `tasklist` → PID(er): `<PLACEHOLDER>`
  - [ ] Scheduled tasks: `schtasks /query /fo LIST /v`
  - [ ] Startup-mapper
  - [ ] NSSM-/service-innslag
  - [ ] Noter hvor konfig og nøkkel ligger: `<PLACEHOLDER: sti>`
- [ ] **Stopp agenten** og deaktiver kjøremekanismen
- [ ] **Revokér API-nøkkelen hos leverandøren** og roter den — den gamle nøkkelen
  skal være **død**, ikke bare ubrukt. (Kryssref. `../ROTASJON_SJEKKLISTE.md`.)
  - [ ] Revokert: `<PLACEHOLDER: tidsstempel>`
  - [ ] Ny nøkkel lagret som miljøvariabel (ikke i kode/repo): `<PLACEHOLDER>`
- [ ] **Arkiver** agentens konfigurasjon og logger sammen med AGP_TAGIN-arkivet
  (`ARCHIVE_AGP_TAGIN_2026-07-18`, samme manifest)
- [ ] **Meld skriftlig tilbake** med tidsstempler

## Avhengighetskontroll

- [ ] Avdekker avskruingen avhengigheter vi ikke kjenner (noe annet slutter å
  virke)? Hvis JA: **stopp, dokumentér, og meld tilbake FØR videre handling.**
  Observasjon: `<PLACEHOLDER>`

## Kommandoreferanse

```powershell
tasklist
schtasks /query /fo LIST /v
taskkill /PID <pid> /F
```

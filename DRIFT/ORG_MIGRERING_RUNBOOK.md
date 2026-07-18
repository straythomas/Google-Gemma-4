# Org-migrering — runbook (G1-exit-oppgave)

> **SCAFFOLD.** Migrering av repoet til selskaps-organisasjonen. Dette er en
> **G1-exit-oppgave** — utføres i ett kontrollert endringsvindu, ikke midt i G0.
> Bevissikringen skal ikke forstyrres underveis. Ingen kommandoer kjøres herfra.

## Prinsipp (fra WhatsApp punkt 5)

Vi migrerer ikke midt i G0: watchdog-alertene, hourly journal-push og
15-minutters-polleren er koblet mot dagens repo/branch. Repo-bytte under
bevissikring er nøyaktig den operasjonelle forstyrrelsen vi skal unngå. Derfor:
push til `desktop-tutorial` gjennom G0 og G1, migrering som exit-oppgave på G1.

## Mål-tilstand

- Full historikk og alle branches bevart i ny org.
- Poller og push-scripts peker om i **samme** endringsvindu.
- Gammelt repo arkiveres **read-only som bevis** (ikke slettet).

## Steg 1 — speilklon (bevarer alt)

```bash
# Full mirror-klon av kilde-repoet (alle refs, branches, tags)
git clone --mirror <PLACEHOLDER: URL til straythomas/desktop-tutorial> desktop-tutorial.git

# Opprett tomt mål-repo i selskaps-org (uten auto-init), så:
cd desktop-tutorial.git
git remote set-url --push origin <PLACEHOLDER: URL til <org>/<repo>>
git push --mirror
```

- [ ] Verifiser at branch-antall og tag-antall i mål == kilde. `<PLACEHOLDER>`
- [ ] Verifiser at siste commit-SHA per branch matcher. `<PLACEHOLDER>`

## Steg 2 — ompeking i samme endringsvindu

Alt som peker på gammelt repo flyttes samtidig:

- [ ] **Poller (15-min)** — remote/URL pekt om til nytt repo. `<PLACEHOLDER>`
- [ ] **watchdog ALERT-push** — remote pekt om. `<PLACEHOLDER>`
- [ ] **hourly_journal push** — remote pekt om. `<PLACEHOLDER>`
- [ ] **Deploy-nøkler/tokens** for nytt repo utstedt (og gamle revokert — koordiner
  med rotasjonssjekklisten). `<PLACEHOLDER>`
- [ ] Lokale arbeidskopier: `git remote set-url origin <nytt>`. `<PLACEHOLDER>`

## Steg 3 — arkiver gammelt repo read-only

- [ ] Sett `straythomas/desktop-tutorial` til **read-only/arkivert** (ikke slettet)
  — bevares som bevis. `<PLACEHOLDER>`
- [ ] Noter arkiveringstidspunkt og hvem som utførte. `<PLACEHOLDER>`

## Verifikasjon etter migrering (samme vindu)

- [ ] ALERT-commit havner i nytt repo. `<PLACEHOLDER>`
- [ ] journal-push havner i nytt repo. `<PLACEHOLDER>`
- [ ] Poller leser fra nytt repo (ALERT/[CRITICAL]-prefiks fanges). `<PLACEHOLDER>`

## Rollback-sjekkliste

Hvis noe feiler i vinduet:

- [ ] Pek poller, watchdog-push og journal-push **tilbake** til gammelt repo
  (fortsatt intakt, ikke slettet).
- [ ] Behold speilkopien i ny org for ny migrering senere.
- [ ] Ikke sett gammelt repo read-only før verifikasjonen (Steg 3) er grønn —
  rekkefølgen sikrer at rollback alltid er mulig.
- [ ] Dokumentér feil og tidsstempler, meld til Thomas før nytt forsøk.

> Rent, sporbart, null tap: git mirror bevarer historikk, ompeking skjer atomisk
> i ett vindu, og gammelt repo står som read-only bevis til migreringen er
> bekreftet.

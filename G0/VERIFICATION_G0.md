# VERIFICATION_G0

> **Ingen verdi i dette dokumentet er gyldig uten at den er målt på serveren.**

Alle `<PLACEHOLDER>`-felt fylles inn av operatøren fra faktisk kjøring på
Server 2. Forventede hasher er hentet ordrett fra beslutningsdokumentet
(spørsmål 4) og tjener kun som sammenligningsgrunnlag — de erstatter ikke måling.

- **Operatør:** `<PLACEHOLDER: navn>`
- **Maskin:** `<PLACEHOLDER: hostname>`
- **Dato/tid (start):** `<PLACEHOLDER: ÅÅÅÅ-MM-DD tt:mm TZ>`
- **Arkiv-baseline:** `ARCHIVE_BOT_2026-06-24` (offisiell frys-baseline, jf. spørsmål 4)

---

## 1. Artefakt-verifisering (SHA256)

Kjør kommandoen i «Kommando»-kolonnen på serveren, lim den målte hashen inn i
«Målt SHA256», og sett PASS/FAIL ved sammenligning mot «Forventet SHA256».

| # | Filsti (relativ til arkiv) | Forventet SHA256 | Målt SHA256 | PASS/FAIL | Tidsstempel | Operatør | Maskin |
|---|----------------------------|------------------|-------------|-----------|-------------|----------|--------|
| 1 | `<arkiv>\aurum\bot.py` | `7f46d70d855ee4a660286bb664a44601c19a526c74f6fd7788a74ddf6229c349` (frosset Day 14) | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| 2 | `<arkiv>\cascade\oracle.py` | prefiks `5112faa1…` — full hash måles på server, deretter kanonisk | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| 3 | `scripts_v2\trigger_watchdog.py` | `7140f076072fc8e3eb26c849a36991c6fcce0a8b2d2038e97653f907752a2152` (watchdog v2, TZ-fix) | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| 4 | `checkpoints\ultra_scalper\20260419_030814\best.pt` (seed 7777, step 28672) | Ingen publisert referanse — **første målte hash blir kanonisk** | `<PLACEHOLDER>` | `<PLACEHOLDER (kanonisk)>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

### Kommandoer (PowerShell)

Kjør i arkivroten. Erstatt `<arkiv>` med faktisk arkivsti.

```powershell
Get-FileHash -Algorithm SHA256 <arkiv>\aurum\bot.py
Get-FileHash -Algorithm SHA256 <arkiv>\cascade\oracle.py
Get-FileHash -Algorithm SHA256 scripts_v2\trigger_watchdog.py
Get-FileHash -Algorithm SHA256 checkpoints\ultra_scalper\20260419_030814\best.pt
```

**Merknad oracle.py:** kun prefiks `5112faa1` er kjent fra dokumentet. Den fulle
målte hashen føres inn her og blir den kanoniske referansen fremover.

**Merknad best.pt:** det finnes ingen publisert referansehash. Den første hashen
du måler her defineres som kanonisk baseline og skal ikke endres i ettertid.

---

## 2. Datasett-verifisering (`data\verified\`)

8-årig SHA-låst datasett, M1/M3/M5, 587k bars (jf. spørsmål 4).

- Manifest til stede i `data\verified\`? `[ ] Ja  [ ] Nei`
- Hvis JA — verifiser hver fil mot medfølgende manifest: `[ ] Alle PASS  [ ] Avvik (se under)`
- Hvis NEI — **generer manifest nå og frys det** (se `MANIFEST_README.md`).

| Fil | Forventet (fra manifest) | Målt | PASS/FAIL |
|-----|--------------------------|------|-----------|
| `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

Avvik dokumenteres her: `<PLACEHOLDER>`

---

## 3. Andre kopier

Enhver annen kopi (løse mapper på Server 2, GPU-server) SHA-sammenlignes mot
baselinen før den overhodet vurderes. Avvik = **ikke autoritativ**.

| Funnet kopi (sti) | Hash | Matcher baseline? | Konklusjon |
|-------------------|------|-------------------|------------|
| `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

Erland verifiserer GPU-serveren for nyere checkpoints (rapporteres skriftlig).
Inntil da: kun 24. juni-arkivet er autoritativt.

---

## 4. PROJECT_LEXICON — inventar (dokumentasjon, ikke inngrep)

LEXICON **røres ikke** utover det som er spesifisert i
`PROSEDYRER/LEXICON_VERIFISERING.md` (deaktivering av kun Mike-avledede feeds,
jf. punkt 10). Denne seksjonen dokumenterer kun tilstand.

| Felt | Verdi |
|------|-------|
| PID(er) | `<PLACEHOLDER>` |
| Konfig-sti | `<PLACEHOLDER>` |
| Lagringssti (tick-data) | `<PLACEHOLDER>` |
| Daglig datavolum | `<PLACEHOLDER>` |
| Sist oppdatert (observert) | `<PLACEHOLDER>` |
| Capture-only bekreftet? (ingen `order_send`/MT5-handelskall) | `[ ] Ja  [ ] Nei → frys` |
| Feeds i konfig (liste) | `<PLACEHOLDER>` |
| Mike-avledede feeds identifisert | `<PLACEHOLDER>` |
| Mike-avledede feeds deaktivert (punkt 10) | `[ ] Ja  [ ] N/A` |

Se beslutningstreet i `PROSEDYRER/LEXICON_VERIFISERING.md`.

---

## 5. Rotasjonsstatus (referanse)

Kryssrefereres mot `ROTASJON_SJEKKLISTE.md`. Kort status her:

- Rotasjonsliste fullført: `[ ] Ja  [ ] Delvis  [ ] Nei` — detaljer i egen sjekkliste.

---

## 6. Signatur

- **Operatør (utført av):** `<PLACEHOLDER>` — dato `<PLACEHOLDER>`
- **Godkjent av (Thomas):** `<PLACEHOLDER>` — dato `<PLACEHOLDER>`

> Utkriterium for G0 (jf. spørsmål 2): signert manifest committet i repo.

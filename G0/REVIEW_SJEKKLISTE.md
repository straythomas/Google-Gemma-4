# REVIEW_SJEKKLISTE — mekanisk kontroll av utfylt VERIFICATION_G0

> **SCAFFOLD.** Denne kontrollen kjøres når `VERIFICATION_G0.md` kommer utfylt
> tilbake fra Server 2. Den er rent mekanisk: den avgjør om dokumentet er
> *komplett og internt konsistent*, ikke om tallene er «riktige» (det avgjøres av
> selve målingen). Ethvert avvik **eskaleres til Thomas før noe FJERN-punkt
> effektueres.**

## 1. Ingen gjenstående placeholders

- [ ] Søk gjennom hele `VERIFICATION_G0.md` etter `<PLACEHOLDER`. Treff = 0.
  ```powershell
  Select-String -Path .\VERIFICATION_G0.md -Pattern "<PLACEHOLDER" | Measure-Object
  ```
  Antall treff: `<PLACEHOLDER: skal være 0>` → `[ ] OK`
- [ ] Ingen tomme tabellceller i artefakt-tabellen (§1), datasett (§2), andre
  kopier (§3), LEXICON-inventar (§4).

## 2. PASS/FAIL konsistent mot forventet-kolonnen

For hver rad i §1:
- [ ] Der «Forventet SHA256» er en full hash: PASS **kun hvis** målt == forventet
  (tegn-for-tegn), ellers FAIL.
- [ ] `oracle.py`: målt hash skal starte med prefiks `5112faa1`. Hvis ja og
  resten er utfylt → PASS, og den fulle målte hashen er nå kanonisk.
- [ ] `best.pt`: ingen forventet referanse — «PASS» betyr kun at en hash er målt
  og markert kanonisk. Ingen sammenligning.
- [ ] Ingen rad står som PASS med tom «Målt SHA256».

## 3. Tidsstempler i UTC og monotone

- [ ] Alle tidsstempel-felt er eksplisitt UTC (ikke brokertid UTC+3, ikke naiv
  lokaltid — jf. Bug 3).
- [ ] Tidsstemplene er monotont ikke-avtagende i den rekkefølgen operasjonene ble
  utført (start ≤ per-artefakt ≤ signatur).
- [ ] Starttid (§topp) ≤ alle radtidsstempler ≤ signaturtid (§6).

## 4. Manifest-radantall stemmer med filantall i arkivmappene

For hver `ARCHIVE_<system>_<dato>`:
- [ ] Antall datarader i `MANIFEST_<system>.csv` (ekskl. header) ==
  antall filer i arkivmappen.
  ```powershell
  $csv = Import-Csv .\MANIFEST_<system>.csv
  $filer = Get-ChildItem -Path .\ARCHIVE_<system>_<dato> -Recurse -File
  "$($csv.Count) manifest-rader vs $($filer.Count) filer"
  ```
  Resultat: `<PLACEHOLDER>` → `[ ] Match`
- [ ] Ingen fil i arkivmappen mangler manifest-rad; ingen manifest-rad peker på
  fil som ikke finnes.

## 5. Eskalering (hard port før FJERN)

- [ ] Ethvert avvik i punkt 1–4 loggføres her og **eskaleres til Thomas**:

  | Avvik | Fil/rad | Beskrivelse | Eskalert til Thomas (dato) | Beslutning |
  |-------|---------|-------------|----------------------------|------------|
  | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

- [ ] **Ingen FJERN-punkt (ScalpingBots, GBOX) effektueres før:**
  - [ ] alle avvik er lukket eller eksplisitt godkjent av Thomas, **og**
  - [ ] Thomas' skriftlige godkjenning per punkt foreligger (`ARKIVPLAN.md`).

> Utkriterium G0: signert, konsistent manifest committet i repo. Denne
> sjekklisten er porten som bekrefter «konsistent».

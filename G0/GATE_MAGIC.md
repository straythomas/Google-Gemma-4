# GATE_MAGIC — diskriminator før noe stoppes

> **SCAFFOLD.** Denne kontrollen kjøres FØR enhver stopp/arkivering av et
> handelssystem. Feil her betyr at V7-parallellen kan bli stoppet ved en feil.

## Regel

- **Magic `7000002` på konto `24775387`** = **V7-parallellen** → **STÅR URØRT.**
- Alt med prefiks **`AGP_`** → **går i arkiv** (se `ARKIVPLAN.md`).
- Er du i tvil om magic på en kjørende prosess: **ikke stopp den** — dokumentér og
  spør før handling.

## Hvor magic faktisk sjekkes

1. **Åpne posisjoner og ordrer i MT5-terminalen**
   - Trade / History → kolonnen **Magic** (slå på om skjult).
   - Noter magic per åpen posisjon og ordre før du rører noe.
2. **Config-filene** til det aktuelle systemet
   - Søk etter `magic`, `magic_number`, `MagicNumber` i konfig/kode.
   - Foreslått søk (tilpass på server):
     ```powershell
     Select-String -Path <SYSTEM_ROT>\* -Pattern "magic" -Recurse
     ```

## Kontroll-logg

| Kjørende prosess / system | Magic funnet | Konto | Konklusjon (URØRT / ARKIV) | Bekreftet av |
|---------------------------|--------------|-------|-----------------------------|--------------|
| `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

> Risikorammer som krever Thomas' godkjenning (spm. 17): magic 7000002,
> lot-størrelse 0,01, drawdown-caps USD 250 dag / USD 500 uke, og enhver form for
> live-eksponering.

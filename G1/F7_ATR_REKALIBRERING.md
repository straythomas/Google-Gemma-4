# F7 — ATR-terskel rekalibrering (analyseprotokoll)

> **SCAFFOLD.** Ingen målte tall. Referansehendelser er **[REF]** fra
> gransking/handover og brukes som kjente sammenligningspunkter, ikke som måling.
> All backtest kjøres på Server 2 mot det SHA-låste datasettet.

## Problem

ATR/volatilitets-terskelen er kalibrert feil for retail-broker-miljøet. F7 fra
granskingen: terskelen fanget ikke bevegelser den skulle. Kostnads-/terskelmodell
kalibrert mot COMEX er ikke overførbar til retail-broker (samme prinsipp som
kostnadsmodellen i beslutningsdok. Fase A).

## Kjente referansepunkter [REF]

- **15. mai-krasjet på USD 130** — kjent **miss**: bevegelsen skulle vært fanget.
  Enhver kandidat-fix **skal** fange denne. Dette er backtestens hardkrav.
- **FOMC 11. juni** — **datahull**: dataene kan ikke rekonstrueres. Perioden
  ekskluderes eksplisitt fra backtesten og skal **aldri** telles som verken
  hit eller miss. Ikke fabrikér erstatningsdata.

## Fix-opsjoner

| Opsjon | Beskrivelse |
|--------|-------------|
| **A** | Senket ATR-terskel, intervall **1.3–1.5** (sweep innenfor dette) |
| **B** | Absolutt prismove-trigger (terskel i pris, ikke ATR-multippel) |
| **C** | Hybrid: ATR-multippel OG absolutt prismove-gulv, den som utløses først |

## Backtest-design

- Datagrunnlag: SHA-låst datasett (`data\verified\`), walk-forward, dato-basert
  split (aldri random, aldri look-ahead).
- Kostnadsmodell kalibrert mot Vantage-miljøet (spread per sesjon, slippage,
  kommisjon, swap) — ikke børsdata.
- **Hardkrav:** 15. mai USD 130-bevegelsen [REF] flagges som fanget av kandidaten.
- **Eksklusjon:** FOMC 11. juni [REF] utelates fra alle tellinger (datahull).
- Rapportér per regime (TRENDING_BULL/BEAR × vol-nivå, RANGE, VOLATILE), ikke bare
  aggregat.
- Sammenlign A vs B vs C på samme splitter, samme kostnadsmodell.

## Akseptkriterie-mal (tomme felt)

| Kriterium | Opsjon A | Opsjon B | Opsjon C |
|-----------|----------|----------|----------|
| Fanger 15. mai USD 130 [REF] | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| FOMC 11. juni korrekt ekskludert | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| False-positive-rate (per regime) | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| Netto effekt etter kostnader | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |
| Robusthet på tvers av regimer | `<PLACEHOLDER>` | `<PLACEHOLDER>` | `<PLACEHOLDER>` |

- [ ] Valgt opsjon: `<PLACEHOLDER>` — begrunnelse: `<PLACEHOLDER>`
- [ ] Testdekning + dokumentert fix + review (definisjon av «lukket»): `<PLACEHOLDER>`

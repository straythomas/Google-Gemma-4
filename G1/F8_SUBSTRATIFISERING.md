# F8 — Regime-substratifisering (TRENDING_*_HIGH_VOL)

> **SCAFFOLD.** Ingen målte tall. Referansetallene under er **[REF]** fra
> granskingen og føres inn som dokumentert sammenligningsgrunnlag, ikke måling.

## Problem

Feilene er regimespesifikke (jf. beslutningsdok. Fase A: «F8 viste at feilene er
regimespesifikke»). Dagens regime-inndeling er for grov: `TRENDING_BULL` og
`TRENDING_BEAR` skiller ikke på volatilitetsnivå, og høyvol-trending oppfører seg
annerledes enn lavvol-trending.

## Spesifikasjon: substratifisering

Innfør volatilitetslag på trending-regimene:

| Nytt regime | Definisjon (fylles inn etter kalibrering) |
|-------------|-------------------------------------------|
| `TRENDING_BULL_HIGH_VOL` | `<PLACEHOLDER: vol-terskel>` |
| `TRENDING_BULL_LOW_VOL`  | `<PLACEHOLDER>` |
| `TRENDING_BEAR_HIGH_VOL` | `<PLACEHOLDER>` |
| `TRENDING_BEAR_LOW_VOL`  | `<PLACEHOLDER>` |

Vol-terskelen defineres empirisk på serveren (f.eks. ATR-persentil per sesjon) —
ingen antatt verdi her.

## Kjent sammenligningsgrunnlag [REF]

- **47 blocks** — antall blokkeringer i referanseperioden (fra gransking).
- **22 false positives** — antall av disse som var uberettigede (fra gransking).

Målet med substratifiseringen er å redusere false positives uten å miste
berettigede blocks. Etter fix sammenlignes de nye tallene mot disse [REF]-tallene.

## Walk-forward-protokoll

- Dato-basert split (aldri random, aldri look-ahead).
- Tren/kalibrer regimegrenser på treningsvindu, evaluer på neste vindu, rull
  fremover.
- Rapportér blocks og false positives **per substrat**, ikke aggregat.
- Bruk kanonisk event spine (`EVENT_SPINE_SCHEMA.md`) som datakilde slik at
  signal → beslutning → fill er reconciled.

## Akseptkriterie-mal (tomme felt)

| Kriterium | Referanse [REF] | Etter F8 |
|-----------|-----------------|----------|
| Blocks (totalt) | 47 | `<PLACEHOLDER>` |
| False positives | 22 | `<PLACEHOLDER>` |
| False-positive-rate | `47→22` som utgangspunkt | `<PLACEHOLDER>` |
| Berettigede blocks bevart | — | `<PLACEHOLDER>` |
| Per-substrat brutt ned | — | `<PLACEHOLDER>` |

- [ ] F8-aware features spesifisert for eventuell retrening (G2): `<PLACEHOLDER>`
- [ ] Testdekning + dokumentert fix + review: `<PLACEHOLDER>`

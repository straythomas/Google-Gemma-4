# G1 — Reparasjon (scope og definisjon av ferdig)

> **STATUS: SCAFFOLD — bygget under G0, kjøres på Server 2.** Ingen målte verdier.
> De eneste konkrete tallene er referansetall som står ordrett i beslutnings- og
> handover-dokumentet, merket **[REF]** — de er sammenligningsgrunnlag, ikke
> måling. Alle scripts er skeletons; feltnavn må verifiseres mot faktisk logg før
> kjøring.

## Definisjon av «lukket»

Et punkt er **lukket** når og bare når alle tre foreligger:

1. **Testdekning** — deterministisk test som feiler før fix, passerer etter.
2. **Dokumentert fix** — endring committet med referanse til rotårsak og test.
3. **Review** — gjennomgått og godkjent (jf. G1-utkriterium: hver feil har
   testdekning og dokumentert fix committet).

## Scope — fem rotårsaker + F7/F8/F9

| # | Punkt | Kilde | Artefakt her | Avhengighet |
|---|-------|-------|--------------|-------------|
| R1 | Regimeskifte-håndtering | Gransking | `F8_SUBSTRATIFISERING.md` (overlapper) | — |
| R2 | Svak exit-logikk | Gransking | `EXIT_OG_SL_TESTSPEC.md` | Blokkerer R5-observability |
| R3 | Distribution shift trening/live | Gransking | (G2-modellbevis; her kun observability-krok) | Måles i G2 |
| R4 | Feil bruk av confidence (conviction-decay) | Gransking | `EXIT_OG_SL_TESTSPEC.md` §confidence | — |
| R5 | Svak observability (execution, stops, logging, broker-reconciliation) | Gransking | `EVENT_SPINE_SCHEMA.md` + `scripts/spine_validate.py` | Fundament for R2/R3-verifisering |
| F9 | Udokumentert `action_mask`-gate | Gransking | `F9_DEEPDIVE_PROTOKOLL.md` + `scripts/f9_actionmask_audit.py` | **HARD BLOCKER for ENFORCING** |
| F7 | ATR-terskel rekalibrering | Gransking | `F7_ATR_REKALIBRERING.md` | — |
| F8 | Regime-substratifisering (TRENDING_*_HIGH_VOL) | Gransking | `F8_SUBSTRATIFISERING.md` | Bygger på R5-spine |

## Rekkefølge og avhengigheter

1. **F9 først** — hard blocker for ENFORCING. Ingenting promoteres til ENFORCING
   før F9 er forstått og lukket. Se `F9_DEEPDIVE_PROTOKOLL.md`.
2. **R5 / event spine** — fundamentet: uten kanonisk spine kan verken exit-logikk
   (R2), distribution shift (R3) eller F8 verifiseres reproduserbart.
   Se `EVENT_SPINE_SCHEMA.md`.
3. **R2 + R4 (exit/SL + confidence-decay)** — bygger på spine. Kritisk regel:
   entry-blocking skal **aldri** kunne blokkere exit-management.
4. **F7 + F8** — kalibrering/substratifisering, verifiseres mot spine og
   backtest.
5. **R1/R3** — regimeskifte og distribution shift; R1 overlapper F8, R3 avsluttes
   empirisk i G2.

## Tverrgående krav

- All hendelsesdata samles i **én kanonisk event spine** (R5).
- Entry-blocking skal aldri blokkere exit (`EXIT_OG_SL_TESTSPEC.md`).
- Stop-loss verifiseres eksplisitt for **både long og short**.
- Kjente, allerede fiksede måle-bugs (int-timestamps i `history_deals_get`,
  ENTRY `bar_time`-matching, naiv datetime tolket som brokertid UTC+3) **bevares**
  — de skal ikke «ryddes» bort (jf. beslutningsdok. spm. 10).

## Utkriterium G1

Hver feil (R1–R5, F7, F8, F9) har testdekning + dokumentert fix committet + review.

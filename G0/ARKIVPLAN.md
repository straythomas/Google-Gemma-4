# ARKIVPLAN — G0

> **SCAFFOLD.** Beslutningene under er hentet ordrett fra beslutningsdokumentet
> (spørsmål 6, samt WhatsApp-avklaringene for AGP_M5, M16/M17 og LEXICON).
> Ingen system stoppes uten at `GATE_MAGIC.md` er sjekket først.

## Navnekonvensjon

- Arkivmappe: `ARCHIVE_<SYSTEM>_<ÅÅÅÅ-MM-DD>`
- Alle arkivmapper settes **read-only** etter flytting.
- «Sletting» = flytting til låst, read-only arkiv. Fysisk sletting kun for
  FJERN-rader, kun etter **Thomas' skriftlige godkjenning per punkt**, og
  manifestet beholdes uansett.
- Git-arbeid skjer aldri direkte i `ARCHIVE_*`-mapper — kun i arbeidskopier.

## Standard arkiveringsprosedyre (alle ARKIVER/FJERN)

1. Stopp prosesser og planlagte oppgaver.
2. Eksporter kontohistorikk/deals der systemet har handlet.
3. Generer SHA256-manifest per fil (se `MANIFEST_README.md`).
4. Flytt til `ARCHIVE_<system>_<dato>` og sett read-only.
5. Committ manifestet i repo.

## Systemtabell

| System | Dom | Arkivmål | Prosedyre | Thomas' skriftlige godkjenning (kun FJERN) |
|--------|-----|----------|-----------|--------------------------------------------|
| V7 + Cascade (arkivmappen) | **BEHOLD** | — | Aktivt hovedspor. Ingen endringer i arkivmappen; arbeid i git-kontrollerte arbeidskopier. | — |
| AGP_TAGIN | **ARKIVER** | `ARCHIVE_AGP_TAGIN_2026-07-18` | `PROSEDYRER/AGP_TAGIN.md` | — |
| AGP_M5 | **ARKIVER** | Inn under `ARCHIVE_AGP_TAGIN_2026-07-18` | `PROSEDYRER/AGP_M5.md` (samme motorfamilie, samme manifest) | — |
| «signal reverse» (Mike-kopiboten) | **ARKIVER** | `ARCHIVE_SIGNAL_REVERSE_<ÅÅÅÅ-MM-DD>` | Standardprosedyre. Kildekode, state og logger fryses med manifest. Ingen sletting. | — |
| Delphic 3.0 / EURUSD | **ARKIVER** | `ARCHIVE_DELPHIC_<ÅÅÅÅ-MM-DD>` | Stans tjeneste + demo-kontoens bot-prosess, eksporter kontohistorikk, manifest, låst arkiv. | — |
| ScalpingBots (AN5, AN6, MAbot) | **FJERN** | `ARCHIVE_SCALPINGBOTS_<ÅÅÅÅ-MM-DD>` (manifest beholdes) | Fullstendig backup + SHA256-manifest FØR sletting. | Godkjent: `<PLACEHOLDER>`  Dato: `<PLACEHOLDER>`  Signatur: `<PLACEHOLDER>` (per mappe: AN5 / AN6 / MAbot) |
| ScalpScore (aurum_nexus_clean) | **ARKIVER** | `ARCHIVE_SCALPSCORE_<ÅÅÅÅ-MM-DD>` | Frosset sammenligningsgrunnlag (ML-referanse fra oktober). | — |
| GBOX (MT5-terminal nr. 2) | **FJERN** | `ARCHIVE_GBOX_<ÅÅÅÅ-MM-DD>` (historikk beholdes) | Eksporter handelshistorikk, konto-statements, terminal-logger, manifest — DERETTER kan terminalinstallasjonen fjernes. Historikken kan ikke destrueres. | Godkjent: `<PLACEHOLDER>`  Dato: `<PLACEHOLDER>`  Signatur: `<PLACEHOLDER>` |
| M16/M17-observerne | **ARKIVER** | Inn under `ARCHIVE_GBOX_<ÅÅÅÅ-MM-DD>` (M17 hører til GBOX-familien) | `PROSEDYRER/M16_M17.md`. Observere legger ikke ordrer — ingen posisjoner å lukke. | — |
| Den automatiske agenten (eierløs, spm. 8) | **ARKIVER** | Inn under `ARCHIVE_AGP_TAGIN_2026-07-18` | `PROSEDYRER/AUTOMATISK_AGENT.md`. Stopp, revokér + roter nøkkel, arkiver konfig/logger. | — |
| PROJECT_LEXICON | **RØRES IKKE** (dokumenteres) | — | `PROSEDYRER/LEXICON_VERIFISERING.md`. Capture-laget i shadow-trader-sporet; separat kodebase, hard grense mot V7+Cascade. Kun Mike-avledede feeds deaktiveres (punkt 10); innsamlingen ellers uavbrutt. | — |

## Doktrine (jf. WhatsApp + spm. 6/10)

Én aktiv motor på handelssiden (**V7 + Cascade**) og ett aktivt innsamlingsspor
(**shadow-capture / LEXICON**, capture-only). Alt annet er arkiv.

> Kontinuitet for LEXICON: et hull i innsamlingen ødelegger sample-integriteten
> og kan ikke rekonstrueres. Derfor arkiveres den ikke og stoppes ikke — kun
> Mike-avledede feeds deaktiveres. Se prosedyren.

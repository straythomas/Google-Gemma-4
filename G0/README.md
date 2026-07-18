# G0 — Sikring og frys (scaffold-pakke)

> **STATUS: SCAFFOLD — IKKE BEVIS.**
> Denne pakken inneholder *maler* for G0-arbeidet. Ingen forensiske verdier
> (hasher, PID-er, tidsstempler, datavolum) i denne pakken er ekte. Alt slikt
> står som `<PLACEHOLDER>` og **skal måles på Server 2 av operatøren** før det
> har noen gyldighet. Se den enkelte malen.

## Formål

Selvstendig, flyttbar pakke som skal kopieres uendret inn på Ferdinands branch
i det kanoniske repoet `straythomas/desktop-tutorial`. Dette repoet
(`straythomas/Google-Gemma-4`) brukes kun som staging. Alle referanser internt i
pakken er relative, slik at hele `G0/`-mappen kan flyttes uten endring.

## Innhold

| Fil | Formål |
|-----|--------|
| `VERIFICATION_G0.md` | Artefakt-verifisering: forventet vs. målt SHA256, PASS/FAIL, LEXICON-inventar |
| `MANIFEST_MAL.csv` | Tom manifest-mal (én rad per fil) |
| `MANIFEST_README.md` | Hvordan generere manifestet (PowerShell one-liner) |
| `ARKIVPLAN.md` | Dom per system, navnekonvensjon, read-only, godkjenningsfelt |
| `GATE_MAGIC.md` | Magic-nummer-diskriminator før noe stoppes |
| `ROTASJON_SJEKKLISTE.md` | Credential-rotasjon (punkt 13) med funksjonstester |
| `GITIGNORE.mal` | .gitignore-mal — hindrer at hemmeligheter committes |
| `PROSEDYRER/AGP_TAGIN.md` | Stopp + arkiver AGP_TAGIN |
| `PROSEDYRER/AGP_M5.md` | Stopp + arkiver AGP_M5 (inn under AGP_TAGIN-arkivet) |
| `PROSEDYRER/M16_M17.md` | Stopp + arkiver M16/M17-observerne (inn under GBOX-arkivet) |
| `PROSEDYRER/AUTOMATISK_AGENT.md` | Stopp, revokér og roter den eierløse agentens nøkkel |
| `PROSEDYRER/LEXICON_VERIFISERING.md` | Verifiser capture-only, deaktiver kun Mike-avledede feeds |

## Referansegrunnlag

Beslutningsdokumentet «AURUM NEXUS / V7 — Svar på Ferdinands 17 spørsmål»
(18.07.2026) og NEXUS masterplan v3.0 (G0–G5 s. 53; immutable baseline s. 49).
Alle beslutninger her er avledet av det dokumentet — pakken innfører ingen nye
beslutninger.

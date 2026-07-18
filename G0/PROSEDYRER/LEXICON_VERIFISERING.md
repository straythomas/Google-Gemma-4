# PROSEDYRE — PROJECT_LEXICON (verifisering, ikke arkivering)

> **SCAFFOLD — beslutningstre kodet fra WhatsApp + punkt 10 i
> beslutningsdokumentet.** Selve inspeksjonen skjer på Server 2, av Ferdinand.
> Dette dokumentet foreskriver *hva som skal sjekkes og hvilken beslutning som
> følger av funnet* — det gjør ingen inspeksjon selv.

## Utgangspunkt

LEXICON er etter alt å dømme **capture-laget** i shadow-trader-programmet:
et rent observasjonssystem som fanger tick-vinduer og et 60-feature
DNA-fingerprint per signal fra en definert pool av eksterne tradere, **uten
ordrelegging**. Det er et bevisst, separat spor med **hard grense mot V7 +
Cascade** (egen kodebase, egne stier, ingen delte data) — derfor sto det ikke i
systemlisten.

**LEXICON arkiveres ikke og stoppes ikke.** Kontinuitet er hele poenget: et hull
i innsamlingen ødelegger sample-integriteten og kan aldri rekonstrueres.
Det eneste inngrepet er deaktivering av **kun** Mike-avledede feeds (punkt 10).

## Steg 1 — Verifiser karakter FØR du konkluderer

- [ ] **Bekreft capture-only.** Søk i koden etter handelskall — det skal ikke
  finnes noen:
  - [ ] `order_send` / `OrderSend`
  - [ ] `mt5.order_send`, `positions_...`-modifikasjon, `order_check` fulgt av send
  - [ ] Andre MT5-handelskall som legger/endrer/lukker ordrer
  - Funn: `<PLACEHOLDER: filer/linjer, eller «ingen»>`
  - Forslag til søk (tilpass språk/rammeverk på server):
    ```powershell
    Select-String -Path <LEXICON_ROT>\*.py -Pattern "order_send|OrderSend|order_check" -Recurse
    ```
- [ ] **List feeds fra konfig.** Konfig-sti: `<PLACEHOLDER>`
  - Feeds definert: `<PLACEHOLDER: liste>`

## Steg 2 — Dokumentér (inn i `../VERIFICATION_G0.md` §4)

- [ ] PID(er): `<PLACEHOLDER>`
- [ ] Konfig-sti: `<PLACEHOLDER>`
- [ ] Lagringssti (tick-data): `<PLACEHOLDER>`
- [ ] Daglig datavolum: `<PLACEHOLDER>`

## Steg 3 — Beslutningstre (følg utfallet)

```
Er systemet capture-only (ingen order_send / MT5-handelskall)?
├─ NEI  → systemet KAN legge ordrer
│         └─ FRYS etter standard arkiveringsprosedyre og RAPPORTÉR
│            før videre handling. Ikke fortsett.
└─ JA
   └─ Følger systemet UTELUKKENDE Mike?
      ├─ JA  → FRYS etter standardprosedyre og RAPPORTÉR før videre
      │        handling. Ikke fortsett.
      └─ NEI → Deaktiver KUN Mike-avledede feeds (punkt 10).
               Resten av innsamlingen skal kjøre UAVBRUTT.
```

### Handlinger per utfall

- [ ] **Capture-only bekreftet + ikke utelukkende Mike** →
  - [ ] Identifisér Mike-avledede feeds: `<PLACEHOLDER>`
  - [ ] Deaktiver **kun** disse (punkt 10). Øvrige feeds: **rør ikke**.
  - [ ] Bekreft at innsamlingen ellers kjører uavbrutt: `<PLACEHOLDER>`
- [ ] **Kan legge ordrer, ELLER følger utelukkende Mike** →
  - [ ] FRYS etter standard arkiveringsprosedyre (`../ARKIVPLAN.md`)
  - [ ] RAPPORTÉR til Thomas **før videre handling**. Ikke gjør noe mer.

## Grenser (utenfor din rydding)

- Programmets egne porter gjelder for enhver **utvidelse** (bl.a. skriftlig
  Vantage-bekreftelse på multi-terminal før neste fase). Det er styring av
  shadow-sporet — **ikke** en del av G0-ryddingen.
- Mikes egen live-terminal (ANR1MT5) er ekstern, kjører live penger, og skal
  **ikke røres** (spm. 10).

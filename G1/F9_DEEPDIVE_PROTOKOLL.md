# F9 — Deep-dive protokoll: udokumentert `action_mask`-gate

> **SCAFFOLD. F9 er HARD BLOCKER for ENFORCING — står øverst i G1.**
> Ingen målte tall. Kjente forekomster refereres som **[REF]** fra granskingen.
> `scripts/f9_actionmask_audit.py` er en skeleton: feltnavn må verifiseres mot
> faktisk `cascade_internal_bot.jsonl` før kjøring — den feiler høylytt på ukjent
> skjema i stedet for å gjette.

## Hypotese

Det finnes en udokumentert `action_mask`-gate i Cascade som kan blokkere SHORT
selv når bias tilsier at SHORT skal være tillatt. Så lenge dette ikke er
forstått og lukket, kan ENFORCING gi systematisk skjeve beslutninger.

## Kjente forekomster [REF]

| Ticket | Status |
|--------|--------|
| `1320335539` | Kjent forekomst (fra gransking) — skal gjenfinnes av auditen |
| `1326952259` | Kjent forekomst (fra gransking) — skal gjenfinnes av auditen |

Auditen er «korrekt» først når begge ticketene gjenfinnes blant de flaggede
tilfellene. Gjør de ikke det, er parseren eller skjemaforståelsen feil — **ikke**
anta at forekomstene er borte.

## Protokoll

1. **Verifiser skjema.** Åpne et utvalg linjer i `cascade_internal_bot.jsonl` og
   bekreft de faktiske feltnavnene for: event-type/`action_mask`-markør,
   `bias_state`, `allow_L`, `allow_S`, ticket-referanse, tidsstempel.
   Oppdater `ASSUMED_SCHEMA` i scriptet til de faktiske navnene.
2. **Kjør auditen** (`scripts/f9_actionmask_audit.py`). Den:
   - filtrerer alle `action_mask`-events,
   - grupperer på `bias_state` × (`allow_L`, `allow_S`),
   - flagger alle tilfeller der **SHORT blokkeres** (`allow_S == false`) i
     `SHORT_BIAS` eller `NEUTRAL`,
   - kryssrefererer ticket `1320335539` og `1326952259`.
3. **Bekreft gjenfunn.** Begge [REF]-ticketene skal være i den flaggede mengden.
4. **Rotårsak.** Lokaliser koden som setter masken; dokumentér under hvilke
   betingelser SHORT maskeres, og om det er tilsiktet.
5. **Fix + test.** Deterministisk test som reproduserer et flagget tilfelle og
   verifiserer korrekt maskeatferd etter fix. Lukket = test + fix + review.

## Output

- `f9_actionmask_audit.csv` — én rad per `action_mask`-event med gruppering og flagg.
- Oppsummering (stdout / `f9_summary.txt`): antall per gruppe, antall flaggede,
  og PASS/FAIL på gjenfunn av de to [REF]-ticketene.

## Akseptkriterie (tomme felt)

- [ ] Begge [REF]-ticketene gjenfunnet: `<PLACEHOLDER>`
- [ ] Rotårsak dokumentert: `<PLACEHOLDER>`
- [ ] Test feiler før fix / passerer etter: `<PLACEHOLDER>`
- [ ] Review godkjent: `<PLACEHOLDER>`
- [ ] ENFORCING-blocker løftet: `[ ] Ja` (kun når alt over er grønt)

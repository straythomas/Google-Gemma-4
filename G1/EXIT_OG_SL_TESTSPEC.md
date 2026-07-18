# Exit & Stop-Loss — testspesifikasjon (deterministiske scenarier)

> **SCAFFOLD.** Testspesifikasjon, ikke test-data. Scenariene er deterministiske
> og kjøres på Server 2 mot faktisk motor. Ingen målte tall. Dekker R2 (svak
> exit-logikk) og R4 (feil bruk av confidence).

## Invariant 1 — entry-blocking blokkerer ALDRI exit-management

Dette er hard-regelen fra beslutningsdok. spm. 2: «entry-blocking skal aldri
kunne blokkere exit-management».

| ID | Scenario | Forventet |
|----|----------|-----------|
| EX-1 | Åpen posisjon finnes; entry-gate returnerer BLOCK for nye entries | Exit-logikk kjører uhindret; posisjonen kan lukkes/justeres |
| EX-2 | `action_mask` blokkerer retning X for entry mens åpen posisjon i X må exites | Exit av åpen X-posisjon skjer; masken påvirker kun nye entries |
| EX-3 | Alle entries blokkert (global block) | Alle åpne posisjoners exit-management og SL forblir aktive |
| EX-4 | Regimeskifte utløser entry-block midt i åpen posisjon | Exit/SL følger posisjonen, ikke entry-porten |

Hver test: sett opp åpen posisjon → aktiver entry-block → verifiser at exit-vei og
SL fortsatt fungerer. **FAIL hvis exit hindres av en entry-block.**

## Invariant 2 — stop-loss eksplisitt for BÅDE long og short

Verifiseres separat per retning — ikke anta symmetri.

| ID | Retning | Scenario | Forventet |
|----|---------|----------|-----------|
| SL-L1 | LONG | Pris faller til SL-nivå | SL utløses, posisjon lukkes på/forbi SL |
| SL-L2 | LONG | Pris gapper forbi SL | SL utløses på første tilgjengelige pris; ingen «henge igjen» |
| SL-S1 | SHORT | Pris stiger til SL-nivå | SL utløses, posisjon lukkes på/forbi SL |
| SL-S2 | SHORT | Pris gapper forbi SL | SL utløses på første tilgjengelige pris |
| SL-B1 | BEGGE | SL-nivå beregnet fra entry ± avstand | Fortegn korrekt per retning (klassisk long/short-forveksling fanges her) |

- Deterministisk pris-serie per scenario (ingen tilfeldighet).
- Verifiser mot broker-deals i event spine at SL faktisk effektuerte.

## Invariant 3 — korrekt confidence/conviction-decay (R4)

> **Definisjonsmal — fylles ut som del av fix, ikke antas her.**

| Element | Definisjon |
|---------|------------|
| `confidence` (rå) | `<PLACEHOLDER: hva modellen faktisk outputter>` |
| `conviction` (avledet) | `<PLACEHOLDER: hvordan conviction utledes av confidence>` |
| Decay-funksjon | `<PLACEHOLDER: hvordan conviction avtar over tid/barer uten bekreftelse>` |
| Decay-parametre | `<PLACEHOLDER>` |
| Feil bruk som skal unngås | `<PLACEHOLDER: den observerte feilbruken fra granskingen>` |

| ID | Scenario | Forventet |
|----|----------|-----------|
| CD-1 | Høy confidence, ingen bekreftelse over N barer | conviction decayer per definert funksjon |
| CD-2 | Confidence brukt der conviction skulle vært brukt | Test fanger forvekslingen (skal FAIL før fix) |
| CD-3 | Decay treffer gulv | Posisjonshåndtering følger definert regel ved gulv |

## Lukket når

- [ ] EX-1..4, SL-*, CD-1..3 har deterministiske tester som feiler før fix / passerer etter
- [ ] Dokumentert fix committet
- [ ] Review godkjent

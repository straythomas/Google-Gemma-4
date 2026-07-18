# Kanonisk Event Spine — skjema (R5, observability-fundament)

> **SCAFFOLD.** Skjemadefinisjon. `scripts/spine_validate.py` er en skeleton som
> feiler høylytt på ukjent skjema. Feltnavn her er den **kanoniske målformen** —
> når spine bygges fra eksisterende logger, må mapping fra faktiske loggfelt
> verifiseres før validering. Ingen målte tall.

## Hensikt

Alle signaler, cascade-beslutninger, ordrer, fills og broker-deals i **én**
tidsserie med felles nøkler, slik at validator kan reconcile
signal → beslutning → fill → PnL uten manuell liming (jf. beslutningsdok. spm. 5).

## Feltdefinisjoner (én rad per event)

| Felt | Type | Beskrivelse |
|------|------|-------------|
| `event_id` | str (unik) | Global unik ID for eventen |
| `ts_utc` | ISO-8601 UTC | Tidsstempel, **alltid UTC** (se tidssoneregel) |
| `kilde` | enum | `signal` \| `cascade_decision` \| `order` \| `fill` \| `deal` |
| `signal` | obj/null | Signal-nyttelast (symbol, retning, features-ref) |
| `cascade_decision` | obj/null | Oracle/Navigator/Executor-utfall, `action_mask`-tilstand |
| `order` | obj/null | Ordre lagt (type, pris, volum, SL/TP) |
| `fill` | obj/null | Fill (pris, volum, tid) |
| `deal` | obj/null | Broker-deal (deal-id, PnL, kommisjon, swap) |
| `magic` | int | Magic-nummer (se `GATE_MAGIC` i G0: 7000002 = V7) |
| `konto` | str | Kontonummer (f.eks. 24775387 / 25205110) |
| `sha_proveniens` | str | SHA256 av kode/konfig/checkpoint som produserte eventen |

## Nøkler som binder kjeden

- `signal.signal_id` → refereres av `cascade_decision.signal_id`
- `cascade_decision.decision_id` → refereres av `order.decision_id`
- `order.order_id` → refereres av `fill.order_id`
- `fill.fill_id` / broker-ticket → refereres av `deal.order_ref`

En komplett kjede: `signal → cascade_decision → order → fill → deal (PnL)`.
Validator skal kunne følge kjeden ende-til-ende per `signal_id`.

## Tidssoneregel (Bug 3 — eksplisitt)

- **Alt lagres i UTC.** `ts_utc` er alltid UTC.
- **Brokertid er UTC+3** og konverteres **eksplisitt** til UTC ved innlesing.
- En naiv datetime skal **aldri** tolkes som brokertid implisitt — det var
  nøyaktig Bug 3 (naiv datetime tolket som brokertid UTC+3). Konverteringen skal
  være eksplisitt og testet.
- Bevar de allerede fiksede måle-bugene (int-timestamps i `history_deals_get`,
  ENTRY `bar_time`-matching) — ikke rydd dem bort.

## Valideringskrav (se `scripts/spine_validate.py`)

1. **Skjemasjekk** — alle påkrevde felt til stede og riktig type; ukjent skjema
   feiler høylytt.
2. **Monotoni** — `ts_utc` ikke-avtagende i spine-rekkefølge; brudd rapporteres.
3. **Foreldreløse events** — enhver `cascade_decision`/`order`/`fill`/`deal` som
   refererer en forelder-nøkkel som ikke finnes, flagges.

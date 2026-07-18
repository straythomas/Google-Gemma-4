#!/usr/bin/env python3
# =============================================================================
# F9 action_mask audit  —  SKELETON. Kjøres på Server 2.
#
# ADVARSEL: Feltnavnene i ASSUMED_SCHEMA er ANTATT og MÅ VERIFISERES mot faktisk
# cascade_internal_bot.jsonl FØR kjøring. Scriptet GJETTER ALDRI: møter det en
# linje som ikke matcher forventet skjema, feiler det høylytt (SystemExit) i
# stedet for å hoppe over eller anta. Rett ASSUMED_SCHEMA til de faktiske navnene
# og kjør på nytt.
#
# Formål: filtrer action_mask-events, grupper på bias_state x (allow_L, allow_S),
# flagg alle tilfeller der SHORT blokkeres i SHORT_BIAS eller NEUTRAL, og
# kryssrefererer de kjente [REF]-ticketene fra granskingen.
# =============================================================================
import argparse
import csv
import json
import sys
from collections import Counter

# --- KJENTE FOREKOMSTER (referansegrunnlag fra gransking, IKKE måling) --------
REF_TICKETS = {"1320335539", "1326952259"}

# --- ANTATT SKJEMA — VERIFISER MOT FAKTISK LOGG FØR KJØRING -------------------
# Bytt disse strengene til de faktiske nøklene i cascade_internal_bot.jsonl.
ASSUMED_SCHEMA = {
    "event_type_field": "event_type",     # feltet som markerer event-typen
    "action_mask_value": "action_mask",   # verdien som identifiserer action_mask-events
    "bias_state": "bias_state",           # forventede verdier: LONG_BIAS / SHORT_BIAS / NEUTRAL
    "allow_long": "allow_L",
    "allow_short": "allow_S",
    "ticket": "ticket",
    "ts": "ts",                           # tidsstempel-felt (forventes UTC — se Bug 3)
}
REQUIRED_FIELDS = [
    ASSUMED_SCHEMA["event_type_field"],
    ASSUMED_SCHEMA["bias_state"],
    ASSUMED_SCHEMA["allow_long"],
    ASSUMED_SCHEMA["allow_short"],
]
# Bias-tilstander der en blokkert SHORT er mistenkelig (F9-flagg).
FLAG_BIAS_STATES = {"SHORT_BIAS", "NEUTRAL"}


def die(msg):
    sys.stderr.write("F9-AUDIT AVBRUTT: " + msg + "\n")
    sys.exit(2)


def as_bool(value, field, lineno):
    """Streng bool-tolkning. Ukjent representasjon => høylytt feil, ingen gjetting."""
    if isinstance(value, bool):
        return value
    if value in (0, 1):
        return bool(value)
    if isinstance(value, str) and value.strip().lower() in ("true", "false"):
        return value.strip().lower() == "true"
    die(f"linje {lineno}: feltet '{field}' har ukjent bool-representasjon: {value!r}. "
        f"Verifiser skjema og oppdater as_bool().")


def parse_line(raw, lineno):
    try:
        rec = json.loads(raw)
    except json.JSONDecodeError as e:
        die(f"linje {lineno}: ugyldig JSON ({e}).")
    if not isinstance(rec, dict):
        die(f"linje {lineno}: forventet JSON-objekt, fikk {type(rec).__name__}.")
    return rec


def is_action_mask(rec, lineno):
    etf = ASSUMED_SCHEMA["event_type_field"]
    if etf not in rec:
        die(f"linje {lineno}: mangler forventet felt '{etf}'. "
            f"Ukjent skjema — verifiser mot faktisk logg.")
    return rec[etf] == ASSUMED_SCHEMA["action_mask_value"]


def audit(path, out_csv, out_summary):
    groups = Counter()
    flagged = []
    ref_hits = set()
    total_mask = 0

    with open(path, "r", encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            raw = raw.strip()
            if not raw:
                continue
            rec = parse_line(raw, lineno)
            if not is_action_mask(rec, lineno):
                continue
            total_mask += 1

            for f in REQUIRED_FIELDS:
                if f not in rec:
                    die(f"linje {lineno}: action_mask-event mangler forventet felt "
                        f"'{f}'. Ukjent skjema — verifiser mot faktisk logg.")

            bias = rec[ASSUMED_SCHEMA["bias_state"]]
            allow_l = as_bool(rec[ASSUMED_SCHEMA["allow_long"]], "allow_long", lineno)
            allow_s = as_bool(rec[ASSUMED_SCHEMA["allow_short"]], "allow_short", lineno)
            ticket = str(rec.get(ASSUMED_SCHEMA["ticket"], ""))
            ts = rec.get(ASSUMED_SCHEMA["ts"], "")

            groups[(bias, allow_l, allow_s)] += 1

            short_blocked = (not allow_s) and (bias in FLAG_BIAS_STATES)
            if short_blocked:
                flagged.append({
                    "line": lineno, "ts": ts, "bias_state": bias,
                    "allow_L": allow_l, "allow_S": allow_s, "ticket": ticket,
                    "flag": "SHORT_BLOCKED_IN_" + str(bias),
                })
            if ticket in REF_TICKETS:
                ref_hits.add(ticket)

    with open(out_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["line", "ts", "bias_state",
                                           "allow_L", "allow_S", "ticket", "flag"])
        w.writeheader()
        w.writerows(flagged)

    lines = []
    lines.append(f"action_mask-events totalt: {total_mask}")
    lines.append(f"flaggede (SHORT blokkert i {sorted(FLAG_BIAS_STATES)}): {len(flagged)}")
    lines.append("grupper (bias_state, allow_L, allow_S) -> antall:")
    for (bias, al, as_), n in sorted(groups.items()):
        lines.append(f"  {bias:12} L={al!s:5} S={as_!s:5} -> {n}")
    missing = REF_TICKETS - ref_hits
    lines.append("")
    lines.append(f"[REF] ticket-gjenfunn: funnet {sorted(ref_hits)}; mangler {sorted(missing)}")
    lines.append("GJENFUNN: " + ("PASS" if not missing else
                 "FAIL — kjente forekomster IKKE gjenfunnet. Anta IKKE at de er borte; "
                 "verifiser skjema/parser."))
    summary = "\n".join(lines)
    with open(out_summary, "w", encoding="utf-8") as fh:
        fh.write(summary + "\n")
    print(summary)


def main():
    ap = argparse.ArgumentParser(description="F9 action_mask audit (skeleton).")
    ap.add_argument("logfile", help="sti til cascade_internal_bot.jsonl")
    ap.add_argument("--out-csv", default="f9_actionmask_audit.csv")
    ap.add_argument("--out-summary", default="f9_summary.txt")
    args = ap.parse_args()
    audit(args.logfile, args.out_csv, args.out_summary)


if __name__ == "__main__":
    main()

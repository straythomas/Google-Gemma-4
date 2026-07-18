#!/usr/bin/env python3
# =============================================================================
# Event Spine validator  —  SKELETON. Kjøres på Server 2.
#
# ADVARSEL: Feltnavnene i REQUIRED_FIELDS / PARENT_KEYS er den KANONISKE målformen
# fra EVENT_SPINE_SCHEMA.md. Når spine bygges fra eksisterende logger MÅ mappingen
# fra faktiske loggfelt VERIFISERES før validering. Scriptet GJETTER ALDRI: møter
# det ukjent skjema, manglende felt eller uparsbar tid, feiler det høylytt
# (SystemExit) i stedet for å anta.
#
# Sjekker: (1) skjema, (2) monotoni på ts_utc, (3) foreldreløse events.
# =============================================================================
import argparse
import json
import sys
from datetime import datetime, timezone

KILDE_ENUM = {"signal", "cascade_decision", "order", "fill", "deal"}

REQUIRED_FIELDS = ["event_id", "ts_utc", "kilde"]

# Forelder-nøkkel per kilde: (felt som peker oppover, kilden forelderen har).
# Verifiser mot faktisk spine-bygg før bruk.
PARENT_KEYS = {
    "cascade_decision": ("signal_id", "signal"),
    "order": ("decision_id", "cascade_decision"),
    "fill": ("order_id", "order"),
    "deal": ("order_ref", "fill"),
}
# Nøkkelen hver kilde eksponerer for sine barn.
CHILD_EXPOSED_KEY = {
    "signal": "signal_id",
    "cascade_decision": "decision_id",
    "order": "order_id",
    "fill": "fill_id",
}


def die(msg):
    sys.stderr.write("SPINE-VALIDATE AVBRUTT: " + msg + "\n")
    sys.exit(2)


def parse_ts_utc(value, lineno):
    """Streng UTC-parsing. Naiv datetime => høylytt feil (Bug 3: naiv tid skal
    ALDRI tolkes implisitt som brokertid UTC+3)."""
    if not isinstance(value, str):
        die(f"linje {lineno}: 'ts_utc' må være ISO-8601-streng, fikk {type(value).__name__}.")
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as e:
        die(f"linje {lineno}: kan ikke parse 'ts_utc'={value!r} ({e}).")
    if dt.tzinfo is None:
        die(f"linje {lineno}: 'ts_utc'={value!r} er NAIV (uten tzinfo). "
            f"Avvist — brokertid UTC+3 må konverteres eksplisitt til UTC (Bug 3).")
    return dt.astimezone(timezone.utc)


def load(path):
    events = []
    with open(path, "r", encoding="utf-8") as fh:
        for lineno, raw in enumerate(fh, 1):
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except json.JSONDecodeError as e:
                die(f"linje {lineno}: ugyldig JSON ({e}).")
            if not isinstance(rec, dict):
                die(f"linje {lineno}: forventet objekt, fikk {type(rec).__name__}.")
            for f in REQUIRED_FIELDS:
                if f not in rec:
                    die(f"linje {lineno}: mangler påkrevd felt '{f}'. Ukjent skjema.")
            if rec["kilde"] not in KILDE_ENUM:
                die(f"linje {lineno}: ukjent 'kilde'={rec['kilde']!r}. "
                    f"Forventet én av {sorted(KILDE_ENUM)}.")
            rec["_ts"] = parse_ts_utc(rec["ts_utc"], lineno)
            rec["_line"] = lineno
            events.append(rec)
    return events


def check_monotoni(events):
    problems = []
    prev = None
    for e in events:
        if prev is not None and e["_ts"] < prev["_ts"]:
            problems.append(
                f"linje {e['_line']}: ts_utc {e['ts_utc']} < forrige {prev['ts_utc']} "
                f"(linje {prev['_line']}) — ikke-monoton.")
        prev = e
    return problems


def check_orphans(events):
    exposed = {kilde: set() for kilde in CHILD_EXPOSED_KEY}
    for e in events:
        k = e["kilde"]
        key_field = CHILD_EXPOSED_KEY.get(k)
        if key_field and key_field in e:
            exposed[k].add(e[key_field])
    problems = []
    for e in events:
        k = e["kilde"]
        if k in PARENT_KEYS:
            ref_field, parent_kilde = PARENT_KEYS[k]
            if ref_field not in e:
                problems.append(
                    f"linje {e['_line']}: '{k}' mangler forelder-referanse '{ref_field}'.")
                continue
            if e[ref_field] not in exposed.get(parent_kilde, set()):
                problems.append(
                    f"linje {e['_line']}: foreldreløs '{k}' — {ref_field}={e[ref_field]!r} "
                    f"finnes ikke blant '{parent_kilde}'-events.")
    return problems


def main():
    ap = argparse.ArgumentParser(description="Event spine validator (skeleton).")
    ap.add_argument("spinefile", help="sti til kanonisk event spine (jsonl)")
    args = ap.parse_args()

    events = load(args.spinefile)
    mono = check_monotoni(events)
    orphans = check_orphans(events)

    print(f"events lest: {len(events)}")
    print(f"monotoni-brudd: {len(mono)}")
    for p in mono:
        print("  " + p)
    print(f"foreldreløse events: {len(orphans)}")
    for p in orphans:
        print("  " + p)

    if mono or orphans:
        sys.exit(1)
    print("SPINE OK: skjema, monotoni og foreldre-referanser konsistente.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""CSV Cleaner Lite - local, no dependencies (Python 3.10+).

Free lite edition: cleans up to 50 data rows. Trims whitespace, drops
empty rows, dedupes, normalizes emails to lowercase, and writes a
validation report. Full toolkit (unlimited rows, $19):
https://payhip.com/b/QKy7D
Bundle with InvoiceSheet ($29): both for $39:
https://bailey3039.gumroad.com/l/pfjeif
"""

import argparse, csv, json, sys

VERSION = "0.1.2"
MAX_ROWS = 50
FULL_VERSION_URL = "https://payhip.com/b/QKy7D?utm_source=docker&utm_medium=cli&utm_campaign=csv_cli_overlimit"
BUNDLE_URL = "https://bailey3039.gumroad.com/l/pfjeif?utm_source=docker&utm_medium=cli&utm_campaign=csv_cli_overlimit_bundle"

def clean(rows, dedupe=True, lower_email=True):
    report = {"rows_in": len(rows), "empty_dropped": 0, "dupes_dropped": 0,
              "cells_trimmed": 0, "emails_lowered": 0}
    out = []; seen = set()
    for r in rows:
        nr = {}
        for k, v in r.items():
            if v is None: v = ""
            t = v.strip()
            if t != v: report["cells_trimmed"] += 1
            if lower_email and k and "email" in k.lower() and t != t.lower():
                t = t.lower(); report["emails_lowered"] += 1
            nr[k] = t
        if not any(nr.values()):
            report["empty_dropped"] += 1; continue
        key = tuple((k, (v.lower() if isinstance(v, str) else v)) for k, v in nr.items())
        if dedupe and key in seen:
            report["dupes_dropped"] += 1; continue
        seen.add(key); out.append(nr)
    report["rows_out"] = len(out)
    return out, report

def main():
    ap = argparse.ArgumentParser(
        description="Clean a messy CSV locally (free lite edition, up to 50 rows). "
                    "Full toolkit: https://payhip.com/b/QKy7D")
    ap.add_argument("input", nargs="?")
    ap.add_argument("-o", "--output", default="cleaned.csv")
    ap.add_argument("--report", default="clean_report.json")
    ap.add_argument("--keep-dupes", action="store_true")
    ap.add_argument("--version", action="version", version=f"csv-cleaner {VERSION}")
    a = ap.parse_args()
    if not a.input:
        ap.error("the following arguments are required: input")
    with open(a.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f); fields = reader.fieldnames or []
        rows = list(reader)
    out, report = clean(rows, dedupe=not a.keep_dupes)
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
    json.dump(report, open(a.report, "w"), indent=2)
    print(json.dumps(report, indent=2))
    print(f"wrote {a.output} and {a.report}")
    if len(rows) > MAX_ROWS:
        print(f"note: this file has {len(rows)} data rows, beyond the {MAX_ROWS}-row free lite limit; it was cleaned in full this time.")
        print(f"For batch cleaning of whole folders, column rules and reporting, the full CSV Cleaner Toolkit ($19, one-time) is at {FULL_VERSION_URL}")
        print(f"Bundle with InvoiceSheet ($29): both for $39 at {BUNDLE_URL}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

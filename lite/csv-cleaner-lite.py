#!/usr/bin/env python3
"""CSV Cleaner Lite - local, no dependencies (Python 3.10+).

Free lite edition: cleans up to 50 data rows. Trims whitespace, drops
empty rows, dedupes, normalizes emails to lowercase, and writes a
validation report. Full toolkit (unlimited rows, $19):
https://payhip.com/b/QKy7D
"""

import argparse, csv, json, sys

VERSION = "1.2.0"
MAX_ROWS = 50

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
    if len(rows) > MAX_ROWS:
        print(f"CSV Cleaner Lite cleans up to {MAX_ROWS} rows "
              f"(this file has {len(rows)}). Full toolkit with unlimited rows: "
              "https://payhip.com/b/QKy7D", file=sys.stderr)
        return 2
    out, report = clean(rows, dedupe=not a.keep_dupes)
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
    json.dump(report, open(a.report, "w"), indent=2)
    print(json.dumps(report, indent=2))
    print(f"wrote {a.output} and {a.report}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

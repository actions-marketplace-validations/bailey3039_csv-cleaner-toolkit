#!/usr/bin/env python3
"""Clean a CSV file: trim whitespace, drop empty rows/columns, remove exact duplicates."""
import argparse, csv, sys

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--dedupe", default="true")
    p.add_argument("--drop-empty-columns", default="true")
    a = p.parse_args()
    with open(a.input, newline="", encoding="utf-8-sig") as f:
        rows = [[c.strip().lower() if "@" in c else c.strip() for c in r] for r in csv.reader(f)]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        print("rows_in=0 rows_out=0"); open(a.output,"w").close(); return
    width = max(len(r) for r in rows)
    rows = [r + [""]*(width-len(r)) for r in rows]
    if a.drop_empty_columns.lower() == "true":
        keep = [i for i in range(width) if any(r[i] for r in rows)]
        rows = [[r[i] for i in keep] for r in rows]
    rows_in = len(rows)
    if a.dedupe.lower() == "true" and len(rows) > 1:
        seen, out = set(), [rows[0]]
        for r in rows[1:]:
            t = tuple(r)
            if t not in seen:
                seen.add(t); out.append(r)
        rows = out
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)
    print(f"rows_in={rows_in} rows_out={len(rows)} duplicates_removed={rows_in-len(rows)}")

if __name__ == "__main__":
    main()

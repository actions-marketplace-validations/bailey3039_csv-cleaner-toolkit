#!/usr/bin/env python3
"""Clean a CSV file: trim cells, drop empty rows, dedupe, normalize emails."""
import argparse, csv, sys

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--dedupe", default="true")
    args = p.parse_args()
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        open(args.output, "w").close(); print("rows_in=0 rows_out=0"); return
    header = [c.strip() for c in rows[0]]
    email_cols = [i for i, h in enumerate(header) if "email" in h.lower()]
    seen, out, dupes, empties = set(), [], 0, 0
    for raw in rows[1:]:
        row = [c.strip() for c in raw]
        if not any(row):
            empties += 1; continue
        for i in email_cols:
            if i < len(row):
                row[i] = row[i].lower()
        key = tuple(row)
        if args.dedupe.lower() == "true" and key in seen:
            dupes += 1; continue
        seen.add(key); out.append(row)
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(out)
    print(f"rows_in={len(rows)-1} rows_out={len(out)} duplicates_removed={dupes} empty_rows_removed={empties}")

if __name__ == "__main__":
    main()

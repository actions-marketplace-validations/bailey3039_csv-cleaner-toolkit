"""csv-cleaner-lite: trim cells, drop empty rows, dedupe rows.

Free lite tier: up to 50 data rows per run.
Full version ($19): https://payhip.com/b/QKy7D?utm_campaign=pypi_csv
"""
import argparse
import csv
import sys

FREE_ROW_LIMIT = 50


def clean(rows):
    """Return (cleaned rows incl. header, empty_dropped, dupes_dropped, truncated)."""
    out, seen = [], set()
    empty = dupes = truncated = 0
    for i, raw in enumerate(rows):
        row = [c.strip() for c in raw]
        if i == 0:
            out.append(row)
            continue
        if all(not c for c in row):
            empty += 1
            continue
        key = tuple(c.lower() for c in row)
        if key in seen:
            dupes += 1
            continue
        seen.add(key)
        if len(out) - 1 >= FREE_ROW_LIMIT:
            truncated += 1
            continue
        out.append(row)
    return out, empty, dupes, truncated


def main(argv=None):
    p = argparse.ArgumentParser(prog="csv-cleaner-lite",
        description="Clean a CSV: trim cells, drop empty rows, dedupe rows. Free lite tier: up to 50 data rows.")
    p.add_argument("input")
    p.add_argument("-o", "--output")
    args = p.parse_args(argv)
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    out, empty, dupes, truncated = clean(rows)
    dest = open(args.output, "w", newline="", encoding="utf-8") if args.output else sys.stdout
    try:
        csv.writer(dest).writerows(out)
    finally:
        if args.output:
            dest.close()
    print(f"{len(out)-1} data rows, {empty} empty dropped, {dupes} dupes dropped"
          + (f", {truncated} rows over free {FREE_ROW_LIMIT}-row limit truncated" if truncated else ""),
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

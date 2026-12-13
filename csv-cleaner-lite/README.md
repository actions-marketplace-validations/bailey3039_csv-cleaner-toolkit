# csv-cleaner-lite

A tiny, dependency-free Rust CLI that cleans a messy CSV file locally:
trims whitespace in every cell, drops empty rows, and removes duplicate rows.

Free lite tier: up to **50 data rows** per run (extra rows are truncated with a warning).

## Install

```sh
cargo install csv-cleaner-lite
```

Also available via Docker: `docker pull bailey3039/csv-cleaner-lite`

## Usage

```sh
csv-cleaner-lite input.csv -o cleaned.csv

# or print to stdout:
csv-cleaner-lite input.csv
```

## Full version

Need batch cleaning, validation reports and larger files?
CSV Cleaner Toolkit (full version, $19): https://payhip.com/b/QKy7D

Bundle deal: CSV Cleaner Toolkit ($19) + InvoiceSheet ($29) = $48 separately; get both for $39 (save $9): https://bailey3039.gumroad.com/l/pfjeif?utm_source=crates&utm_campaign=bundle_cross_sell

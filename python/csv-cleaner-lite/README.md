# csv-cleaner-lite

A tiny, dependency-free Python CLI that cleans a messy CSV file locally:
trims whitespace in every cell, drops empty rows, and removes duplicate rows.

Free lite tier: up to **50 data rows** per run (extra rows are truncated with a warning).

## Install

```sh
pip install csv-cleaner-lite
```

## Usage

```sh
csv-cleaner-lite input.csv -o cleaned.csv
# or print to stdout:
csv-cleaner-lite input.csv
```

## Full version

Need batch cleaning, validation reports and larger files?
CSV Cleaner Toolkit (full version, $19): https://payhip.com/b/QKy7D?utm_campaign=pypi_csv

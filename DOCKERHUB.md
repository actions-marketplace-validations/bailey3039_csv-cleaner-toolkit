# CSV Cleaner Lite — clean messy CSV files locally, no uploads

Exported a contact or order list full of duplicates, stray spaces and SHOUTING emails? Run one command, get a clean CSV plus an audit report showing exactly what changed. Your data never leaves your machine.

The free lite edition cleans up to 50 rows per run: it trims whitespace, drops empty rows, dedupes rows (case-insensitive), lowercases email columns, and writes a cleaned CSV + JSON validation report (rows in/out, dupes/empty dropped, cells trimmed).

## Quick start

```bash
docker pull bailey3039/csv-cleaner-lite
docker run --rm -v "$PWD:/work" bailey3039/csv-cleaner-lite messy.csv -o cleaned.csv --report clean_report.json
```

Works on any CSV with a header row. Excel/Google Sheets: export CSV first.

## Free lite vs full toolkit

- **Free lite (this image):** up to 50 rows per run, local CLI, no account, no uploads.
- **Full toolkit — $19 one-time:** unlimited rows, batch cleaning, validation reports, local tool plus documentation: https://payhip.com/b/QKy7D?utm_source=dockerhub&utm_medium=referral&utm_campaign=dockerhub_csv

Also from the same maker: InvoiceSheet Batch Toolkit turns a folder of supplier invoice PDFs into one clean Excel workbook, locally. Get both tools in one bundle for **$39** (save $9): https://bailey3039.gumroad.com/l/pfjeif?utm_source=dockerhub&utm_medium=referral&utm_campaign=bundle_cross_sell

Source and other install channels (pip, cargo, Homebrew, asdf, Scoop): https://github.com/bailey3039/csv-cleaner-toolkit

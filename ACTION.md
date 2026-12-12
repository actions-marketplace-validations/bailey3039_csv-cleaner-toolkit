# CSV Cleaner Toolkit Action

Clean a messy CSV file in CI: trim whitespace, drop empty rows and columns,
and remove exact duplicate rows. No uploads — everything runs in your runner.

## Usage

```yaml
- uses: bailey3039/csv-cleaner-action@v1
  with:
    input: data/messy.csv
    output: data/cleaned.csv
    # dedupe: 'true'            # default
    # drop-empty-columns: 'true' # default
```

## Example

Input (`examples/messy.csv`):

```csv
 name , email , , city
 Alice , alice@example.com , , NYC
Bob,bob@example.com,,LA

 Alice , alice@example.com , , NYC
```

Output:

```csv
name,email,city
Alice,alice@example.com,NYC
Bob,bob@example.com,LA
```

Self-test: `rows_in=4 rows_out=3 duplicates_removed=1`

## Need more CSV tools?

This Action covers the basics. The browser-based CSV Cleaner Toolkit does
more (merge, split, sort, find & replace, rename columns, and more) with no
uploads:

- Free version (up to 50 rows): https://worriedly-milo-989.rehost.page/?utm_campaign=gh_action_csv
- Full toolkit ($19, one-time): https://payhip.com/b/QKy7D?utm_campaign=gh_action_csv

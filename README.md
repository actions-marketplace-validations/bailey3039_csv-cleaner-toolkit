# CSV Cleaner Toolkit

Clean messy CSV files in seconds — locally, privately, no uploads, no account.

**[Try the free version (up to 50 rows)](https://worriedly-milo-989.rehost.page/)** · **[Get the full toolkit — $19 one-time](https://payhip.com/b/QKy7D?utm_source=github&utm_medium=readme&utm_campaign=github_csv&utm_content=top_cta)**

## Where to get it

- **itch.io page:** https://bailey3039.itch.io/csv-cleaner-toolkit
- **Interactive demo (free, up to 50 rows):** https://csv-cleaner-toolkit-demo.streamlit.app/ — runs on Streamlit Community Cloud servers, so use sample data there; the full toolkit runs 100% locally.
- **Full toolkit — $19 one-time (Payhip):** https://payhip.com/b/QKy7D?utm_source=github&utm_medium=readme&utm_campaign=github_csv
- **Also on Gumroad:** https://bailey3039.gumroad.com/l/hipnp

## What it does

- Removes duplicate rows and empty rows automatically
- Trims stray whitespace in every cell
- Normalizes email addresses (case and spacing)
- Produces a clear validation report of everything it changed
- Runs 100% locally in your browser — your data never leaves your machine
- No dependencies, no subscription, one-time purchase

## Before / after

Messy input (`examples/messy.csv` in this repo):

```csv
name, email , city
 Alice , ALICE@Example.com , Berlin
Bob,bob@example.com,Paris
 Alice , ALICE@Example.com , Berlin

Carol,carol@example.com , Rome
```

Cleaned output (`examples/cleaned.csv`):

```csv
name,email,city
Alice,alice@example.com,Berlin
Bob,bob@example.com,Paris
Carol,carol@example.com,Rome
```

## Pricing

- **Free version:** clean up to 50 rows in your browser — https://worriedly-milo-989.rehost.page/
- **Full toolkit: $19 one-time** on Payhip — unlimited rows, local tool plus documentation — https://payhip.com/b/QKy7D?utm_source=github&utm_medium=readme&utm_campaign=github_csv&utm_content=pricing
- Bundle: InvoiceSheet + CSV Cleaner Toolkit together for $39 (separately $48, save $9): https://bailey3039.gumroad.com/l/pfjeif?utm_source=github&utm_medium=readme&utm_campaign=bundle_cross_sell

## FAQ

**Does my data get uploaded?** No. Cleaning happens locally; nothing is sent to a server.

**Do I need to install anything for the free version?** No, it runs in your browser for files up to 50 rows.

**Is it a subscription?** No, it is a one-time payment.

## GitHub Action

Clean CSV files in CI with this repository as a composite Action — listed on the GitHub Marketplace: https://github.com/marketplace/actions/csv-cleaner-toolkit-action

```yaml
- uses: bailey3039/csv-cleaner-toolkit@v1.1.1
  with:
    input: data/messy.csv
    output: data/cleaned.csv
    dedupe: 'true'
```

It trims whitespace, removes duplicate and empty rows, and normalizes email
addresses (Python 3 standard library only). This Action covers those basic
steps; it does not include every feature of the full toolkit.

- **Free browser version (up to 50 rows):** https://worriedly-milo-989.rehost.page/?utm_source=github&utm_medium=action&utm_campaign=gh_action_csv
- **Full toolkit — $19 one-time:** https://payhip.com/b/QKy7D?utm_source=github&utm_medium=action&utm_campaign=gh_action_csv

## Container image (free lite)

```bash
docker pull ghcr.io/bailey3039/csv-cleaner-lite:latest
docker run --rm -v "$PWD:/work" ghcr.io/bailey3039/csv-cleaner-lite:latest /work/messy.csv -o /work/cleaned.csv
```

Trims whitespace, removes duplicate and empty rows, and lowercases email
columns (Python standard library only). This free lite image covers those
basic steps; it does not include every feature of the full toolkit.

- **Full toolkit — $19 one-time:** https://payhip.com/b/QKy7D?utm_campaign=ghcr_csv

## Docker Hub image (free lite)

```bash
docker pull bailey3039/csv-cleaner-lite:latest
docker run --rm -v "$PWD:/work" bailey3039/csv-cleaner-lite:latest /work/messy.csv -o /work/cleaned.csv
```

Also on Docker Hub: https://hub.docker.com/r/bailey3039/csv-cleaner-lite

- **Free browser version (up to 50 rows):** https://worriedly-milo-989.rehost.page/?utm_campaign=dockerhub_csv
- **Full toolkit — $19 one-time:** https://payhip.com/b/QKy7D?utm_campaign=dockerhub_csv

## Install the free lite CLI

Prefer the command line? The free lite version (up to 50 rows per run) is available via PyPI (pip/pipx/uvx/mise), crates.io, Homebrew, asdf, Scoop (Windows) and JSR (Deno):

```bash
pip install csv-cleaner-lite
pipx install csv-cleaner-lite
uvx csv-cleaner-lite
mise use pypi:csv-cleaner-lite
cargo install csv-cleaner-lite
brew tap bailey3039/tap
brew install csv-cleaner
asdf plugin add csv-cleaner https://github.com/bailey3039/asdf-csv-cleaner
asdf install csv-cleaner 0.1.0
scoop bucket add bailey3039 https://github.com/bailey3039/scoop-bucket
scoop install csv-cleaner
deno add jsr:@bailey3039/csv-cleaner-lite
nix run github:bailey3039/csv-cleaner-toolkit -- --help
```

- PyPI: https://pypi.org/project/csv-cleaner-lite/?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- crates.io: https://crates.io/crates/csv-cleaner-lite?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- Homebrew tap: https://github.com/bailey3039/homebrew-tap?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- asdf plugin: https://github.com/bailey3039/asdf-csv-cleaner?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- Scoop bucket: https://github.com/bailey3039/scoop-bucket?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- JSR (Deno): https://jsr.io/@bailey3039/csv-cleaner-lite
- Open VSX (VS Code extension, free up to 50 rows): https://open-vsx.org/extension/bailey3039/csv-cleaner-lite?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- VS Code Marketplace (VS Code extension, free up to 50 rows): https://marketplace.visualstudio.com/items?itemName=bailey3039.csv-cleaner-lite&utm_source=github&utm_medium=readme&utm_campaign=readme_vscode
- Microsoft Edge Add-ons (browser extension, free): https://microsoftedge.microsoft.com/addons/detail/csv-cleaner-lite/jpdlmhpceckoafdhebkbcfcnndkkkoig?utm_source=github&utm_medium=readme&utm_campaign=readme_install
- LibHunt project page: https://www.libhunt.com/r/csv-cleaner-toolkit?utm_source=github&utm_medium=readme&utm_campaign=readme_libhunt

Need unlimited rows, batch cleaning and validation reports? The full toolkit is $19 one-time: https://payhip.com/b/QKy7D?utm_source=github&utm_medium=readme&utm_campaign=readme_install

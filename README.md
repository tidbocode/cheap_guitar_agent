# cheap_guitar_agent

A CLI tool that searches the [Reverb](https://reverb.com) marketplace for cheap guitars and displays results as a table with clickable URLs.

## Requirements

- Python 3.11+
- A Reverb personal access token ([get one here](https://reverb.com/my/api_tokens))

## Setup

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows bash
pip install -e .
cp .env.example .env             # add your REVERB_API_KEY
```

## Usage

```bash
# Defaults: electric guitar, under $200, 25 results
cheap-guitar

# Examples
cheap-guitar --sort price_asc
cheap-guitar --query "acoustic guitar" --max-price 300 --limit 10
cheap-guitar --query "fender stratocaster" --condition excellent --sort price_asc
cheap-guitar --help
```

## Options

| Flag | Short | Default | Description |
|------|-------|---------|-------------|
| `--max-price` | `-p` | 200 | Maximum price in USD |
| `--query` | `-q` | `electric guitar` | Search terms |
| `--condition` | `-k` | `all` | `all`, `brand-new`, `mint`, `excellent`, `very-good`, `good`, `fair`, `poor`, `non-functioning` |
| `--limit` | `-l` | 25 | Max results to return |
| `--sort` | `-s` | `relevance` | `relevance`, `price_asc`, `price_desc`, `newest` |

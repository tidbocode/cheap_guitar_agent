# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

`cheap_guitar_agent` is a CLI tool that queries the Reverb marketplace API and returns guitar listings under a configurable price threshold, displayed as a Rich table in the terminal followed by a numbered URL list.

## Stack

- **Python 3.11+**
- `click` — CLI argument parsing
- `requests` — Reverb API HTTP calls
- `rich` — terminal table output
- `python-dotenv` — loads `REVERB_API_KEY` from `.env`

## Setup

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows bash
pip install -e .
cp .env.example .env             # then add your Reverb personal access token
```

## Commands

```bash
# Run with defaults ($200 max, "electric guitar" query, any condition, 25 results, relevance sort)
cheap-guitar

# Or via module
python -m cheap_guitar_agent

# All options
cheap-guitar --max-price 150 --query "acoustic guitar" --condition good --limit 10 --sort price_asc
cheap-guitar --help
```

### CLI options

| Flag | Short | Default | Choices |
|------|-------|---------|---------|
| `--max-price` | `-p` | 200 | any float |
| `--query` | `-q` | `electric guitar` | any string |
| `--condition` | `-k` | `all` | `all`, `brand-new`, `mint`, `excellent`, `very-good`, `good`, `fair`, `poor`, `non-functioning` |
| `--limit` | `-l` | 25 | any int |
| `--sort` | `-s` | `relevance` | `relevance`, `price_asc`, `price_desc`, `newest` |

## Architecture

```
cheap_guitar_agent/
  client.py    # fetch_listings() — Reverb API call, filters and sorts results
  display.py   # show_listings()  — renders Rich table + numbered URL list
  cli.py       # Click entry point, wires options → client → display
```

The Reverb API base is `https://api.reverb.com/api`. Listings are fetched from `GET /listings` using `query`, `price_max`, `condition_slugs[]`, `per_page`, and `sort` params. Auth is a Bearer token via `Authorization` header with `Accept-Version: 3.0` required. Price is enforced client-side after the API response since the API doesn't strictly honor `price_max`.

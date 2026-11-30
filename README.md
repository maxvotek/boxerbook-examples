# Boxerbook examples: boxing data in Python

Small, dependency-free Python scripts over the [Boxerbook](https://boxerbook.com) boxing catalog: 205,000+ professional
bouts, 36,000+ boxers, and for upcoming bouts a win probability with its signals and the market consensus.

Guides and field definitions: **[boxerbook.ai](https://boxerbook.ai)** ([developers](https://boxerbook.ai/developers/),
[data](https://boxerbook.ai/data/), [boxing dataset for machine learning](https://boxerbook.ai/data/boxing-dataset/)).

| Script | What it does | Key |
|---|---|---|
| [`model_vs_market.py`](model_vs_market.py) | Next 30 days of cards: model probability against the market consensus, largest gaps first | none |
| [`dataset_sample.py`](dataset_sample.py) | Loads the public sample from Hugging Face and scores its forecasts (accuracy, Brier) | none |
| [`bout_signals.py`](bout_signals.py) | The pre-fight signals of one bout: record, age, layoff, form, stoppage share, rating, model, market | free |
| [`implied_probability.py`](implied_probability.py) | Decimal, American or fractional odds to implied probability, margin removed | none |

```bash
python3 model_vs_market.py
python3 dataset_sample.py
export BOXERBOOK_API_KEY=...   # free: https://boxerbook.com/developers
python3 bout_signals.py 193203
```

## The API in one minute

- Base URL `https://boxerbook.com/v1`, JSON, OpenAPI 3.1 at [`/v1/openapi.json`](https://boxerbook.com/v1/openapi.json).
- No key: `/schedule`, `/results`, `/boxers/search`, `/rankings/{division}`. Free key: lookups by id (`/bouts/{id}`, `/boxers/{id}`).
- `forecast.p_a` is the model's probability that side a wins; `market.p_a` is the consensus of quoted prices with the margin
  removed. Both are information, not advice.
- For AI assistants the same data is an MCP server: `https://mcp.boxerbook.com/mcp` (no key), see
  [boxerbook-mcp](https://github.com/maxvotek/boxerbook-mcp).

## Studies on the same data

- [What affects the probability of winning a boxing match?](https://boxerbook.ai/articles/what-affects-the-probability-of-winning-a-boxing-match/) (34,414 bouts)
- [How accurate are boxing odds?](https://boxerbook.ai/articles/how-accurate-are-boxing-odds/) (1,766 bouts)

## Terms

The scripts are MIT-licensed. The data is under the [Boxerbook data terms](https://boxerbook.com/terms#data): free to read
and cite with a link; products and bulk use need a plan or a licence.

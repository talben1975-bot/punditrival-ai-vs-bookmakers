# Our football model loses to the betting market. Here is the data.

A walk-forward test of a Dixon-Coles football model against Pinnacle's margin-free closing price,
over **10,930 matches** in **9 European leagues**, **5 August 2022 to 14 January 2026**.

| Metric (1X2, lower is better) | Our model | Pinnacle close |
|---|---|---|
| **Log loss** | **0.9866** | **0.9628** |
| Hit rate | 52.3% | 53.9% |

Always picking the home side scores 44.1%. **The market is sharper than the model, in every one of the
nine leagues.** We publish that because a track record is only worth reading if the losses are in it.

This repository is the per-match data behind that result, free to reuse under CC BY 4.0.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24493762.svg)](https://doi.org/10.5281/zenodo.24493762)

The same data is archived on Zenodo with a DOI, so it can be cited in work that needs a fixed,
versioned reference: <https://doi.org/10.5281/zenodo.24493762>.

It is also on the Hugging Face Hub, where the rows can be browsed in the dataset viewer or
loaded directly: <https://huggingface.co/datasets/Talebn1975/ai-vs-bookmakers>

It is on Kaggle too, with the same files and description:
<https://www.kaggle.com/datasets/talb1975/ai-vs-bookmakers-football-model-vs-pinnacle>

```python
from datasets import load_dataset
matches = load_dataset("Talebn1975/ai-vs-bookmakers", "matches", split="train")
```

## What is in here

| File | What it is |
|---|---|
| `data/matches.csv` | 10,930 rows, one per match: both sides, the score, Pinnacle's opening and closing prices for all three outcomes, the best market price, and the model's own win/draw/loss probabilities |
| `data/by-league.csv` | The same result aggregated per league: log loss and hit rate, model against market, and - scored separately - Pinnacle's **opening** price, how much the price improved by kick-off, a 95% paired-bootstrap interval on that improvement, and the bookmaker's margin at both points |
| `data/by-league-and-calibration.json` | Calibration buckets - how often calls rated 20-30%, 40-50% and so on actually came true |
| `reproduce.py` | Recomputes both log losses and both hit rates from `matches.csv`. No dependencies beyond the standard library |
| `METHODOLOGY.md` | How the model is fitted, how the bookmaker margin is removed, and what the columns mean |
| `CITATION.cff` | Machine-readable citation |

## Reproduce the headline numbers

```
python reproduce.py
```

It reads `data/matches.csv` and prints the two log losses and the two hit rates. If they do not match the
table above, the table is wrong and we want to know.

## The one thing to be careful about

A model losing to the closing line is the normal result, not a scandal. The closing price of a sharp
bookmaker is one of the best-calibrated public forecasts that exists for football. The interesting
question is not whether a model beats it - almost none do - but by how much, and in which leagues. The
per-league table in `data/by-league.csv` is there for exactly that.

## Scope and honest limits

- Nine leagues only: Premier League, Championship, Ligue 1, La Liga, Serie A, Bundesliga, Eredivisie,
  Primeira Liga and the Scottish Premiership. Cups, other divisions and national teams are not in this set.
- Walk-forward: for every match the model is fitted only on matches played before it. No look-ahead.
- Prices are Pinnacle's, with the margin removed multiplicatively. That choice is ours and it is
  debatable; `METHODOLOGY.md` says exactly what was done so a different choice can be applied to the raw
  prices, which are included unmodified.
- The model's goals and both-teams-to-score probabilities are not in this dataset. Those are a members
  feature on the site and no accuracy figure has been published for them, so none is implied here.

## Licence and attribution

### Cite this dataset

> PunditRival (2026). *Football prediction model vs Pinnacle closing odds: 10,930 matches, nine European
> leagues, 2022-2026* [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.24493762>

That DOI always resolves to the newest version. `CITATION.cff` in this repository carries the same
reference in machine-readable form.

CC BY 4.0. Use it, change it, publish on top of it - please credit **PunditRival** and link to
<https://punditrival.com/research/ai-vs-bookmakers>, which is the home of this dataset and where the
figures are kept up to date.

Live graded predictions, hashed before kick-off and settled afterwards, are at
<https://punditrival.com/archive>.

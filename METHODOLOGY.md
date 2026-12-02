# Methodology

## The model
A Dixon-Coles bivariate Poisson goal model. Each team gets an attack and a defence rating fitted from
roughly the last two seasons of its own league, with recent matches weighted more heavily. Those ratings
give expected goals for both sides; a grid of scorelines follows, and the home / draw / away probabilities
are read off that grid. They sum to 1.

**Walk-forward.** For every match in this dataset the model was fitted only on matches played *before*
that match. Nothing is fitted on data from the future of its own prediction. This is why the result is a
test and not a description.

## Removing the bookmaker's margin
A decimal price implies a probability of `1 / price`. Because a margin is built into every price, the
implied probabilities of the three outcomes sum to more than 1. We divide each by that sum, which is the
multiplicative (proportional) method.

Worked example: prices 2.10 / 3.40 / 3.60 imply 47.6% / 29.4% / 27.8%, a total of 104.8%. Dividing each by
1.048 gives 45.4% / 28.1% / 26.5%.

**This choice is debatable and it is ours.** Shin, power and additive methods all exist and give slightly
different numbers. The raw prices are in `data/matches.csv` unmodified, so any other method can be applied
to them directly rather than inheriting ours.

## The scores
- **Log loss** is the multiclass log loss over the three outcomes: `-mean(log p_actual)`. Lower is better.
  It punishes confident wrong calls much harder than a hit rate does, which is why it is the headline here.
- **Hit rate** counts how often the highest-probability outcome was the one that happened, over every
  match in the set - not over a selection.

## Columns in `data/matches.csv`

| Column | Meaning |
|---|---|
| `league` | Football-Data league code: E0 Premier League, E1 Championship, F1 Ligue 1, SP1 La Liga, I1 Serie A, D1 Bundesliga, N1 Eredivisie, P1 Primeira Liga, SC0 Scottish Premiership |
| `season` | Season the match belongs to |
| `date` | Match date |
| `home`, `away` | The two sides |
| `hg`, `ag` | Full-time goals, home and away (90 minutes) |
| `ps_h`, `ps_d`, `ps_a` | Pinnacle **opening** decimal price, home / draw / away, margin still in |
| `psc_h`, `psc_d`, `psc_a` | Pinnacle **closing** decimal price, home / draw / away, margin still in |
| `max_h`, `max_d`, `max_a` | Best decimal price available in the market |
| `m_home`, `m_draw`, `m_away` | Our model's probabilities. These sum to 1 and already contain no margin |
| `res` | Result on the 90-minute score: `home`, `draw` or `away` |

To compare like with like, take `psc_*`, convert each to `1/price`, divide by their sum, and set the
result against `m_*`.

## What is deliberately not here
The model's over 1.5, over 2.5 and both-teams-to-score probabilities. They come from the same scoreline
grid, they are a members feature on the site, and no accuracy figure has ever been published for them - so
publishing the probabilities without a published accuracy result would invite a comparison nobody can
check. The raw goals-market prices are not included for the same reason.

## Source
Match results and bookmaker prices: Football-Data.co.uk. Model probabilities: PunditRival.
Dataset home, kept up to date: <https://punditrival.com/research/ai-vs-bookmakers>

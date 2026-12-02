"""Recompute the headline numbers from data/matches.csv. Standard library only.

    python reproduce.py

Prints the 1X2 log loss and hit rate for the model and for Pinnacle's margin-free closing price,
overall and per league. If these do not match the README, the README is wrong.
"""
import csv, math, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "data", "matches.csv")
OUTCOMES = ("home", "draw", "away")
EPS = 1e-15  # keeps log() finite if a probability is ever stored as 0


def devig(prices):
    """Decimal prices -> probabilities that sum to 1, by the multiplicative method."""
    implied = [1.0 / p for p in prices]
    total = sum(implied)
    return [x / total for x in implied]


def main():
    agg = collections.defaultdict(lambda: {"n": 0, "ll_m": 0.0, "ll_p": 0.0, "hit_m": 0, "hit_p": 0})
    with open(PATH, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            try:
                model = [float(row["m_home"]), float(row["m_draw"]), float(row["m_away"])]
                close = [float(row["psc_h"]), float(row["psc_d"]), float(row["psc_a"])]
            except (TypeError, ValueError):
                continue  # a match with no closing price cannot be scored against one
            if min(close) <= 1.0 or row["res"] not in OUTCOMES:
                continue
            market = devig(close)
            i = OUTCOMES.index(row["res"])
            for key in ("ALL", row["league"]):
                a = agg[key]
                a["n"] += 1
                a["ll_m"] -= math.log(max(model[i], EPS))
                a["ll_p"] -= math.log(max(market[i], EPS))
                a["hit_m"] += model.index(max(model)) == i
                a["hit_p"] += market.index(max(market)) == i

    print(f"{'':<6} {'matches':>8} {'model LL':>9} {'close LL':>9} {'model hit':>10} {'close hit':>10}")
    for key in ["ALL"] + sorted(k for k in agg if k != "ALL"):
        a = agg[key]
        print(f"{key:<6} {a['n']:>8} {a['ll_m']/a['n']:>9.4f} {a['ll_p']/a['n']:>9.4f}"
              f" {a['hit_m']/a['n']:>9.1%} {a['hit_p']/a['n']:>9.1%}")


if __name__ == "__main__":
    main()

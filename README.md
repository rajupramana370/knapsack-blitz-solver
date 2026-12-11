[![0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rajupramana370/knapsack-blitz-solver/rank.svg)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rajupramana370/knapsack-blitz-solver/reward.svg)](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# Knapsack Blitz — exact solver, cheapest method per case

An exact 0/1 knapsack solver for the [0/1 Knapsack Blitz](https://make.fun/competitions/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) competition on make.fun. Every case in the batch meets at least one of four bounds, so instead of one textbook DP it prices the exact methods against each other per case and runs the cheapest:

- **Everything fits** — if the usable items' total weight is within capacity, the answer is their total value.
- **Capacity DP** — a one-row table updated with slice list comprehensions, items sorted by weight so the live prefix of the table stays short while it grows.
- **Value DP** — least weight per achievable value, for cases with small values and astronomical weights.
- **Meet in the middle** — both halves enumerated, Pareto-pruned, and joined with binary search, for up to ~30 items with huge weights and values.

Cases with far more items than capacity first shed items that can never be taken: of each weight, only the most valuable `capacity // weight` copies can matter. Parsing is a single `map(int, data.split())`, and the whole program is deterministic, standard library only, no network.

## Run it

Requires Python 3.13 (nothing to install). The program reads the single batch file in `/input` (`<id>.in`: first line `T`, then per case `N W` and `N` weight/value lines) and writes one answer per case to `/output/<id>.out`.

```sh
python3 main.py
```

## Files

- `main.py` — the whole solver: parsing, method choice, and the four exact methods.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun competition above. If you enter too, use my referral link: https://make.fun/?ref=raju-pramana

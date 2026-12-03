[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Hugo1874/tiny-checkers-v3-20261203/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Hugo1874/tiny-checkers-v3-20261203/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB English draughts engine

Entry for the make.fun bounty **"The strongest checkers engine in 4 KB of
Python"** (`tiny-checkers-01-run-20261201`). Written from scratch for this
entry; `main.py` (3,522 bytes) is the whole engine.

## How it plays

- Full rules move generation on the 32 dark squares: compulsory captures
  with free choice, multi-jumps, crowning ends the move, men capture
  forward only (OpenSpiel's dialect, as the kit specifies).
- Iterative-deepening alpha-beta search with a transposition table,
  capture-first move ordering, and a capture-only quiescence extension so
  a leaf is never a position with a capture still to make.
- Deterministic by construction: a fixed node budget of 18,000 nodes per
  move (counted cumulatively across the deepening iterations; a depth
  that would pass the budget is dropped whole). No clock reads, no
  randomness — the replay plays the same moves.
- Evaluation: material (man 100, king 325) plus piece-square terms —
  advancement, centre and back-rank guard for men, centrality for kings —
  with endgame magnification: below 20 pieces the score is scaled up by
  (20 − pieces)/24, so a side ahead presses its advantage home before
  the 40-ply no-capture draw arrives.

## Measured strength (local practice, kit trial-0)

Graded locally with the kit's own env and scorer on practice trial-0
(the house variation key is redrawn every run, so scores move):

- Run 1: **Elo 1142** — 24 games, 2 won / 16 drawn / 6 lost
- Run 2: **Elo 1105** — 24 games, 6 won / 11 drawn / 7 lost

Thinking time measured by the env: ≈231 s of the 360 s trial clock,
slowest single move 0.48 s (limit 10 s).

## Tuning round (revision)

Three variants were each graded on a full 24-game trial-0 run:

- Per-depth node-counter reset with a 9,000-node budget: **Elo 1006**
  (2/15/7), thinking ≈230 s but slowest move 2.14 s — rejected.
- Stronger endgame magnification (÷16 instead of ÷24): **Elo 1020**
  (3/15/6), thinking ≈246 s — rejected.
- King value 300 → 325: **Elo 1115** (5 won / 16 drawn / 3 lost),
  thinking ≈224 s, slowest move 0.48 s — level with the original
  samples and the best win/loss record, so it is the one change kept.
  No variant beat the original configuration outright; the search and
  the rest of the evaluation are unchanged.

## License

MIT — see `LICENSE`.

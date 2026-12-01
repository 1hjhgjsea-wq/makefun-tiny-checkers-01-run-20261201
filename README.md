# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/1hjhgjsea-wq/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/1hjhgjsea-wq/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for [The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250, 10 places).

One file, `main.py` (4,062 bytes), is the whole engine: it plays 8x8
English draughts through the env at `MAKEFUN_ENV_URL`. Python 3.13,
standard library only, no model calls, no clock in the search.

## How it works

- Bitboard board (black / white / kings as 32-bit masks), with
  precomputed step / jump / jumped-square tables per square.
- Move generation follows the rules as OpenSpiel plays them: captures
  compulsory, a jump that can go on must go on with the same piece,
  a man crowning ends the move, a side with no legal move loses.
- Search: negamax with alpha-beta, iterative deepening to a fixed
  node budget (22,000 nodes a move, cumulative; an iteration that
  runs past the budget is dropped whole), capture extension, a
  transposition table, two killer moves a ply, and a history table.
  Principal-variation search at every node.
- Evaluation: material (man 100, king 165), piece-square terms
  (advancement, centre, edge, back-rank guard for men; centralisation
  for kings), and a trade bonus that grows as pieces leave the board.
  The 40-ply no-capture and 400-ply draws score 0 in the search.
- Deterministic: the search is sized by nodes, never by a clock, and
  uses no randomness, so a replay plays the same moves. A lone legal
  move is played at once, without searching.

## Results (practice, kit's own grader)

- Full practice run, all 7 instances (final entry, 22,000 nodes):
  mean Elo 1160 (35W 85D 48L over 168 games; per-trial 1164,
  1104, 1150, 1174, 1239, 1145, 1142). Longest trial 290 s,
  inside the 360 s clock.
- Trial 0 alone: 12,000 nodes, Elo 1090 (4W 13D 7L); 24,000
  nodes, Elo 1120 (5W 15D 4L); final entry, Elo 1095 (5W 14D 5L).
- Sparring against the house ladder's own code (20 games, seed 11):
  7W 11D 2L vs depth-6 (rated 1087), about Elo 1176 on that scale.
- Move generation verified against checkers-lite's independent
  implementation: 0 mismatches over 60 random games and 3,000
  sparse positions; determinism checked by replaying the same
  positions (byte-identical moves).

## Licence

MIT, see `LICENSE`.

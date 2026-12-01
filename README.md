# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0xrifai/makefun-tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0xrifai/makefun-tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python 3.13 standard library, written for the make.fun bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

`main.py` is the whole engine: bitboard move generation with compulsory
captures and multi-jumps, iterative-deepening alpha-beta search under a fixed
node budget (never a clock, so replays match move for move), capture
quiescence, a transposition table with killer/history move ordering, and an
evaluation with material (man 100, king 300), piece-square terms, advancement
and endgame scaling. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` and exits when the trial is over.

## Run it

```sh
python3 main.py
```

## License

MIT — see LICENSE.

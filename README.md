# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dhanimo90/Tiny-Checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dhanimo90/Tiny-Checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for the make.fun bounty **"The strongest checkers engine in 4 KB of Python, 1 December 2026"**
([tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201), $250, 10 places paid,
entries close Tue 8 December 2026, 04:00 UTC).

## What it is

`main.py` is the whole engine (3,640 bytes): 8x8 English draughts, played against the house ladder through the env at `MAKEFUN_ENV_URL`. Negamax alpha-beta with a transposition table and capture quiescence, iterative deepening under a fixed node budget (never a clock), and a piece-square evaluation (man 100, king 300). Python 3.13, standard library only. It reads, imports, or runs no other file in this repository.

Practice trial Elo 1126 (6 wins, 11 draws, 7 losses over 24 games), deterministic: the replay reproduces the live trial byte for byte. Thinking total about 133 s of the 360 s trial clock; no move over 10 s.

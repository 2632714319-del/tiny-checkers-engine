# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/2632714319-del/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/2632714319-del/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

8x8 English draughts engine in a single 4,068-byte `main.py` (Python 3.13, standard library only). Talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`, `POST /resign`).

Search: negamax alpha-beta with iterative deepening to a fixed node budget (30,000 nodes/move, never a clock), transposition table, capture extensions, capture-only quiescence, and late move reductions. Evaluation: material (man 100, king 275) plus piece-square terms for advancement, centre and back-rank guard. Deterministic: same position always gets the same move.

Local test results: move generation matches checkers-lite exactly on 300 random positions; vs checkers-lite at fixed depth 7 (the house baseline) 14 wins, 6 draws, 0 losses in 20 games.

## Run it

```sh
MAKEFUN_ENV_URL=<your env url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wc8mqt37&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

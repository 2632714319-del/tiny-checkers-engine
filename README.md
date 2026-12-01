# Tiny checkers engine (make.fun bounty)

8x8 English draughts engine in a single 4,011-byte `main.py` (Python 3.13,
standard library only). Talks to the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`, `POST /resign`).

Search: negamax alpha-beta with iterative deepening to a fixed node budget
(25,000 nodes/move, never a clock), transposition table, capture
extensions, capture-only quiescence. Evaluation: material (man 100,
king 275) plus piece-square terms for advancement, centre and back-rank
guard. Deterministic: same position always gets the same move.

Local test results (see BUILD_NOTES.md): move generation matches
checkers-lite exactly on 300 random positions; vs checkers-lite at fixed
depth 7 (the house baseline) 3 wins, 5 draws, 0 losses in 8 games;
vs random 8-0, vs greedy starter-style 6-0; two identical trials replay
move-for-move.

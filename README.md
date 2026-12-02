# Tiny checkers engine (make.fun bounty)

8x8 English draughts engine in a single 4,067-byte `main.py` (Python 3.13,
standard library only). Talks to the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`, `POST /resign`).

Search: negamax alpha-beta with iterative deepening to a fixed node budget
(25,000 nodes/move, never a clock), transposition table, capture
extensions, capture-only quiescence, late move reductions (quiet moves
after the 3rd are searched 2 plies shallower and re-searched if good;
captures are never reduced), and a root aspiration window (each root move
is first tested only against the current best score; a move that fails
the test is cut at once, a good one is re-searched for its exact score).
Evaluation: material (man 100, king 275) plus piece-square terms for
advancement, centre and back-rank guard. Deterministic: same position
always gets the same move.

Local test results: move generation matches checkers-lite exactly on
300 random positions; vs checkers-lite at fixed depth 7 (the house
baseline) 10 wins, 10 draws, 0 losses in 20 games; vs the previous
best version (same engine without the root window) 8 wins, 30 draws,
2 losses in 40 full-budget games; vs random 8-0, vs greedy
starter-style 6-0; two identical trials replay move-for-move.

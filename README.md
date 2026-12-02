# makefun-checkers-1des

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jawaddevisser-coder/makefun-checkers-1des/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jawaddevisser-coder/makefun-checkers-1des/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python (stdlib only): bitboard negamax,
iterative deepening on a fixed node budget, transposition table, killer-move
ordering, MVV capture ordering, quiescence through forced captures.
Eval is material + piece-square tables + trade term. Deterministic.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT MAKEFUN_TRIAL_SEED=<seed> python3 main.py
```

Speaks the competition env over HTTP (`POST /game`, `/move`, `/resign`).
English draughts 8x8: compulsory capture, multi-jump, crowning ends the
move, 40-ply no-capture draw. Bounty `tiny-checkers-01-run-20261201`,
$250 in USDC, closes 8 Dec 2026 04:00 UTC.

## License

MIT — see [LICENSE](LICENSE).

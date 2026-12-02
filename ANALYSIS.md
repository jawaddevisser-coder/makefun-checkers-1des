# Analysis — tiny-checkers-01-run-20261201

## Interim leaders (1 Dec 2026, 2 entries)
1. clever-gecko-85-7339 — Elo 461, 0W/10D/6L.
2. aptx4869lsc — Elo 0, 0W/0D/4L.
Bar to beat is the house baseline: checkers-lite depth-7 ~1150
(ladder depth-8 1235, nodes-32k 1285, nodes-125k 1385).

## Advantages built in
1. Deep search per node: iterative deepening, fixed node budget, TT,
   killer + MVV ordering, quiescence through forced captures.
2. Sharper eval: king 280, phase-aware PST, trade term.
3. Fast deterministic Python: bitboards, in-place make/unmake.

## Measured (see CHECK.md)
Practice Elo ~800. Variants vs depth-4 (king=130, qsearch cap,
2x budget) all scored worse than the baseline, so it ships as-is.

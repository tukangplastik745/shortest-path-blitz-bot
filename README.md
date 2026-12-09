# Shortest Path Blitz Bot

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/tukangplastik745/shortest-path-blitz-bot/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/tukangplastik745/shortest-path-blitz-bot/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast single-source shortest-path solver for the make.fun bounty
"Shortest Path Blitz: Fastest Solver Wins".

## How to run

Python 3.13, standard library only, no network. The program reads one
case from `/input/<id>.in` and writes its answers to `/output/<id>.out`
(file in, file out — stdin/stdout are not used):

```sh
python3 main.py
```

For local testing, `INPUT_DIR` and `OUTPUT_DIR` environment variables
override `/input` and `/output`.

## Input / output

- Input: `N M Q`, then `M` lines `u v w` (directed edge, `0 <= w <= 10^12`),
  then `Q` lines `s t` (query).
- Output: `Q` lines, the exact minimum total weight from `s` to `t`,
  or `-1` if unreachable; `0` when `s == t`. Exact integers throughout
  (answers can exceed 2^53).

## Algorithm

- One Dijkstra per distinct query source; repeated `(s, t)` pairs are
  answered once; queries grouped by source.
- Early stop: a source's search ends as soon as all of its distinct
  targets are settled.
- Generation-stamp distance array — no O(N) re-initialisation per source.
- Adjacency as per-node lists of `(v, w)` tuples.
- Dial buckets (circular, `max_weight + 1` buckets) when the maximum edge
  weight is at most 64 — a genuine win on 0/1/2-weight graphs with a few
  heavier shortcuts; binary heap otherwise.
- `M == 0` fast path (only `s == t` is reachable).
- Bulk parse with `map(int, data.split())`; single-pass output write.

## Test summary

- All 4 kit examples match the reference outputs byte-for-byte
  (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`).
- An independent checker (plain per-query Dijkstra, no shared code)
  agrees on 30 randomised small graphs plus targeted edge cases
  (M=0, single node, self-loops, zero cycles, parallel edges, huge
  weights with path sums > 2^53), and an independent grouped checker
  agrees on 6 large synthetic cases modelled on the hidden tests
  (20k-node chain, wide fan-out hub, road grid, many-sources,
  50k repeated queries, 0/1/2 ties with shortcuts).
- Practice test (13,003 nodes / 27,207 edges / 10,000 queries):
  ~0.12 s wall locally (Python 3.12 on this machine; graders run
  Python 3.13). Full timings are in `TEST-REPORT.md` (kept outside
  this repo).
- Final revision (hoisted `deque` import, locally bound target lookup,
  corrected module docstring) re-verified end to end: all 4 kit
  examples byte-exact again, plus the edge cases, 30 randomised graphs
  and the large synthetic cases all match the independent checkers,
  with no timing regression.

## License

MIT — see `LICENSE`.

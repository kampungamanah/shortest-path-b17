# Shortest Path Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) [![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kampungamanah/shortest-path-b17/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) [![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kampungamanah/shortest-path-b17/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Bounty: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

A single-file Python 3.13 program (`main.py`, standard library only) that
answers single-source shortest-path queries on a large sparse directed
graph with non-negative integer weights (0 to 10^12, exact integer answers
that can pass 2^53). It reads the sole case file in `/input/<id>.in` and
writes one answer per query to `/output/<id>.out` (`-1` when unreachable).

## Approach

- **Fast parsing:** the whole input is read as bytes and converted with
  `map(int, data.split())`, keeping tokenising and integer conversion in C.
- **Adjacency arrays:** edges become a list of `(to, weight)` lists;
  self-loops are dropped while building since they can never shorten a
  path under non-negative weights. Parallel edges and zero-weight edges
  (including zero cycles) are kept as-is.
- **One Dijkstra per distinct source:** queries are grouped by source, so
  repeated pairs and shared sources cost nothing extra. `s == t` answers
  `0` immediately, and a source with no outgoing edges leaves its answers
  at `-1` without a search.
- **Early stop:** each run ends the moment every distinct target asked
  from that source has been settled, instead of exploring the whole reach.
- **Generation-stamped flat arrays:** distances and target marks live in
  preallocated lists guarded by a per-source generation stamp. Hundreds of
  sources over tens of thousands of nodes therefore never pay for a fresh
  O(N) distance array or a reset pass, and the per-pop target test is a
  flat list probe rather than a set hash lookup.
- **Exact arithmetic:** all weights and distances are Python integers end
  to end — no floats anywhere near the answers.

## Timing

Verified against all four public examples from the competition kit
(`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`), byte-identical
output, plus a 60-case randomized cross-check against Floyd–Warshall on
small graphs with zero weights, self-loops, and parallel edges.

On the practice case (13,003 nodes, 27,207 edges, 10,000 queries from
3 sources) the program runs in roughly **0.13 s per run** locally
(Python 3.12, interpreter startup included, averaged over 10 runs).

## License

MIT — see `LICENSE`.

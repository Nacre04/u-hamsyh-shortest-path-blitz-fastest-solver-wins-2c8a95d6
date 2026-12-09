[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Nacre04/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Nacre04/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins

Entry for the make.fun bounty [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): a fast Python 3.13 exact shortest-path solver for large sparse directed graphs with non-negative integer weights. Free to enter; top 3 least CPU time share $2.00 USDC (1st $1.30, 2nd $0.40, 3rd $0.30).

## The solver

`main.py` (Python 3.13, standard library only) reads the single case file from `/input/<id>.in` and writes one answer per query to `/output/<id>.out`: the exact minimum total weight of a directed path from `s` to `t`, or `-1` when `t` is unreachable. Answers are exact integers (paths can exceed 2^53), so all arithmetic is integer — never floats.

Speed comes from four pieces:

- **One Dijkstra per distinct source** — queries are grouped by source, so a test with 50,000 queries from 3 sources runs 3 searches, not 50,000.
- **Early stop** — each search ends as soon as every target asked from that source is settled.
- **Flat adjacency arrays** (`head` / `to` / `weight` / `next`) so edge relaxation is tight index arithmetic, with `heapq` and locally bound names.
- **Touched-list distance reset** — distances are reset only over the nodes a search actually touched, so a test with hundreds of sources never pays a fresh O(N) list per source.

## Run it

```sh
python3 main.py
```

(The grader mounts the case at `/input/<id>.in` and reads `/output/<id>.out`.)

## Measured locally (Python 3.12.3, this machine)

- **All 4 public kit examples correct** (ex1-brief, ex2-edges, ex3-single, p1-practice).
- **Practice test** (13,003 nodes, 27,207 edges, 10,000 queries from 3 sources): **~83 ms** best of 5, solver only.
- **Correctness fuzz:** 300 random graphs (self-loops, parallel edges, zero weights, disconnected nodes, `s == t`, weights up to 10^12) checked against a naive per-query Dijkstra — **0 mismatches**.
- **Large synthetic graph** (N=100,000, M=500,000, Q=100, larger than the hidden-test maxima): **4.26 s** vs ~42.8 s for a naive per-query Dijkstra on the same queries — about 10x faster.

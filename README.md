# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nofrizal05/makefun-shortest-path-blitz/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/nofrizal05/makefun-shortest-path-blitz/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

`main.py` (Python 3.13, standard library only) reads the single case in
`/input/<id>.in` — `N M Q`, then `M` directed edges `u v w`, then `Q`
queries `s t` — and writes one exact integer per query to
`/output/<id>.out`: the least total weight of a directed path from `s` to
`t`, or `-1` when `t` is unreachable.

Speed notes:

- The whole input is parsed in one `map(int, data.split())` pass, and the
  solver runs inside a function so its hot loops use local variables.
- Queries are grouped by source, so Dijkstra (binary heap via `heapq`)
  runs once per distinct source, not once per query.
- A search stops as soon as every distinct target asked from that source
  is settled; `s == t` answers 0 and sources with no outgoing edge are
  skipped.
- Repeated query pairs convert each distinct answer to text once.
- With many sources, distance/target arrays are reused and only touched
  nodes are reset, instead of allocating fresh length-`N` lists per source.
- Distances are exact Python integers (weights up to 10^12, answers past
  2^53 stay exact).

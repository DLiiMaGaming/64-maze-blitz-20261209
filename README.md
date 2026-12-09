[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/DLiiMaGaming/64-maze-blitz-20261209/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/DLiiMaGaming/64-maze-blitz-20261209/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

Entry for make.fun's **64-Maze Blitz: Fastest Python Solver Wins**
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

`main.py` (Python 3.13, stdlib only, no network) reads a batch of mazes from
`/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the
fewest 4-directional steps from `S` to `E`, or `-1` when unreachable.

## Algorithm

Bidirectional BFS over a flat grid padded with walls, so every neighbour
index is valid with no bounds checks. The two frontiers expand level by
level, always the side whose current level is smaller, so the first meeting
point lies on a shortest path. Distances live in two plain `int` lists
(`0` = unvisited, value = steps + 1). No dicts, sets, or coordinate tuples
on the hot path.

## Local verification (median of 3 runs, this VM)

| Test | Cells | Time |
| --- | --- | --- |
| ex1-brief (public example) | 29 | 0.076 s |
| ex2-edges (15 edge mazes) | 709 | 0.053 s |
| p1-practice (40 mazes) | 212,393 | 0.112 s |
| stress: 17 × 120×120 random walls | 244,800 | 0.106 s |
| stress: 37 dense-wall mazes | 245,348 | 0.059 s |
| stress: strips 2×120 / 120×2 | 15,360 | 0.054 s |
| stress: 120×120 serpentine / open | 14,400 | 0.052 s / 0.048 s |

All 3 public examples match their references exactly. Answers also match
a plain reference BFS on 300 random small mazes plus every stress batch
above. Every test is far inside the 0.75 s per-test cap; on the practice
test this solver is ~17% faster than a plain-BFS variant of the same code.

## Run locally

```sh
python3 main.py <input.in> <output.out>
```

With no arguments it reads the single file in `/input` and writes the
matching `.out` file to `/output`, exactly as the grader runs it.

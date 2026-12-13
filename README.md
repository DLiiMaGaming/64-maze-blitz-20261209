[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/DLiiMaGaming/64-maze-blitz-20261209/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/DLiiMaGaming/64-maze-blitz-20261209/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

Entry for make.fun's **64-Maze Blitz: Fastest Python Solver Wins**
(`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

`main.py` (Python 3.13, stdlib only, no network) reads a batch of mazes from
`/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the
fewest 4-directional steps from `S` to `E`, or `-1` when unreachable.

## Algorithm (v2)

Bidirectional BFS where each grid is one Python bigint bitmask (one bit per
cell; the newline after each row is the wall bit that stops rows wrapping).
A whole BFS level is four shifts and masks in C, always expanding the
smaller frontier; the first level whose new cells touch the other side's
visited set gives the exact distance from the two levels. Corridor mazes
(tiny frontier, thousands of levels — serpentines, perfect mazes) are
detected after 64 levels and handed to a cell-by-cell bidirectional BFS
with one signed distance list, which is faster there.

## Local verification (median of 5 runs, this VM, startup included)

| Test | v1 | v2 |
| --- | --- | --- |
| p1-practice (40 mazes, 212k cells) | 73.9 ms | 48.6 ms |
| stress: 17 × 120×120 random walls (245k cells) | 74.3 ms | 46.2 ms |
| 64 mazes 30–60 random walls | 51.7 ms | 41.0 ms |
| 19 open grids 81–120 | 66.7 ms | 44.5 ms |
| 25 serpentine corridors | 72.2 ms | 63.7 ms |
| 12 braided perfect mazes 119×119 | 59.8 ms | 51.6 ms |
| total, 13 batches (3 public + 10 stress) | 702.5 ms | 580.9 ms |

All 3 public examples match their references exactly. Answers also match a
plain reference BFS on 1,920 random mazes, serpentine corridors up to
7,140 steps, strips, an unreachable pocket, and every stress batch above
(v2 output byte-identical to v1 on all of them). Every test is far inside
the 0.75 s per-test cap.

## Run locally

```sh
python3 main.py <input.in> <output.out>
```

With no arguments it reads the single file in `/input` and writes the
matching `.out` file to `/output`, exactly as the grader runs it.

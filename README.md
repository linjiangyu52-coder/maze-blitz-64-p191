# maze-blitz-64-p191

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/linjiangyu52-coder/maze-blitz-64-p191/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/linjiangyu52-coder/maze-blitz-64-p191/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Integer wavefront dilation with a corridor exit: each maze is packed
into a single Python int (one bit per cell, a zero separator bit per
row) and the BFS frontier expands by four shifts and three ORs per
layer, all in C. When a search runs deep with a frontier of only a
few cells — serpentine, spiral and perfect mazes — it converts the
unvisited mask to a flat bytearray and finishes per-cell, so cost
tracks the cells left instead of layers times grid size.

Exact fewest 4-directional steps from `S` to `E` (or `-1`) for batches
of up to 64 grids of at most 120x120.

## Run it

```sh
python3 main.py
```

Reads `/input/<id>.in`, writes `/output/<id>.out`. With no `/input`
directory it reads stdin and writes stdout, so the public sample works
as a pipe too.

Verified against all three public examples (brief, edges, practice)
and fuzzed against a naive BFS on random, perfect, braided and
serpentine mazes.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>

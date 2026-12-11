# qqg-makefun-0ebf78fa

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Lancerzio/qqg-makefun-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Lancerzio/qqg-makefun-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Reads one undirected weighted graph from `/input/<id>.in` and writes the total weight of a
minimum spanning tree, or `-1` when the graph is disconnected. Python 3.13, standard library
only, no network.

## Run it

```sh
mkdir -p /input /output   # or point MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR at your own dirs
cp some-graph.in /input/
python3.13 main.py
cat /output/some-graph.out
```

## How it works

Kruskal. Every edge is packed into a single integer (weight in the high bits, endpoints in
16 bits apiece) so sorting is one C-level `list.sort()` over plain ints instead of tuples.
The disjoint-set forest keeps a negative size at every root, unions by size and halves the
path on the way up.

- 50,000 vertices / 100,000 edges in about 0.4 s of CPU on one core, against a 1.05–1.28 s cap.
- Exact for loops, parallel edges, equal weights, `m = 0`, a single vertex and disconnected graphs;
  answers past 2^63 are written in full.

MIT licensed.

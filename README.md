# Tiny Maze Shortest Path: Fewest Python Bytes Wins

![make.fun](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)
![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/shubings/makefun-tiny-maze-20261215/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/shubings/makefun-tiny-maze-20261215/reward.svg)

Competition: [Tiny Maze Shortest Path on make.fun](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

A golfed BFS maze solver: a frontier set expanded over rows joined
with `#` walls, carefully avoiding edge wrap so the search cannot
leak around the border. The public sample gives 5 and -1, and the
solver was validated against brute force on random mazes.

Fewest bytes wins, so every character in `main.py` earns its place;
this README, sadly, does not count in our favour.

## Run

```bash
python3 main.py
```

Reads the maze input and writes the shortest path length per the
bounty contract, or -1 when the exit is unreachable.

## Files

- `main.py` — the golfed solver.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry wallet claim file.

Revised after local tests: sample and random mazes re-verified.

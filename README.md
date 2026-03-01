# Dynamic Pathfinding Agent

A grid-based pathfinding visualizer built with Python and Tkinter. Supports A* and Greedy Best-First Search (GBFS) with real-time dynamic obstacle handling.

## Requirements

- Python 3.x (Tkinter is included in the standard library — no extra installs needed)

## Run

```bash
python pathfinding_agent.py
```

## How to Use

1. **Generate Maze** — creates a random grid (adjust density with the slider)
2. **Select Algorithm** — choose A* or GBFS
3. **Select Heuristic** — Manhattan or Euclidean
4. **Draw Mode** — click/drag on the grid to place walls, set start/goal, or erase
5. **Run** — starts the search and animates the agent
6. **Dynamic Mode** — tick the checkbox before running; obstacles spawn randomly while the agent moves and the agent re-plans automatically

## Controls

| Button | Action |
|--------|--------|
| Run | Start pathfinding |
| Generate Maze | Random obstacle grid |
| Clear | Remove all obstacles |
| Stop | Halt animation |
| Reset View | Redraw grid without re-running |

## Color Guide

| Color | Meaning |
|-------|---------|
| Green | Start node |
| Red | Goal node |
| Black | Wall / obstacle |
| Light blue | Visited nodes (A*) |
| Yellow | Visited nodes (GBFS) |
| Orange | Final path |
| Purple | Agent current position |

## Algorithms

**A\*** — `f(n) = g(n) + h(n)` — optimal, explores more nodes  
**GBFS** — `f(n) = h(n)` — faster, not always optimal

**Heuristics:** Manhattan (recommended for 4-dir grids) · Euclidean

## Metrics (shown after each run)

- **Nodes Visited** — total expanded nodes
- **Path Cost** — steps in final path
- **Time** — execution time in milliseconds
- **Re-plans** — how many times agent rerouted (Dynamic Mode only)

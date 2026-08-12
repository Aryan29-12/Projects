# Sudoku Solver

A Python program that solves any valid 9x9 Sudoku puzzle using recursive backtracking with constraint validation.

## How it works

The solver scans the grid for the next empty cell, then tries digits 1–9 in that cell. For each candidate digit, it checks whether placing it violates the row, column, or 3x3 box constraint. If the digit is valid, it's placed and the algorithm recurses into the next empty cell. If a later cell has no valid digit, the algorithm backtracks — undoing the previous placement and trying the next candidate — until the full grid is filled or no solution exists.

## Features

- Solves any valid, uniquely-solvable 9x9 Sudoku puzzle
- Choice of a built-in sample puzzle or manual input
- Reports solve time and number of recursive calls made
- Clean grid display with 3x3 box separators

## Requirements

- Python 3.x (no external libraries needed)

## Usage

```bash
python sudoku_solver.py
```

You'll be prompted to choose:

1. **Use sample puzzle** — solves a built-in example immediately
2. **Enter my own puzzle** — type 9 rows, each with 9 space-separated numbers (use `0` for blank cells)

### Example manual input

```
0 0 0 2 6 0 7 0 1
6 8 0 0 7 0 0 9 0
1 9 0 0 0 4 5 0 0
8 2 0 1 0 0 0 4 0
0 0 4 6 0 2 9 0 0
0 5 0 0 0 3 0 2 8
0 0 9 3 0 0 0 7 4
0 4 0 0 5 0 0 3 6
7 0 3 0 1 8 0 0 0
```

### Sample output

```
Solved sudoku:
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
---------------------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
---------------------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9

Solved in 0.0297 seconds using 4209 recursive calls
```

## Algorithm complexity

Backtracking with constraint checking has a worst-case exponential time complexity, but in practice solves standard Sudoku puzzles in well under a second, since invalid branches are pruned early via row/column/box validation rather than being fully explored.

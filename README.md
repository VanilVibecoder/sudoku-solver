# Sudoku Solver

A command-line Sudoku solver written in Python. It uses recursive backtracking to solve 9×9 puzzles and checks whether the solution is unique.

## Features

- Loads puzzles from a text file and selects one at random.
- Validates the board dimensions, cell values, rows, columns and 3×3 blocks.
- Solves puzzles using recursive backtracking.
- Distinguishes between no solution, one solution and multiple solutions.
- Preserves the first solution using `deepcopy`.
- Displays the board in the terminal with Unicode borders.

## Example output

```text
┌─────────┬─────────┬─────────┐
│ 4  2  8 │ 5  3  1 │ 7  9  6 │
│ 3  6  5 │ 9  4  7 │ 1  8  2 │
│ 9  7  1 │ 2  6  8 │ 4  3  5 │
├─────────┼─────────┼─────────┤
│ 2  1  4 │ 8  9  6 │ 5  7  3 │
│ 6  9  7 │ 4  5  3 │ 2  1  8 │
│ 5  8  3 │ 1  7  2 │ 9  6  4 │
├─────────┼─────────┼─────────┤
│ 8  4  9 │ 6  1  5 │ 3  2  7 │
│ 7  5  2 │ 3  8  9 │ 6  4  1 │
│ 1  3  6 │ 7  2  4 │ 8  5  9 │
└─────────┴─────────┴─────────┘
```

## Getting started

Requirements: Python 3.14 (development version used). No third-party Python packages are required.

```bash
git clone https://github.com/VanilVibecoder/sudoku-solver.git
cd sudoku-solver
python sudoku.py
```

Run the script from the project directory with `sudoku.txt` present. The puzzle dataset comes from [Project Euler — Problem 96](https://projecteuler.net/problem=96). A zero represents an empty cell.

## How it works

The solver finds an empty cell, tries candidate digits and checks Sudoku constraints. It recursively continues from valid candidates and backtracks when a branch reaches a dead end. The first complete solution is saved independently of the working board, and the search stops early if a second solution is found.

## Learning goals

This educational project focuses on nested lists, file parsing, validation, recursion, backtracking, mutable state, deep copying and terminal formatting.

## Project status

The main solving workflow and terminal display are implemented. The supplied puzzle dataset was reported to pass local runs. Dedicated tests for invalid boards, unsolvable puzzles and puzzles with multiple solutions are not yet documented.

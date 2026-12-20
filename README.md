# Futoshiki Blitz Solver

Python 3 solver for the make.fun bounty "Futoshiki Blitz: Fastest Inequality Grid Solver".

Reads from stdin: T puzzles; each puzzle is `N K`, then N rows of the grid
(0 = empty), then K inequality lines `r1 c1 r2 c2` meaning
grid[r1][c1] < grid[r2][c2]. Writes each solved grid, one row per line.

Method: MRV backtracking with row/column bitmasks, assigned-neighbour
inequality filtering, and longest-chain value bounds per cell.

Run: `python3 main.py < sample.txt`

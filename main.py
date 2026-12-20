#!/usr/bin/env python3
"""Futoshiki solver: MRV backtracking with row/column bitmasks,
inequality-neighbour checks and longest-chain value bounds."""
import sys
sys.setrecursionlimit(10000)


def solve_one(n, grid, cons):
    cells = n * n
    less = [[] for _ in range(cells)]     # cells that must be greater
    greater = [[] for _ in range(cells)]  # cells that must be smaller
    for r1, c1, r2, c2 in cons:
        a, b = r1 * n + c1, r2 * n + c2
        less[a].append(b)
        greater[b].append(a)

    # Longest inequality chains give value bounds: v >= lo, v <= hi.
    lo = [1] * cells
    hi = [n] * cells
    for _ in range(cells):
        changed = False
        for a in range(cells):
            for b in less[a]:
                if lo[b] < lo[a] + 1:
                    lo[b] = lo[a] + 1
                    changed = True
                if hi[a] > hi[b] - 1:
                    hi[a] = hi[b] - 1
                    changed = True
        if not changed:
            break

    vals = [0] * cells
    row_mask = [0] * n
    col_mask = [0] * n
    empties = []
    for r in range(n):
        for c in range(n):
            v = grid[r][c]
            if v:
                vals[r * n + c] = v
                row_mask[r] |= 1 << v
                col_mask[c] |= 1 << v
            else:
                empties.append(r * n + c)
    full = (1 << (n + 1)) - 2  # bits 1..n

    def candidates(i):
        r, c = divmod(i, n)
        mask = full & ~row_mask[r] & ~col_mask[c]
        # value bounds from chains
        mask &= (1 << (hi[i] + 1)) - (1 << lo[i])
        for b in less[i]:          # vals[i] < vals[b]
            if vals[b]:
                mask &= (1 << vals[b]) - 2
        for a in greater[i]:       # vals[a] < vals[i]
            if vals[a]:
                mask &= ~((1 << (vals[a] + 1)) - 1)
        return mask

    def search(left):
        if left == 0:
            return True
        # pick empty cell with fewest candidates (MRV)
        best, best_mask, best_count = -1, 0, 99
        for i in empties:
            if vals[i] == 0:
                mask = candidates(i)
                cnt = bin(mask).count("1")
                if cnt == 0:
                    return False
                if cnt < best_count:
                    best, best_mask, best_count = i, mask, cnt
                    if cnt == 1:
                        break
        r, c = divmod(best, n)
        mask = best_mask
        while mask:
            bit = mask & -mask
            v = bit.bit_length() - 1
            vals[best] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(left - 1):
                return True
            vals[best] = 0
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
            mask &= mask - 1
        return False

    search(len(empties))
    return [vals[r * n:(r + 1) * n] for r in range(n)]


def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it); k = next(it)
        grid = [[next(it) for _ in range(n)] for _ in range(n)]
        cons = [(next(it), next(it), next(it), next(it)) for _ in range(k)]
        sol = solve_one(n, grid, cons)
        out.extend(" ".join(map(str, row)) for row in sol)
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()

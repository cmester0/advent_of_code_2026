import sys
import heapq
import scipy
import sympy as sp
import math
from math import gcd
from itertools import product
from functools import reduce
from collections import deque

inp = [x[:-1] for x in sys.stdin]

bottom = {}
code = {}
m = {}
for x in inp:
    key, val = x.split(" is ")

    if not key in code:
        code[key] = []

    if "at" in val[:2]:
        coords = tuple(map(int, val[3:].split(",")))
        m[key] = coords
        code[key].append((0,coords))
    elif "between" in val:
        a,b = val[8:].split(" and ")
        code[key].append((1,(a,b)))

        if not a in bottom:
            bottom[a] = []
        if not b in bottom:
            bottom[b] = []

        bottom[a].append((1,(key,b)))
        bottom[b].append((1,(key,a)))
    else:
        c, T = val.split(" from ")
        x,y = tuple(map(int, c.split(",")))
        code[key].append((2,T,(x,y)))

        if not T in bottom:
            bottom[T] = []

        bottom[T].append((2,key,(-x,-y)))


def compute_top_down(v):
    # print("compute", v)
    if not v in m:
        if not v in code:
            return None

        for val in code[v]:
            if val[0] == 1:
                v1 = compute_top_down(val[1][0])
                if v1 is None:
                    continue

                v2 = compute_top_down(val[1][1])
                if v2 is None:
                    continue

                x1, y1 = v1
                x2, y2 = v2
                m[v] = ((x1 + x2) // 2, (y1 + y2) // 2)
                break
            elif val[0] == 2:
                v0 = compute_top_down(val[1])
                if v0 is None:
                    continue

                x0,y0 = v0
                m[v] = (x0+val[2][0], y0+val[2][1])
                break
            else:
                print("UNKNOWN", val)
        else:
            return None
    return m[v]

sx0,sy0 = compute_top_down("SHOVEL")
print(f"{sx0},{sy0}")

keys = {x: i for i, x in enumerate(set(list(code) + list(bottom)))}

A = []
b = []

for v in code:
    vi = keys[v]
    for val in code[v]:
        if val[0] == 0:
            # m[v] = (val[1][0], val[1][1])

            # m[v][x] = val[1][0]
            A.append([0]*(2*len(keys)))
            A[-1][2*vi+0] = 1
            b.append(0)
            b[-1] = val[1][0]

            # m[v][y] = val[1][1]
            A.append([0]*(2*len(keys)))
            A[-1][2*vi+1] = 1
            b.append(0)
            b[-1] = val[1][1]

        if val[0] == 1:
            v1 = keys[val[1][0]]
            v2 = keys[val[1][1]]

            # m[v] = ((x1 + x2) // 2, (y1 + y2) // 2)

            # 2 * m[v][y] - x1 - x2 = 0
            A.append([0]*(2*len(keys)))
            A[-1][2*vi+0] = 2
            A[-1][2*v1+0] = -1
            A[-1][2*v2+0] = -1
            b.append(0)

            # 2 * m[v][y] - y1 - y2 = 0
            A.append([0]*(2*len(keys)))
            A[-1][2*vi+1] = 2
            A[-1][2*v1+1] = -1
            A[-1][2*v2+1] = -1
            b.append(0)

        if val[0] == 2:
            v0 = keys[val[1]]

            # m[v] = (x0+val[2][0], y0+val[2][1])

            # m[v][x] - x0 = val[2][0]
            A.append([0]*(2*len(keys)))
            A[-1][2*vi+0] = 1
            A[-1][2*v0+0] = -1
            b.append(0)
            b[-1] = val[2][0]

            A.append([0]*(2*len(keys)))
            A[-1][2*vi+1] = 1
            A[-1][2*v0+1] = -1
            b.append(0)
            b[-1] = val[2][1]

# Gauss elimination
# Reuse from day10 of 2025
def gauss_elimination(A, b):
    # Solve A x = b for rectangular A (m x n)
    A = [row[:] for row in A]  # deep copy
    b = b[:]
    m = len(A)
    n = len(A[0])
    indexes = [i for i in range(len(b))]

    prev_pivot = 1

    free_vars = []
    pivot_cols = []

    rank = 0

    # Forward pass
    print("Forward pass")
    for col in range(n):
        print("col", col, "/", n)

        # Find pivot
        for row in range(rank,m): # scan all y's
            if A[row][col] != 0:
                swap = row
                break
        else:
            continue

        if swap != rank:
            A[rank],A[swap] = A[swap],A[rank]
            b[rank],b[swap] = b[swap],b[rank]
            indexes[rank],indexes[swap] = indexes[swap],indexes[rank]

        pivot_cols.append(col)

        pivot = A[rank][col]

        # eliminate
        for j in range(rank+1,m): # scan all y's
            factor = A[j][col]

            if factor == 0:
                if pivot == prev_pivot:
                    continue

                b[j] = (pivot * b[j]) // prev_pivot
                A[j][col + 1:] = [
                    (pivot * x) // prev_pivot
                    for x in A[j][col + 1:]
                ]
                continue

            assert (pivot * b[j] - factor * b[rank]) % prev_pivot == 0
            b[j] = (pivot * b[j] - factor * b[rank]) // prev_pivot
            for k in range(n):
                assert (pivot * A[j][k] - factor * A[rank][k]) % prev_pivot == 0
            A[j] = [(pivot * A[j][k] - factor * A[rank][k]) // prev_pivot for k in range(n)]

        prev_pivot = pivot
        rank += 1
        if rank == m:
            break

    # normalize (divide by gcd)
    for i in range(rank):
        g = reduce(gcd, A[i] + [b[i]])

        if g > 1:
            A[i] = [x // g for x in A[i]]
            b[i] //= g

    free_vars = [k for k in range(n) if not k in pivot_cols]

    # Backward pass
    print("Backward pass")
    prev_pivot = 1  # or last pivot from forward elimination

    for row_index in reversed(range(rank)):
        col = pivot_cols[row_index]
        pivot = A[row_index][col]

        print("row", row_index, "col", col)

        for j in range(row_index):
            factor = A[j][col]

            if factor == 0:
                if pivot == prev_pivot:
                    continue

                A[j] = [(pivot * A[j][k]) // prev_pivot for k in range(n)]
                b[j] = (pivot * b[j]) // prev_pivot
                continue

            # Use previous pivot for exact division
            for k in range(n):
                numerator = pivot * A[j][k] - factor * A[row_index][k]
                assert numerator % prev_pivot == 0
                A[j][k] = numerator // prev_pivot

            numerator_b = pivot * b[j] - factor * b[row_index]
            assert numerator_b % prev_pivot == 0
            b[j] = numerator_b // prev_pivot

        prev_pivot = pivot  # update prev_pivot for next iteration

    def row_gcd(row, b_i):
        return reduce(gcd, row + [b_i])

    # Normalize
    for i, col in enumerate(pivot_cols):
        pivot_sign = A[i][col] // abs(A[i][col])
        gcd_val = pivot_sign * row_gcd(A[i], b[i])
        for k in range(col, n):
            A[i][k] //= gcd_val
        b[i] //= gcd_val

    assert sorted(pivot_cols+free_vars) == list(range(n))

    # particular solution (free vars = 0)
    x0 = [0] * n
    for i, col in enumerate(pivot_cols):
        x0[col] = b[i]

    pivots = [1]*n
    for i, col in enumerate(pivot_cols):
        pivots[i] = A[i][col]

    # nullspace basis
    basis = []
    for free in free_vars:
        v = [0] * n
        v[free] = 1
        for i, col in enumerate(pivot_cols):
            v[col] = -A[i][free]
        basis.append(v)

    result = list(x0)
    for v, bas in zip([10], basis):
        for j in range(n):
            result[j] = (result[j] + v * bas[j]) // pivots[j]

    return x0, basis, pivots, pivot_cols, free_vars, indexes


# A x = b
elim = gauss_elimination(A, b)[0]
print(elim[2*keys["SHOVEL"]+0], elim[2*keys["SHOVEL"]+1])
print(elim[2*keys["X"]+0], elim[2*keys["X"]+1])

# from z3 import *

# key_x = {}
# key_y = {}

# for v in list(code) + list(bottom):
#     key_x[v] = Real(f"X_{v}")
#     key_y[v] = Real(f"Y_{v}")

# solver = Solver()

# res = []
# for v in code:
#     vx, vy = key_x[v], key_y[v]

#     for i, val in enumerate(code[v]):
#         if val[0] == 0:
#             # m[v] = (val[1][0], val[1][1])
#             solver.add(
#                 vx == val[1][0],
#                 vy == val[1][1]
#             )

#         elif val[0] == 1:
#             x1, y1 = key_x[val[1][0]], key_y[val[1][0]]
#             x2, y2 = key_x[val[1][1]], key_y[val[1][1]]

#             # m[v] = ((x1 + x2) // 2, (y1 + y2) // 2)
#             solver.add(
#                 2 * vx == x1 + x2,
#                 2 * vy == y1 + y2
#             )

#         elif val[0] == 2:
#             x0, y0 = key_x[val[1]], key_y[val[1]]

#             # (x0+val[2][0], y0+val[2][1])
#             solver.add(
#                 vx == x0 + val[2][0],
#                 vy == y0 + val[2][1]
#             )

# # Check satisfiability
# result = solver.check()
# print(result)

# if result == sat:
#     # Get one solution
#     model = solver.model()

#     for x in key_x:
#         Xx = model.eval(key_x[x])
#         Xy = model.eval(key_y[x])
#         print(f"{x}: {Xx},{Xy}")

#     print()

#     Xx = model.eval(key_x["SHOVEL"])
#     Xy = model.eval(key_y["SHOVEL"])
#     print(f"SHOVEL: {Xx},{Xy}")

#     Xx = model.eval(key_x["X"])
#     Xy = model.eval(key_y["X"])
#     print(f"X: {Xx},{Xy}")
# elif result == unsat:
#     print("Constraints are inconsistent (unsatisfiable).")
#     for c in solver.unsat_core():
#         print(c)
# else:
#     print("Solver returned unknown:", solver.reason_unknown())

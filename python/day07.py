import sys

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

from z3 import *

key_x = {}
key_y = {}

for v in list(code) + list(bottom):
    key_x[v] = Real(f"X_{v}")
    key_y[v] = Real(f"Y_{v}")

solver = Solver()

res = []
for v in code:
    vx, vy = key_x[v], key_y[v]

    for i, val in enumerate(code[v]):
        if val[0] == 0:
            # m[v] = (val[1][0], val[1][1])
            solver.add(
                vx == val[1][0],
                vy == val[1][1]
            )

        elif val[0] == 1:
            x1, y1 = key_x[val[1][0]], key_y[val[1][0]]
            x2, y2 = key_x[val[1][1]], key_y[val[1][1]]

            # m[v] = ((x1 + x2) // 2, (y1 + y2) // 2)
            solver.add(
                2 * vx == x1 + x2,
                2 * vy == y1 + y2
            )

        elif val[0] == 2:
            x0, y0 = key_x[val[1]], key_y[val[1]]

            # (x0+val[2][0], y0+val[2][1])
            solver.add(
                vx == x0 + val[2][0],
                vy == y0 + val[2][1]
            )

# Check satisfiability
result = solver.check()
print(result)

if result == sat:
    # Get one solution
    model = solver.model()
    # print(model)
    Xx = model.eval(key_x["X"])
    Xy = model.eval(key_y["X"])
    print(f"{Xx},{Xy}")
elif result == unsat:
    print("Constraints are inconsistent (unsatisfiable).")
    for c in solver.unsat_core():
        print(c)
else:
    print("Solver returned unknown:", solver.reason_unknown())

import sys
import bisect

inp = [x[:-1][len("acc = "):] for x in sys.stdin]
acc = 2026

compute = []

for x in inp:
    clambda = ("=", 0)
    if "if" in x:
        x,c = x.split(" if ")
        if ">" in c:
            clambda = (">", int(c[len("acc > "):])) # (lambda limit: lambda acc: acc > limit)(int(c[len("acc > "):]))
        else:
            clambda = ("<", int(c[len("acc < "):])) # (lambda limit: lambda acc: acc < limit)(int(c[len("acc < "):]))

    if x[0] == "a":
        compute.append(("+", int(x[len("acc + "):]), clambda))
    else:
        x,_ = x.split(" - ")
        compute.append(("-", int(x), clambda))

def computeID(v):
    acc = v
    for (s, x, (ct, cv)) in compute:
        c = lambda acc: (True if ct == "=" else (acc > cv if ct == ">" else acc < cv))
        if c(acc):
            if s == "+":
                acc += x
            else:
                acc = x - acc
    return acc

part1 = computeID(2026)
print(part1)

# part2 inverse fucnction

solutions = [(2026, 2026+1)]
for i, (s, x, (ct, cv)) in enumerate(reversed(compute)):
    c = lambda acc: (True if ct == "=" else (acc > cv if ct == ">" else acc < cv))

    print(i, "/", len(compute), ":", sum(ve-vs for vs, ve in solutions), len(solutions))
    next_sol = []

    def add_to_next(vvs, vve):
        global next_sol

        vi = 0

        # if len(next_sol) > 0 and next_sol[-1][0] <= vvs and next_sol[-1][1] < vve:
        #     vi = len(next_sol)
        # else:
        #     for vi, (vs, ve) in enumerate(next_sol):
        #         if vs >= vvs and ve > vve:
        #             break

        vi = bisect.bisect_left(next_sol, (vvs, vve))

        next_sol.insert(vi, (vvs, vve))
        # next_sol = next_sol[:vi] + [(vvs, vve)] + next_sol[vi:]
        assert(next_sol == sorted(next_sol))

        indx = vi
        # print(indx)
        while indx+1 < len(next_sol):
            vs1, ve1 = next_sol[indx]
            vs2, ve2 = next_sol[indx+1]

            if vs1 <= vs2 <= ve1 or vs2 <= vs1 <= ve2:
                next_sol[indx+1] = (min(vs1, vs2), max(ve1, ve2))
                del next_sol[indx]
                continue

            if indx > vi+2:
                break

            indx += 1

    print()
    for vs, ve in solutions:
        # print(vs, ve)

        # if not c(vs) and not c(ve-1):
        #     add_to_next(vs, ve)
        # el
        if ct != "=":
            vso = vs
            veo = ve

            if ct == ">":
                veo = min(cv+1, veo)
            elif ct == "<":
                vso = max(cv, vso)
            if vso < veo:
                add_to_next(vso, veo)

        if s == "+":
            vs -= x
            ve -= x
        else:
            vs = x - vs
            ve = x - (ve-1)

            vs, ve = min(vs, ve), max(vs, ve)+1

        # if c(vs) and c(ve-1):
        #     add_to_next(vs, ve)
        # else:
        if True:
            vso = vs
            veo = ve

            if ct == ">":
                vso = max(cv+1, vso)
            elif ct == "<":
                veo = min(cv, veo)
            if vso < veo:
                add_to_next(vso, veo)

    solutions = next_sol

print(solutions)
print(sum(ve-vs for vs, ve in solutions))

# 175503000579814

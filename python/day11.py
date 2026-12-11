import sys
inp = [x[:-1][len("acc = "):] for x in sys.stdin]
acc = 2026

compute = []

for x in inp:
    clambda = lambda _: True
    if "if" in x:
        x,c = x.split(" if ")
        if ">" in c:
            clambda = (lambda limit: lambda acc: acc > limit)(int(c[len("acc > "):]))
        else:
            clambda = (lambda limit: lambda acc: acc < limit)(int(c[len("acc < "):]))

    if x[0] == "a":
        compute.append(("+", int(x[len("acc + "):]), clambda))
    else:
        x,_ = x.split(" - ")
        compute.append(("-", int(x), clambda))

def computeID(v):
    acc = v
    for (s, x, c) in compute:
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
for i, (s, x, c) in enumerate(reversed(compute)):
    print(i, "/", len(compute), ":", sum(ve-vs for vs, ve in solutions))
    next_sol = []
    def add_to_next(vvs, vve):
        global next_sol
        next_sol.append((vvs, vve))
        next_sol = sorted(next_sol)

        indx = 0
        while indx+1 < len(next_sol):
            vs1, ve1 = next_sol[indx]
            vs2, ve2 = next_sol[indx+1]

            if vs1 <= vs2 <= ve1:
                next_sol[indx+1] = (vs1, ve2)
                del next_sol[indx]
                continue

            indx += 1

    print()
    for vs, ve in solutions:
        print(vs, ve)

        if not c(vs) and not c(ve-1):
            add_to_next(vs, ve)
        else:
            ds, de = 0, 0
            # TODO: Binary search..
            while vs+ds < ve and c(vs+ds):
                ds += 1
            while ve-de > ds+de and c(ve-de-1):
                de += 1

            if vs+ds < ve-de:
                add_to_next(vs+ds, ve-de)

            # for v in range(vs,ve):
            #     if not c(v):
            #         add_to_next(v, v+1)

        if s == "+":
            vs -= x
            ve -= x
        else:
            vs = x - vs
            ve = x - (ve-1)

            vs, ve = min(vs, ve), max(vs, ve)+1

        if c(vs) and c(ve-1):
            add_to_next(vs, ve)
        else:
            ds, de = 0, 0
            # TODO: Binary search.. or directly calculate
            while vs+ds < ve and not c(vs+ds):
                ds += 1
            while ve-de > ds+de and not c(ve-de-1):
                de += 1

            if vs+ds < ve-de:
                add_to_next(vs+ds, ve-de)

        # else:
        #     for v in range(vs,ve):
        #         if c(v):
        #             add_to_next(v, v+1)

        # print(vs, ve)
        # for v in range(vs,ve):
        #     if not c(v):
        #         add_to_next(v, v+1)
        #     if s == "+":
        #         v -= x
        #     else:
        #         v = x - v

        #     if c(v):
        #         add_to_next(v, v+1)
    solutions = next_sol

print(solutions)
print(sum(ve-vs for vs, ve in solutions))

# vals = {}
# for x in range(1000000):
#     i = computeID(x)
#     if not i in vals:
#         vals[i] = []
#     vals[i].append(x)

# for x in vals:
#     print(x, vals[x])

# print(vals[2026])

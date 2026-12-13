import sys

val = "\n".join([x[:-1] for x in sys.stdin]).split("\n\n")

m = {}
for x, y, z in zip(val[::3], val[1::3], val[2::3]):
    m[x.split('"')[1]] = (list(map(lambda x: list(x), y.split('\n'))),
                          list(map(lambda x: list(x), z.split('\n'))))

h = len(m["T"][0])
w = len(m["T"][0][0])

up = (w // 2, 0)
down = (w // 2, h-1)
left = (0, h // 2)
right = (w-1, h // 2)

flip_direction = {"l":"r","r":"l","u":"d","d":"u"}

def stringM(y):
    return "\n".join(map("".join, y))
    # return "'"+"'\n'".join(map("".join, y))+"'"
def printM(y):
    print(stringM(y))
    # print("\n".join(map("".join, y)))

def index2M(i, j, d=8, nm = "T"):
    for dep in reversed(range(1,d)):
        nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
    return m[nm][2]

def indexM(i, j, d=8, nm = "T"):
    for dep in reversed(range(1,d)):
        nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
    nm = m[nm][1][i % h][j % w]
    return nm

for x in m:
    y,z = m[x]
    print(x)
    print()
    printM(y)
    print()
    printM(z)
    print("="*50)
    print()
    print()

def sol_0():
    solutions = {}
    for mi in m:
        # print(mi)
        # printM(m[mi][1])

        def bfs(start, direction, end):
            dir_to_ds = {"u":(0,1),"d":(0,-1),"l":(1,0),"r":(-1,0)}

            ds = dir_to_ds[direction]
            stk = [(start, direction, 0)]
            indx = 0
            visisted = set()
            while indx < len(stk):
                (x,y),direction,steps = stk[indx]
                indx += 1

                ds = dir_to_ds[direction]
                x,y = (x+ds[0], y+ds[1])
                steps+=1

                if (x,y) == end:
                    return steps

                # Border..
                if not (0 < x < w-1 and
                        0 < y < h-1):
                    continue

                # print(x,y,m[mi][1][y][x])
                if m[mi][1][y][x] != ".":
                    continue

                if ((x,y), direction) in visisted:
                    continue
                visisted.add(((x,y),direction))

                def add(next_direction):
                    stk.append((
                        (x,y),
                        flip_direction[next_direction],
                        steps,
                    ))

                for d in {"u":"ldr","l":"udr","r":"uld","d":"ulr"}[direction]:
                    add(d)

            # No solution
            return 0

        def add_to_sol(f,t,d):
            if d == 0:
                return
            if not mi in solutions:
                solutions[mi] = {}
            if not f in solutions[mi]:
                solutions[mi][f] = {}
            if not t in solutions[mi]:
                solutions[mi][t] = {}
            solutions[mi][f][t] = d
            solutions[mi][t][f] = d

        add_to_sol("u","l",bfs(up, "u", left))
        add_to_sol("u","d",bfs(up, "u", down))
        add_to_sol("u","r",bfs(up, "u", right))

        add_to_sol("l","d",bfs(left, "l", down))
        add_to_sol("l","r",bfs(left, "l", right))

        add_to_sol("d","r",bfs(down, "d", right))

    return solutions

# import heapq

def sol_n(sol):
    solutions = {}
    for mi in m:

        # print(mi)
        # printM(m[mi][0])
        # print()

        def bfs(start, direction, end, end_dir):
            dir_to_ds = {"u":(0,1),"d":(0,-1),"l":(1,0),"r":(-1,0)}

            ds = dir_to_ds[flip_direction[direction]]
            stk = [(0, (start[0]+ds[0], start[1]+ds[1]), direction)]

            end_ds = dir_to_ds[end_dir]

            indx = 0
            visisted = set()

            options = []

            while indx < len(stk):
                steps,(x,y),direction = stk[indx]
                indx += 1

                # steps,(x,y),direction = heapq.heappop(stk)

                ds = dir_to_ds[direction]
                x,y = (x+ds[0], y+ds[1])
                steps += 1

                # Border..
                if not (0 <= x < w and
                        0 <= y < h):
                    continue

                nmi = m[mi][0][y][x]
                if (not nmi in sol or
                    not direction in sol[nmi]):
                    continue

                if (x,y) == end:
                    if (not end_dir in sol[nmi][direction]):
                        continue

                    return steps+sol[nmi][direction][end_dir]-1

                if ((x,y), direction) in visisted:
                    continue
                visisted.add(((x,y),direction))

                for next_direction in sol[nmi][direction]:
                    fd = flip_direction[next_direction]
                    nsteps = steps+sol[nmi][direction][next_direction]
                    stk.append((nsteps, (x,y), fd))
                    # heapq.heappush(stk,(nsteps, (x,y), fd))

            # No solution
            return 0

        def add_to_sol(f,t,d):
            if d == 0:
                return
            if not mi in solutions:
                solutions[mi] = {}
            if not f in solutions[mi]:
                solutions[mi][f] = {}
            if not t in solutions[mi]:
                solutions[mi][t] = {}
            solutions[mi][f][t] = d
            solutions[mi][t][f] = d

        add_to_sol("u","l",bfs(up, "u", left, "l"))
        add_to_sol("u","d",bfs(up, "u", down, "d"))
        add_to_sol("u","r",bfs(up, "u", right, "r"))

        add_to_sol("l","d",bfs(left,"l",down,"d"))
        add_to_sol("l","r",bfs(left,"l",right,"r"))

        add_to_sol("d","r",bfs(down,"d",right,"r"))

    return solutions

def sol_depth(depth):
    sn = sol_0()
    for dep in reversed(range(1,depth)):
        sn = sol_n(sn)
    return sn

def validate(depth):
    def indexMbfs(depth,mi,f,t):
        def bfs(start, direction, end):
            dir_to_ds = {"u":(0,1),"d":(0,-1),"l":(1,0),"r":(-1,0)}

            ds = dir_to_ds[direction]
            stk = [(start, direction, 0)]
            indx = 0
            visisted = set()
            while indx < len(stk):
                (x,y),direction,steps = stk[indx]
                indx += 1

                # print(x,y)

                if (x,y) == end:
                    return steps

                ds = dir_to_ds[direction]
                x,y = (x+ds[0], y+ds[1])
                steps += 1

                # Border..
                if not (0 <= x < w**depth and
                        0 <= y < h**depth):
                    continue

                if indexM(y,x,d=depth,nm=mi) != ".":
                    continue

                if ((x,y), direction) in visisted:
                    continue
                visisted.add(((x,y),direction))

                def add(next_direction):
                    stk.append((
                        (x,y),
                        flip_direction[next_direction],
                        steps
                    ))

                for d in {"u":"ldr","l":"udr","r":"uld","d":"ulr"}[direction]:
                    add(d)

            # No solution
            return 0

        # Left-to-right
        left = (0,h**depth//2)
        right = (w**depth-1,h**depth//2)
        up = (w**depth//2,0)
        down = (w**depth//2,h**depth)

        udlr = {
            "u":up,
            "d":down,
            "l":left,
            "r":right,
        }

        return bfs(udlr[f], "l", udlr[t])

    for mi in ["T"]: # m:
        sds0_pre = [sol_depth(i)[mi] for i in range(1,depth)]

        for f,t in ["lr"]: # ["ul","ud","ur","ld","lr","dr"]:
            sds0 = [((sds0_pre[i][f][t] if t in sds0_pre[i][f] else 0)
                    if f in sds0_pre[i] else 0)
                    for i in range(depth-1)]
            sds1 = [indexMbfs(i,mi,f,t) for i in range(1,depth)]

            print("="*100)

            for i in range(1,depth-1):
                print(sds0[i], sds1[i])
            print()

            for i in range(1,depth-1):
                print(sds0[i], sds1[i])
                assert(sds0[i] == sds1[i])
            print("="*100)

# validate(depth=7)

s0 = sol_0()
print(0,s0["T"]["l"]["r"])
sn = sol_n(s0)
print(1,sn["T"]["l"]["r"])
for i in range(8):
    sn = sol_n(sn)
    print(2+i, sn["T"]["l"]["r"])

print()
print("part 1:",sol_depth(10)["T"]["l"]["r"])

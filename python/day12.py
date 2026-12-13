import sys

val = "\n".join([x[:-1] for x in sys.stdin]).split("\n\n")

m = {}
for x, y, z in zip(val[::3], val[1::3], val[2::3]):
    m[x.split('"')[1]] = (list(map(lambda x: list(x), y.split('\n'))),
                          list(map(lambda x: list(x), z.split('\n'))))

v = m["T"][0]

h = len(m["T"][0])
w = len(m["T"][0][0])

def stringM(y):
    return "\n".join(map("".join, y))
    # return "'"+"'\n'".join(map("".join, y))+"'"
def printM(y):
    print(stringM(y))
    # print("\n".join(map("".join, y)))

# @lru_cache(maxsize=None)
def index2M(i, j, d=8, nm = "T"):
    for dep in reversed(range(1,d)):
        nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
    return m[nm][2]

# @lru_cache(maxsize=None)
def indexM(i, j, d=8, nm = "T"):
    for dep in reversed(range(1,d)):
        nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
    nm = m[nm][1][i % h][j % w]

    # nm = m[nm][0][i // w**(2**7)][j // w**(2**7)]
    # nm = m[nm][0][i % w**(2**7) // w**(2**6)][j % h**(2**7) // h**(2**6)]
    # nm = m[nm][0][i % w**(2**6) // w**(2**5)][j % h**(2**6) // h**(2**5)]
    # nm = m[nm][0][i % w**(2**5) // w**(2**4)][j % h**(2**5) // h**(2**4)]
    # nm = m[nm][0][i % w**(2**4) // w**(2**3)][j % h**(2**4) // h**(2**3)]
    # nm = m[nm][0][i % w**(2**3) // w**(2**2)][j % h**(2**3) // h**(2**2)]
    # nm = m[nm][0][i % w**(2**2) // w**(2**1)][j % h**(2**2) // h**(2**1)]
    # nm = m[nm][0][i % w**(2**1) // w**(2**0)][j % h**(2**1) // h**(2**0)]
    # nm = m[nm][1][i % w**(2**0)][j % h**(2**0)]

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

solutions = {
    0: {
        mi: {
            "l": {        "r": 0, "u":0, "d":0},
            "r": {"l": 0,         "u":0, "d":0},
            "u": {"l": 0, "r": 0,        "d":0},
            "d": {"l": 0, "r": 0, "u":0},
        } for mi in m
    }
}

def sol_0():
    solutions = {}
    for mi in m:
        # print(mi)
        # printM(m[mi][1])

        up = (w // 2, 0)
        down = (w // 2, h-1)
        left = (0, h // 2)
        right = (w-1, h // 2)

        # print(up,down,left,right)

        solution = {
            d: {
                "u": (0,-1),
                "l": (-1,0),
                "d": (0,1),
                "r": (1,0),
            }
            for d in "udlr"
        }
        flip_direction = {"l":"r","r":"l","u":"d","d":"u"}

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

                if (x,y) == end:
                    return steps+1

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
                        steps+1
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

import heapq

def sol_n(sol,depth):
    solutions = {}
    for mi in m:
        up = (w // 2, 0)
        down = (w // 2, h-1)
        left = (0, h // 2)
        right = (w-1, h // 2)

        flip_direction = {"l":"r","r":"l","u":"d","d":"u"}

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
                # steps,(x,y),direction = stk[indx]
                # indx += 1

                steps,(x,y),direction = heapq.heappop(stk)

                ds = dir_to_ds[direction]
                x,y = (x+ds[0], y+ds[1])
                steps += 1

                if (x,y) == end:
                    # print(x,y)
                    nmi = m[mi][0][y][x]
                    # print(nmi, direction, end_dir)

                    if (not nmi in sol or
                        not direction in sol[nmi] or
                        not end_dir in sol[nmi][direction]):
                        continue

                    nsteps = steps+sol[nmi][direction][end_dir]-1

                    # print(nsteps)

                    options.append(nsteps)
                    # exit()
                    continue

                # Border..
                if not (0 <= x < w and
                        0 <= y < h):
                    continue

                if ((x,y), direction) in visisted:
                    continue
                visisted.add(((x,y),direction))

                def add(next_direction):
                    nmi = m[mi][0][y][x]

                    if (not nmi in sol or
                        not direction in sol[nmi] or
                        not next_direction in sol[nmi][direction]):
                        return

                    fd = flip_direction[next_direction]

                    nsteps = steps+sol[nmi][direction][next_direction]

                    # stk.append((nsteps, (x,y), fd))
                    heapq.heappush(stk,(nsteps, (x,y), fd))

                for d in {"u":"ldr","l":"udr","r":"uld","d":"ulr"}[direction]:
                    add(d)

            # No solution
            # print(options)
            return 0 if len(options) == 0 else min(options)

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

        add_to_sol("l","d",bfs(left, "l", down, "d"))
        # print("l","r")
        add_to_sol("l","r",bfs(left, "l", right, "r"))
        # print("/l","r/")

        add_to_sol("d","r",bfs(down, "d", right, "r"))
        # print()

    return solutions

def validate(depth):
    def indexMbfs(depth,mi,f,t):

        flip_direction = {"l":"r","r":"l","u":"d","d":"u"}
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

                # print(x,y,m[mi][1][y][x])
                # print(x,y,indexM(y,x,depth))
                if indexM(y,x,depth,mi) != ".":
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

        return bfs(left, "l", right)

    def sol_depth(depth):
        sn = sol_0()
        for dep in reversed(range(1,depth)):
            sn = sol_n(sn, dep)
        return sn

    sds0 = [sol_depth(i)["T"]["l"]["r"] for i in range(1,depth)]
    sds1 = [indexMbfs(i,"T","l","r") for i in range(1,depth)]

    print("="*100)

    for i in range(depth-1):
        print(sds0[i], sds1[i])
    print()

    for i in range(1,depth-1):
        print(sds0[i], sds1[i])
        assert(sds0[i] == sds1[i])

# validate(depth=7)

s0 = sol_0()
print(s0["T"]["l"]["r"])
sn = sol_n(s0, depth=1)
print(sn["T"]["l"]["r"])
for i in range(8):
    sn = sol_n(sn, depth=2+i)
    print(2+i, sn["T"]["l"]["r"])

def sol_depth(depth):
    sn = sol_0()
    for dep in reversed(range(1,depth)):
        sn = sol_n(sn, dep)
    return sn

print()
print("part 1:",sol_depth(10)["T"]["l"]["r"])

# def bfs(mi,f,t,r,depth,f_typ):
#     indx = 0
#     stk = [(f, 1, f_typ)]
#     visited = set()

#     while indx < len(stk):
#         (x,y), instr, f_typ = stk[indx]
#         indx += 1

#         print(stk)
#         assert(0 <= x < 5 and 0 <= y < 5)
#         # print(x,y)

#         # print(x,y,w**depth,h**depth)

#         # Restrictred positions
#         if (x,y) in r:
#             continue

#         if ((x,y), f_typ) in visited:
#             continue
#         visited.add(((x,y), f_typ))

#         if t == (x,y):
#             return instr

#         def add(ds):
#             if not ds in solutions[depth-1][mi][f_typ]:
#                 return

#             steps = solutions[depth-1][mi][f_typ][ds]
#             fp,(ndx,ndy),(dx,dy) = {
#                 "d":("u",(w**(depth-1)//2,h**(depth-1)-1),(0,1)),
#                 "l":("r",(0,h**(depth-1)//2),(-1,0)),
#                 "r":("l",(w-1,h**(depth-1)//2),(1,0)),
#                 "u":("d",(w**(depth-1)//2,0),(0,-1)),
#             }[ds]
#             npx = (x // (w**(depth-1))) * (w**(depth-1)) + ndx
#             npy = (y // (h**(depth-1))) * (h**(depth-1)) + ndy

#             # print(fp,(ndx,ndy),(dx,dy))

#             if indexM(npy+dy,npx+dx,depth,mi) == ".":
#                 print(
#                     (x,y),
#                     (npx,dx,npy,dy),
#                     instr, steps,
#                     {"l":"r","r":"l","u":"d","d":"u"}[ds]
#                 )
#                 stk.append((
#                     (npx+dx,npy+dy),
#                     instr+steps,
#                     {"l":"r","r":"l","u":"d","d":"u"}[ds]
#                 ))

#         for t in "lrud":
#             add(t)

#         if indx > 100:
#             exit(0)

#         # if m[y+1][x] == ".":
#         #     stk.append(((x,y+1), instr+[(0,1)]))
#         # if m[y][x+1] == ".":
#         #     stk.append(((x+1,y), instr+[(1,0)]))
#         # if m[y-1][x] == ".":
#         #     stk.append(((x,y-1), instr+[(0,-1)]))
#         # if m[y][x-1] == ".":
#         #     stk.append(((x-1,y), instr+[(-1,0)]))

#     return 0


# def bfs_fix(mi,f,d,t,os,depth,f_typ):
#     # mu = [[m[y][x] for x in range(len(m[y]))] for y in range(len(m))]
#     # mu[f[1]][f[0]] = "S"
#     # for o in os:
#     #     mu[o[1]][o[0]] = "#"

#     if indexM(f[1]+d[1], f[0]+d[0], depth, mi) != ".":
#         return []

#     instr = bfs(mi,(f[0]+d[0],f[1]+d[1]),t,set([f]+os),depth,f_typ)

#     return instr

# for mi in m:
#     printM(m[mi][1])
#     print()

# def bfs_depth(depth):
#     for mi in m:
#         up = (w ** depth // 2, 0)
#         down = (w ** depth // 2, h ** depth-1)
#         left = (0, h ** depth // 2)
#         right = (w ** depth-1, h ** depth // 2)

#         ul = bfs_fix(mi, up, (0, 1), left, [down, right],depth, "u")
#         ud = bfs_fix(mi, up, (0, 1), down, [left, right],depth, "u")
#         ur = bfs_fix(mi, up, (0, 1), right, [left, down],depth, "u")

#         ld = bfs_fix(mi, left, (1, 0), down, [up, right],depth, "l")
#         lr = bfs_fix(mi, left, (1, 0), right, [up, down],depth, "l")

#         dr = bfs_fix(mi, down, (0, -1), right, [up, left],depth, "d")

#         sols = {}
#         for a,b,l in [("u","l",ul),
#                       ("u","d",ud),
#                       ("u","r",ur),
#                       ("l","d",ld),
#                       ("l","r",lr),
#                       ("d","r",dr)]:
#             if not l:
#                 continue

#             solutions[depth]

#             if not a in sols:
#                 sols[a] = {}
#             sols[a][b] = l

#             if not b in sols:
#                 sols[b] = {}
#             sols[b][a] = l

#         print(sols)

# # Epected:
# # {'u': {'l': 8, 'd': 6, 'r': 4}, 'l': {'u': 8, 'd': 4, 'r': 6}, 'd': {'u': 6, 'l': 4, 'r': 4}, 'r': {'u': 4, 'l': 6, 'd': 4}}
# # {'u': {'r': 4}, 'r': {'u': 4}, 'l': {'d': 4}, 'd': {'l': 4}}
# # {}
# # {'u': {'l': 4}, 'l': {'u': 4}, 'd': {'r': 4}, 'r': {'d': 4}}

# bfs_depth(1)

# #     nm = [["#" for x in range(len(m[mi][1][0]))] for y in range(len(m[mi][1]))]
# #     for c, d in [(up, ul), (up, ud), (up, ur), (left, ld), (left, lr), (down, dr)]:
# #         if len(d) == 0:
# #             continue

# #         nm[c[1]][c[0]] = "."
# #         for (dx, dy) in d:
# #             c = (c[0]+dx, c[1]+dy)
# #             nm[c[1]][c[0]] = "."

# #     m[mi] = (m[mi][0], nm, sols)


# # print("*"*10)
# # print()

# # for mi in m:
# #     print(mi)
# #     printM(m[mi][1])
# #     print()


# # def recurse(x, isRecursive=True):
# #     r = []

# #     for i in range(h*len(x)):
# #         xi = i // h

# #         r.append([])
# #         for j in range(w*len(x[xi])):
# #             xj = j // w

# #             mij = m[x[xi][xj]][0 if isRecursive else 1]
# #             yi = i % len(mij)
# #             yj = j % len(mij[yi])

# #             r[-1].append(mij[yi][yj])
# #     #         print(r)
# #     #         print()

# #     #     print("*"*10)
# #     # print("DOOONE")
# #     return r

# # def printMP(cm):
# #     def categorize(sols):
# #         up = "u" in sols
# #         left = "l" in sols
# #         down = "d" in sols
# #         right = "r" in sols

# #         sol = (int(up), int(left), int(down), int(right))

# #         if sol == (0,1,1,0):
# #             return "╗"
# #         if sol == (1,0,0,1):
# #             return "╚"
# #         if sol == (1,1,0,0):
# #             return "╝"
# #         if sol == (0,0,1,1):
# #             return "╔"
# #         if sol == (0,1,1,1):
# #             return "╦"
# #         if sol == (1,0,1,1):
# #             return "╠"
# #         if sol == (1,1,0,1):
# #             return "╩"
# #         if sol == (1,1,1,0):
# #             return "╣"
# #         if sol == (0,1,0,1):
# #             return "═"
# #         if sol == (1,0,1,0):
# #             return "║"
# #         if sol == (1,1,1,1):
# #             return "╬"
# #         if sol == (0,0,0,0):
# #             return " " # "█"

# #         print(sol)

# #     v = [[categorize(m[cm[y][x]][2]) for x in range(len(cm[y]))] for y in range(len(cm))]

# #     print("'"+"'\n'".join(map(lambda x: "".join(x)[:100], v))+"'")

# # # final
# # height = h**(2**8)
# # width = w**(2**8)

# # print("="*30)
# # print("="*30)

# # from functools import lru_cache

# # # @lru_cache(maxsize=None)
# # def index2M(i, j, d=8):
# #     nm = "T"

# #     for dep in reversed(range(1,d)):
# #         nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
# #     return m[nm][2]

# # # @lru_cache(maxsize=None)
# # def indexM(i, j, d=8):
# #     nm = "T"

# #     for dep in reversed(range(1,d)):
# #         nm = m[nm][0][(i % h**(dep+1)) // h**(dep)][(j % w**((dep+1))) // w**(dep)]
# #     nm = m[nm][1][i % h][j % w]

# #     # nm = m[nm][0][i // w**(2**7)][j // w**(2**7)]
# #     # nm = m[nm][0][i % w**(2**7) // w**(2**6)][j % h**(2**7) // h**(2**6)]
# #     # nm = m[nm][0][i % w**(2**6) // w**(2**5)][j % h**(2**6) // h**(2**5)]
# #     # nm = m[nm][0][i % w**(2**5) // w**(2**4)][j % h**(2**5) // h**(2**4)]
# #     # nm = m[nm][0][i % w**(2**4) // w**(2**3)][j % h**(2**4) // h**(2**3)]
# #     # nm = m[nm][0][i % w**(2**3) // w**(2**2)][j % h**(2**3) // h**(2**2)]
# #     # nm = m[nm][0][i % w**(2**2) // w**(2**1)][j % h**(2**2) // h**(2**1)]
# #     # nm = m[nm][0][i % w**(2**1) // w**(2**0)][j % h**(2**1) // h**(2**0)]
# #     # nm = m[nm][1][i % w**(2**0)][j % h**(2**0)]

# #     return nm

# # def full_matrix(d):
# #     return [[indexM(i,j,d) for j in range(w**d)] for i in range(h**d)]


# # # 1 = v
# # # 2 = recurse(v)
# # # 3 = recurse(recurse(v))
# # def recurse_depth(d):
# #     if d == 1:
# #         return m["T"][1]

# #     v = m["T"][0]
# #     for i in range(2,d):
# #         v = recurse(v)

# #     return recurse(v, False)

# # def validate(d):
# #     mv = recurse_depth(d)
# #     # printM(mv)
# #     # print()

# #     for i in range(h**d):
# #         for j in range(w**d):
# #             # print(mv[i][j], end="")
# #             # print(indexM(i,j,d), end="")
# #             assert(indexM(i,j,d) == mv[i][j])

# #         # print()
# #     print("TRUE", d)

# # # validate(1)
# # # validate(2)
# # # validate(3)
# # # validate(4)
# # # validate(5)

# # # validate(10)


# # import heapq

# # def dist(a,b):
# #     # return h ** 2 * abs(a[0]//w-b[0]//w) + abs(a[1]//h-b[1]//h)
# #     return abs(a[0]-b[0]) + abs(a[1]-b[1])
# #     # return 100 * abs(a[0]-b[0]) + abs(a[1]-b[1])
# #     # return (a[0]-b[0])**2 + (a[1]-b[1])**2

# # def search(search_depth=10):
# #     start = 0
# #     while indexM((h**search_depth) // 2 + start * h//2, 0) == "#":
# #         start += 1
# #     start = (0, (h**search_depth) // 2 + start * h//2)

# #     end = 0
# #     while indexM((h**search_depth) // 2 + end * h//2, w**search_depth-1) == "#":
# #         end += 1
# #     end = (w**search_depth-1, (h**search_depth) // 2 + end * h//2)


# #     print(start)
# #     print(end)

# #     stk = [(dist((start[0]-1, start[1]),end), -1, (start[0]-1, start[1]), "l", (1,0))]
# #     visited = {}

# #     # # PM
# #     # printM(recurse_depth(search_depth))

# #     iters = 0
# #     while len(stk) > 0:
# #         d, s, (px, py), f, (pdx, pdy) = heapq.heappop(stk)

# #         iters += 1

# #         # Improved directionality?
# #         if ((px, py), f) in visited and visited[((px, py), f)] >= s:
# #             continue
# #         visited[((px, py), f)] = s

# #         if d == 0 or (px,py) == end:
# #             print(d,s, iters)
# #             return d,s, iters

# #         x = px + pdx
# #         y = py + pdy

# #         print(iters, d, s, (x,y))

# #         def add(x,y,p,dx,dy,sd):
# #             if not (((x,y),p) in visited and visited[((x,y),p)] >= s+1+sd):
# #                 heapq.heappush(stk,(
# #                     s+1+sd+dist((x,y),end),
# #                     s+1+sd,
# #                     (x,y),
# #                     p,
# #                     (dx,dy)
# #                 ))

# #         sols = index2M(y,x,search_depth)
# #         if not f in sols:
# #             continue

# #         for t in sols[f]:
# #             fp,(ndx,ndy),(dx,dy) = {
# #                 "d":("u",(w//2,h-1),(0,1)),
# #                 "l":("r",(0,h//2),(-1,0)),
# #                 "r":("l",(w-1,h//2),(1,0)),
# #                 "u":("d",(w//2,0),(0,-1)),
# #             }[t]
# #             npx = (x // w) * w + ndx
# #             npy = (y // h) * h + ndy

# #             def print_section_scale(sec_scale):
# #                 for di in range(h**sec_scale):
# #                     for dj in range(w**sec_scale):
# #                         nidx = ((x // (w ** sec_scale)) * (w ** sec_scale)+dj, (y // (h ** sec_scale)) * (h ** sec_scale)+di)
# #                         # if nidx[0] == npx and nidx[1] == npy:
# #                         #     print("S", end="")
# #                         # elif nidx[0] == x and nidx[1] == y:
# #                         #     print("E", end="")
# #                         # else:
# #                         #     print(indexM(nidx[1], nidx[0]), end="")
# #                         print(indexM(nidx[1], nidx[0]), end="")
# #                     print()
# #                 print()
# #                 print()
# #             # print_section_scale(2)

# #             add(npx,npy,fp,dx,dy,sols[f][t])


# # level = [{} for i in range(10)]


# # # def solve_mazes():
# # #     def bfs(m,f,t):
# # #         indx = 0
# # #         stk = [(f, [])]
# # #         visited = set()

# # #         while indx < len(stk):
# # #             (x,y), instr = stk[indx]
# # #             indx += 1

# # #             if (x,y) in visited:
# # #                 continue
# # #             visited.add((x,y))

# # #             if t == (x,y):
# # #                 return instr

# # #             if m[y+1][x] == ".":
# # #                 stk.append(((x,y+1), instr+[(0,1)]))
# # #             if m[y][x+1] == ".":
# # #                 stk.append(((x+1,y), instr+[(1,0)]))
# # #             if m[y-1][x] == ".":
# # #                 stk.append(((x,y-1), instr+[(0,-1)]))
# # #             if m[y][x-1] == ".":
# # #                 stk.append(((x-1,y), instr+[(-1,0)]))

# # #     return []
# # #     for x in m:
# # #         print(x)

# # #         printM(recurse(x, False))

# # #         left = (0, h ** d // 2)
# # #         right = (w ** d - 1, h ** d // 2)
# # #         up = (w ** 2 // 2, 0)
# # #         down = (w ** 2 // 2, h ** 2 - 1)

# # #         ul = bfs_fix(m[mi][1], up, (0, 1), left, [down, right])
# # #         ud = bfs_fix(m[mi][1], up, (0, 1), down, [left, right])
# # #         ur = bfs_fix(m[mi][1], up, (0, 1), right, [left, down])

# # #         ld = bfs_fix(m[mi][1], left, (1, 0), down, [up, right])
# # #         lr = bfs_fix(m[mi][1], left, (1, 0), right, [up, down])

# # #         dr = bfs_fix(m[mi][1], down, (0, -1), right, [up, left])

# # #         bfs(recurse(x, False), w ** d // 2)

# # # solve_mazes()

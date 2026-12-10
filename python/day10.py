import sys
import heapq

maps = [list(map(list,l.split("\n"))) for l in "\n".join([x[:-1] for x in sys.stdin]).split("\n\n")]

def printMap(m):
    for y in range(len(m)):
        for x in range(len(m[y])):
            print(m[y][x], end="")
        print()

def printMaps():
    for m in maps:
        printMap(m)
        print()
        print()

# Find starting positions and goals
starts = []
goals = []
for m in maps:
    starts.append([])
    goals.append([])
    for y in range(len(m)):
        for x in range(len(m[y])):
            if m[y][x] == "@":
                m[y][x] = "."
                starts[-1].append((x, y))
            if m[y][x] == "S":
                goals[-1].append((x, y))

submaps = []
for mi, m in enumerate(maps):
    submaps.append([])
    for i in range(len(starts[mi])):
        smap = []
        for y in range(len(m)):
            smap_column = []
            for j in range((len(m[y])-1) // (len(starts[mi]))):
                x = i * ((len(m[y])-1) // (len(starts[mi]))) + j
                smap_column.append(m[y][x])
            smap.append(smap_column + ["#"])
        submaps[-1].append(smap)

for i in range(len(starts)):
    for j in range(len(starts[i])):
        starts[i][j] = (1, 1)

        goals[i][j] = (goals[i][j][0] % (len(submaps[i][j][0])-1), goals[i][j][1])

from functools import lru_cache

part1 = 1
part2 = 1
for mi, m in enumerate(maps):

    @lru_cache(maxsize=None)
    def bfs_map(smi, start):
        sm = submaps[mi][smi]
        stk = [(start, [])]
        indx = 0
        visited = set()

        while indx < len(stk):
            (x, y), instr = stk[indx]
            indx += 1

            if (x, y) in visited:
                continue
            visited.add((x,y))

            # done
            if sm[y][x] == "S":
                res = instr
                break

            def valid_step(x, y):
                return not (x,y) in visited and sm[y][x] != "#"

            if valid_step(x,y-1):
                stk.append(((x,y-1), instr+["U"]))
            if valid_step(x-1,y):
                stk.append(((x-1,y), instr+["L"]))
            if valid_step(x,y+1):
                stk.append(((x,y+1), instr+["D"]))
            if valid_step(x+1,y):
                stk.append(((x+1,y), instr+["R"]))


        else:
            print("FAILED")
            return None

        return instr

    part1_contribution = 0
    for smi, (sm, start) in enumerate(zip(submaps[mi], starts[mi])):
        printMap(sm)
        instr = bfs_map(smi, start)
        print(len(instr), "".join(instr))
        part1_contribution += len(instr)

    print(part1_contribution)
    part1 *= part1_contribution


    @lru_cache()
    def compute_step(length, starts):
        distances = [len(bfs_map(smi, start)) for smi, (sm, start) in enumerate(zip(submaps[mi], starts))]
        return length+max(distances), sum(distances)

    stk = [(compute_step(0, tuple(starts[mi])), starts[mi], [])]

    min_step = 9999999999

    indx = 0
    visited = {}
    while len(stk) > 0:
        heap_val, positions, instr = heapq.heappop(stk)
        # print(heap_val + len(instr), "Remaining steps")

        if tuple(positions) in visited and len(instr) >= visited[tuple(positions)]:
            continue
        visited[tuple(positions)] = len(instr)

        if heap_val[0] >= min_step:
            # print("heap:", heap_val, min_step, "".join(instr))
            continue

        # positions, instr = stk[indx]
        indx += 1

        if indx % 10000 == 0:
            print(heap_val, len(instr), len(stk), indx)

        # done
        if tuple(positions) == tuple(goals[mi]):
            res = instr
            min_step = len(instr)
            print("DONEEE:", heap_val, min_step, "".join(instr))
            continue

        def apply_step(dx, dy):
            new_position = []
            for smi, (x, y) in enumerate(positions):
                if submaps[mi][smi][y+dy][x+dx] == "#":
                    new_position.append((x,y))
                else:
                    new_position.append((x+dx,y+dy))
            return new_position

        def valid_step(dx, dy, I):
            new_pos = apply_step(dx,dy)
            if not (tuple(new_pos) in visited and len(instr+I) >= visited[tuple(new_pos)]):
                heapq.heappush(stk, (compute_step(len(instr+I), tuple(new_pos)), new_pos, instr+I))

        valid_step(0,-1, ["U"])
        valid_step(-1,0, ["L"])
        valid_step(0,+1, ["D"])
        valid_step(+1,0, ["R"])

    # else:
    #     print("FAILED")
    #     continue

    print(min_step)
    print("===")
    print(min_step)
    part2 *= min_step
    print()
    print()
    print()

    # # for sm, start in zip(submaps[mi], starts[mi]):


print(part1)
print(part2)

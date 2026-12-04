import sys

inp = [x[:-1] for x in sys.stdin]

def check(l, s):
    xs = [set(l[i::s]) for i in range(s)]
    for x in xs:
        # print(x,s)
        if len(x-set("?")) > 1:
            return False
    return True

def getLength(l):
    for i in range(1,len(l)+1):
        if check(l,i):
            return i

part1 = 0
for l in inp:
    part1 += getLength(l)

# 7236 too low (used len(l) instead of len(l)+1)
print(part1)

full = "".join(inp)

part2 = getLength(full)
print(part2)

import sys
import math

seed, start, length = [x[:-1].split(": ")[1] for x in sys.stdin]
start = int(start)
length = int(length)

def compute(seed, start, length):
    step = 1
    l=[]
    while len(seed) < start+length:
        rev_str = "".join(reversed(list(seed[step-1:step+step-1])))
        seed += rev_str
        step += 1
    return seed[start-1:start+length-1]

print("part1:", compute(seed, start, length))

def intervals(seed, i):
    return i*(i-1)//2+len(seed)

def inverse(seed, x):
    # x=i*(i-1)//2+k
    # (x-k)*2=i*(i-1)
    # 0=i**2-i-(x-k)*2

    # a=1, b=-1, c=-(x-k)*2
    # i = (-b + sqrt(1 - 4ac)) / 2a
    # i = 1/2 * (1 + sqrt(8 * x - 8 k + 1))
    return math.floor((1 + math.sqrt(1 + 8 * x - 8 * len(seed))) / 2)


def compute2(seed, start, length):
    result = ""
    steps = {}
    for i in range(start, start+length):
        # compute(seed, i, 1)
        k = inverse(seed, i-1)
        if not k in steps:
            steps[k] = compute(seed, 1, k+k-1)
        seed2 = steps[k]
        # val = list(reversed(seed2[k-1:k+k-1]))[i-1-intervals(k)]
        val = seed2[2*k+intervals(seed, k)-i-1]
        result += val
    return result

print("part2:", compute2(seed, start+100000000000000, length))

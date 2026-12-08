import sys
import math

from functools import lru_cache

seed, start, length = [x[:-1].split(": ")[1] for x in sys.stdin]
start = int(start)
length = int(length)

@lru_cache()
def compute(seed, start, length):
    step = 1
    l=[]
    while len(seed) < start+length:
        rev_str = "".join(reversed(list(seed[step-1:step+step-1])))
        seed += rev_str
        step += 1
    return seed[start-1:start+length-1]

print("part1:", compute(seed, start, length))

def intervals2(i):
    return (i*(i-1)//2+8, i*(i+1)//2+8)

def intervals(i):
    return i*(i-1)//2+8

def inverse(x):
    # (x-8)*2=i*i-i
    # i = 1/2 * (1 + sqrt(8 * x - 63))
    return math.floor((1 + math.sqrt(8 * x - 63)) / 2)

def compute2(seed, start, length):
    result = ""
    steps = {}
    for i in range(start, start+length):
        # compute(seed, i, 1)
        k = inverse(i-1)
        if not k in steps:
            steps[k] = compute(seed, 1, k+k-1)
        seed2 = steps[k]
        # val = list(reversed(seed2[k-1:k+k-1]))[i-1-intervals(k)]
        val = seed2[2*k+intervals(k)-i-1]
        result += val
    return result

@lru_cache()
def compute3(seed, length):
    result = ""
    steps = {}
    for i in range(1, 1+length):
        if i <= len(seed):
            result += seed[i-1]
            continue

        # compute(seed, i, 1)
        k = inverse(i-1)
        if not k in steps:
            steps[k] = compute3(seed, k+k-1)
        seed2 = steps[k]
        # val = list(reversed(seed2[k-1:k+k-1]))[i-1-intervals(k)]
        val = seed2[2*k+intervals(k)-i-1]
        result += val
    return result

# print("part1:", compute2(seed, start, length))
# print("part1:", compute3(seed, start-1+length)[start-1:])
print("part2:", compute2(seed, start+100000000000000, length))

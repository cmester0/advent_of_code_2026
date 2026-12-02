import sys
inp = [x[:-1] for x in sys.stdin][0]
print("input:", inp)
vals = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

part1 = 0
positions = "r" + inp
for i, j in zip(positions, positions[1:]):
  step = ((vals[j] - vals[i]) - 1) % 6 + 1
  part1 += step

part2 = 0
positions = "r" + "".join([i*inp.count(i) for i in "rvbgyo"])
for i, j in zip(positions, positions[1:]):
  step = ((vals[j] - vals[i]) - 1) % 6 + 1
  part2 += step

print(part1)
print(part2)

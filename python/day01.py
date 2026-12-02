import sys
ids = [x for x in sys.stdin]
unique_ids = set(ids)
id_map = {i: 0 for i in unique_ids}
for i in ids:
    id_map[i] += 1
large_ids = []
small_ids = []
for j in unique_ids:
    if id_map[j] > 5:
        print(j, id_map[j])
        large_ids.append(int(j))

    if id_map[j] < 3:
        print("small", j, id_map[j])
        small_ids.append(int(j))

part1 = large_ids[0] * large_ids[1] * large_ids[2]
print(part1)

part2 = small_ids[0] * small_ids[1] * small_ids[2]
print(part2)

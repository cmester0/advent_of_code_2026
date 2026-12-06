import sys

buttons = []

inp = [x[:-1].split(" ") for x in sys.stdin][0]
for b in inp:
    val = b[1:-1]
    if "bksp" in val:
        buttons.append(lambda x: 0  if x < 10 else int(str(x)[:-1]))
    elif "oct" in val:
        buttons.append(lambda x: int(oct(x)[2:]))
    elif "->" in val:
        a,b = val.split("->")
        buttons.append((lambda a, b: lambda x: int(str(x).replace(a,b)))(a,b))
    elif "/" in val:
        buttons.append((lambda val: lambda x: x // val)(int(val[1:])))
    elif "*" in val:
        buttons.append((lambda val: lambda x: x * val)(int(val[1:])))
    else:
        buttons.append((lambda val: lambda x: int(str(x)+val))(val))

numbers = {0: ""}
visited = set()
def step():
    to_visit = []
    for i in numbers:
        if i in visited:
            continue
        to_visit.append(i)
    if len(to_visit) == 0:
        return False

    for i in to_visit:
        visited.add(i)
        for i0, b0 in enumerate(buttons):
            val = b0(i)

            # at most 4 digits
            if val > 9999:
                continue

            if not val in numbers:
                numbers[val] = numbers[i] + inp[i0]
    return True

step()
numbers[0] = "(no buttons pushed)"
step()
step()

part1 = 0
for i in sorted(numbers):
    print(i, numbers[i])
    part1 += i
print(part1)

while step():
    pass

part2 = 0
for i in sorted(numbers):
    print(i, numbers[i])
    part2 += i
print(part2)

print("====")
print(part1)
print(part2)

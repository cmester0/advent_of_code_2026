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

numbers = {0: "(no buttons pushed)"}
for i0, b0 in enumerate(buttons):
    val = b0(0)
    if not val in numbers:
        numbers[val] = inp[i0]

for i0, b0 in enumerate(buttons):
    for i1, b1 in enumerate(buttons):
        val = b1(b0(0))
        if not val in numbers:
            numbers[val] = inp[i0]+inp[i1]

for i0, b0 in enumerate(buttons):
    for i1, b1 in enumerate(buttons):
        for i2, b2 in enumerate(buttons):
            val = b2(b1(b0(0)))
            if not val in numbers:
                numbers[val] = inp[i0]+inp[i1]+inp[i2]

part1 = 0
for i in sorted(numbers):
    print(i, numbers[i])
    part1 += i
print(part1)

# for b0 in buttons:
#     for b1 in buttons:
#         for b2 in buttons:
            
#             b2(b1(b0(0)))

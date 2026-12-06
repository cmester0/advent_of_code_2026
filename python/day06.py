import sys
import math

inp = [x[:-1].split("-") for x in sys.stdin]

m = {}

for v, xs in inp:
    x = int(v)
    l = list(map(int, xs.split(",")))

    for y in l:
        if not x in m:
            m[x] = []
        if not y in m:
            m[y] = []

        m[x].append(y)
        m[y].append(x)

start = None
for x in m:
    if len(m[x]) == 2:
        start = x
        break

visited = set()

def check(x):
    return len(list(y for y in m[x] if not y in visited))

def checkVisited(x):
    return len(list(y for y in m[x] if y in visited))

square = []

curr = start

height = None

firstLine = True

# Remaining lines
while True: # todo while
    visited.add(curr)
    square.append(curr)

    hitCorner = False
    finalStep = False
    for x in m[curr]:
        if x in visited:
            continue

        if not firstLine:
            if checkVisited(x) != 2:
                continue

        if check(x) == 2:
            curr = x
            break

        if check(x) == 1:
            curr = x
            hitCorner = True
            if firstLine:
                height = len(square)
                firstLine = False
            break

        if check(x) == 0:
            finalStep = True
            break

    if finalStep:
        break

    # Turn corner
    if hitCorner:
        visited.add(curr)
        # square.append(curr)

        for x in m[start]:
            if x in visited:
                continue
            start = x
            curr = x
            break
        # break

    # if len(square) == len(m): # max is 1680
    #     visited.add(curr)
    #     square.append(curr)
    #     break

assert(len(square) == len(set(square)))

print("MAX", max(m))
print("MAX", len(m))
        # print(x, check(x))
full_square = [[] for i in range(height)]
for i in range(height):
    j = 0
    while i+j*height < len(square):
        full_square[i].append(f"{square[i+j*height]:4d}")
        j += 1

# Print square
print("="*(5*len(full_square[0])-1))
print("\n".join(list(" ".join(l) for l in full_square)))
print("="*(5*len(full_square[0])-1))

part1 = full_square[len(full_square)//2][len(full_square[len(full_square)//2])//2]
print(part1)

indexes = {y: x for x,y in enumerate(square)}
x1,y1 = (indexes[1] % height, indexes[1] // height)
x2,y2 = (indexes[2] % height, indexes[2] // height)
x3,y3 = (indexes[3] % height, indexes[3] // height)
x2026,y2026 = (indexes[2026] % height, indexes[2026] // height)

tx_1, ty_1 = (47, 30)
tx_2, ty_2 = (29, 59)
tx_3, ty_3 = (56, 35)

def shift(inp):
    (inp_x, inp_y) = inp
    return (inp_x - x1, inp_y - y1)

def inv_shift(inp):
    (inp_x, inp_y) = inp
    return (inp_x + tx_1, inp_y + ty_1)

def rotate(inp):
    # x2+x_shift,y2+y_shift
    # A.B / |A|*|B|
    v1_x, v1_y = (tx_2 - tx_1, ty_2 - ty_1)
    v2_x, v2_y = shift((x2, y2))
    angle = math.acos(
        (v1_x * v2_x + v1_y * v2_y) /
        (math.sqrt(v1_x ** 2 + v1_y ** 2) * math.sqrt(v2_x ** 2 + v2_y ** 2)))

    # Rotation matrix
    # cos(a) -sin(a)
    # sin(x)  cos(a)
    rotation_matrix = [
        [math.cos(angle), - math.sin(angle)],
        [math.sin(angle),   math.cos(angle)]
    ]

    shift_x, shift_y = shift(inp)
    return (math.cos(angle) * shift_x - math.sin(angle) * shift_y,
            math.sin(angle) * shift_x + math.cos(angle) * shift_y)

def scale(inp):
    k1 = (tx_2 - tx_1) / rotate((x2,y2))[0]
    # print("k1", k1)
    k2 = (ty_2 - ty_1) / rotate((x2,y2))[1]
    # print("k2", k2)

    assert(abs(k1 - k2) < 0.0000001)

    rot_x, rot_y = rotate(inp)
    return (rot_x * k2, rot_y * k2)

def mirror(inp):
    m_x, m_y = (tx_2 - tx_1, ty_2 - ty_1)

    mirror_matrix = [
        [m_x ** 2 - m_y ** 2, 2 * m_x * m_y],
        [2 * m_x * m_y, m_y ** 2 - m_x ** 2]
    ]
    mirror_matrix_scalar = 1 / (m_x**2 + m_y**2)

    (work_x, work_y) = scale(inp)
    r_x = mirror_matrix_scalar * (mirror_matrix[0][0] * work_x + mirror_matrix[0][1] * work_y)
    r_y = mirror_matrix_scalar * (mirror_matrix[1][0] * work_x + mirror_matrix[1][1] * work_y)

    return (r_x, r_y)

def compute(inp):
    r_x, r_y = inv_shift(mirror(inp))
    return round(r_x), round(r_y)

def compute_matrix(inp):
    # v1_x, v1_y = (tx_2 - tx_1, ty_2 - ty_1)
    # v2_x, v2_y = shift((x2, y2))
    # angle = math.acos(
    #     ((tx_2 - tx_1) * v2_x + (ty_2 - ty_1) * v2_y) /
    #     (math.sqrt((tx_2 - tx_1) ** 2 + (ty_2 - ty_1) ** 2) * math.sqrt(v2_x ** 2 + v2_y ** 2)))

    # mul = [
    #     [math.cos(angle) * ((tx_2 - tx_1) ** 2 - (ty_2 - ty_1) ** 2) + math.sin(angle) * (2 * (tx_2 - tx_1) * (ty_2 - ty_1)),
    #      - math.sin(angle) * ((tx_2 - tx_1) ** 2 - (ty_2 - ty_1) ** 2) + math.cos(angle) * (2 * (tx_2 - tx_1) * (ty_2 - ty_1))],
    #     [math.cos(angle) * (2 * (tx_2 - tx_1) * (ty_2 - ty_1)) + math.sin(angle) * ((ty_2 - ty_1) ** 2 - (tx_2 - tx_1) ** 2),
    #      - math.sin(angle) * (2 * (tx_2 - tx_1) * (ty_2 - ty_1)) + math.cos(angle) * ((ty_2 - ty_1) ** 2 - (tx_2 - tx_1) ** 2)]
    # ]
    # matrix_scalar = 1 / ((tx_2 - tx_1)**2 + (ty_2 - ty_1)**2)
    # x = matrix_scalar * ((inp[0]-x1) * mul[0][0] + (inp[1]-y1) * mul[0][1]) + tx_1
    # y = matrix_scalar * ((inp[0]-x1) * mul[1][0] + (inp[1]-y1) * mul[1][1]) + ty_1

    mul = [[-1, 0], [0, 1]]
    x = ((inp[0]-x1) * mul[0][0] + (inp[1]-y1) * mul[0][1]) + tx_1
    y = ((inp[0]-x1) * mul[1][0] + (inp[1]-y1) * mul[1][1]) + ty_1
    return (x,y)

print("1",compute((x1, y1)))
print("2",compute((x2, y2)))
print("3",compute((x3, y3)))
print("2026",compute(((x2026, y2026))))

import sys

inp = [x[:-1] for x in sys.stdin]
m = [[] for _ in range(len(inp))]

for x, l in enumerate(inp):
    for y, v in enumerate(l):
        if v == "#":
            m[x].append(y)
        print(v,end="")
    print()

print(m)



s = []
for x, l in enumerate(m):
    for i, y0 in enumerate(l):
        for y1 in l[i+1:]:
            if x+(y1-y0) < len(m):
                if y0 in m[x+(y1-y0)] and y1 in m[x+(y1-y0)]:
                    s.append(((x,x+(y1-y0)),(y0,y1)))
part1 = len(s)
print(part1)

def translate_rotate_translate(x,y,cx,cy):
    # 0 -1
    # 1 0

    # Translate
    tx = (x - cx)
    ty = (y - cy)

    # Rotate
    rx = 0 * tx + -1 * ty
    ry = 1 * tx +  0 * ty

    # Translate back
    return (int(rx + cx), int(ry + cy))

r = []
for x0, l0 in enumerate(m):
    for i, y0 in enumerate(l0):
        for x1, l1 in list(enumerate(m))[x0+1:]:
            for i, y1 in enumerate(l1):
                # x0, y0, x1, y1
                x_center = min(x0,x1)+(max(x0,x1)-min(x0,x1))/2
                y_center = min(y0,y1)+(max(y0,y1)-min(y0,y1))/2

                # 0 -1
                # 1 0

                (x2,y2) = translate_rotate_translate(x0, y0, x_center, y_center)
                (x3,y3) = translate_rotate_translate(x1, y1, x_center, y_center)

                if (0 <= x2 < len(m) and y2 in m[x2]) and (0 <= x3 < len(m) and y3 in m[x3]):
                    # Is a square
                    if (y2-y0 == y1-y3) and (x2-x0 == x1-x3):
                        r.append(tuple(sorted([(x0,y0),(x1,y1),(x2,y2),(x3,y3)])))

#                 print(x0, y0, x1, y1)
#                 print()

# print()
# for t in sorted(set(r)):
#     print(t)

print(len(set(r)))

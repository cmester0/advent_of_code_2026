import sys

m = [list(x[:-1]) for x in sys.stdin]

height = len(m)
width = len(m[0])

def step():
    change = False
    for y in range(height):
        for x in range(width):
            if m[y][x] == ".":
                top_blocked = y - 1 < 0 or not m[y-1][x] in [".", "F", "7", "|"]
                left_blocked = x - 1 < 0 or not m[y][x-1] in [".", "F", "L", "-"]
                down_blocked = y + 1 >= height or not m[y+1][x] in [".", "L", "J", "|"]
                right_blocked = x + 1 >= width or not m[y][x+1] in [".", "J", "7", "-"]

                if (top_blocked + left_blocked + down_blocked + right_blocked) == 2:
                    change = True
                    if top_blocked:
                        if left_blocked:
                            # right
                            # down
                            m[y][x] = "F"
                        elif down_blocked:
                            # right
                            # left
                            m[y][x] = "-"
                        elif right_blocked:
                            # left
                            # down
                            m[y][x] = "7"
                    elif left_blocked:
                        if down_blocked:
                            # top
                            # right
                            m[y][x] = "L"
                        elif right_blocked:
                            # top
                            # down
                            m[y][x] = "|"
                    else:
                        # top
                        # left
                        m[y][x] = "J"

                top_connected = y - 1 >= 0 and m[y-1][x] in ["F", "7", "|"]
                left_connected = x - 1 >= 0 and m[y][x-1] in ["F", "L", "-"]
                down_connected = y + 1 < height and m[y+1][x] in ["L", "J", "|"]
                right_connected = x + 1 < width and m[y][x+1] in ["J", "7", "-"]

                if (top_connected + left_connected + down_connected + right_connected) == 2:
                    change = True
                    if top_connected:
                        if left_connected:
                            # top
                            # left
                            m[y][x] = "J"
                        elif down_connected:
                            # top
                            # down
                            m[y][x] = "|"
                        elif right_connected:
                            # top
                            # right
                            m[y][x] = "L"
                    elif left_connected:
                        if down_connected:
                            # left
                            # down
                            m[y][x] = "7"
                        elif right_connected:
                            # right
                            # left
                            m[y][x] = "-"
                    else:
                        # right
                        # down
                        m[y][x] = "F"

    return change

def printM():
    print("="*width)
    for y in range(height):
        for x in range(width):
            if m[y][x] == ".":
                print(" ", end="")
            else:
                print(m[y][x], end="")
        print()
    print("="*width)
    print()

def compute():
    res = 0
    for y in range(height):
        for x in range(width):
            res += {".":0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}[m[y][x]] * (1 + y + 1000 * x)
    return res

            # exit()

printM()
while step():
    pass

printM()

print(compute())

def step2():
    change = False
    for y in range(height):
        for x in range(width):
            if m[y][x] == ".":
                # top_blocked = y - 1 < 0 or not m[y-1][x] in [".", "F", "7", "|"]
                # left_blocked = x - 1 < 0 or not m[y][x-1] in [".", "F", "L", "-"]
                # down_blocked = y + 1 >= height or not m[y+1][x] in [".", "L", "J", "|"]
                # right_blocked = x + 1 >= width or not m[y][x+1] in [".", "J", "7", "-"]

                top_blocked = y - 1 < 0 or m[y-1][x] in ["-", "J", "L"]
                left_blocked = x - 1 < 0 or not m[y][x-1] in ["|", "J", "7"]
                down_blocked = y + 1 >= height or not m[y+1][x] in ["-", "F", "7"]
                right_blocked = x + 1 >= width or not m[y][x+1] in ["|", "F", "L"]

                top_connected = y - 1 >= 0 and m[y-1][x] in ["F", "7", "|"]
                left_connected = x - 1 >= 0 and m[y][x-1] in ["F", "L", "-"]
                down_connected = y + 1 < height and m[y+1][x] in ["L", "J", "|"]
                right_connected = x + 1 < width and m[y][x+1] in ["J", "7", "-"]

                # print("ELSE?")
                if right_connected:
                    m[y][x] = "<"
                    change = True

                    # if left_connected or top_connected or down_connected:
                    #     print()
                    #     print("!!!")
                    #     print("!!!")
                    #     print("!!!")
                    #     print()

                elif left_connected:
                    m[y][x] = ">"
                    change = True

                    # if top_connected or down_connected:
                    #     print()
                    #     print("!!!")
                    #     print("!!!")
                    #     print("!!!")
                    #     print()

                elif top_connected:
                    m[y][x] = "v"
                    change = True

                    # if down_connected:
                    #     print()
                    #     print("!!!")
                    #     print("!!!")
                    #     print("!!!")
                    #     print()

                elif down_connected:
                    m[y][x] = "^"
                    change = True

while step2():
    pass
# printM()

cc = [[-1 for _ in range(width)] for _ in range(height)]
icons = "0123456789abcdefghijklmnopqrstuvxyz"
def printCC():
    print("="*width)
    for y in range(height):
        for x in range(width):
            if cc[y][x] == -1:
                print(" ", end="")
            else:
                print(icons[cc[y][x] % len(icons)], end="")
        print()
    print("="*width)
    print()


def connect(ox, oy, cx, cy, indx):
    cc[oy][ox] = indx

    i = 0
    while not m[cy][cx] in ["^", "<", ">", "v"]:
        cc[cy][cx] = indx

        tx, ty = cx, cy

        if m[cy][cx] == "|":
            cy += cy-oy
        elif m[cy][cx] == "-":
            cx += cx-ox
        elif m[cy][cx] == "L":
            if cy>oy:
                cx += 1
            else:
                cy -= 1
        elif m[cy][cx] == "F":
            if cy<oy:
                cx += 1
            else:
                cy += 1
        elif m[cy][cx] == "7":
            if cy<oy:
                cx -= 1
            else:
                cy += 1
        elif m[cy][cx] == "J":
            if cy>oy:
                cx -= 1
            else:
                cy -= 1

        ox,oy = tx,ty

    cc[cy][cx] = indx
    return (ox, oy), (cx, cy)


# {".":0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}[m[y][x]] * (1 + y + 1000 * x)

visited = set()
connections = {}
connections_end = {}
indx = 0
for y in range(height):
    for x in range(width):
        if (y,x) in visited:
            continue

        if m[y][x] == "^":
            nx, ny = x,y+1
        elif m[y][x] == "<":
            nx, ny = x+1,y
        elif m[y][x] == ">":
            nx, ny = x-1,y
        elif m[y][x] == "v":
            nx, ny = x,y-1
        else:
            continue

        if m[y][x] in ["^", "<", ">", "v"]:
            (rox, roy), (rcx, rcy) = connect(x,y,nx,ny,indx)

            connections[(x,y)] = (rcx, rcy)
            connections[(rcx,rcy)] = (x, y)

            connections_end[(x,y)] = (nx, ny)
            connections_end[(rcx,rcy)] = (rox, roy)

            visited.add((y, x))
            indx += 1

# printCC()
# print("MAX: ", indx)

edges = {}
for x, y in connections:
    visited = set()
    stk = []
    while len(stk) > 0:
        cx, cy = stk.pop()
        if (cx, cy) in visited:
            continue

        visited.add((cx, cy))
        # print(cx,cy)

def get_look():
    look = [["." for _ in range(width)] for _ in range(height)]

    # print("="*width)
    for y in range(height):
        for x in range(width):
            if m[y][x] == "#":
                look[y][x] = "#"
                # print("#",end="")
            elif (x,y) in connections:
                look[y][x] = cc[y][x] # icons[cc[y][x] % len(icons)]
                # print(icons[cc[y][x] % len(icons)],end="")
                # print("o",end="")
            elif cc[y][x] != -1:
                look[y][x] = "#"
    #             print("#",end="")
    #         else:
    #             print(" ",end="")
    #     print()
    # print("="*width)

    return look


look = get_look()

def assign(px,py,x1,y1,x2,y2):
    up = (0,-1) in [(px-x1, py-y1), (x2-x1,y2-y1)]
    left = (-1,0) in [(px-x1, py-y1), (x2-x1,y2-y1)]
    down = (0,1) in [(px-x1, py-y1), (x2-x1,y2-y1)]
    right = (1,0) in [(px-x1, py-y1), (x2-x1,y2-y1)]

    if up and left:
        m[y1][x1] = "J"
    elif up and down:
        m[y1][x1] = "|"
    elif up and right:
        m[y1][x1] = "L"
    elif left and down:
        m[y1][x1] = "7"
    elif left and right:
        m[y1][x1] = "-"
    elif down and right:
        m[y1][x1] = "F"

def combine(x1,y1,x2,y2):
    px,py = connections_end[(x1,y1)]
    assign(px,py,x1,y1,x2,y2)

    if (x2,y2) in connections:
        px,py = connections_end[(x2,y2)]
        assign(px,py,x2,y2,x1,y1)

        # delete it
        # look[connections[(x1,y1)][1]][connections[(x1,y1)][0]] = look[y1][x1]
        look[connections[(x2,y2)][1]][connections[(x2,y2)][0]] = look[y1][x1]
        look[y2][x2] = "#"

        connections[connections[(x1,y1)]] = connections[(x2, y2)]
        connections[connections[(x2,y2)]] = connections[(x1, y1)]

        del connections[(x2,y2)]
    else:
        connections_end[(x2,y2)] = (x1,y1)

        look[y2][x2] = look[y1][x1]

        connections[connections[(x1,y1)]] = (x2, y2)
        connections[(x2, y2)] = connections[(x1, y1)]

        connections_end[(x1,y1)] = (x1,y1)

    del connections[(x1,y1)]
    look[y1][x1] = "#"

def step4():
    change = False
    for y in range(height):
        for x in range(width):
            def blocked(x,y,indx):
                return not (0 <= y < height) or not (0 <= x < width) or look[y][x] == "#" or look[y][x] == indx

            # Is an indx
            if (x,y) in connections:
                top_blocked   = blocked(x, y-1, look[y][x])
                left_blocked  = blocked(x-1, y, look[y][x])
                down_blocked  = blocked(x, y+1, look[y][x])
                right_blocked = blocked(x+1, y, look[y][x])

                if (top_blocked + left_blocked + down_blocked + right_blocked) >= 3:
                    change = True

                    if top_blocked and left_blocked and right_blocked and down_blocked:
                        if y < height and look[y][x] == look[y+1][x]:
                            combine(x,y,x,y+1)
                        elif 0 <= y and look[y][x] == look[y-1][x]:
                            combine(x,y,x,y-1)
                        elif x < width and look[y][x] == look[y][x+1]:
                            combine(x,y,x+1,y)
                        elif 0 <= x and look[y][x] == look[y][x-1]:
                            combine(x,y,x-1,y)

                        # return False

                    elif not top_blocked:
                        # top open
                        combine(x,y,x,y-1)

                    elif not left_blocked:
                        # left open
                        combine(x,y,x-1,y)

                    elif not down_blocked:
                        # down open
                        combine(x,y,x,y+1)

                    elif not right_blocked:
                        # right open
                        combine(x,y,x+1,y)

                    # if top_blocked:
                    #     if left_blocked:
                    #         if down_blocked:
                    #             # right open
                    #             combine(x,y,x+1,y)
                    #         elif right_blocked:
                    #             # down open
                    #             combine(x,y,x,y+1)
                    #     else:
                    #         # left open
                    #         combine(x,y,x-1,y)
                    # else:
                    #     # top open
                    #     combine(x,y,x,y-1)

    return change

while step4():
    pass

def step5():
    change = False
    for y in range(height):
        for x in range(width):
            if m[y][x] == ".":
                    top = y - 1 >= 0 and m[y-1][x] in ["&", "."]
                    left = x - 1 >= 0 and m[y][x-1] in ["&", "."]
                    down = y + 1 < height and m[y+1][x] in ["&", "."]
                    right = x + 1 < width and m[y][x+1] in ["&", "."]

                    top_a = y - 1 >= 0 and m[y-1][x] in ["&"]
                    left_a = x - 1 >= 0 and m[y][x-1] in ["&"]
                    down_a = y + 1 < height and m[y+1][x] in ["&"]
                    right_a = x + 1 < width and m[y][x+1] in ["&"]

                    if top + left + down + right == 2:
                        if top_a:
                            combine(x,y-1,x,y)
                        elif left_a:
                            combine(x-1,y,x,y)
                        elif down_a:
                            combine(x,y+1,x,y)
                        elif right_a:
                            combine(x+1,y,x,y)
                        else:
                            continue

                        m[y][x] = "&"
                        change = True

    return change

for y in range(height):
    for x in range(width):
        if m[y][x] in "^<>v":
            m[y][x] = "."

for x, y in connections:
    if m[y][x] == ".":
        m[y][x] = "&"
    else:
        print("WII WUU", x, y)

while step5():
    pass
# printM()
while step4():
    pass
# printM()
while step5():
    pass
# printM()
while step4():
    pass
# printM()

def step6():
    for y in range(height-2):
        for x in range(width-1):
            if look[y][x] in ["#", "."]:
                continue

            if look[y][x] == look[y+2][x] and look[y][x+1] == look[y+2][x+1]:
                combine(x,y,x,y+1)
                combine(x,y+1,x+1,y+1)
                combine(x+1,y+1,x+1,y)

step6() # WHY?
while step4():
    pass

# for y in range(height):
#     for x in range(width):
#         if look[y][x] in ["#", ".", "?"]:
#             print(look[y][x], end="")
#         else:
#             print(icons[look[y][x] % len(icons)], end="")
#     print()

printM()

print(compute())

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
    printM()

print(compute())

def step2():
    change = False
    for y in range(height):
        for x in range(width):
            if m[y][x] == ".":
                top_blocked = y - 1 < 0 or not m[y-1][x] in [".", "F", "7", "|"]
                left_blocked = x - 1 < 0 or not m[y][x-1] in [".", "F", "L", "-"]
                down_blocked = y + 1 >= height or not m[y+1][x] in [".", "L", "J", "|"]
                right_blocked = x + 1 >= width or not m[y][x+1] in [".", "J", "7", "-"]

                if x - 1 >= 0 and m[y][x-1] == "L" and top_blocked:
                    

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

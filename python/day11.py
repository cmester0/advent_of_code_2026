import sys
inp = [x[:-1][len("acc = "):] for x in sys.stdin]
acc = 2026
for x in inp:
    conditioned = True
    if "if" in x:
        x,c = x.split(" if ")
        if ">" in c:
            conditioned = acc > int(c[len("acc > "):])
        else:
            conditioned = acc < int(c[len("acc < "):])

    if conditioned:
        if x[0] == "a":
            acc += int(x[len("acc + "):])
        else:
            x,_ = x.split(" - ")
            acc = int(x) - acc


    print(acc)
print(acc)


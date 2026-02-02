# 6
def f6(a, b):
    res = []
    for i in a:
        if i in b and i not in res:
            res.append(i)
    return res

# 7
def f7(t):
    s = 0
    for i in t:
        if i in "0123456789":
            s += int(i)
    return s

# 8
def f8(lst):
    res = []
    for i in lst:
        if i not in res:
            res.append(i)
    return res

# 9
def f9(w):
    c = 0
    for i in w.lower():
        if i in "aeiou":
            c += 1
    return c

# 10
def f10(d1, d2):
    for k in d2:
        d1[k] = d2[k]
    return d1

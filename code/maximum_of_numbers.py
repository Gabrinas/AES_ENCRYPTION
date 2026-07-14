# Python program to find the maximum of three numbers

def find_max(list):
    ls = [list[0]]
    q = 1
    lt = len(list)
    while q < lt:
        v1 = list[q]
        cmp = ls[-1]
        if v1 > cmp:
            mx = v1
        elif v1 < cmp:
            mx = cmp
        else:
            mx = cmp
        ls.append(mx)
        q += 1
    res = ls[-1]
    return res

print(find_max([106, 548, 40, 6, 82, 222, 9, 12]))

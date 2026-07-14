v = '0123456789ABCDEF'
ls = [v.index(i) for i in v]
print(ls)
ls = [bin(i)[2: ].zfill(4) for i in ls]
print(ls)

def reverse_bits(txt):
    q = 0
    lt = len(txt)
    lsc = []
    while q < lt:
        va = txt[q]
        lk = ''.join(['1' if i == '0' else '0' for i in va])
        lsc.append(lk)
        q += 1
    #lsc = [int(i, 2) for i in lsc]
    return lsc

print(reverse_bits(ls))

#g =  '5448B45320495399704845204D184E00'
#g = '5448495320495320544845204D414E'
g = '0123456789ABCDEFFEDCBA9876543210'

chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'

ls = [chars.index(i) for i in g]
lsb = ''.join([bin(i)[2: ].zfill(4) for i in ls])
lsn = [lsb[i: i + 8] for i in range(0, len(lsb), 8)]
lsn = [(int(i, 2)) for i in lsn]
print(lsn)

print(ord('I'))


q = 0
lt = len(lsn)
lsc = []
while q < lt:
    v = lsn[q]
    while v > 90:
        v = v % 90
    lsc.append(v)
    q += 1
print(lsc)
lsf = [chr(i) for i in lsc]
print(lsf)
print(len('BC73F4F56F8197897276D90FA479915C49C2C776DA597F7608AF695C265C12FE'))


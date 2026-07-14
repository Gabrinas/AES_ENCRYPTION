Python 3.10.1 (tags/v3.10.1:2cd268a, Dec  6 2021, 18:54:59) [MSC v.1929 32 bit (Intel)] on win32
Type "help", "copyright", "credits" or "license()" for more information.


def double_dadd(numb):
    st = str(numb)
    ft = st[0]
    vaf = int(ft) * 2
    q = 1
    ls = [vaf]
    lt = len(st) - 1
    while q < lt:
        vn = ls[-1] + 1;
        fv = vn * 2
        return fv

print(double_dadd(111010))
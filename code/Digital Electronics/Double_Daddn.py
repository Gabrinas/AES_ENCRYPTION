# Binary to decimal conversion using the Double_Dadd Method
def double_dadd(numb):
    st = str(numb)
    ft = st[0]
    vaf = int(ft) * 2
    q = 1
    ls = [vaf]
    lt = len(st) - 1
    while q < lt:
        vn = ls[-1] + int(st[q]);
        fv = vn * 2
        ls.append(fv)
        q += 1
    res = ls[-1] + int(st[-1])
    return res

print(double_dadd(11001))


#Decimal to binary conversion using the Double Dadd Method

def dec_bin_dd(numb):
    ls = []
    qt = numb // 2
    rmd = numb % 2
    ls.append(rmd)
    while qt != 1:
        vn = qt // 2
        rmd = qt % 2
        ls.append(rmd)
        qt = vn
    res = [qt] + ls[::-1]
    return res


print(dec_bin_dd(21))


# Decimal point numbers to binary numbers using Double Dadd Method

def dec_bin_dd(numb):
    st = str(numb)
    lt = len(st)
    ls = [numb]
    lsr = []
    q =  0
    while q < 8:
        val = float(ls[-1]) * 2
        vn =  str(val)[0]
        if vn == '1':
            lsr.append(1)
        else:
            lsr.append(0)
        vnn = str(val).split('.')
        vf = '0' + '.' + vnn[-1]
        if vf == "0.0" or vf == "1.0":
            res = "0" + "." + "".join(map(str, lsr))
            return res
        ls.append(vf)
        q += 1
    res = "0" + "." + "".join(map(str, lsr))
    return res

print(dec_bin_dd(0.125))




#Decimal to binary conversion using the Double Dadd Method

def dec_bin_dd(numb):
    ls = []
    qt = numb // 2
    rmd = numb % 2
    ls.append(rmd)
    while qt != 0:
        vn = qt // 2
        rmd = qt % 2
        ls.append(rmd)
        qt = vn
    res = ls[::-1]
    return res


print(dec_bin_dd(50))



#Decimal to octal conversion using the Double Dadd Method

def dec_bin_dd(numb):
    ls = []
    qt = numb // 8
    rmd = numb % 8
    ls.append(rmd)
    while qt != 0:
        vn = qt // 8
        rmd = qt % 8
        ls.append(rmd)
        qt = vn
    res = ls[::-1]
    return res


print(dec_bin_dd(25))


# Decimal point numbers to octal numbers using Double Dadd Method

def dec_bin_dd(numb):
    st = str(numb)
    lt = len(st)
    ls = [numb]
    lsr = []
    q =  0
    while q < 8:
        val = float(ls[-1]) * 8
        vn =  str(val)[0]
        if vn != '0':
            lsr.append(vn[0])
        else:
            lsr.append(0)
        vnn = str(val).split('.')
        vf = '0' + '.' + vnn[-1]
        if vf == "0.0" or vf == "1.0":
            res = "0" + "." + "".join(map(str, lsr))
            return res
        ls.append(vf)
        q += 1
    res = "0" + "." + "".join(map(str, lsr))
    return res

print(dec_bin_dd(0.6))


# Conversion from binary to octal

def bin_to_octal(numb):
    ls = [numb[i: i + 3] for i in range(0, len(numb), 3)]    
    lsr = int(''.join([str(int(i, 2)) for i in ls]))
    return lsr


print(bin_to_octal('111110111'))



# Octal to decimal conversion using the Double_Dadd Method
def double_dadd(numb):
    st = str(numb)
    ft = st[0]
    vaf = int(ft) * 8
    q = 1
    ls = [vaf]
    lt = len(st) - 1
    while q < lt:
        vn = ls[-1] + int(st[q]);
        fv = vn * 8
        ls.append(fv)
        q += 1
    res = ls[-1] + int(st[-1])
    return res

print(double_dadd(777))



















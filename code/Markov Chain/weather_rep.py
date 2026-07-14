from itertools import permutations, product

def weather_seq2(ls):
    seq = list(product(ls, ls))
    seq = list(product(seq, ls))
    seq = [list(i[0]) + [i[1]] for i in seq]

    print(seq)
    pr1 = [[0.7, 0.3], [0.4, 0.6]]          #   [healthy, fever]
    pr2 = [[0.1, 0.4, 0.5], [0.6, 0.3, 0.1]]   #[dizzy, cold, normal]
    pr3 = [0.6, 0.4] # these are approximate values, the correct values are: 0.5714285714285706, and 0.42857142857142794
    q = 0
    lt = len(seq)
    lsc = []
    lsy = []
    while q < lt:
        val = seq[q]
        vn1 = ls.index(val[0])
        v1 = pr3[vn1]
        v2 = pr2[vn1][2]
        vn2 = ls.index(val[1])
        idx  = [vn1, vn2]
        v3 = pr1[idx[0]][idx[1]]
        v4 = pr2[vn2][1]
        vn3 = ls.index(val[2])
        idx2 = [vn2, vn3]
        v5 = pr1[idx2[0]][idx2[1]]
        v6 = pr2[vn3][0]
        res = v1 * v2 * v3 * v4 * v5 * v6
        #print(v1, v2, v3, v4, v5, v6)
        #return res
        lsc.append([res, list(val)])
        lsy.append(res)
        q += 1
    rF = sorted(lsc, key = lambda x: x[0])
    #print(list(zip(seq, lsy)), len(lsy))
    print("The sequence with a maximum value of " + str(rF[-1][0]) + " is: ")
    rF = rF[-1][-1]
    print("The sum of all sequences is :" + str(sum(lsy)))
    return rF
 # for observation: normal, cold, dizzy


print(weather_seq2(["healthy", "fever"]))


print("\n")
print("---------------------------------------------------------------------------------------")



#from itertools import permutations, product

def weather_seq2(ls):
    seq = list(product(ls, ls))
    seq = list(product(seq, ls))
    seq = [list(i[0]) + [i[1]] for i in seq]

    print(seq)
    pr1 = [[0.5, 0.5], [0.3, 0.7]]  #  [rainny, sunny]
    pr2 = [[0.8, 0.2], [0.4, 0.6]]    #[sad, happy]
    pr3 = [0.375, 0.625] # these are approximate values, the correct values are: 0.5714285714285706, and 0.42857142857142794
    q = 0
    lt = len(seq)
    lsc = []
    lsy = []
    while q < lt:
        val = seq[q]
        vn1 = ls.index(val[0])
        v1 = pr3[vn1]
        v2 = pr2[vn1][0]
        vn2 = ls.index(val[1])
        idx  = [vn1, vn2]
        v3 = pr1[idx[0]][idx[1]]
        v4 = pr2[vn2][0]
        vn3 = ls.index(val[2])
        idx2 = [vn2, vn3]
        v5 = pr1[idx2[0]][idx2[1]]
        v6 = pr2[vn3][1]
        res = v1 * v2 * v3 * v4 * v5 * v6
        #return res
        #print(v1, v2, v3, v4, v5, v6)
        #return res
        lsc.append([res, list(val)])
        lsy.append(res)
        q += 1
    rF = sorted(lsc, key = lambda x: x[0])
    #print(list(zip(seq, lsy)), len(lsy))
    print("The sequence with a maximum value of " + str(rF[-1][0]) + " is: ")
    rF = rF[-1][-1]
    print("The sum of all sequences is :" + str(sum(lsy)))
    return rF, lsy, min(lsy)

# for observation: sad, sad, happy

print(weather_seq2(["rainny", "sunny"]))





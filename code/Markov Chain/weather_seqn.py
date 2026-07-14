
# Finding the weather sequence with maximum output

from itertools import permutations, product
def weather_seq(ls):
    seq = list(product(ls, ls, ls))
    #print(seq)
    pr1 = [[0.5, 0.3, 0.2], [0.4, 0.2, 0.4], [0.0, 0.3, 0.7]]
    pr2 = [[0.9, 0.1], [0.6, 0.4], [0.2, 0.8]]
    pr3 = [0.2181, 0.2727, 0.5090]
    q = 0
    lt = len(seq)
    lsc = []
    lsy = []
    while q < lt:
        val = seq[q]
        vn1 = ls.index(val[0])
        v1 = pr3[vn1]
        v2 = pr2[vn1][1]
        vn2 = ls.index(val[1])
        idx  = [vn1, vn2]
        v3 = pr1[idx[0]][idx[1]]
        v4 = pr2[vn2][1]
        vn3 = ls.index(val[2])
        idx2 = [vn2, vn3]
        v5 = pr1[idx2[0]][idx2[1]]
        v6 = pr2[vn3][0]
        res = v1 * v2 * v3 * v4 * v5 * v6
        lsc.append([res, list(val)])
        lsy.append(res)
        q += 1
    rF = sorted(lsc, key = lambda x: x[0])
    #print(list(zip(seq, lsy)), len(lsy))
    print("The sequence with a maximum value of " + str(rF[-1][0]) + " is: ")
    rF = rF[-1][-1]
    return rF, sum(lsy), max(lsy)

print(weather_seq(["Rainy", "Cloudy", "Sunny"]))
#print(weather_seq(["Rainy", "Cloudy", "Sunny"]))


print("\n")
print("--------------------------------------------------------------------")



def weather_seq2(ls):
    seq = list(product(ls, ls))
    seq = list(product(seq, ls))
    seq = [list(i[0]) + [i[1]] for i in seq]
    return seq


print(weather_seq2(["Rainy", "Sunny"]))









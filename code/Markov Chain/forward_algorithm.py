# The Forward Algorithm for computing the sum of all possible sequences for a given observation
# Note that the codes here work for 2 by 2 transition matrix irrespective of the dimension of emission matrix

from itertools import permutations, product

# For 2 by 2 transition matrix, and 2 by 2 emission matrix

def mood_seq(ls):
    md = ["sad", "sad", "happy"]
    md_un = ["sad", "happy"]
    md_needed = [md_un] * len(md_un)
    pr1 = [[0.5, 0.5], [0.3, 0.7]]  #  [rainny, sunny]
    pr2n = [[0.8, 0.2], [0.4, 0.6]]
    zpl = list(zip(md_needed, pr2n))
    zpn = [list(zip(i[1],  i[0])) for i in zpl]
    #pr2 = [["0.8" + md_un[0], "0.2" + md_un[1]], ["0.4" + md_un[0], "0.6" + md_un[1]]]    #[sad, happy]
    m = 0
    lt = len(zpn)
    lsd = []
    while m < lt:
        vq = zpn[m]
        vr = [str(i[0]) + i[1] for i in vq]
        lsd.append(vr)
        m += 1
    pr2 = lsd
    pr3 = [0.375, 0.625] 
    s1 = [ls[0]] * 3
    s2 = [ls[1]] * 3
    seq = [s1, s2]
    vr1 = pr3[0]; rd = pr2[0]
    vrn = float([i for i in rd if i.endswith(md[0])][0].rstrip(md[0]))
    vr1 = vr1 * vrn
    vr2 = pr3[1]; rd = pr2[1]
    vrn2 = float([i for i in rd if i.endswith(md[0])][0].rstrip(md[0]))
    vr2 = vr2 * vrn2
    zp = list(zip(s1, s2))
    res1 = [zp[0][0], vr1]
    res2 = [zp[0][1], vr2]
    lsc = [[res1, res2]]
    q = 1
    lt = len(md)
    lsy = []
    while q < lt:
        val = zp[q]
        cmp = lsc[-1]
        v1 = cmp[0][1]; v2 = cmp[1][1]
        # observation for R
        obs1 = md[q]
        t1 = pr1[0][0]; t2 = pr1[1][0]
        ck = val.index(val[0])
        ln = float([i for i in pr2[ck] if i.endswith(md[q])][0].rstrip(md[q]))
        pd1 = t1 * ln; pd2 = t2 * ln
        rf1 = (v1 * pd1) + (v2 * pd2)
        # observation for S
        obs1 = md[q]
        tb1 = pr1[0][1]; tb2 = pr1[1][1]
        ck2 = val.index(val[1])
        ln2 = float([i for i in pr2[ck2] if i.endswith(md[q])][0].rstrip(md[q]))
        pd1b = tb1 * ln2; pd2b = tb2 * ln2
        rfl2 = (v1 * pd1b) + (v2 * pd2b)
        rF = [[val[0], rf1], [val[1], rfl2]]
        lsc.append(rF)
        q += 1
    reS = lsc[-1]
    reS1 = reS[0][1]; reS2 = reS[1][1]
    ref = reS1 + reS2
    print("Using the Forward Algorithm, the sum of all possible sequences for the observations " + " ".join(md) + " is: ")
    return ref
        
# for observation: sad, sad, happy

print(mood_seq(["rainny", "sunny"]))


print("\n")
print("---------------------------------------------------------------------------------------")


# For 2 by 2 transition matrix, and 2 by 3 emission matrix

def mood_seq(ls):
    md = ["normal", "cold", "dizzy"]
    md_un = ["dizzy", "cold", "normal"]
    md_needed = [md_un] * len(md_un)
    pr1 = [[0.7, 0.3], [0.4, 0.6]]  #  [healthy, fever]
    pr2n = [[0.1, 0.4, 0.5], [0.6, 0.3, 0.1]]
    zpl = list(zip(md_needed, pr2n))
    zpn = [list(zip(i[1],  i[0])) for i in zpl]
    #pr2 = [["0.8" + md_un[0], "0.2" + md_un[1]], ["0.4" + md_un[0], "0.6" + md_un[1]]]    #[sad, happy]
    m = 0
    lt = len(zpn)
    lsd = []
    while m < lt:
        vq = zpn[m]
        vr = [str(i[0]) + i[1] for i in vq]
        lsd.append(vr)
        m += 1
    pr2 = lsd
    pr3 = [0.6, 0.4] # these are approximate values, the correct values are: 0.5714285714285706, and 0.42857142857142794
    s1 = [ls[0]] * 3
    s2 = [ls[1]] * 3
    seq = [s1, s2]
    vr1 = pr3[0]; rd = pr2[0]
    vrn = float([i for i in rd if i.endswith(md[0])][0].rstrip(md[0]))
    vr1 = vr1 * vrn
    vr2 = pr3[1]; rd = pr2[1]
    vrn2 = float([i for i in rd if i.endswith(md[0])][0].rstrip(md[0]))
    vr2 = vr2 * vrn2
    zp = list(zip(s1, s2))
    res1 = [zp[0][0], vr1]
    res2 = [zp[0][1], vr2]
    lsc = [[res1, res2]]
    q = 1
    lt = len(md)
    lsy = []
    while q < lt:
        val = zp[q]
        cmp = lsc[-1]
        v1 = cmp[0][1]; v2 = cmp[1][1]
        # observation for R
        obs1 = md[q]
        t1 = pr1[0][0]; t2 = pr1[1][0]
        ck = val.index(val[0])
        ln = float([i for i in pr2[ck] if i.endswith(md[q])][0].rstrip(md[q]))
        pd1 = t1 * ln; pd2 = t2 * ln
        rf1 = (v1 * pd1) + (v2 * pd2)
        # observation for S
        obs1 = md[q]
        tb1 = pr1[0][1]; tb2 = pr1[1][1]
        ck2 = val.index(val[1])
        ln2 = float([i for i in pr2[ck2] if i.endswith(md[q])][0].rstrip(md[q]))
        pd1b = tb1 * ln2; pd2b = tb2 * ln2
        rfl2 = (v1 * pd1b) + (v2 * pd2b)

        rF = [[val[0], rf1], [val[1], rfl2]]
        lsc.append(rF)
        q += 1
    reS = lsc[-1]
    reS1 = reS[0][1]; reS2 = reS[1][1]
    ref = reS1 + reS2
    print("Using the Forward Algorithm, the sum of all possible sequences for the observations " + " ".join(md) + " is: ")
    return ref
        
# for observation: sad, sad, happy

print(mood_seq(["healthy", "fever"]))




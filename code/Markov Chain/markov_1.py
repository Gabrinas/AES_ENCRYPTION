# Markov Chain to find the probabilities of Hamburger (H), Pizza (P), and Hotdog (HD)   
# Given the conditional probability of each as a transition matrix called
# mat (input) to the algorithm.

# For 3 states
def markov(mat):
    pa = [0, 0, 1]
    q = 1
    lsc = [pa]
    while q:
        val = lsc[-1]
        h = 0
        lst = []
        lt = 3
        while h < lt:
            v1 = mat[0][h]; v2 = mat[1][h]; v3 = mat[2][h]
            pa1 = val[0]; pa2 = val[1]; pa3 = val[2]
            res1 = (v1 * pa1) + (v2 * pa2) + (v3 * pa3)
            lst.append(res1)
            h += 1
        if lst == val:
            print("The probability of H, P, and HD are respectively:")
            return lst, q
        lsc.append(lst)
        q += 1
    #return lsc

#print(markov([[0.2, 0.6, 0.2], [0.3, 0, 0.7], [0.5, 0, 0.5]]))
print(markov([[0.5, 0.3, 0.2], [0.4, 0.2, 0.4], [0.0, 0.3, 0.7]]))
#print(markov([[0.6, 0.3, 0.1], [0.2, 0.3, 0.5], [0.4, 0.1, 0.5]]))


# For 2 states

def markov(mat):
    pa = [0, 1]
    q = 1
    lsc = [pa]
    while q:
        val = lsc[-1]
        h = 0
        lst = []
        lt = 2
        while h < lt:
            v1 = mat[0][h]; v2 = mat[1][h];
            pa1 = val[0]; pa2 = val[1];
            res1 = (v1 * pa1) + (v2 * pa2)
            lst.append(res1)
            h += 1
        if lst == val:
            print("The probability of Raining, and Sunny, are respectively:")
            return lst, q
        lsc.append(lst)
        q += 1
    #return lsc

print(markov([[0.5, 0.5], [0.3, 0.7]]))
#print(markov([[0.7, 0.3], [0.4, 0.6]]))
#print(markov([[0.4, 0.6], [0.2, 0.8]]))


print("#-------------------------------------------------------------------------")

print("Next Program: ")
print("\n")

# To find the probability of state i given state j after n step is obtained
# by finding A ** n where A is the Transition Matrix, n is the step.


def probij(mat, steps):
    f =  0
    lf = steps
    lr = [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]]
    while f < steps:
        vw = lr[-1]
        lt = len(mat)
        lsc = []
        q = 0
        while q < lt:
            val = mat[q]
            #print(val)
            vn = vw
            lsn = []
            m = 0
            lh = len(mat)
            while m < lh:
                v1 = [vw[i][m] for i in range(len(mat))]
                #v1 = [vw[0][m], vw[1][m], vw[2][m]]
                s1 = [val[i] for i in range(len(mat))]
                #s1 = [val[0], val[1], val[2]]
                rs = list(zip(v1, s1))
                rs = sum([i[0] * i[1] for i in rs])
                lsn.append(rs)
                m += 1
            lsc.append(lsn)
            q += 1
        #if lsc[0] == lsc[1] and lsc[0] == lsc[2]:
            #return lsc
        lr.append(lsc)
        f += 1
    return lr
        #return val

# Notice in the program that as the number of steps approaches infinity, the three sublists
# inside each list are thesame. e.g. at n = 50, lr = [[0.44444444444444464, 0.33333333333333337, 0.22222222222222232],
#                                                     [0.44444444444444464, 0.33333333333333337, 0.22222222222222227],
#                                                     [0.44444444444444453, 0.33333333333333337, 0.22222222222222232]]]

print(probij([[0.5, 0.2, 0.3], [0.6, 0.2, 0.2], [0.1, 0.8, 0.1]], 3))
#print(probij([[0.5, 0.5], [0.2, 0.8]], 100))
#print(probij([[0.5, 0.3, 0.2], [0.4, 0.2, 0.4], [0.0, 0.3, 0.7]], 3))






















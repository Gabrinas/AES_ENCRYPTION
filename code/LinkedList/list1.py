class daynames:
    def __init__(self, value = None):
        self.value = value
        self.next = None

e1 = daynames("Mon")
e2 = daynames("Tue")
e3 = daynames("Wed")
#e4 = daynames("Thu")

e1.next = e3
e3.next = e2
e2.next = e3

print(e1.next.value)
print(e2.next.value)
print(e3.next.value)


vg = e1
ls = [vg.value]
l = 3
q = 0
while q < l:
    print(vg.value)
    vg = vg.next
    ls.append(vg.value)
    q += 1
print(vg)
print(ls)

print(e3.next.value)





class daynames:
    def __init__(self, value = None):
        self.value = value
        self.next = None

e1 = daynames("Mon")
e2 = daynames("Wed")
e3 = daynames("Tue")
e4 = daynames("Thu")

e1.next = e3
e3.next = e2
e2.next = e4
e4.next = e1

print(e1.next.value)

vg = e1
q = 0
lt = 4
ls = [e1.value]
while q < lt:
    vg = vg.next
    ls.append(vg.value)
    q += 1
print(ls)

print("\n")
print("=================================================================")

class Node:
    def __init__(self, value = None):
        self.value = value
        self.next = None

class sLinkedList:
    def __init(self):
        self.head = None

lst = sLinkedList()
lst.head = Node("Mon")
e2 = Node("Tue")
e3 = Node("Wed")
e2.next = e3
lst.head.next = e2

print(e2.value)
print(e2.next.value)
print(lst.head.value)
print(lst.head.next.value)




print("\n")
print("=================================================================")

class Node:
    def __init__(self, value = None):
        self.value = value
        self.next = None

class sLinkedList:
    def __init(self):
        self.head = None

    def lstprint(self):
        printvl = self.head
        print(printvl)
        ls = [printvl.value]
        q = 0
        while q < 2:
            print(printvl.value)
            printvl = printvl.next
            ls.append(printvl.value)
            q += 1
        print(ls)

lst = sLinkedList()
lst.head = Node("Mon")
e2 = Node("Tue")
e3 = Node("Wed")
e2.next = e3
lst.head.next = e2

"""
print(e2.value)
print(e2.next.value)
print(lst.head.value)
print(lst.head.next.value)
"""
lst.lstprint()





print("\n")
print("=================================================================")

class Node:
    def __init__(self, value = None):
        self.value = value
        self.next = None

class sLinkedList:
    def __init(self):
        self.head = None

    def lstprint(self):
        printvl = self.head
        print(printvl)
        ls = [printvl.value]
        q = 0
        #while printvl is not None:
        while q < 3:
            print(printvl.value)
            printvl = printvl.next
            ls.append(printvl.value)
            q += 1
        print(ls)

    def atbegin(self, newdata):
        self.newdata = newdata
        newdt = Node(self.newdata)

        newdt.next = self.head
        self.head = newdt

lst = sLinkedList()
lst.head = Node("Mon")
e2 = Node("Tue")
e3 = Node("Wed")
e2.next = e3
lst.head.next = e2

"""
print(e2.value)
print(e2.next.value)
print(lst.head.value)
print(lst.head.next.value)
"""
lst.atbegin("Sun")
lst.lstprint()





















































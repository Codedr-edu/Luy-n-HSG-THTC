finp = open("THUTHACH.INP",'r')
fout = open("THUTHACH.OUT",'w')
n = int(finp.readline())
for i in range(n):
    a = [int(i) for i in finp.readline().split()]
    b = []
    c = 0
    c1 = 1
    k = True
    while k:
        if a[1]%c1 != 0 or a[2]%c1!=0:
            b.append(c1)
            if len(b) >= a[0]:
                
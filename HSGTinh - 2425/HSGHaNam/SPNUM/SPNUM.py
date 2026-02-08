import math
finp = open("SPNUM.INP", 'r')
fout = open("SPNUM.OUT", 'w')
a = [int(i) for i in finp.readline().split()]
start = a[0]
stop = a[1]
snt = [0]*((10**7)+1)
snt[0] = 1
snt[1] = 1
for i in range(2, (10**7)+1):
    if snt[i] == 0:
        for j in range(i*2, (10**7)+1, i):
            snt[j] = 1
c = 0
for i in range(start, stop+1):
    d = math.sqrt(i)
    if d == int(d):
        if snt[int(d)] == 0:
            c += 1
print(c)

import math
finp = open("CAU1.INP", 'r')
fout = open("CAU1.OUT", 'w')
c = 2
a = [int(i) for i in finp.readline().split()]
b = int(math.sqrt(a[0]))
for i in range(1, b+1):
    if i % a[1] == 0 and i % a[2] == 0:
        c += 1
fout.write(str(c))
fout.close()

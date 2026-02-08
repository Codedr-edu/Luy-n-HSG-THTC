finp = open("QPALIN.INP", 'r')
fout = open("QPALIN.OUT", 'w')
a = [int(i) for i in finp.readline().split()]
s = finp.readline()
c = []
for i in range(a[1]):
    b = [int(j) for j in finp.readline().split()]
    st = b[0]-1
    sp = b[1]
    d = s[st:sp]
    if d == d[::-1]:
        c.append(1)
    else:
        c.append(0)
for i in c:
    fout.write(str(i)+"\n")
fout.close()
finp.close()

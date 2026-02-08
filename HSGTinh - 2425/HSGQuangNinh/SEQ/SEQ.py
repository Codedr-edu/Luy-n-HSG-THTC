finp = open("SEQ.INP", 'r')
fout = open("SEQ.OUT", 'w')
n = [int(i) for i in finp.readline().split()]
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]
a1 = [a[0]]
d = {}
for i in b:
    if i not in d:
        d.update({i: -1})
for i in range(1, n[0]):
    a1.append(a1[i-1]+a[i])
for i in a1:
    if i in d:
        d[i] = a1.index(i)+1
r = []
for i in b:
    r.append(d[i])
rs = ""
for i in r:
    rs += str(i)+" "
fout.write(rs)
fout.close()

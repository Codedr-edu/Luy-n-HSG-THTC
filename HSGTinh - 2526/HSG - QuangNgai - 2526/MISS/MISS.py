finp = open("MISS.INP",'r')
fout = open("MISS.OUT",'w')

n,q = map(int,finp.readline().split())
a = [int(i) for i in finp.readline().split()]
t = []
for i in range(q):
    t.append(int(finp.readline()))
b = []
for i in range(a[0],a[-1]):
    if i not in a:
        b.append(i)
lb = b[-1]
r = []
for i in t:
    if i <= lb:
        r.append(b[i-1])
    else:
        r.append(i+n)
#print(r)


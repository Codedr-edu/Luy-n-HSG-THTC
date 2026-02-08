finp = open("BAI3.INP",'r')
fout = open("BAI3.OUT",'w')

n = int(finp.readline())
co = []
for i in range(n):
    b = [int(j) for j in finp.readline().split()]
    co.append(b)
t = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
r = []

for i in range(t):
    co_count = 0
    for j in range(n):
        if a[i] >= co[j][0] and a[i] <= co[j][1]:
            co_count += 1
    r.append(co_count)

for i in r:
    fout.write(str(i)+"\n")
fout.close()
finp.close()

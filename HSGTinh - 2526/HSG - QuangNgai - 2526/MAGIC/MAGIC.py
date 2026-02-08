finp = open("MAGIC.INP",'r')
fout = open("MAGIC.OUT",'w')

n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]
t = int(finp.readline())
q = []
for i in range(t):
    z = [int(j) for j in finp.readline().split()]
    q.append(z)
r = []
for i in range(t):
    """
    if q[i][0] == q[i][1]:
        for j in a[:q[i][0]]:
            if j not in a:
                check = False
                break
    """
    s = b[:q[i][1]]
    s1 = a[:q[i][0]]
    check = True
    for j in s:
        if j not in s1:
            check = False
            break
    for j in s1:
        if j not in s:
            check = False
            break
    if check == False:
        r.append("NO")
    else:
        r.append("YES")
print(r)
for i in r:
    fout.write(i+"\n")
fout.close()
finp.close()

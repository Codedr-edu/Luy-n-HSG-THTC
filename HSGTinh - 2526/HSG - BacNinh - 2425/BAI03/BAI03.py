finp = open("BAI03.INP",'r')
fout = open("BAI03.OUT",'w')

n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]

r = []
for i in range(n):
    if a[i] + b[i] < n:
        check = False
        for j in range(i,n,b[i]):
            if a[i] < a[j]:
                check = True
                break
        if check:
            r.append(a[j])
           # print(a[i],a[j])
        else:
            r.append(-1)
            #print(-1)
    else:
        r.append(-1)
        #print(-1)

for i in r:
    fout.write(str(i)+" ")
fout.close()
finp.close()

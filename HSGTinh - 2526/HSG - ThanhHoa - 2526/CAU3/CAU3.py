import math

finp = open("CAU3.INP",'r')
fout = open("CAU3.OUT",'w')

n,m=map(int,finp.readline().split())
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]
cnt = 0
b_value = [0]*(10**6)
for i in b:
    b_value[i] += 1

snt = [0]*(10*6+1)
snt[0] = snt[1] = 1
for i in range(2,10**6+1):
    if snt[i] == 0:
        for j in range(i*i,10**6+1,i):
            snt[j] = 1

c1 = True
for i in a:
    if snt[i] == 1:
        c1=False
        break
if c1:
    for i in b:
        if snt[i]==1:
            c1=False
            break

if c1==False:
    for i in range(n):
        check = True
        for j in range(m):
            if math.gcd(a[i],b[j]) != 1:
                check = False
        if check:
          cnt += 1
else:
    for i in range(n):
        if b_value[a[i]] == 0:
            cnt += 1
fout.write(str(cnt))
fout.close()
finp.close()

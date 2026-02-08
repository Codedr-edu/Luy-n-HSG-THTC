finp = open("CAU1.INP",'r')
fout = open("CAU1.OUT",'w')

l,r = map(int,finp.readline().split())

snt = [0]*(10**6)
snt[0] = snt[1] = 1
for i in range(2,10**6):
    if snt[i] == 0:
        for j in range(i*i,10**6,i):
            snt[j] = 1
cnt = 0
"""            
for i in range(r,l-1,-1):
    for j in range(i-1,l-1,-1):
        a = int((i**2) - (j**2))
        if snt[a] == 0:
            cnt += 1
"""
for i in range(l,r):
    if snt[(2*i)+1]  == 0:
        cnt += 1
fout.write(str(cnt))
fout.close()
finp.close()

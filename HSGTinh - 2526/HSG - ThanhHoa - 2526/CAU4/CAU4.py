finp = open("CAU4.INP",'r')
fout = open("CAU4.OUT",'w')

n,m=map(int,finp.readline().split())
s=finp.readline()
res = -1

for i in range(n//m,0,-1):
    cf = True
    for j in range(n-i):
        s1 = s[j:j+i]
        print(s1)
        if s.count(s1) >= m:
            res = i
            cf = False
            break
    if cf==False:
        break
print(res)
fout.write(str(res))
fout.close()
finp.close()

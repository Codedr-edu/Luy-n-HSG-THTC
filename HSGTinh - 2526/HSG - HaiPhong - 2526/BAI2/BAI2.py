finp = open("BAI2.INP",'r')
fout = open("BAI2.OUT",'w')

n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
cnt = 0

snt = [0]*(10**6+1)
snt[0] = snt[1] = 1
for i in range(2,10**6+1):
    if snt[i] == 0:
        for j in range(i*i,10**6+1,i):
            snt[j] = 1

def tong_chu_so(num):
    str_num = str(num)
    s_num = 0
    for z in str_num:
        s_num += int(z)
    return s_num

for i in range(n):
    #print(i)
    ##print(tong_chu_so(i))
    if snt[a[i]] == 0 and snt[tong_chu_so(a[i])] == 0:
        cnt += 1

fout.write(str(cnt))
fout.close()
finp.close()

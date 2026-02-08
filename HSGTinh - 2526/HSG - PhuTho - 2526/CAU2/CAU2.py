finp = open("CAU2.INP",'r')
fout = open("CAU2.OUT",'w')

l,r,k = map(int, finp.readline().split())
snt = [0]*(10**7+1)
snt[0] = snt[1] = 1
for i in range(2,10**7+1):
    if snt[i] == 0:
        for j in range(i*i,10**7+1,i):
            snt[j] = 1

def tong_chu_so(num):
    s_num = str(num)
    sr_num = 0
    for z in s_num:
        sr_num += int(z)
    return sr_num

cnt = 0
for i in range(l,r+1):
    if snt[i] == 0:
        no = tong_chu_so(i)
        if no % k == 0:
            cnt += 1
fout.write(str(cnt))
fout.close()
finp.close()

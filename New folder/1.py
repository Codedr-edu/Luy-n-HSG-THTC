# MOD = 998244353
from collections import defaultdict

finp = open("LCM.INP", 'r')
fout = open("LCM.OUT", 'w')

n = [int(i) for i in finp.readline().split()]

snt = [True]*10**6
snt_list = []
snt[0] = snt[1] = False
for i in range(2, 10**6):
    if snt[i]:
        snt_list.append(i)
        for j in range(i*i, 10**6, i):
            snt[j] = False

e = defaultdict(int)


def thua_snt(x, prime_list=snt_list, e=e):
    temp = x
    d = defaultdict(int)
    s = 1
    for p in snt_list:
        if p*p > temp:
            break
        if temp % p == 0:
            cnt = 0
            while temp % p == 0:
                cnt += 1
                temp //= p
            d[p] = cnt
    if temp > 1:
        d[temp] += 1
    for p in d:
        e[p] += d[p]


for i in range(n[0], n[1]+1):
    thua_snt(i, prime_list=snt_list, e=e)

s = 1
for i in e:
    # print(e[i])
    s *= 2*e[i]+1
    # print(2*e[i]+1)
    # s += 2(e[i]+1)
# print(s)

fout.write(str(s))
fout.close()
finp.close()

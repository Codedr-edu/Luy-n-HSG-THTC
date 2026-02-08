finp = open("BAI1.INP", 'r')
fout = open("BAI1.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
mx = max(a)
fibo = [1, 2]
# fibo_dict = {1: 1, 2: 2}
if mx > 2:
    for i in range(2, mx+1):
        fibo.append(fibo[i-1]+fibo[i-2])
        # fibo_dict.update({fibo[i]: 1})
b = [a[0]]
r = 0
for i in range(1, n):
    b.append(b[i-1]+a[i])
# print(b)
for i in range(n):
    for j in range(i+1, n):
        c = b[j] - b[i]
        # print(c)
        # print(b[i], b[j], i, j)
        if c in fibo:
            r = max(r, j-i)
fout.write(str(r))
fout.close()
finp.close()

'''
r = 0
for i in range(n):
    for j in range(i+1, n):
        c = sum(a[i:j])
        if a.index(c):
            r = len(c)
            break

fout.write(str(r))
fout.close()
finp.close()
'''

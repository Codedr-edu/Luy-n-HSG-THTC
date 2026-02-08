finp = open("BTS.INP", 'r')
fout = open("BTS.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
c = 0
for i in range(n-1):
    temp = [0]
    # print(i)
    for j in range(i+1, n-1):
        if a[j] > temp[-1]:
            temp.append(a[j])
    # print(temp)
    c += len(temp)-1
# print(c)
fout.write(str(c))
fout.close()

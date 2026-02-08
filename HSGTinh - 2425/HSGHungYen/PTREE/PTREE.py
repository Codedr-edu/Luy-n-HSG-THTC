finp = open("PTREE.INP", 'r')
fout = open("PTREE.OUT", 'w')
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]
c = 0
for i in range(a[0]):
    for j in range(i+1, a[0]):
        if abs(b[i]-b[j]) <= a[1]:
            c += 1
fout.write(str(c))
fout.close()

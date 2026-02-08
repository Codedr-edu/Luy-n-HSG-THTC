finp = open("HOPQUA.INP", 'r')
fout = open("HOPQUA.OUT", 'w')
n = [int(i) for i in finp.readline().split()]
c = [int(i) for i in finp.readline().split()]
b = sum([int(i) for i in finp.readline().split()])
r = 10**10
c.sort()
for i in range(n[0]-1, 0, -1):
    if c[i] + c[0] >= b:
        r = min(r, c[i] + c[0])
fout.write(str(r))

finp = open("EMOTOR.INP", 'r')
fout = open("EMOTOR.OUT", 'w')
t = int(finp.readline())
for _ in range(t):
    n, m, q = [int(i) for i in finp.readline().split()]
    a = []
    for i in range(n):
        b = [int(j) for j in finp.readline().split()]
        a.append(b)
    x, f = [int(i) for i in finp.readline().split()]
    x -= 1
    s = 0

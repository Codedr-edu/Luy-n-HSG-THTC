finp = open("DANCE.INP", 'r')
fout = open("DANCE.OUT", 'w')
t = int(finp.readline())

r = []

for _ in range(t):
    n = int(finp.readline())
    a = [int(i) for i in finp.readline().split()]
    b = [int(i) for i in finp.readline().split()]
    step = 0
    point = 0
    for i in range(n):
        if step + a[i] >= 0:
            step += a[i]
            point += b[i]
    r.append(point)
fout.write('\n'.join(map(str, r)))
fout.close()
finp.close()

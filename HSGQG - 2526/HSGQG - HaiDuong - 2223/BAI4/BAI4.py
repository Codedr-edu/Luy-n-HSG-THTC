finp = open("BAI4.INP", 'r')
fout = open("BAI4.OUT", 'w')
n = int(finp.readline())

c = 0

for x in range(n):
    for y in range(x, n):
        for z in range(y, n):
            if x < y and y < z and x < z and x + y + z == n:
                c += 1

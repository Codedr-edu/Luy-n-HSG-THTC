finp = open("BAI2.INP", 'r')
fout = open("BAI2.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = []
for i in a:
    c = bin(i)
    b.append(c[2:])
# print(b)


def hamming(x, y):
    d = len(x)
    e = len(y)
    f = d-e
    count = 0
    if abs(f) != 0:
        if d > e:
            y = y[::-1]
            y += "0"*abs(f)
            y = y[::-1]
        else:
            x = x[::-1]
            x += "0"*abs(f)
            x = x[::-1]
    # print(x, y)
    for i in range(e):
        if x[i] != y[i]:
            count += 1
    return count


r = 10**10
for i in range(n):
    for j in range(i+1, n):
        c = hamming(b[i], b[j])
        # print(c)
        r = min(r, c)
fout.write(str(r))
fout.close()
finp.close()

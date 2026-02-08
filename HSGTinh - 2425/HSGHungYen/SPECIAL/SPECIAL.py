import math


def check_uoc(n):
    a = int(math.sqrt(n))
    s = 0
    for i in range(1, a+1):
        if n % i == 0:
            s += n//i
            s += i
    return s


finp = open("SPECIAL.INP", 'r')
fout = open("SPECIAL.OUT", 'w')
a = [int(i) for i in finp.readline().split()]
c = 0
for i in range(a[0], a[1]+1):
    if check_uoc(i) > 2*i:
        c += 1
fout.write(str(c))
fout.close()

finp = open("BTVN.INP", 'r')
fout = open("BTVN.OUT", 'w')
n = int(finp.readline())
r = []


def check_giai_thua(n):
    s = 1
    for i in range(1, n+1):
        s *= i
    return s


def check_uoc(n):
    sm = []
    for i in range(1, n+1):
        if n % i == 0:
            if i not in sm:
                sm.append(i)
            elif n//i not in sm:
                sm.append(n//i)
    return sm


for i in range(n):
    a = int(finp.readline())
    r1 = check_giai_thua(a)
    r2 = check_uoc(r1)
    # print(r2)
    r.append(sum(r2))

for i in r:
    fout.write(str(i)+"\n")
fout.close()

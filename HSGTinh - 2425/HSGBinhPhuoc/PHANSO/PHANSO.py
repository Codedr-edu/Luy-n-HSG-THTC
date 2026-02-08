from fractions import Fraction as fract
finp = open("PHANSO.INP", 'r')
fout = open("PHANSO.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = [int(i) for i in finp.readline().split()]
s = 0
for i in range(n):
    c = str(a[i])+"/"+str(b[i])
    s += fract(c)
s = str(s)
s1 = [int(i) for i in s.split("/")]
# print(s1)
r = ""
if s1[0] > s1[1]:
    h = s1[0]//s1[1]
    t = s1[0] % s1[1]
    r = f"{h} {t} {s1[1]}"
else:
    r = f"{s1[0]} {s1[1]}"
fout.write(r)
fout.close()

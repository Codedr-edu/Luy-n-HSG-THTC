finp = open("CTREE.INP", 'r')
fout = open("CTREE.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = min(a)
c = a.count(b)
d = 0
if n != c:
    d = n - c
    e = f"{str(b)} {str(d)}"
else:
    e = f"{str(b)} {str(c)}"
fout.write(e)
fout.close()

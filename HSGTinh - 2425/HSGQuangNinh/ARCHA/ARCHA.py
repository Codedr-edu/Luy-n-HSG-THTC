finp = open("ARCHA.INP", 'r')
fout = open("ARCHA.OUT", 'w')
n = int(finp.readline())
a = finp.readline()
b = ""
d = ""
e = {}
for i in a:
    if i not in e:
        e.update({i: 1})
    else:
        e[i] += 1
c = len(a)
for i in range(1, c):
    if a[i] == a[i-1] and e[a[i]] % 2 != 0:
        b = a[:i-1]+""+a[i:]
        d = a[i]
if n == 1:
    b = b[::-1]
c = int(len(a)**(1/2))
fout.write(d+"\n")
fout.write(b[:c+1])
fout.close()

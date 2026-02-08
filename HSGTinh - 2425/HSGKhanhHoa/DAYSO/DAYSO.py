finp = open("DAYSO.INP", 'r')
fout = open("DAYSO.OUT", 'w')
n = int(finp.readline())
b = [int(i) for i in finp.readline().split()]
a = [b[0]]
for i in range(1, n):
    # print(a[:i])
    # print(b[i])
    c = (b[i]*(i+1))-sum(a[:i])
    a.append(c)
# a.pop(0)
r = ""
for i in a:
    r += str(i)+" "
# print(r)
fout.write(r)
fout.close()

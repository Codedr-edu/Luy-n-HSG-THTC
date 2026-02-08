finp = open("CAU1.INP",'r')
fout = open("CAU1.OUT",'w')

a = [int(i) for i in finp.readline().split()]
b = len(a)
c = sorted(a,reverse=True)
d = sorted(a)

if a == d:
    fout.write("ascending")
elif a == c:
    fout.write("descending")
else:
    fout.write("mixed")

fout.close()
finp.close()

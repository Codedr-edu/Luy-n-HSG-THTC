finp = open("BAI01.INP",'r')
fout = open("BAI01.OUT",'w')

n = finp.readline()
s = 0

for i in n:
    s += int(i)
fout.write(str(s))
fout.close()

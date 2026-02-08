finp = open("MATMA.INP",'r')
fout = open("MATMA.OUT",'w')

a,n = map(int,finp.readline().split())
r = a**n
rs = str(r)
fout.write(rs[-1])
fout.close()
finp.close()

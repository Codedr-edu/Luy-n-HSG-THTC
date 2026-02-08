finp = open("BAI1.INP",'r')
fout = open("BAI1.OUT",'w')

n = int(finp.readline())
scp_count = 0
scp_thua = 0
for i in range(1,10**7):
    sk = (i*(i+1)*(2*i+1))/6
    if sk <= n:
        scp_count += 1
        scp_thua = n - sk
    else:
        break
fout.write(str(scp_count)+"\n")
fout.write(str(int(scp_thua)))
fout.close()
        

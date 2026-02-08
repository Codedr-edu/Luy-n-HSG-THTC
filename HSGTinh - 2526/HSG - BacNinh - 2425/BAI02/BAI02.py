finp = open("BAI02.INP",'r')
fout = open("BAI02.OUT",'w')

n,m=map(int,finp.readline().split())
a = [int(i) for i in finp.readline().split()]
s = a[0]
cnt = 1
if m == 1:
    fout.write("0")
else:
    for i in range(1,n):
        if s < m:
            s += a[i]-1
            cnt += 1
        else:
            break
    if s < m:
        #print(-1)
        fout.write("-1")
    else:
        #print(cnt)
        fout.write(str(cnt))
fout.close()
finp.close()
        

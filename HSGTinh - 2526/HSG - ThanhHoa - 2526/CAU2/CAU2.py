finp = open("CAU2.INP",'r')
fout = open("CAU2.OUT",'w')

n,k = map(int,finp.readline().split())
h = [int(i) for i in finp.readline().split()]

s = 0
a = max(h)
if k == 0:
    #a = max(h)
    for i in h:
        s += (a-i)
elif k == -1:
    #a = max(h)
    st = h[0]
    for i in h:
        if i > st:
            st = a
        s += (st - i)
else:
    idx = h.index(a)
    prefix = [h[0]]
    mx = [h[0]]
    for i in range(1,n):
        prefix.append(prefix[i-1]+h[i])
        mx.append(max(mx[i-1],h[i]))
    #print(prefix)
    #print(mx)
    for i in h:
        s += (a-i)
    for i in range(1,n):
        cal = ((mx[i-1]*(i))-(prefix[i-1])) + ((a*(n-i))-(prefix[-1]-prefix[i-1]))
        #print(cal)
        s = min(s,cal)
fout.write(str(s))
fout.close()
finp.close()

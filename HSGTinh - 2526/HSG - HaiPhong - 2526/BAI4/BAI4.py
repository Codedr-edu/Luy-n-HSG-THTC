finp = open("BAI4.INP",'r')
fout = open("BAI.OUT",'w')

a = [int(i) for i in finp.readline().split()]
n, q = a[0], a[1]
s = finp.readline()[:-1]
b = [int(i) for i in finp.readline().split()]

#print(n,q,s,b)

#print(list(s))
"""
for i in b:
    if i == 0:
        min_char = s.index(min(s))
        #print(min_char)
        s = s[:min_char]+s[min_char+1:]
    else:
        max_char = s.index(max(s))
        #print(max_char)
        s = s[:max_char]+s[max_char+1:]
    ##print(s)

fout.write(s)
fout.close()
finp.close()
"""
d = {0:b.count(0),1:b.count(1)}
dt = {}
for i in s:
    if i in dt:
        dt[i] += 1
    else:
        dt[i] = 1
dt = dict(sorted(dt.items()))
for i in dt:
    while d[0] > 0:
        if d[0] >= dt[i]:
            s = s.replace(i,"")
            d[0] -= dt[i]
        else:
            s = s.replace(i,"",d[0])
            d[0] = 0
dt1 = dict(sorted(dt.items(),reverse=True))
for i in dt1:
    while d[1] > 0:
        if d[1] >= dt1[i]:
            s = s.replace(i,"")
            d[1] -= dt1[i]
        else:
            s = s.replace(i,"",d[1])
            d[1] = 0



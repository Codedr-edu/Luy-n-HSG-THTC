#from collections import defaultdict

finp = open("BAI3.INP",'r')
fout = open("BAI3.OUT",'w')

a = [int(i) for i in finp.readline().split()]
m, n, s = a[0], a[1], a[2]
d = []
for i in range(m):
    b = [int(j) for j in finp.readline().split()]
    d.append(b)
"""
mx_num = 0
status = True
for i in range(m):
    for j in range(n):
        for k in range(i,m):
            for l in range(j,n):
                if i != k or j != l:
                    if d[i][j] + d[k][l] == s:
                        mx_num = d[i][j] + d[k][l]
                        status = False
                        break
                    elif d[i][j] + d[k][l] < s:
                        mx_num = max(mx_num,d[i][j] + d[k][l])
            if status == False:
                break
        if status == False:
            break
    if status == False:
        break

fout.write(str(mx_num))
fout.close()
finp.close()
"""

dt = {}
for i in d:
    #print(i)
    for j in i:
        if j in dt:
            dt[j] += 1
        else:
            dt[j] = 1
sorted_by_keys = dict(sorted(dt.items()))
#print(dt)
ln = len(dt)
st_key = list(dt.keys())
mx_num = -1
for i in st_key:
    l = 0
    r = ln-1
    while l <= r:
        mid = (l+r)//2
        if dt[st_key[mid]] > 1 or (dt[st_key[mid]] == 1 and st_key[mid] != i):
            if st_key[mid] + i <= s:
                #print(st_key[mid],d[i][j])
                mx_num = max(mx_num,st_key[mid] + i)
                l = mid + 1
            else:
                r = mid - 1
fout.write(str(mx_num))
fout.close()
finp.close()
    


finp = open("CAU5.INP",'r')
fout = open("CAU5.OUT",'w')

n,k=map(int,finp.readline().split())
a = [int(i) for i in finp.readline().split()]
res = 0

if k == 1:
    res = min(a)
else:
    prefix = [a[0]]
    for i in range(1,n):
        prefix.append(min(prefix[i-1],a[i]))
    a1 = a[::-1]
    postfix_tmp = [a1[0]]
    for i in range(1,n):
        postfix_tmp.append(min(postfix_tmp[i-1],a1[i]))
    postfix = postfix_tmp[::-1]
    for i in range(n):
        if i == n-1:
            res = max(res,prefix[i])
        else:
            res = max(res,prefix[i]+postfix[i+1])
print(res)
fout.write(str(res))
fout.close()
finp.close()
    

finp = open("XAUCON.INP",'r')
fout = open("XAUCON.OUT",'w')

s = finp.readline()
a = len(s)
nguyenam = "aeiou"
cnt = 0
for i in range(a):
    for j in range(i+1,a):
        b = s[i:j+1]
        #print(b)
        if (b[0] in nguyenam and b[-1] not in nguyenam) or (b[-1] in nguyenam and b[0] not in nguyenam):
            #print("ok")
            cnt += 1
#print(cnt)
fout.write(str(cnt))
fout.close()
finp.close()

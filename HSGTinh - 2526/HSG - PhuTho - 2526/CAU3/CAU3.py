finp = open("CAU3.INP",'r')
fout = open("CAU3.OUT",'w')

n = int(finp.readline())
st = finp.readline()
cnt = []

for i in range(n):
    for j in range(i,n):
        sub_st = st[i:j]
        if st.count(sub_st) >= 2 and sub_st not in cnt:
            cnt.append(sub_st)

res_len = 0            
if len(cnt) > 0:
    for i in cnt:
        r = len(i)
        #print(i,r,res_len)
        if r >= res_len:
            res_len = r
#print(res_len)

fout.write(str(res_len))
fout.close()
finp.close()


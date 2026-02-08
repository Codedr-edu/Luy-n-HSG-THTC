finp = open("BAI4.INP",'r')
fout = open("BAI4.OUT",'w')

a = [int(i) for i in finp.readline().split()]

def check_valid_bin(b_no):
    zero_count = 0
    for z in b_no:
        if z == "0":
            zero_count += 1
    return zero_count

res = 0
for i in range(1,a[0]+1):
    if check_valid_bin(str(bin(i))) == a[1]:
        res += 1
        
fout.write(str(res))
fout.close()
finp.close()

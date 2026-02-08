finp = open("BAI2.INP",'r')
fout = open("BAI2.OUT",'w')

st = finp.readline()
#check_digit = False
digit = "1234567890"
s = 0
num = ""
for i in st:
    if i in digit:
        num += i
        #check_digit = True
    else:
        if num != "":
            s += int(num)
        #print(num)
        num = ""
        #check_digit = False
fout.write(str(s))
fout.close()
finp.close()

        

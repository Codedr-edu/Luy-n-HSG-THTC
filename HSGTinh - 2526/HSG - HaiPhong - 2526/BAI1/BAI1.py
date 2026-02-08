finp = open("BAI1.INP",'r')
fout = open("BAI1.OUT",'w')

s = finp.readline()
digit = "1234567890"
char = ""
num = 0

for i in s:
    if i in digit:
        num += int(i)
    else:
        char += i

fout.write(str(num)+"\n")
if char != "":
    fout.write(char[::-1])
else:
    fout.write("-1")
fout.close()
finp.close()

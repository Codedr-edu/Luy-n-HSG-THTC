finp = open("GAME.INP",'r')
fout = open("GAME.OUT",'w')

a = finp.readline()
d = {"L":0,"U":0,"R":0,"D":0}
for i in a:
    d[i] += 1
r = 0
if d["L"] > 0 and d["R"] > 0:
    r += abs(d["L"]-d["R"])
else:
    r = -1

if d["U"] > 0 and d["D"] > 0 and r != -1:
    r += abs(d["U"]-d["D"])
else:
    r = -1
    
if r != -1:
    res = len(a) - r
else:
    res = -1
fout.write(str(res))
fout.close()
finp.close()

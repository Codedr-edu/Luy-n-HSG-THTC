finp = open("TURNO.INP", 'r')
fout = open("TURNO.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
revenue = 0
price = 300000
for i in a:
    if i <= 10 and i > 5:
        revenue += price * (80/100)
    elif i > 10 and i <= 15:
        revenue += price * (50/100)
    elif i >= 60:
        revenue += price * (20/100)
    elif i <= 5:
        revenue += 0
    else:
        revenue += price
revenue = int(revenue)
fout.write(str(revenue))
fout.close()

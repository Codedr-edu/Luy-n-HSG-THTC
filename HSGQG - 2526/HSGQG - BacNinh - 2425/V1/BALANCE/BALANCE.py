finp = open("BALANCE.INP", 'r')
fout = open("BALANCE.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]
b = [a[0]]
for i in range(1, n):
    b.append(b[i-1]+a[i])
min_diff = 10**9
stt = b[n-1]
for i in range(n-1):
    shead = b[i]
    stail = stt - shead

    if stt % 2 != 0:
        sht = stt//2
        step = abs(shead - sht) + abs(stail - sht)
        min_diff = min(min_diff, step)
    else:
        sht1 = (stt//2) - 1
        sht2 = (stt//2) + 1
        step1 = abs(shead - sht1) + abs(stail - sht1)
        step2 = abs(shead - sht2) + abs(stail - sht2)
        min_diff = min(min_diff, step1, step2)
fout.write(str(min_diff))
fout.close()
finp.close()

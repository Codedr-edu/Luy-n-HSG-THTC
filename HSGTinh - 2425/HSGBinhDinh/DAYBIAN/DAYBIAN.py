finp = open("DAYBIAN.INP", 'r')
fout = open("DAYBIAN.OUT", 'w')
n = [int(i) for i in finp.readline().split()]
a = [int(i) for i in finp.readline().split()]
count = 0
b = [a[0]]
if n[1] in a:
    count += 1
for i in range(1, n[0]):
    b.append(b[i-1]+a[i])
# print(b)
for i in range(n[0]):
    # print(b[-1], b[i])
    c = b[-1] - b[i]
    # print(c)
    for j in range(i+1, n[0]):
        c -= b[j]
        # print(b[j])
        # print(c)
        if c == n[1]:
            count += 1
    if c == n[1]:
        count += 1
fout.write(str(count))
'''
for i in range(n[0]):
    for j in range(i+1,n[0]):
        c = sum(a[i:j+1])
        if c == n[1]
'''

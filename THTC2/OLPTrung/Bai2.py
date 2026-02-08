a = [int(i) for i in input().split()]
b = [int(i) for i in input().split()]
c = [b[0]]
for i in range(1, a[0]):
    c.append(c[i-1]*b[i])
if a[1] == 1:
    r = c[a[2]-1]
    r = str(r)
else:
    r = c[a[2]-1] - c[a[1]-1]
    r = str(r)
print(r[-1])

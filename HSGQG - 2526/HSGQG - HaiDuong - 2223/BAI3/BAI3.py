b = [int(i) for i in input().split()]
n = b[0]
m = b[1]
a = [int(i) for i in input().split()]

l = 0
r = n - 1
s = 0

for i in range(m):
    if a[l] <= a[r]:
        s += a[r]
        r -= 1
    else:
        s += a[l]
        l += 1

print(s)

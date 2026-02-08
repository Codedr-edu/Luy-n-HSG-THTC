n = int(input())
a = [int(i) for i in input().split()]
b = []
for i in range(1, n):
    b.append(a[i] % a[i-1])
print(max(b))

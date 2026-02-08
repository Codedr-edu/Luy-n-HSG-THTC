n, m = [int(i) for i in input().split()]
a = [int(i) for i in input().split()]

# n,m = 6, 3
# a = [2,4,6]

b = list(range(1, n+1))
# print(b)
len_b = n
for i in range(m):
    # print(i)
    if a[i] - 1 < len_b:
        print(b[a[i]-1])
        b.pop(a[i]-1)
        len_b -= 1
    else:
        print(0)

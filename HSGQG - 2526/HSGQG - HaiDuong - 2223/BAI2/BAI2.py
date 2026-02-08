n = int(input())
a = input()
check = 0
mark = 0
for i in range(n):
    if a[i] == '1':
        mark += 1 + check
        check += 1
    else:
        check = 0
print(mark)

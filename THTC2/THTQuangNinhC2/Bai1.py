import math
n = int(input())
a = [int(i) for i in input().split()]
a = set(a)
print(a)
n = len(a)
n1 = math.factorial(n)
k = 2
t = math.factorial(n-2)
r = (n1)//(k*t)
print(r)

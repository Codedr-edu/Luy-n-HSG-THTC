import math
a = int(input())
alpha = int(input())
b = int(input())

c = math.tan(math.radians(alpha))
d = a * c
print(round(d + b))

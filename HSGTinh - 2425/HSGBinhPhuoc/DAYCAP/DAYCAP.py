def check(L, a, k):
    e = [x//L for x in a]
    return sum(e) >= k


def binary_search(a, k):
    left = 1
    right = max(a)
    result = 0
    while left <= right:
        b = (left + right) // 2
        if check(b, a, k):
            result = b
            left = b + 1
        else:
            right = b - 1
    return result


finp = open("DAYCAP.INP", 'r')
fout = open("DAYCAP.OUT", 'w')
a = [int(i) for i in finp.readline().split()]
d = []
for i in range(a[0]):
    d.append(int(finp.readline()))
fout.write(str(binary_search(d, a[1])))
fout.close()

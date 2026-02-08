finp = open("KFACTOR.INP", 'r')
fout = open("KFACTOR.OUT", 'w')

a = [int(i) for i in finp.readline().split()]
k = a[0]
# snt = [True]*(10**6+1)
# snt[0] = snt[1] = False
spf = [0]*(10**6+1)  # smallest prime factor for each number
omega = [0]*(10**6+1)  # number of distinct prime factors for each number
for i in range(2, 10**6+1):
    if spf[i] == 0:
        spf[i] = i
        for j in range(i*2, 10**6+1, i):
            if spf[j] == 0:
                spf[j] = i

for i in range(2, 10**6+1):
    omega[i] = omega[i // spf[i]] + 1

omega[1] = 0
count = 0

for i in range(a[1], a[2]+1):
    if omega[i] <= k:
        max_prime = 0
        temp = i
        while temp > 1:
            prime_factor = spf[temp]
            if prime_factor > max_prime:
                max_prime = prime_factor
            temp //= prime_factor

        # Kiểm tra điều kiện phụ
        if max_prime <= k:
            count += 1
fout.write(str(count))
fout.close()
finp.close()

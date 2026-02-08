n, k, m = [int(i) for i in input().split()]

dp = [[0 for _ in range(m)] for _ in range(n + 1)]
dp[0][0] = 1

odd = [i for i in range(1, k + 1, 2)]
even = [i for i in range(2, k + 1, 2)]

for i in range(1, n + 1):
    card = odd if i % 2 != 0 else even
    for j in range(m):
        for c in card:
            prev = (j - c + m) % m
            dp[i][j] += (dp[i - 1][prev]) % 1000000007
print(dp[n][0] % 1000000007)

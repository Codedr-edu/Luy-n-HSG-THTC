n, k = [int(i) for i in input().split()]
a = [int(i) for i in input().split()]

dp = [float('inf')]*(n)
dp[1] = abs(a[1]-a[0])
dp[0] = 0
for i in range(2, n):
    # dp[i] = min(dp[i-1]+abs(a[i-1]-a[i]), dp[i-2]+abs(a[i-2]-a[i]))
    if i < k:
        for j in range(1, i+1):
            dp[i] = min(dp[i-j]+abs(a[i-j]-a[i]), dp[i])
    else:
        for j in range(1, k+1):
            dp[i] = min(dp[i-j]+abs(a[i-j]-a[i]), dp[i])
print(dp[n-1])
print(dp)

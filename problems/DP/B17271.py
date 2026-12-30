N, B = map(int, input().split())

dp = [0] * (N+1)

dp[1] = 1

for i in range(2, N+1):
    dp[i] += dp[i-1]

    if i == B : 
        dp[i] += 1

    if i-B > 0:
        dp[i] += dp[i-B]


print(dp[N] % 1000000007)
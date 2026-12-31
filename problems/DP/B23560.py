import sys

N = int(sys.stdin.readline())

dp = [0] * (N+1)

dp[1] = 2

for i in range(2, N+1):
    for j in range(1, i):
        dp[i] += dp[i-j]*2

    dp[i] += 2


print(dp[N])
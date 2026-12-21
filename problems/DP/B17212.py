import sys

N = int(sys.stdin.readline())
nums = [1, 2, 5, 7]

dp = [1e9] * (N+1)

dp[0] = 0
dp[1] = 1
dp[2] = 1
dp[5] = 1
dp[7] = 1

for i in range(1, N+1):
    for j in nums:
        dp[i] = min(dp[i], dp[j]*(i//j) + dp[i%j])
    print(dp[i])

# print(dp[N])
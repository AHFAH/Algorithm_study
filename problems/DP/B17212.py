import sys

N = int(sys.stdin.readline())
nums = [1, 2, 5, 7]

dp = [1e9] * (N+1)

dp[0] = 0

for i in range(1, N+1):
    for j in nums:
        if i - j < 0:
            break
        else:
            dp[i] = min(dp[i-j] + 1, dp[i])
        

print(dp[N])
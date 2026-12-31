import sys

N = int(sys.stdin.readline())

dp = [[0, 0, 0] for _ in range(N+1)]
nums = [0]
count = 0

for i in range(N):
    nums.append(int(sys.stdin.readline()))


for i in range(1, N+1):
    if i-1 >= 0:
        dp[i][0] = max(dp[i-1][2], dp[i-1][1], dp[i-1][0])
        dp[i][1] = dp[i-1][0] + nums[i]
        dp[i][2] = dp[i-1][1] + nums[i]
     

print(max(dp[N]))
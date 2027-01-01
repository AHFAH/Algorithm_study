import sys

x, y = map(int, sys.stdin.readline().split())

dp = [[0] * (x+1) for _ in range(y+1)]
dp[1][1] = 1
num = 1000000007


for i in range(1, y+1):
    for j in range(1, x+1):
        if j-1 >= 1:
            dp[i][j] += dp[i][j-1]
        if j-1 >=1 and i-1 >= 1:
            dp[i][j] += dp[i-1][j-1]
        if i-1 >= 1:
            dp[i][j] += dp[i-1][j]
        dp[i][j] = dp[i][j] % num

print(dp[y][x])
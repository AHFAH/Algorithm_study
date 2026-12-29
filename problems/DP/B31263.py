import sys

n = int(sys.stdin.readline())
s = str(sys.stdin.readline().strip())

dp = [1e9] * (n+1)

dp[0] = 0


for i in range(1, n+1):
    for j in range(1, 4):
        if 0 <= i-j and s[i-j] != '0' and int(s[i-j:i]) <= 641:
            dp[i] = min(dp[i-j]+1, dp[i]) 

print(dp[n])

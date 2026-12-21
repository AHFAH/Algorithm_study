N = int(input())

councile = []

for i in range(N):
    councile.append(list(map(int, input().split())))

dp = [0] * (N+1)

for i in range(N):
    for j in range(i+councile[i][0], N+1):
        if dp[j] < dp[i] + councile[i][1]:
            dp[j] = dp[i] + councile[i][1]


print(dp[N])
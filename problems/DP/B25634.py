import sys

N = int(sys.stdin.readline())

a = list(map(int, sys.stdin.readline().split()))
b = list(map(int, sys.stdin.readline().split()))

dp = [0] * (N+1)

cur_sum = 0
flip = [0]

for i in range(1, N+1):
    if b[i-1] == 0:
        flip.append(a[i-1])
    else:
        flip.append(-a[i-1])
        cur_sum += a[i-1]



for i in range(1, N+1):
    dp[i] = max(flip[i], dp[i-1] + flip[i])

result = max(dp[1:]) + cur_sum

if result < 0:
    print(0)
else:
    print(result)


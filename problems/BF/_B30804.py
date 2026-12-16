from collections import defaultdict

N = int(input())

fruit = list(map(int, input().split()))

fruit_set = len(set(fruit))
r, l = 0, 0
count = defaultdict(int)
max_count = 0

while r < N:
    count[fruit[r]] += 1
    while len(count.keys()) > 2:
        count[fruit[l]] -= 1
        if count[fruit[l]] == 0:
            del count[fruit[l]]
        l += 1
    r += 1
    max_count = max(max_count, r-l)
print(max_count)

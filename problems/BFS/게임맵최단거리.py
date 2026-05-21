from collections import deque

def solution(maps):
    m = len(maps)
    n = len(maps[0])
    
    dx = [-1, 1, 0, 0] 
    dy = [0, 0, -1, 1]
    
    q = deque([])
    q.append((1, 0, 0))
    maps[0][0] = 0

    while q:
        cnt, y, x = q.popleft()

        if x == n-1 and y == m-1:
            return cnt

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            
            if 0 <= nx < n and 0 <= ny < m and maps[ny][nx] == 1:
                q.append((cnt+1, ny, nx))
                maps[ny][nx] = 0

    return -1
    
def solution(tickets):
    tickets.sort()
    
    l = len(tickets)
    visited = [False] * l
    
    path = ["ICN"]
    
    def dfs(airport, count):
        if count == l:
            return True
                
        for i in range(l):
            a, b = tickets[i]

            if a == airport and not visited[i]:
                visited[i] = True
                path.append(b)
                
                if dfs(b, count+1):
                    return True
                
                visited[i] = False
                path.pop()
            
        return False
    
    dfs("ICN", 0)
    return path
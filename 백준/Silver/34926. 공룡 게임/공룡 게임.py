from collections import deque

n, k = map(int, input().split())
arr = list(input())

queue = deque([0])
visited = [False] * n
visited[0] = True
while queue:
    x = queue.popleft()
    if x == n-1:
        break
    
    if (x+1) < n and arr[x+1] == '_' and not visited[x+1]:
        queue.append(x+1)
        visited[x+1] = True
    if (x+k) < n and arr[x+k] == '_' and not visited[x+k]:
        queue.append(x+k)
        visited[x+k] = True

if visited[n-1]:
    print("YES")
else:
    print("NO")
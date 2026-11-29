from collections import deque

def bfs(a, start, end):
    dist = [-1] * n
    dist[start] = 0
    parent = [-1] * n
    Q = deque([start])

    while Q:
        current = Q.popleft()
        if current == end:
            break
        for neighbor in range(n):
            if a[current][neighbor] == 1 and dist[neighbor] == -1:
                dist[neighbor] = dist[current] + 1
                parent[neighbor] = current
                Q.append(neighbor)

    return dist, parent
    

n = int(input())
a = [list(map(int, input().split())) for i in range(n)]
start, end = map(int, input().split())
start -= 1
end -= 1

dist, parent = bfs(a, start, end)

if dist[end] == -1:
    print(-1)
else:
    print(dist[end])
    if dist[end] > 0:
        path = []
        curr = end
        while curr != -1:
            path.append(curr + 1)
            curr = parent[curr]
        path.reverse()
        print(*path)
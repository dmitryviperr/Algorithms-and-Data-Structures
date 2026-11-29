from collections import deque

def bfs(n, start, end, moves):
    dist = [[-1] * n for _ in range(n)]
    parent = [[None] * n for _ in range(n)]
    
    dist[start[0]][start[1]] = 0
    Q = deque([start])
    
    while Q:
        cx, cy = Q.popleft()
        if (cx, cy) == end:
            break
        for dx, dy in moves:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == -1:
                dist[nx][ny] = dist[cx][cy] + 1
                parent[nx][ny] = (cx, cy)
                Q.append((nx, ny))
                
    return dist, parent
n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
moves = [
    (-1, -2), (-1, 2), (2, -1), (2, 1),
    (-2, -1), (-2, 1), (1, -2), (1, 2)
]


start = (x1 - 1, y1 - 1)
end = (x2 - 1, y2 - 1)

dist, parent = bfs(n, start, end, moves)

print(dist[end[0]][end[1]])

path = []
curr = end
while curr is not None:
    path.append(curr)
    curr = parent[curr[0]][curr[1]]
path.reverse()

for x, y in path:
    print(x + 1, y + 1)
n, m = map(int, input().split())
graph = {i: [] for i in range(1, n + 1)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

if m != n - 1:
    print("NO")
else:
    visited = [False] * (n + 1)
    stack = [1]
    visited[1] = True
    count = 0

    while stack:
        v = stack.pop()
        count += 1
        for neighbor in graph[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                stack.append(neighbor)

    if count == n:
        print("YES")
    else:
        print("NO")
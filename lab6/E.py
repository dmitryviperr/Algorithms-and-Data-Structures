n, m = map(int, input().split())
graph = {i: [] for i in range(n)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u - 1].append(v - 1)
    graph[v - 1].append(u - 1)

visited = [False] * n
comps = []
  
for i in range(n):
    if not visited[i]:
        stack = [i]
        visited[i] = True
        current_component = []

        while stack:
            v = stack.pop()
            current_component.append(v + 1)

            for neighbor in graph[v]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)

        comps.append(current_component)

print(len(comps))
for comp in comps:
    print(len(comp))
    print(*comp)


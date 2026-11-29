n, m = map(int, input().split())

edges = []
for _ in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

permutation = list(map(int, input().split()))

pos = [0] * (n + 1)
for i in range(n):
    pos[permutation[i]] = i

is_topological = True
for u, v in edges:
    if pos[u] > pos[v]:
        is_topological = False
        break

if is_topological:
    print("YES")
else:
    print("NO")
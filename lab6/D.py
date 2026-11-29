n, s = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

def dfs(start):
    visited[start] = True
    for i in range(n):
        if a[start][i] == 1 and not visited[i]:
            dfs(i)

visited = [False] * n
cnt = 0
dfs(s - 1)
for el in visited:
    if el:
        cnt += 1
print(cnt)


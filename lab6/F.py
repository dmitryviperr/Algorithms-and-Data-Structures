def dfs(start):
    color[start] = "gray"
    for v in graph[start]:
        if color[v] == "gray": 
            return True
        if color[v] == "white" and dfs(v):
            return True
    color[start] = "black"
    return False
n = int(input())
a = [list(map(int, input().split())) for i in range(n)]
result = 0
color = ["white"] * n
graph = {i: [] for i in range(n)}
for i in range(n):
    for j in range(n):
        if a[i][j] == 1:
            graph[i].append(j)
flag = False
for i in range(n):
    if color[i] == "white" and dfs(i):
        flag = True
        break
print(1 if flag else 0)



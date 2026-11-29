n = int(input())
a = [list(map(int, input().split())) for i in range(n)]

ans = True
for i in range(n):
    for j in range(n):
        if a[i][j] != a[j][i]:
            ans = False
        elif i == j and a[i][j] == 1:
            ans = False
if ans:
    print("YES")
else:
    print("NO")

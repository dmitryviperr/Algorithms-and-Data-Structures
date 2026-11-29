n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

sources = []
sinks = []

for i in range(n):
    is_source = True
    for m in range(n):
        if a[m][i] != 0:
            is_source = False
            break
            
    is_sink = True
    for m in range(n):
        if a[i][m] != 0:
            is_sink = False
            break

    if is_source:
        sources.append(i + 1)
    if is_sink:
        sinks.append(i + 1)

print(len(sources))
if sources:
    print(*sources)

print(len(sinks))
if sinks:
    print(*sinks)
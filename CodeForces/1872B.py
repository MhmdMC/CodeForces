import math
t = int(input())

for __ in range(t):
    n = int(input())
    traps = []
    for _ in range(n):
        x, y = map(int, input().split())
        traps.append((x, y))
    traps.sort()
    
    trap0 = traps[0]
    max_k = trap0[0] + math.ceil(trap0[1]/2 - 1) 

    for i in range(1, n):
        trap = traps[i]
        if trap[0] >= max_k:
            break
        limit = x + math.ceil(y / 2 - 1)
        if limit < max_k:
            max_k = limit

    print(max_k)
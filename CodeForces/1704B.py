t = int(input())

for _ in range(t):
    ran = []
    c = 0
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    for ai in a:
        ran.append((-x + ai, x + ai))
    
    r = ran[0]
    for i in range(1, n):
        a = max(r[0], ran[i][0])
        b = min(r[1], ran[i][1])
        if a > b:
            c += 1
            r = ran[i]
        else:
            r = (a, b)
    print(c)
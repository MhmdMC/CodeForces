
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    l = [[2*b, idx, a] for (idx, b), a in zip(enumerate(b), a)]
    if len(l) >= 2:
        l[0][0] //= 2
        l[n-1][0] //= 2

    l.sort()
    c = 0
    i = 0
    start = 0
    end = n-1
    while n > 0:
        n -= 1
        idx = l[i][1]
        b = l[i][0]
        a = l[i][2]
        if idx == start:
            start += 1
        elif idx == end:
            end -= 1
        if start < n-1 and end < n:
            l[start][0] //= 2
            l[end][0] //= 2
        if len(l) > 1:
            c += b + a
        else:
            c += a
        l.pop(0)
 
    print(c)
    

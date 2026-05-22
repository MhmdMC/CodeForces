t = int(input())
for _ in range(t):
    n = int(input())
    s = list(map(int, input().split()))
    f = []
    p = 0
    for c in s[::-1]:
        if c > p and c!=0:
            f.append(1)
            p = c
        elif p>0:
            f.append(1)
        else:
            f.append(0)
        p -= 1
    
    print(*f[::-1])


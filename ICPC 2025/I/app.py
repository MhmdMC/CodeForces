t = int(input())

for _ in range(t):
    n, m =  map(int, input().split())
    c = 0
    for b in input().split():
        b = int(b)
        c += abs(b-round(b/m)*m)
    print(c)
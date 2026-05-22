fibs = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

t = int(input())
for _ in range(t):
    n, m = map(int, input().split())
    fib1, fib2 = fibs[:n][-1], fibs[:n][-2]

    s = []
    for __ in range(m):
        a, b, c = map(int, input().split())
        h = max(a, b, c)
        w = min(a, b, c)
        l = a + b + c - h - w
        
        if h < fib1 + fib2:
            s.append('0')
            continue
        if min(w, l) < fib1:
            s.append('0')
            continue
        s.append('1')
    
    print(''.join(s))
        
        


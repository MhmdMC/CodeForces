t = int(input())

def mex(a, n):
    s = set(a)
    for i in range(n + 1):
        if i not in s:
            return i

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    if n == 1:
        if k%2 == 0:
            print(0) if a[0] == 0 else print(1)
        else:
            print(1) if a[0] == 0 else print(0)
        continue

    b = [-1]*n
    m = mex(a, n)
    idx = (k-1)%(n+1)
    b[idx] = m
    idx_affe = n - idx - 1

    i = idx + 1
    for ai, num in enumerate(a):
        if ai == idx_affe:
            continue
        if i == n:
            i = 0
        b[i] = num
        i += 1
    
    print(*b)

                


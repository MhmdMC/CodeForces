t = int(input())
 
def nb_sowrds(a, x):
    start = 0
    end = len(a)
    while start < end:
        mid = (start + end) // 2
        if a[mid] < x:
            start = mid + 1
        else:
            end = mid
 
    return len(a) - start

def mons(a, x):
    start = 0
    end = len(a)
    while start < end:
        mid = (start + end) // 2
        if a[mid] <= x: 
            start = mid + 1
        else:
            end = mid
    return start
 
 
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    a.sort()
 
    arr = []
    am = []
    s = 0
    for m in b:
        s += m
        am.append(s)

    for x in a:
        swords = nb_sowrds(a, x)
        c = mons(am, swords)
        arr.append(c*x)

    
    print(max(arr))
 
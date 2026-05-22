#def mex(arr):
#    s = set(arr)
#    for i in range(len(arr) + 1):
#        if i not in s:
#            return i

#import itertools

t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    z = arr.count(0)
    if z == 0:
        print("NO")
        continue
    if z == 1:
        print("Yes")
        continue
    if 1 in arr:
        print("YES")
        continue
    print("NO")
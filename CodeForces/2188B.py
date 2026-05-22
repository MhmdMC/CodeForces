import math
t = int(input())

for _ in range(t):
    n = int(input())
    s = input()
    if n == 1 or n == 2:
        print(1)
        continue

    c = s.count('1')
    s = s.split('1')

    if c == 0:
        print(math.ceil(n/3))
        continue

    b = [s[0], s[-1]] if len(s) > 1 else [s[0]]
    
    for si in b:
        if si:
           c += math.ceil((len(si)-1)/3)
    
    if b[-1]:
        s.pop(-1)
    if b[0] and len(s) > 0:
        s.pop(0)
    
    

    for si in s:
        l = len(si)
        if l > 2:
            c += l // 3
    
    print(c)

"""
1 : 0
2 : 0
3 : 1
4 : 1
5 : 1
6 : 2
7 : 2
8 : 2
9 : 3

1 : 0
2 : 1
3 : 1
4 : 1
5 : 2


"""
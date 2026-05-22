t = int(input())

for _ in range(t):
    n = int(input())
    s = input()
    s = list(s)

    c = 0
    a = 0
    for i in range(n - 1):
        if s[i] == 'A' and s[i + 1] == 'A':
            a += 1
        if s[i] == 'A' and s[i + 1] == 'B':
            c += 1 + a
            a = 0
            s[i + 1] = 'A'
    print(c)
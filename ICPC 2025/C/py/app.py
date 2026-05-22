s = input()
t = input()
c = 0
while s != t:
    if len(s) < len(t):
        t = t[1:]
    elif len(t) <= len(s):
        s = s[1:]
    c += 1

print(c)
t = int(input())

for _ in range(t):
    s = input()
    if s[0] not in "Yes":
        print("NO")
        continue
    for i in range(1, len(s)):
        if s[i] == "Y" and s[i-1] != "s":
            print("NO")
            break
        elif s[i] == "e" and s[i-1] != "Y":
            print("NO")
            break
        elif s[i] == "s" and s[i-1] != "e":
            print("NO")
            break
        elif s[i] not in "Yes":
            print("NO")
            break
    else:
        print("YES")
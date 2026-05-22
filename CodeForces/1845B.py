# B. Come Together
# https://codeforces.com/contest/1845/problem/B

def allowed(pos, home):
    a = []
    if pos[0] + 1 <= home[0]:
        a.append((pos[0] + 1, pos[1]))
    if pos[1] + 1 <= home[1]:
        a.append((pos[0], pos[1] + 1))
    if pos[0] - 1 >= home[0]:
        a.append((pos[0] - 1, pos[1]))
    if pos[1] - 1 >= home[1]:
        a.append((pos[0], pos[1] - 1))
    return a

def move(homeA, homeB, homeC):
    B = C = homeA
    c = 0
    while B != homeB or C != homeC:
        for m in allowed(B, homeB):
            if m in allowed(C, homeC):
                B = C = m
                c += 1
                break
        else:
            break
    return c
            
t = int(input())
for _ in range(t):
    A = tuple(map(int, input().split()))
    B = tuple(map(int, input().split()))
    C = tuple(map(int, input().split()))

    ans = 1
    if A[0] - B[0] < 0 and A[0] - C[0] < 0 or A[0] - B[0] > 0 and A[0] - C[0] > 0:
        ans += abs(min(abs(A[0]-B[0]), abs(A[0]-C[0])))
    if A[1] - B[1] < 0 and A[1] - C[1] < 0 or A[1] - B[1] > 0 and A[1] - C[1] > 0:
        ans += abs(min(abs(A[1]-B[1]), abs(A[1]-C[1])))
    print(ans)

    #print(move(A, B, C) + 1)
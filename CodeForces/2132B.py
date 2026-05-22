# n = x + y = x + (10^k * x) = x * (10^k + 1)
# n % (10^k + 1) == 0

t = int(input())
for _ in range(t):
    n = int(input())
    k = 1

    ans = []
    while True:
        power = 10 ** k + 1
        if n % power == 0:
            ans.append(n // power)
        if power > n:
            break
        k +=1 
    
    print(len(ans))
    if ans:
        print(*sorted(ans))
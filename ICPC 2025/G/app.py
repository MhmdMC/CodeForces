def rec(n, a, b, s):
    if a > n or b > n:
        return None
    
    if a == n or b == n:
        return s 
    
    r1 = rec(n, a, a+b, s+"B")
    r2 = rec(n, a+b, b, s+"F")
    
    if r1 and r2:
        if len(r1) <= len(r2):
            return r1
        else:
            return r2
    
    if r1:
        return r1
    if r2:
        return r2
    
    return None


def fib(n):
    x, y = 0, 1
    while n > 0:
        n-=1
        z = x + y
        x = y
        y = z
    return x
#    
#def fun(n):
#    S = [("F", 1, 1)]
#    while 1:
#        for i in range(len(S)):
#            s, a, b = S[i][0], S[i][1], S[i][2]
#            if a > n or b > n:
#                del S[i]
#            elif (a == n or b == n):
#                print("({}, {})".format(a, b), end=" ")
#                return s
#            else:
#                S.append((s+"B", a, a+b))
#                S.append((s+"F", a+b, b))
#                del S[i]
#            S.sort()
#
##def fan(n):
##    S = None
##    s = "F"
##    a, b = 1, 1
##    while s:
##        if (a == n or b == n) and (not S or len(s) < len(S) or (len(s) == len(S) and s < S)):
##            S = s
##            s = s[:-1]
##        elif a > n or b > n:
##            ...
##        else:
##            ...
#
#
#n = int(input())
for n in range(1, 15):
    print(n, fib(n), end=": ")
    if n == 1 or n == 0:
        print("(0, 1) F")
    else:   
        print(rec(fib(n), 1, 1, "F"))
        #print(rec(fib(n), 1, 1, "F"))


#n = int(input())
# 
#if n in [1, 2]:
#    print(0)
#    print("")
#else:
#    if n % 2 == 0:
#        x = "FB" * (n//2 - 1) + "B"
#    else:
#        x = "FB" * (n//2)
#    print(len(x))
#    print(x)
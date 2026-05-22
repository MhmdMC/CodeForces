import time
start = time.perf_counter()

def count(x):
    c = 0
    while (x != 0):
        x >>= 1
        c += 1
    return 1 << c

t = 100000

for _ in range(t):
    x = 10000000000
    c = count(x) - x - 1
    print(c)

print("Time:", time.perf_counter() - start)
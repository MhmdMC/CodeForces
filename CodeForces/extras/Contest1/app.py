def flip_fast(s, indices):
    s = list(s)
    n = len(s)
    indices_set = set(indices)
    k = len(indices)
    
    final = []
    for i in range(n):
        flips = k - 1 if (i + 1) in indices_set else k
        if flips % 2 == 0:
            final.append(s[i])
        else:
            final.append('0' if s[i] == '1' else '1')
    return ''.join(final)

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    
    ones = [i + 1 for i, c in enumerate(s) if c == '1']
    zeros = [i + 1 for i, c in enumerate(s) if c == '0']
    
    if len(ones) == 0:
        print(0)
        continue
    
    if len(ones) % 2 == 0:
        indices = ones
    else:
        if not zeros:
            print(-1)
            continue
        indices = zeros
    
    final = flip_fast(s, indices)
    if all(c == '0' for c in final):
        print(len(indices))
        print(' '.join(map(str, indices)))
    else:
        print(-1)
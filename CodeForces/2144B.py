t = int(input())

for _ in range(t):
    n = int(input())
    nums = list(map(int, input().split()))

    zeroes = nums.count(0)
    if zeroes == n and n > 1:
        print(n)
        continue
    elif zeroes == n and n == 1:
        print(0)
        continue

    present = set(nums)
    if 0 in present: 
        present.remove(0)
        
    missing = [i for i in range(1, n + 1) if i not in present]
    
    for i in range(n):
        if nums[i] == 0:
            nums[i] = missing.pop()
    
    first_wrong = n 
    for i in range(n):
        if nums[i] != i + 1:
            first_wrong = i
            break

    if first_wrong == n:
        print(0)
    else:
        last_wrong = first_wrong
        for j in range(n - 1, first_wrong, -1):
            if nums[j] != j + 1:
                last_wrong = j
                break
        print(last_wrong - first_wrong + 1)
for n in range(1, 10):
    print(n)
    c = 0
    for x in range(0, 10):
        for y in range(0, 10):
            if x != 0 and y != 0:
                print(x, y, n%(x|y)==0, end="\t")
        print()
    print("\n"*5)
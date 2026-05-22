
def to_seconds(t: str) -> int:
    h, m = map(int, t.split(":"))
    return h * 60 + m


def valid_sub(i, nb_barbers):
    customers = []
    for c in i:
        c = c.split(" ")
        start_time = to_seconds(c[0])
        minutes = int(c[1])
        if start_time + minutes - 1 > to_seconds("24:00"):
            continue
        customers.append((start_time, minutes))

    customers.sort(key=lambda x: (x[0], -x[1]))

    barbers = [(-1, -1)] * nb_barbers
    free_count = nb_barbers 

    for customer in customers:
        current_time = customer[0]

        for b in range(nb_barbers):
            if barbers[b] != (-1, -1):
                if barbers[b][0] + barbers[b][1] - 1 <= current_time:
                    barbers[b] = (-1, -1)
                    free_count += 1 

        if free_count == 0:
            return False

        for j in range(nb_barbers):
            if barbers[j] == (-1, -1):
                barbers[j] = customer
                free_count -= 1 
                break

    return True


i = input().splitlines()

if valid_sub():
    print("Yes")
else:
    print("No")



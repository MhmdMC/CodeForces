t = int(input())

for _ in range(t):
    n, sleep_h, sleep_m = map(int, input().split())
    sleep = sleep_h * 60 + sleep_m
    alarms = [tuple(map(int, input().split())) for _ in range(n)]
    alarms = [h * 60 + m for h, m in alarms]
    alarms.sort()
    for alarm in alarms:
        if alarm >= sleep:
            print((alarm - sleep) // 60, (alarm - sleep) % 60)
            break
    else:
        print((alarms[0] + 1440 - sleep) // 60, (alarms[0] + 1440 - sleep) % 60)
    
    
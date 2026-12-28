# 1137
H, M = map(int, input().split())
alarm_time = H * 60 + M - 45
print((alarm_time//60)%24, alarm_time%60)
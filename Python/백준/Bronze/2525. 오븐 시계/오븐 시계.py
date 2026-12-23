# 입력 : A B\nC
# 출력 : H M

hour, minute = map(int, input().split())

current_time = hour * 60 + minute
cooking_time = int(input())

end_hour, end_minute = divmod(current_time + cooking_time, 60)


print(end_hour % 24, end_minute)
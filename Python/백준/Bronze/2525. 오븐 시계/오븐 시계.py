# 입력 : A B\nC
# 출력 : H M

hour, minute = map(int, input().split())

current_time = hour * 60 + minute
cooking_time = int(input())

end_time = current_time + cooking_time

print((end_time // 60) % 24, end_time % 60 )
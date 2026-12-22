# 입력 : A B C
# 출력 : (A+B)%C \n ((A%C)+(B%C))%C \n (AxB)%C \n ((A%C)x(B%C))%C

A, B, C = map(int, input().split())

print((A+B)%C,((A%C)+(B%C))%C,(A*B)%C, ((A%C)*(B%C))%C, sep="\n")
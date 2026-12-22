def solution(num_list):
    result = [0,0]
    for num in num_list:
        if num%2:
            result[1] +=1
        else:
            result[0] +=1
        
    return result
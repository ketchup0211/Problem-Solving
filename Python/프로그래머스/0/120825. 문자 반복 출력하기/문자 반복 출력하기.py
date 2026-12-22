def solution(my_string, n):
    result = []
    for ch in my_string:
        result.append(ch*n)
    return ''.join(result)
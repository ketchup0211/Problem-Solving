class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # 13:38 - 13:41
        if(str1 + str2 != str2 + str1):
            return ""

        a = len(str1)
        b = len(str2)

        while b != 0:
            tmp = b
            b = a % b
            a = tmp
        

        return str1[:a]

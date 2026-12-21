class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        minLen = min(len(word1), len(word2))
        res = []
        for i in range(minLen):
            res.append(word1[i])
            res.append(word2[i])
        
        res.append(word1[minLen:])
        res.append(word2[minLen:])

        return "".join(res)
        
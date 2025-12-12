class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        words_arr = sentence.split()
        res = []
        for word in words_arr:
            if not res:
                res.append(word[0])
                res.append(word[-1])
            elif res[-1] == word[0]:
                res.pop()
                res.append(word[-1])
            else:
                return False
        return res[0] == res[-1]


sn = Solution()
print(sn.isCircularSentence("leetcode exercises sound delightful"))

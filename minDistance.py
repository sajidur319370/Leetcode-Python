class Solution:
    def minDistance(self, word1: str, word2: str) -> float:
        len1 = len(word1)
        len2 = len(word2)
        dp = [[float("inf")] * (len1 + 1) for i in range (len2 + 1)]
        for i in range(len1+1):
            dp[len2][i] = len1-i
        for j in range(len2+1):
           dp[j][len1] = len2-j
        print(dp)
        for j in range(len2-1, -1, -1):
            for i in range(len1-1, -1, -1):
                if(word1[i] == word2[j]):
                    dp[j][i] = dp[j+1][i+1]
                else:
                    dp[j][i] = 1+min(dp[j + 1][i + 1],dp[j][i + 1],dp[j + 1][i])

        print(dp)
        return dp[0][0]


s = Solution()
print(s.minDistance("sajid", "aid")) #sajid -> aid

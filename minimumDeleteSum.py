class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> float:
        len1 = len(s1)
        len2 = len(s2)
        dp = [[0] * (len1 + 1) for i in range(len2 + 1)]
        for i in range(1, len1 + 1):
            dp[0][i] = dp[0][i - 1] + ord(s1[i - 1])
        for j in range(1, len2 + 1):
            dp[j][0] = dp[j - 1][0] + ord(s2[j - 1])

        for i in range(1, len2 + 1):
            for j in range(1, len1 + 1):
                if s2[i - 1] == s1[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(
                        dp[i - 1][j] + ord(s2[i - 1]),
                        dp[i][j - 1] + ord(s1[j - 1]),
                    )

        print(dp)
        return dp[len2][len1]


s = Solution()
print(s.minimumDeleteSum("sea", "eat"))  #ea
print(s.minimumDeleteSum("book", "broken")) #bok

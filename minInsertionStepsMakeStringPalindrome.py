class Solution:
    def minInsertions(self, s: str) -> int:
        n = len(s)
        r = s[::-1]
        dp = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if s[i - 1] == r[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        lps = dp[n][n]  # longestPalindromicSubsequence
        return n - lps


# Time Complexity: O(N*N)
# Space Complexity: O(N*N)

sn = Solution()
print(sn.minInsertions(s="zzazz"))
print(sn.minInsertions(s="mbadm"))
print(sn.minInsertions(s="leetcode"))

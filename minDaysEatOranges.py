class Solution:
    def minDays(self, n: int) -> int:
        dp = {0: 0, 1: 1}

        def dfs(o):
            if o in dp:
                return dp[o]
            divByTwo = 1 + (o % 2) + dfs(o // 2)
            divByThree = 1 + (o % 3) + dfs(o // 3)
            dp[o] = min(divByTwo, divByThree)
            return dp[o]

        return dfs(n)


s = Solution()
print(s.minDays(10))

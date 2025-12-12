from typing import List


class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        if n < 2: return 0
        dp = [[0] * n for _ in range(k + 1)]
        for i in range(1, k + 1):
            effective_buy = prices[0]
            for j in range(1, n):
                dp[i][j] = max(dp[i][j - 1], prices[j] - effective_buy)
                effective_buy = min(effective_buy, prices[j] - dp[i - 1][j])

        return dp[-1][-1]


# Time:O(K*N)
# Space:O(K*N)

sn = Solution()
print(sn.maxProfit(k=3, prices=[3, 2, 6, 5, 0, 3]))

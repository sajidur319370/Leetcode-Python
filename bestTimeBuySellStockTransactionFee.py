from typing import List


class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        n = len(prices)
        buy = [0] * n
        sell = [0] * n
        buy[0] = -prices[0]
        for i in range(1, n):
            buy[i] = max(buy[i - 1], sell[i - 1] - prices[i])
            sell[i] = max(sell[i - 1], buy[i - 1] + prices[i] - fee)
        return sell[-1]


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.maxProfit(prices=[1, 3, 2, 8, 4, 9], fee=2))
print(sn.maxProfit(prices=[3, 4, 7, 2, 8, 4, 9], fee=2))

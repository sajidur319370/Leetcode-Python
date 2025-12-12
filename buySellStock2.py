from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        lo = prices[0]
        hi = prices[0]
        profit = 0
        i = 0
        while i < n - 1:
            while i < n - 1 and prices[i] >= prices[i + 1]:
                i += 1
            lo = prices[i]
            while i < n - 1 and prices[i] <= prices[i + 1]:
                i += 1
            hi = prices[i]

            profit += hi - lo
        return profit


sn = Solution()
print(sn.maxProfit([7, 1, 5, 3, 6, 4]))
print(sn.maxProfit([1, 2, 3, 4, 5]))
print(sn.maxProfit([7, 6, 4, 3, 1]))

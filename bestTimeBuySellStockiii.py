from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        n = len(prices)
        left = [0] * n
        right = [0] * n

        min_price = prices[0]

        for i in range(1, n):
            if prices[i] < min_price:
                min_price = prices[i]

            profit = prices[i] - min_price
            left[i] = max(left[i - 1], profit)

        max_price = prices[-1]

        for j in range(n - 2, -1, -1):
            if prices[j] > max_price:
                max_price = prices[j]

            profit = max_price - prices[j]
            right[j] = max(right[j + 1], profit)

        max_profit = 0

        for k in range(n):
            max_profit = max(max_profit, left[k] + right[k])

        return max_profit


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.maxProfit(prices=[3, 3, 5, 0, 0, 3, 1, 4]))
print(sn.maxProfit(prices=[7, 6, 4, 3, 1]))

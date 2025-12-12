from typing import List


class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        for i in range(len(prices) - 1):
            for j in range(i + 1, len(prices)):
                if prices[i] >= prices[j]:
                    prices[i] -= prices[j]
                    break
        return prices


sn = Solution()
print(sn.finalPrices([8, 4, 6, 2, 3]))
print(sn.finalPrices([1, 2, 3, 4, 5]))

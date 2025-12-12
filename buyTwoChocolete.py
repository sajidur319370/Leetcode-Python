from typing import List


class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices.sort()

        if money < prices[0] + prices[1]:
            return money
        return money - prices[0] - prices[1]


sn = Solution()
print(sn.buyChoco([1, 2, 2], 3))
print(sn.buyChoco([3, 2, 3], 3))
print(sn.buyChoco([3, 2, 3], 3))
print(sn.buyChoco([23, 5, 44, 66, 88, 34, 55, 95], 100))

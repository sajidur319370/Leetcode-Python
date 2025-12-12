from typing import List


class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        n = len(candies)
        greatest = max(candies)
        is_greatest = [False] * n
        for i in range(n):
            if candies[i] + extraCandies >= greatest:
                is_greatest[i] = True

        return is_greatest


sn = Solution()
print(sn.kidsWithCandies([2, 3, 5, 1, 3], 3))
print(sn.kidsWithCandies([4, 2, 1, 1, 2], 1))
print(sn.kidsWithCandies([10, 10, 12], 10))

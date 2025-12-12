from typing import List


class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        richest = 0
        for row in accounts:
            richest = max(richest, sum(row))
        return richest


# Time Complexity: O(m * n)
# Space Complexity: O(1)


sn = Solution()
print(sn.maximumWealth([[1, 2, 3], [3, 2, 1]]))
print(sn.maximumWealth([[1, 5], [7, 3], [3, 5]]))

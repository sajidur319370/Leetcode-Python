from typing import List


class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        prefix_row1 = grid[0].copy()
        prefix_row2 = grid[1].copy()
        for i in range(1, n):
            prefix_row1[i] += prefix_row1[i - 1]
            prefix_row2[i] += prefix_row2[i - 1]
        res = float("inf")
        for i in range(n):
            top = prefix_row1[-1] - prefix_row1[i]
            bottom = prefix_row2[i - 1] if i > 0 else 0

            robot2 = max(top, bottom)
            res = min(res, robot2)
        return res


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.gridGame([[3, 3, 1], [8, 5, 2]]))
print(sn.gridGame([[1, 3, 1, 15], [1, 3, 3, 1]]))
print(sn.gridGame([[2, 5, 4], [1, 5, 1]]))

from typing import List, Counter


class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        row_count = Counter(tuple(row) for row in grid)  # O(n²)
        res = 0
        for col in zip(*grid):
            res += row_count[tuple(col)]  # O(n) * n = O(n²)
        return res


# Time:O(N^2)
# Space:O(N^2)

sn = Solution()
print(sn.equalPairs([[3, 2, 1], [1, 7, 6], [2, 7, 7]]))
print(sn.equalPairs([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]]))

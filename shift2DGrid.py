from typing import List


class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        total = m * n
        flat_arr = [0] * total
        for i in range(m):
            for j in range(n):
                # equivalent index  to  grid coordinate
                flat_arr[i * n + j] = grid[i][j]
        temp_arr = [0] * total
        for i in range(total):
            temp_arr[(i + k) % total] = flat_arr[i]
        res = []
        for i in range(0, total, n):
            res.append(temp_arr[i:i + n])
        return res


# Time:O(m*n)
# Space:O(m*n)

sn = Solution()
print(sn.shiftGrid(grid=[[1, 2, 3], [4, 5, 6], [7, 8, 9]], k=1))
print(sn.shiftGrid(grid=[[3, 8, 1, 9], [19, 7, 2, 5], [4, 6, 11, 10], [12, 0, 21, 13]], k=4))

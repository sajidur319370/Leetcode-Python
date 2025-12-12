from typing import List


class Solution:
    def closedIsland(self, grid: List[List[int]]) -> int:
        R, C = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r == R or c == C:
                return 0
            if grid[r][c] or (r, c) in visit:
                return 1
            visit.add((r, c))
            return min(
                dfs(r + 1, c),
                dfs(r, c + 1),
                dfs(r - 1, c),
                dfs(r, c - 1)
            )

        res = 0
        for i in range(R):
            for j in range(C):
                if not grid[i][j] and not (i, j) in visit:
                    res += dfs(i, j)
        return res


sn = Solution()
print(sn.closedIsland(
    [[1, 1, 1, 1, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 1, 1, 0], [1, 0, 0, 0, 0, 1, 0, 1],
     [1, 1, 1, 1, 1, 1, 1, 0]]))
print(sn.closedIsland([[0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 1, 1, 1, 0]]))
print(sn.closedIsland([[1, 1, 1, 1, 1, 1, 1],
                       [1, 0, 0, 0, 0, 0, 1],
                       [1, 0, 1, 1, 1, 0, 1],
                       [1, 0, 1, 0, 1, 0, 1],
                       [1, 0, 1, 1, 1, 0, 1],
                       [1, 0, 0, 0, 0, 0, 1],
                       [1, 1, 1, 1, 1, 1, 1]]))

from typing import List


class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visit = set()
        dir = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def dfs(r, c):
            if r < 0 or c < 0 or r == m or c == n \
                    or (r, c) in visit or not grid[r][c]:
                return 0
            visit.add((r, c))
            res = 1
            for dr, dc in dir:
                res += dfs(r + dr, c + dc)
            return res

        land, border_land = 0, 0
        for r in range(m):
            for c in range(n):
                land += grid[r][c]
                if (r in [0, m - 1] or c in [0, n - 1]) and grid[r][c] \
                        and (r, c) not in visit:
                    border_land += dfs(r, c)

        return land - border_land


sn = Solution()
print(sn.numEnclaves([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]))
print(sn.numEnclaves([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]))
print(sn.numEnclaves([[0, 0, 0, 0], [1, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]))

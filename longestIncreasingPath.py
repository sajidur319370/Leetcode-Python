from typing import List


class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        ROW = len(matrix)
        COL = len(matrix[0])

        def dfs(r, c, prev):
            if r < 0 or r >= ROW or c < 0 or c >= COL or matrix[r][c] <= prev:
                return 0
            if (r, c) in dp:
                return dp[(r, c)]
            res = 1
            res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))
            res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))
            dp[(r, c)] = res
            return res

        for i in range(ROW):
            for j in range(COL):
                dfs(i, j, -1)

        return max(dp.values())


s = Solution()
print(s.longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]))

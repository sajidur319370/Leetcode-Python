from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        main_diags = set()
        anti_diags = set()
        res = []
        board = [["."] * n for i in range(n)]

        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            for c in range(n):
                if c in cols or (r - c) in main_diags or (r + c) in anti_diags:
                    continue
                cols.add(c)
                main_diags.add(r - c)
                anti_diags.add(r + c)
                board[r][c] = "Q"
                backtrack(r + 1)
                cols.remove(c)
                main_diags.remove(r - c)
                anti_diags.remove(r + c)
                board[r][c] = "."

        backtrack(0)
        return res


# Time:O(N!)
# Space:O(N^2)

sn = Solution()
print(sn.solveNQueens(4))
print(sn.solveNQueens(8))

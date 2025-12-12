class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        main_diags = set()
        anti_diags = set()
        res = 0

        def backtrack(r):
            if r == n:
                nonlocal res
                res += 1
                return
            for c in range(n):
                if c not in cols and (r - c) not in main_diags and (r + c) not in anti_diags:
                    cols.add(c)
                    main_diags.add(r - c)
                    anti_diags.add(r + c)

                    backtrack(r + 1)

                    cols.remove(c)
                    main_diags.remove(r - c)
                    anti_diags.remove(r + c)

        backtrack(0)
        return res


# Time:O(N!)
# Space:O(N)

sn = Solution()
print(sn.totalNQueens(4))
print(sn.totalNQueens(9))

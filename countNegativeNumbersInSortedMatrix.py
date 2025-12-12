from typing import List


class Solution:
    def bin_search(self, arr):
        l = 0
        r = len(arr) - 1
        while l <= r:
            m = (l + r) // 2
            if arr[m] >= 0:
                l = m + 1
            else:
                r = m - 1
        return l

    def countNegatives(self, grid: List[List[int]]) -> int:
        res = 0
        for row in grid:
            neg_start_idx = self.bin_search(row)
            neg_cnt = len(row) - neg_start_idx
            res += neg_cnt
        return res


# Time(m*logN)
# Space(1)

sn = Solution()
print(sn.countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]))

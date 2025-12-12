import bisect
from typing import List


class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        n = len(intervals)
        res = [-1] * n
        start_val_idx = [(start, i) for i, (start, end) in enumerate(intervals)]
        sorted_start = sorted(start_val_idx)
        start_val = [start for start, i in sorted_start]
        start_idx = [i for start, i in sorted_start]

        for i, (start, end) in enumerate(intervals):
            # Binary Search for the end val
            # which is greater than or equal to start
            idx = bisect.bisect_left(start_val, end)
            if idx < n:
                res[i] = start_idx[idx]

        return res


# Time:O(N*logN)
# Space:O(N)

sn = Solution()
print(sn.findRightInterval([[1, 2]]))
print(sn.findRightInterval([[3, 4], [2, 3], [1, 2]]))
print(sn.findRightInterval([[1, 4], [2, 3], [3, 4]]))

from typing import List


class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        # Sort by start asc, end desc
        intervals.sort(key=lambda x: (x[0], -x[1]))
        res = [intervals[0]]
        for new_start, new_end in intervals[1:]:
            old_start, old_end = res[-1]
            if old_start <= new_start and old_end >= new_end:
                continue
            res.append([new_start, new_end])

        return len(res)


# Time:O(N Log N)
# Space:O(N)

sn = Solution()
print(sn.removeCoveredIntervals([[1, 4], [3, 6], [2, 8]]))
print(sn.removeCoveredIntervals([[1, 4], [2, 3]]))

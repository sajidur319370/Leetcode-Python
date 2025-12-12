from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])  # sort by start time
        res = [intervals[0]]
        count = 0
        for i in range(1, len(intervals)):
            if res[-1][1] > intervals[i][0]:  # overlap
                count += 1
                if res[-1][1] > intervals[i][1]:
                    res[-1] = intervals[i]
            else:
                res.append(intervals[i])
        return count


# Time:O(O(N*logN))
# Space:O(N)

sn = Solution()
print(sn.eraseOverlapIntervals(intervals=[[1, 2], [2, 3], [3, 4], [1, 3]]))
print(sn.eraseOverlapIntervals(intervals=[[1, 2], [1, 2], [1, 2]]))
print(sn.eraseOverlapIntervals(intervals=[[1, 2], [2, 3]]))
print(sn.eraseOverlapIntervals(intervals=[[0, 2], [1, 3], [2, 4], [3, 5], [4, 6]]))

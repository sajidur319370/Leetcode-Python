from bisect import bisect_left
from typing import List


class SummaryRanges:

    def __init__(self):
        self.intervals = []

    def addNum(self, value: int) -> None:
        new_interval = [value, value]
        i = bisect_left(self.intervals, new_interval)
        print("Bisect i:", i)

        # Merge with previous interval if overlapping or adjacent
        if i > 0 and self.intervals[i - 1][1] + 1 >= value:
            i -= 1
        # Merge all overlapping intervals
        while i < len(self.intervals) and self.intervals[i][0] - 1 <= value <= self.intervals[i][1] + 1:
            new_interval[0] = min(new_interval[0], self.intervals[i][0])
            new_interval[1] = max(new_interval[1], self.intervals[i][1])
            del self.intervals[i]

        self.intervals.insert(i, new_interval)

    def getIntervals(self) -> List[List[int]]:
        return self.intervals


# Time: O(n)
# Space: O(n)

summaryRanges = SummaryRanges()
print(summaryRanges.addNum(1))  # arr = [1]
print(summaryRanges.getIntervals())  # return [[1, 1]]
print(summaryRanges.addNum(3))  # arr = [1, 3]
print(summaryRanges.getIntervals())  # return [[1, 1], [3, 3]]
print(summaryRanges.addNum(7))  # arr = [1, 3, 7]
print(summaryRanges.getIntervals())  # return [[1, 1], [3, 3], [7, 7]]
print(summaryRanges.addNum(2))  # arr = [1, 2, 3, 7]
print(summaryRanges.getIntervals())  # return [[1, 3], [7, 7]]
print(summaryRanges.addNum(6))  # arr = [1, 2, 3, 6, 7]
print(summaryRanges.getIntervals())  # return [[1, 3], [6, 7]]

import heapq
from collections import defaultdict
from typing import List


class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        dict = defaultdict(list)
        min_start_day, max_end_day = float("inf"), 0
        for start, end in events:
            dict[start].append(end)
            min_start_day = min(min_start_day, start)
            max_end_day = max(max_end_day, end)
        min_heap = []
        max_events = 0
        for day in range(min_start_day, max_end_day + 1):
            while min_heap and min_heap[0] < day:
                heapq.heappop(min_heap)
            for end_day in dict[day]:
                heapq.heappush(min_heap, end_day)
            if min_heap:
                max_events += 1
                heapq.heappop(min_heap)
        return max_events


sn = Solution()
print(sn.maxEvents([[1, 2], [2, 3], [3, 4], [1, 2]]))

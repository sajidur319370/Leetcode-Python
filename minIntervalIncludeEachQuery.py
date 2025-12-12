import heapq
from typing import List


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        minHeap = []
        queryResult = {}
        idx = 0
        for query in sorted(queries):
            while idx < len(intervals) and intervals[idx][0] <= query:
                left, right = intervals[idx]
                heapq.heappush(minHeap, ((right - left + 1), right))
                idx += 1
            while minHeap and minHeap[0][1] < query:
                heapq.heappop(minHeap)
            if minHeap:
                queryResult[query] = minHeap[0][0]
            else:
                queryResult[query] = -1
        result = []
        for query in queries:
            result.append(queryResult[query])
        return result


# Time: O((n+m) log n + m log m)
# Space: O(n + m)

sn = Solution()
print(sn.minInterval(intervals=[[1, 4], [2, 4], [3, 6], [4, 4]], queries=[2, 3, 4, 5]))
print(sn.minInterval(intervals=[[2, 3], [2, 5], [1, 8], [20, 25]], queries=[2, 19, 5, 22]))

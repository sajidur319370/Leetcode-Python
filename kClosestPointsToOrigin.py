import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_pq = []
        for x, y in points:
            dist = -(x * x + y * y)
            heapq.heappush(min_pq, (dist, x, y))
            if len(min_pq) > k:
                heapq.heappop(min_pq)

        return [[x, y] for (dist, x, y) in min_pq]


s = Solution()
print(s.kClosest([[0, 1], [1, 0], [1, 2], [2, 1], [3, 4]], 3))

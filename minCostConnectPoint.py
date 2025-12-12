import heapq
from typing import List


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        min_heap = [(0, 0)]
        seen = set()
        total_cost = 0
        while len(seen) < n:
            dist, i = heapq.heappop(min_heap)
            if i in seen:
                continue
            seen.add(i)
            total_cost += dist
            xi, yi = points[i]
            for j in range(n):
                if j not in seen:
                    xj, yj = points[j]
                    nei_dist = abs(xj - xi) + abs(yj - yi)
                    heapq.heappush(min_heap, (nei_dist, j))
        return total_cost


# TIME:O(N*N*logN)


sn = Solution()
print(sn.minCostConnectPoints([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]))
print(sn.minCostConnectPoints([[3, 12], [-2, 5], [-4, 1]]))

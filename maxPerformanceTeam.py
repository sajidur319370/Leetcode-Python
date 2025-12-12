import heapq
from typing import List


class Solution:
    def maxPerformance(self, n: int, speed: List[int], efficiency: List[int], k: int) -> int:
        efficiency_speed_tuples = [(e, s) for e, s in zip(efficiency, speed)]
        efficiency_speed_tuples.sort(reverse=True)
        result = 0
        total_speed = 0
        min_heap = []
        for efficiency_individual, speed_individual in efficiency_speed_tuples:
            if len(min_heap) == k:
                total_speed -= heapq.heappop(min_heap)
            total_speed += speed_individual
            heapq.heappush(min_heap, speed_individual)
            result = max(result, total_speed * efficiency_individual)
        return result % ((10 ** 9) + 7)


# Time: O(n log n+n log k)
# Space: O(n)

sn = Solution()
print(sn.maxPerformance(n=6, speed=[2, 10, 3, 1, 5, 8], efficiency=[5, 4, 3, 9, 7, 2], k=2))
print(sn.maxPerformance(n=6, speed=[2, 10, 3, 1, 5, 8], efficiency=[5, 4, 3, 9, 7, 2], k=3))
print(sn.maxPerformance(n=6, speed=[2, 10, 3, 1, 5, 8], efficiency=[5, 4, 3, 9, 7, 2], k=4))

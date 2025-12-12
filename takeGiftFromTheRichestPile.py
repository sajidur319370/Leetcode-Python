import heapq
import math
from typing import List


class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        min_heap = []
        for index, element in enumerate(gifts):
            heapq.heappush(min_heap, (-element, index))

        while k > 0:
            lowest, index = heapq.heappop(min_heap)
            lowest = -math.floor(math.sqrt(-lowest))
            heapq.heappush(min_heap, (lowest, index))
            k -= 1
        res = sum(-x for x, _ in min_heap)
        return res


sn = Solution()
print(sn.pickGifts([25, 64, 9, 4, 100], 4))

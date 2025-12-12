import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heapq = []
        for num in nums:
            heapq.heappush(min_heapq, num)
            if (len(min_heapq)) > k:
                heapq.heappop(min_heapq)

        return min_heapq[0]


m = Solution()
print(m.findKthLargest([1, 2, 3, 4, 6, 8, 3, 2, 5], 3))

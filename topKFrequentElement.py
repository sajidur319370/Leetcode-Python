import heapq
from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        min_pq = []
        counter = Counter(nums)
        for num, count in counter.items():
            heapq.heappush(min_pq, (count, num))
            if len(min_pq) > k:
                heapq.heappop(min_pq)
        return [n for f, n in min_pq]


s = Solution()
print(s.topKFrequent([1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 4], 2))

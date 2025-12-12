import heapq
from typing import List


class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        min_heap = []
        for index, element in enumerate(nums):
            heapq.heappush(min_heap, (element, index))

        while k > 0:
            lowest, index = heapq.heappop(min_heap)
            lowest *= multiplier
            heapq.heappush(min_heap, (lowest, index))
            k -= 1
        n = len(min_heap)
        res = [0] * n  # make an array of size n

        for element, index in min_heap:
            res[index] = element
        return res


sn = Solution()
print(sn.getFinalState([2, 1, 3, 5, 6], 5, 2))
print(sn.getFinalState([1, 3], 3, 4))

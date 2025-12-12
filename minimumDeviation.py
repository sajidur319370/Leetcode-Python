import heapq
from typing import List


class Solution:
    def minimumDeviation(self, nums: List[int]) -> int:
        min_heap = []
        max_val = 0
        for n in nums:
            temp = n
            while n % 2 == 0:
                n //= 2
            heapq.heappush(min_heap, (n, max(temp, 2 * n)))
            max_val = max(max_val, n)
        res = float('inf')
        while len(min_heap) == len(nums):
            n, m = heapq.heappop(min_heap)
            res = min(res, max_val - n)
            if n < m:
                heapq.heappush(min_heap, (n * 2, m))
                max_val = max(max_val, n * 2)
        return res


# Time:O(N logN *logM)
# Space:O(N)

sn = Solution()
print(sn.minimumDeviation([1, 2, 3, 4]))
print(sn.minimumDeviation([4, 1, 5, 20, 3]))
print(sn.minimumDeviation([2, 10, 8]))

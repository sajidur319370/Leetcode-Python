import heapq
from typing import List


class Solution:
    def kthLargestNumber(self, nums: List[str], k: int) -> str:
        maxHeap = [-int(num) for num in nums]
        heapq.heapify(maxHeap)

        while k > 1:
            heapq.heappop(maxHeap)
            k -= 1
        return str(-maxHeap[0])


# Time Complexity:O(n*m + k log n)
# Space Complexity:O(n)

sn = Solution()
print(sn.kthLargestNumber(nums=["3", "6", "7", "10"], k=4))

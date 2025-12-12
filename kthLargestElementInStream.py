import heapq
from typing import List


class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


# Time: O(N*logK)
# Space: O(k)

sn = KthLargest(3, [4, 5, 8, 2])
print(sn.add(3))
print(sn.add(5))
print(sn.add(10))
print(sn.add(9))
print(sn.add(4))

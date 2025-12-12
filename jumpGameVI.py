from collections import deque
from typing import List


class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        q = deque([(nums[0], 0)])
        for i in range(1, len(nums)):  # [1, -1, -2, 4, -7, 3]
            while q and q[0][1] + k < i:
                q.popleft()
            cost = nums[i] + q[0][0]
            while q and cost >= q[-1][0]:
                q.pop()
            q.append((cost, i))
        return q[-1][0]


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.maxResult(nums=[1, -1, -2, 4, -7, 3], k=2))
print(sn.maxResult(nums=[10, -5, -2, 4, 0, 3], k=3))
print(sn.maxResult(nums=[1, -5, -20, 4, -1, 3, -6, -3], k=2))

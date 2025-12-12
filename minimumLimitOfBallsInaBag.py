import math
from typing import List


class Solution:
    def minimumSize(self, nums: List[int], maxOperations: int) -> int:

        def can_divide(max_balls):
            op = 0
            for num in nums:
                op += math.ceil(num / max_balls) - 1
            if op > maxOperations:
                return False
            return True

        max_num = max(nums)
        left = 1
        right = max_num
        ans = right
        while left <= right:
            mid = (left + right) // 2
            if can_divide(mid):
                right = mid - 1
                ans = mid
            else:
                left = mid + 1
        return ans


sn = Solution()
print(sn.minimumSize([6], 2))
print(sn.minimumSize([7], 2))
print(sn.minimumSize([8], 2))
print(sn.minimumSize([9], 2))
print(sn.minimumSize([2, 4, 8, 2], 4))

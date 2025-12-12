from typing import List


class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()
        return nums[-1] * nums[-2] - nums[0] * nums[1]


sn = Solution()
print(sn.maxProductDifference([4, 2, 5, 9, 7, 4, 8]))

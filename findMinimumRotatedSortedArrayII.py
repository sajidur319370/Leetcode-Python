from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            elif nums[m] < nums[r]:
                r = m
            else:
                r -= 1  # nums[m] == nums[r]
        return nums[l]


# Time:O(LogN)
# Space:O(1)

sn = Solution()
print(sn.findMin([1, 3, 5]))
print(sn.findMin([2, 2, 2, 0, 1]))

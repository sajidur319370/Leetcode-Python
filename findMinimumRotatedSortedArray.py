from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        return nums[l]


# Time:O(LogN)
# Space:O(1)

sn = Solution()
print(sn.findMin([3, 4, 5, 1, 2]))
print(sn.findMin([4, 5, 6, 7, 0, 1, 2]))
print(sn.findMin([11, 13, 15, 17]))

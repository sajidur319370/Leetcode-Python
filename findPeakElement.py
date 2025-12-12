from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] < nums[mid + 1]:
                l = mid + 1
            else:
                r = mid
        return l


# Time:O(logN)
# Space:O(1)

sn = Solution()
print(sn.findPeakElement([1, 2, 1, 3, 5, 6, 4]))

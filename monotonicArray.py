from typing import List


class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        l, r = 0, len(nums) - 1
        while l < r:
            if nums[0] <= nums[r]:
                if nums[l] <= nums[l + 1]:
                    l += 1
                else:
                    return False
            else:
                if nums[l] >= nums[l + 1]:
                    l += 1
                else:
                    return False
        return True


sn = Solution()
print(sn.isMonotonic([1, 3, 2]))
print(sn.isMonotonic([1, 2, 3]))
print(sn.isMonotonic([1, 2, 2, 3, 1]))
print(sn.isMonotonic([4, 3, 2, 2, 1]))
print(sn.isMonotonic([4, 3, 2, 3, 1]))

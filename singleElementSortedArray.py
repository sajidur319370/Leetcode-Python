from typing import List


class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            if m % 2 == 1:
                m -= 1
            if nums[m] == nums[m + 1]:
                l = m + 2
            else:
                r = m
        return nums[l]


# Time: O(log n)
# Space: O(1)

sn = Solution()
print(sn.singleNonDuplicate(nums=[1, 1, 2, 3, 3, 4, 4, 8, 8]))
print(sn.singleNonDuplicate(nums=[1, 1, 2, 2, 3, 3, 4, 8, 8]))

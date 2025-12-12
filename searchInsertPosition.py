from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        n = len(nums)
        L = 0
        R = n - 1
        middle = 0
        while L <= R:
            middle = (L + R) // 2
            if nums[middle] < target:
                L = middle + 1
            elif nums[middle] > target:
                R = middle - 1
            else:
                return middle

        if nums[middle] < target:
            return middle + 1
        else:
            return middle


s = Solution()
print(s.searchInsert([1, 3, 5, 6], 5))
print(s.searchInsert([1, 3, 5, 6], 2))
print(s.searchInsert([1, 3, 5, 6], 7))

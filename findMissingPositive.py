from typing import List


class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        if not nums or 1 not in nums:
            return 1
        for i in range(n):
            if nums[i] <= 0 or nums[i] > n:
                nums[i] = 1
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] > 0:
                nums[idx] *= -1

        for i in range(n):
            if nums[i] > 0:
                return i + 1
        return n + 1


sn = Solution()
print(sn.firstMissingPositive([1, 2, 0]))
print(sn.firstMissingPositive([3, 4, -1, 1]))
print(sn.firstMissingPositive([7, 8, 9, 11, 12]))

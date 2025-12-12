from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = 0
        for j in range(len(nums)):
            if nums[j] != 0:
                nums[j], nums[i] = nums[i], nums[j]
                i += 1
        print(nums)


sn = Solution()
print(sn.moveZeroes([0, 1, 0, 0, 3, 2]))
print(sn.moveZeroes([1, 0, 3, 2, 0]))
print(sn.moveZeroes([0, 4, 0, 0, 1, 0]))
print(sn.moveZeroes([0, 0, 0, 0]))

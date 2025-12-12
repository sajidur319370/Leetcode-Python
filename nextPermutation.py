from typing import List


class Solution:
    def nextPermutation(self, nums: List[int]) -> List[int]:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        # Step 1: find pivot
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i == -1:  # last permutation
            nums.reverse()
            return nums
        # Step 2: find successor
        j = n - 1
        while nums[j] <= nums[i]:
            j -= 1
        # Step 3: swap pivot and successor
        nums[i], nums[j] = nums[j], nums[i]
        # Step 4: reverse suffix
        nums[i + 1:] = reversed(nums[i + 1:])

        return nums


# Time:O(N)
# Space:O(1)

sn = Solution()
print(sn.nextPermutation([1, 2, 3, 4, 5, 6, 7]))
print(sn.nextPermutation([7, 6, 5, 4, 3, 2, 1]))
print(sn.nextPermutation([1, 2, 3, 5, 6, 4, 7]))
print(sn.nextPermutation([3, 1, 5, 6, 4, 7, 2]))

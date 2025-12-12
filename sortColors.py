from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0, 0, 0]
        for color in nums:
            count[color] += 1
        R, W, B = count
        nums[:R] = [0] * R
        nums[R : R + W] = [1] * W
        nums[R + W :] = [2] * B
        print(nums)
        # Time: O(N+K)


sn = Solution()
print(sn.sortColors([2, 0, 2, 1, 1, 0]))

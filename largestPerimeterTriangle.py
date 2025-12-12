from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort(reverse=True)
        for i in range(len(nums) - 2):
            a, b, c = nums[i], nums[i + 1], nums[i + 2]
            if b + c > a:
                return a + b + c
        return 0


# Time:O(N*logN)
# Space:O(1)

sn = Solution()
print(sn.largestPerimeter(nums=[2, 1, 2]))
print(sn.largestPerimeter(nums=[1, 2, 1, 10]))

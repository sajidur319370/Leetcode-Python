from typing import List


class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        n = len(nums)
        left_sum = 0
        total = sum(nums)

        for i in range(n):

            right_sum = total - left_sum - nums[i]

            if left_sum == right_sum:
                return i

            left_sum += nums[i]

        return -1


sn = Solution()
print(sn.findMiddleIndex([2, 3, -1, 8, 4]))

from typing import List


class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:

        n = len(nums)
        ans = 0
        i = 0
        sub_total = nums[0]
        while i < n - 1:
            if nums[i + 1] > nums[i]:
                sub_total += nums[i + 1]
            else:
                sub_total = nums[i + 1]
            i += 1
            ans = max(ans, sub_total)

        return ans


sn = Solution()
print(sn.maxAscendingSum([10, 20, 30, 5, 10, 50]))
print("=============================================")
print(sn.maxAscendingSum([12, 17, 15, 13, 10, 11, 12]))

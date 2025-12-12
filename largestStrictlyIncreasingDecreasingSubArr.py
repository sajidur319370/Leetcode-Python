from typing import List


class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        increasing_sub = 1
        decreasing_sub = 1
        ans = 1
        for i in range(len(nums) - 1):
            if nums[i + 1] > nums[i]:
                increasing_sub += 1
                decreasing_sub = 1
            elif nums[i + 1] < nums[i]:
                increasing_sub = 1
                decreasing_sub += 1
            else:
                increasing_sub = 1
                decreasing_sub = 1
            ans = max(ans, increasing_sub, decreasing_sub)
        return ans


sn = Solution()
print(sn.longestMonotonicSubarray([1, 4, 4, 3, 3, 2]))
print(sn.longestMonotonicSubarray([1, 2, 6, 3, 3, 4, 5, 7, 7]))
print(sn.longestMonotonicSubarray([1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 2, 1]))

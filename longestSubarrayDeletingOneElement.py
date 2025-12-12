from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        res = 0
        zero_cnt = 0
        l = 0
        r = 0
        for r in range(len(nums)):
            if nums[r] == 0:
                zero_cnt += 1
            while zero_cnt > 1:
                if nums[l] == 0:
                    zero_cnt -= 1
                l += 1
            res = max(res, r - l)
        return res


# Time:O(N)
# Space: O(1)

sn = Solution()
print(sn.longestSubarray([1, 1, 0, 1]))
print(sn.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]))

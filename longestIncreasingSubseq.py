from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        l = len(nums)
        dp = [1]*l
        for i in range(1,l):
            for j in range(i):
                if nums[i]>nums[j]:
                    dp[i] = max(dp[i],1+dp[j])
        return max(dp)



s = Solution()
print(s.lengthOfLIS([10,9,2,5,3,7,101,18]))
from typing import List


class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        l = len(nums)
        dp = [1]*l
        count = [1]*l
        max_length = 0
        result = 0
        for i in range(l):
            for j in range(i):
                if nums[i]>nums[j]:
                    if dp[j]+1 > dp[i]:
                        dp[i] = dp[j]+1
                        count[i] = count[j]
                    elif dp[j]+1 == dp[i]:
                        count[i] += count[j]
            if dp[i]>max_length:
                max_length = dp[i]
                result = count[i]
            elif dp[i] == max_length:
                result+= count[i]

        return result



s = Solution()
print(s.findNumberOfLIS([1,3,5,4,7]))